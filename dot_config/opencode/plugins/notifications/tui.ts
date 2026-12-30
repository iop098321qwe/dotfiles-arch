import { Plugin } from "@opencode/plugin/tui"
import type { AttentionSoundName } from "@opencode/plugin/tui/context"
import { execFile } from "node:child_process"
import { readFileSync } from "node:fs"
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
  done: { label: "Task completed", when: "blurred", urgency: "critical", timeout: 0, sound: "done" },
  permission: { label: "Permission requested", when: "always", urgency: "critical", timeout: 0, sound: "permission" },
  question: { label: "Question asked", when: "always", urgency: "critical", timeout: 0, sound: "question" },
  error: { label: "Task failed", when: "always", urgency: "critical", timeout: 0, sound: "error" },
  subagent: { label: "Subagent completed", when: "blurred", urgency: "normal", timeout: 5000, sound: "subagent_done" },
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

    let blurred = false
    const focus = () => { blurred = false }
    const blur = () => { blurred = true }
    renderer.on("focus", focus)
    renderer.on("blur", blur)

    function notify(sessionID: string, rule: Rule) {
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
        "-t", String(rule.timeout), `--body-text=${message}`, title, "--exec", ...action,
      ]
      execFile("omarchy", args, { timeout: 3000 }, (error, stdout) => {
        if (error) {
          void attention.notify({ title, message, notification: { when: "always" }, sound: false })
          return
        }
        // Omarchy otherwise imposes a 16-second minimum on normal notifications.
        const id = stdout.trim()
        if (rule.timeout > 0 && /^\d+$/.test(id)) {
          setTimeout(() => {
            execFile("omarchy-shell", ["notifications", "dismissId", id], { timeout: 3000 }, () => {})
          }, rule.timeout)
        }
      })
    }

    const pending = new Set<string>()
    const finished = new Set<string>()
    const stop = [
      data.on("permission.asked", ({ data: request }) => {
        if (pending.has(request.id)) return
        pending.add(request.id)
        notify(request.sessionID, rules.permission)
      }),
      data.on("permission.replied", (event) => pending.delete(event.data.requestID)),
      data.on("form.created", ({ data: { form } }) => {
        if (pending.has(form.id)) return
        pending.add(form.id)
        notify(form.sessionID, rules.question)
      }),
      data.on("form.replied", (event) => pending.delete(event.data.id)),
      data.on("form.cancelled", (event) => pending.delete(event.data.id)),
      data.on("session.execution.started", (event) => finished.delete(event.data.sessionID)),
      data.on("session.deleted", (event) => finished.delete(event.data.sessionID)),
      data.on("session.execution.interrupted", (event) => finished.add(event.data.sessionID)),
      data.on("session.execution.failed", ({ data: { sessionID, error } }) => {
        if (finished.has(sessionID)) return
        finished.add(sessionID)
        notify(sessionID, rules.error)
        // Keep error details in the terminal, off the desktop and lock screen.
        ui.toast.show({ sessionID, title: "Session failed", message: error.message, variant: "error" })
      }),
      data.on("session.execution.succeeded", ({ data: { sessionID } }) => {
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
      renderer.off("focus", focus)
      renderer.off("blur", blur)
      stop.forEach((unsubscribe) => unsubscribe())
    }
  },
})
