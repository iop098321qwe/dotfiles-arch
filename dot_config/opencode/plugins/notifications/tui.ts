import { Plugin } from "@opencode/plugin/tui"
import type { AttentionSoundName } from "@opencode/plugin/tui/context"
import { execFile } from "node:child_process"
import { readFileSync } from "node:fs"
import { createServer } from "node:net"
import { homedir } from "node:os"
import { basename, join } from "node:path"

// Desktop timing is in milliseconds. Omarchy keeps critical alerts until dismissed.
// Set when to "off" to mute just the popup, or sound to false to mute the chime.
type Rule = {
  label: string
  when: "always" | "blurred" | "off"
  urgency: "low" | "normal" | "critical"
  timeout: number
  sound: AttentionSoundName | false
}
const rules: Record<"done" | "permission" | "question" | "error" | "subagent", Rule> = {
  done: { label: "Task completed", when: "always", urgency: "critical", timeout: 0, sound: "done" },
  permission: { label: "Permission requested", when: "always", urgency: "critical", timeout: 0, sound: "permission" },
  question: { label: "Question asked", when: "always", urgency: "critical", timeout: 0, sound: "question" },
  error: { label: "Task failed", when: "always", urgency: "critical", timeout: 0, sound: "error" },
  subagent: { label: "Subagent completed", when: "always", urgency: "normal", timeout: 5000, sound: "subagent_done" },
}

export default Plugin.define({
  id: "grymm.notifications",
  setup({ data, renderer, attention, ui }) {
    // Bind clicks to this TUI, even if the notification outlives its process.
    const config = process.env.XDG_CONFIG_HOME || join(homedir(), ".config")
    const helper = join(config, "opencode/plugins/notifications/focus.py")
    const stat = readFileSync("/proc/self/stat", "utf8")
    const started = stat.slice(stat.lastIndexOf(")") + 2).split(" ")[19]
    const action = ["/usr/bin/python3", "-I", helper, String(process.pid), started]
    if (process.env.TMUX && process.env.TMUX_PANE) action.push(process.env.TMUX, process.env.TMUX_PANE)

    // Each TUI owns one socket in the user's private runtime directory. The
    // helper sends one session ID per connection, then closes it.
    const runtime = process.env.XDG_RUNTIME_DIR || `/run/user/${process.getuid!()}`
    const path = join(runtime, `opencode-tabs-${process.pid}-${started}.sock`)
    const tabs = createServer((socket) => {
      let id = ""
      socket.setTimeout(1500, () => socket.destroy())
      socket.on("error", () => socket.destroy())
      socket.on("data", (chunk) => {
        id += chunk.toString()
        if (id.length > 256) socket.destroy()
      })
      socket.on("end", () => {
        if (!/^ses_[\w-]+$/.test(id) || !data.session.get(id)) return
        if (!ui.tabs.focus(id)) ui.router.navigate({ type: "session", sessionID: id })
      })
    })
    tabs.on("error", () => {
      ui.toast.show({ message: "Could not enable notification tab switching", variant: "error" })
    })
    tabs.listen(path)

    let blurred = false
    const focus = () => { blurred = false }
    const blur = () => { blurred = true }
    renderer.on("focus", focus)
    renderer.on("blur", blur)

    function dismiss(id: string) {
      execFile("omarchy-shell", ["notifications", "dismissId", id], { timeout: 3000 }, () => {})
    }

    type PermissionGroup = {
      requests: Set<string>
      timer?: ReturnType<typeof setTimeout>
      notificationID?: string
    }
    const permissions = new Map<string, PermissionGroup>()

    function notify(sessionID: string, rule: Rule, group?: PermissionGroup) {
      const session = data.session.get(sessionID)
      const project = session && data.project.get(session.projectID)
      const name = project?.name || basename(project?.canonical || session?.location.directory || "")
      const title = name ? `${rule.label} · ${name}` : rule.label
      const message = session?.title || sessionID

      // Keep OpenCode's configured sounds and volume, including while focused.
      if (rule.sound) {
        void attention.notify({ title, message, notification: false, sound: { name: rule.sound, when: "always" } })
      }
      if (rule.when === "off" || (rule.when === "blurred" && !blurred)) return

      const args = [
        "notification", "send", "--app-name", "OpenCode", "-p", "-u", rule.urgency,
        "-t", String(rule.timeout), `--body-text=${message}`, title,
        "--exec", ...action, "--session", data.session.root(sessionID),
      ]
      execFile("omarchy", args, { timeout: 3000 }, (error, stdout) => {
        const id = stdout?.trim()
        // A reply can arrive while Omarchy is still returning the popup ID.
        if (group && permissions.get(sessionID) !== group) {
          if (id && /^\d+$/.test(id)) dismiss(id)
          return
        }
        if (error) {
          void attention.notify({ title, message, notification: { when: "always" }, sound: false })
          return
        }
        // Omarchy otherwise imposes a 16-second minimum on normal notifications.
        if (!id || !/^\d+$/.test(id)) return
        if (group) group.notificationID = id
        if (rule.timeout > 0) setTimeout(() => dismiss(id), rule.timeout)
      })
    }

    function clearPermissions(sessionID: string) {
      const group = permissions.get(sessionID)
      if (!group) return
      permissions.delete(sessionID)
      if (group.timer) clearTimeout(group.timer)
      if (group.notificationID) dismiss(group.notificationID)
    }

    // Autoaccept still emits permission.asked. Give the client time to reply,
    // and keep a single alert per session while genuine requests overlap.
    function queuePermission(sessionID: string, requestID: string) {
      const existing = permissions.get(sessionID)
      if (existing) {
        existing.requests.add(requestID)
        return
      }
      const group: PermissionGroup = { requests: new Set([requestID]) }
      permissions.set(sessionID, group)
      group.timer = setTimeout(async () => {
        const initial = [...group.requests]
        try {
          await data.session.permission.sync(sessionID)
          if (permissions.get(sessionID) !== group) return
          const open = data.session.permission.list(sessionID)
          if (open) {
            for (const id of initial) {
              if (!open.some((request) => request.id === id)) group.requests.delete(id)
            }
          }
        } catch {
          // Keep the event-based alert if the pending list is unavailable.
        }
        if (permissions.get(sessionID) !== group) return
        if (!group.requests.size) return clearPermissions(sessionID)
        notify(sessionID, rules.permission, group)
      }, 1000)
    }

    const pending = new Set<string>()
    const finished = new Set<string>()
    const stop = [
      data.on("permission.asked", ({ data: request }) => queuePermission(request.sessionID, request.id)),
      data.on("permission.replied", ({ data: { requestID } }) => {
        for (const [sessionID, group] of permissions) {
          if (group.requests.delete(requestID) && !group.requests.size) clearPermissions(sessionID)
        }
      }),
      data.on("form.created", ({ data: { form } }) => {
        if (pending.has(form.id)) return
        pending.add(form.id)
        notify(form.sessionID, rules.question)
      }),
      data.on("form.replied", (event) => pending.delete(event.data.id)),
      data.on("form.cancelled", (event) => pending.delete(event.data.id)),
      data.on("session.execution.started", (event) => finished.delete(event.data.sessionID)),
      data.on("session.deleted", ({ data: { sessionID } }) => {
        clearPermissions(sessionID)
        finished.delete(sessionID)
      }),
      data.on("session.execution.interrupted", ({ data: { sessionID } }) => {
        clearPermissions(sessionID)
        finished.add(sessionID)
      }),
      data.on("session.execution.failed", ({ data: { sessionID, error } }) => {
        clearPermissions(sessionID)
        if (finished.has(sessionID)) return
        finished.add(sessionID)
        notify(sessionID, rules.error)
        // Keep error details in the terminal, off the desktop and lock screen.
        ui.toast.show({ sessionID, title: "Session failed", message: error.message, variant: "error" })
      }),
      data.on("session.execution.succeeded", ({ data: { sessionID } }) => {
        clearPermissions(sessionID)
        if (finished.has(sessionID)) return
        const child = data.session.get(sessionID)?.parentID
        // A child reporting back will wake its parent for another turn.
        if (!child && data.session.family(sessionID).some((id) =>
          data.session.get(id)?.parentID === sessionID && data.session.status(id) === "running"
        )) return
        finished.add(sessionID)
        notify(sessionID, child ? rules.subagent : rules.done)
      }),
    ]
    return () => {
      tabs.close()
      renderer.off("focus", focus)
      renderer.off("blur", blur)
      stop.forEach((unsubscribe) => unsubscribe())
      for (const sessionID of permissions.keys()) clearPermissions(sessionID)
    }
  },
})
