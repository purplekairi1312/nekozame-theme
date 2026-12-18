-- nekozame for Neovim. generated from palette.toml by generate.py; edit the palette there.
-- use it: copy to ~/.config/nvim/colors/nekozame.lua, then :colorscheme nekozame
-- (or vim.cmd.colorscheme("nekozame") in init.lua)
vim.cmd("highlight clear")
if vim.fn.exists("syntax_on") == 1 then vim.cmd("syntax reset") end
vim.o.background = "dark"
vim.o.termguicolors = true
vim.g.colors_name = "nekozame"

local c = {
  bg = "{{bg}}", panel = "{{panel}}", deep = "{{deep}}", raised = "{{raised}}",
  selection = "{{selection}}", region = "{{region}}", linenum = "{{linenum}}", dim = "{{dim}}",
  fg = "{{fg}}", muted = "{{muted}}", comment = "{{comment}}", lavender = "{{lavender}}",
  orchid = "{{orchid}}", pink = "{{pink}}", rose = "{{rose}}", link = "{{link}}", error = "{{error}}",
  violet = "{{violet}}", blue = "{{blue}}", cyan = "{{cyan}}", mint = "{{mint}}", green = "{{green}}",
  butter = "{{butter}}", peach = "{{peach}}",
}
local hl = function(group, spec) vim.api.nvim_set_hl(0, group, spec) end

-- the editor
hl("Normal", { fg = c.fg, bg = c.bg })
hl("NormalFloat", { fg = c.fg, bg = c.panel })
hl("FloatBorder", { fg = c.orchid, bg = c.panel })
hl("Cursor", { fg = c.deep, bg = c.orchid })
hl("CursorLine", { bg = c.panel })
hl("CursorLineNr", { fg = c.orchid, bold = true })
hl("LineNr", { fg = c.linenum })
hl("SignColumn", { bg = c.bg })
hl("ColorColumn", { bg = c.panel })
hl("Visual", { bg = c.region })
hl("Search", { fg = c.deep, bg = c.butter })
hl("IncSearch", { fg = c.deep, bg = c.orchid })
hl("CurSearch", { fg = c.deep, bg = c.orchid })
hl("MatchParen", { fg = c.orchid, bold = true, underline = true })
hl("StatusLine", { fg = c.pink, bg = c.deep })
hl("StatusLineNC", { fg = c.dim, bg = c.panel })
hl("TabLine", { fg = c.dim, bg = c.panel })
hl("TabLineSel", { fg = c.deep, bg = c.orchid, bold = true })
hl("TabLineFill", { bg = c.deep })
hl("WinSeparator", { fg = c.selection })
hl("Pmenu", { fg = c.fg, bg = c.panel })
hl("PmenuSel", { fg = c.deep, bg = c.orchid })
hl("PmenuSbar", { bg = c.raised })
hl("PmenuThumb", { bg = c.orchid })
hl("Folded", { fg = c.muted, bg = c.panel })
hl("NonText", { fg = c.raised })
hl("Whitespace", { fg = c.raised })
hl("Title", { fg = c.orchid, bold = true })
hl("Directory", { fg = c.blue })
hl("ErrorMsg", { fg = c.error, bold = true })
hl("WarningMsg", { fg = c.butter })
hl("ModeMsg", { fg = c.pink, bold = true })
hl("MoreMsg", { fg = c.mint })
hl("Question", { fg = c.mint })

-- code
hl("Comment", { fg = c.comment, italic = true })
hl("Constant", { fg = c.peach })
hl("String", { fg = c.mint })
hl("Character", { fg = c.mint })
hl("Number", { fg = c.butter })
hl("Float", { fg = c.butter })
hl("Boolean", { fg = c.peach })
hl("Identifier", { fg = c.lavender })
hl("Function", { fg = c.blue })
hl("Statement", { fg = c.violet })
hl("Keyword", { fg = c.violet })
hl("Conditional", { fg = c.violet })
hl("Repeat", { fg = c.violet })
hl("Operator", { fg = c.lavender })
hl("PreProc", { fg = c.rose })
hl("Type", { fg = c.cyan })
hl("Special", { fg = c.orchid })
hl("SpecialChar", { fg = c.orchid })
hl("Delimiter", { fg = c.muted })
hl("Underlined", { fg = c.link, underline = true })
hl("Todo", { fg = c.deep, bg = c.butter, bold = true })
hl("Error", { fg = c.error })
hl("@variable", { fg = c.lavender })
hl("@variable.builtin", { fg = c.rose })
hl("@variable.parameter", { fg = c.pink })
hl("@module", { fg = c.rose })
hl("@attribute", { fg = c.butter })
hl("@tag", { fg = c.orchid })
hl("@markup.heading", { fg = c.orchid, bold = true })
hl("@markup.link.url", { fg = c.link, underline = true })
hl("@markup.raw", { fg = c.mint })

-- diffs and diagnostics
hl("DiffAdd", { fg = c.green })
hl("DiffChange", { fg = c.butter })
hl("DiffDelete", { fg = c.error })
hl("Added", { fg = c.green })
hl("Changed", { fg = c.butter })
hl("Removed", { fg = c.error })
hl("DiagnosticError", { fg = c.error })
hl("DiagnosticWarn", { fg = c.butter })
hl("DiagnosticInfo", { fg = c.blue })
hl("DiagnosticHint", { fg = c.mint })
hl("DiagnosticUnderlineError", { undercurl = true, sp = c.error })
hl("DiagnosticUnderlineWarn", { undercurl = true, sp = c.butter })

-- the terminal inside Neovim
for i, col in ipairs({ "{{deep}}", "{{error}}", "{{green}}", "{{butter}}", "{{blue}}", "{{orchid}}", "{{cyan}}", "{{pink}}" }) do
  vim.g["terminal_color_" .. (i - 1)] = col
end
