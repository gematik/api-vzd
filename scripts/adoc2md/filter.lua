-- pandoc Lua filter used by adoc2md.py
-- Code blocks: exactly one language class (default "text") so that pandoc
-- writes fenced blocks that kramdown/rouge in the IG Publisher understands.
local lang_map = { txt = "text", c = "text", [""] = "text" }

function CodeBlock(el)
  local lang = el.classes[1] or ""
  lang = lang_map[lang] or lang
  el.classes = { lang }
  el.attributes = {}
  el.identifier = ""
  return el
end
