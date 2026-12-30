-- bootstrap lazy.nvim, LazyVim and your plugins
require("config.lazy")
require("obsidian")
require("yazi")
require('lspconfig').harper_ls.setup {
  -- Avoid a broken-stderr panic on shutdown: Automattic/harper#4734.
  -- Undo record: ~/.local/state/nvim/harper-stderr-workaround/README.md
  cmd = {
    "/bin/sh",
    "-c",
    'umask 077; exec /usr/bin/harper-ls --stdio 2>>"$1"',
    "harper-ls",
    vim.fn.stdpath("state") .. "/harper-ls.stderr.log",
  },
  settings = {
    ["harper-ls"] = {
      excludePatterns = {
        "*CHANGELOG*"
      }
    }
  }
}
-- Surfingkeys starts its headless host before attaching the first UI.
-- Defer Octo's GitHub scope check until an Octo command is actually used.
local host = "luafile " .. vim.env.HOME .. "/.Surfingkeys_NativeMessagingHosts/server.lua"
if vim.tbl_contains(vim.v.argv, host) then
  vim.o.guifont = "JetBrainsMono Nerd Font:h16"

  -- Surfingkeys closes the overlay on write. Quitting the host at the
  -- same time can drop the edit before the browser receives it.
  vim.api.nvim_create_autocmd("BufEnter", {
    pattern = "surfingkeys://*",
    callback = function(event)
      vim.keymap.set("n", "ZZ", function()
        return vim.bo.modified and "<Cmd>write<CR>" or "ZZ"
      end, { buffer = event.buf, expr = true, desc = "Save and close Surfingkeys" })
    end,
  })
else
  require("octo")
end
