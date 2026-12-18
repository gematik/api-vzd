#!/usr/bin/env python3
"""Convert an AsciiDoc document of this repository into an IG Publisher page.

Pipeline: AsciiDoc -> (pre-processing) -> asciidoctor (DocBook 5) -> pandoc
(Markdown restricted to what kramdown/Jekyll in the IG Publisher understands)
-> (post-processing) -> input/pagecontent/<page>.md

The result is a starting point: every page is reviewed and finished by hand.
The script is kept so that AsciiDoc changes on other branches (develop,
feature/*) can be converted the same way.

Usage:
    python3 scripts/adoc2md/adoc2md.py SOURCE.adoc TARGET.md [--lang de|en]
        [--history HISTORY.md]

Requirements: asciidoctor (>= 2.0), pandoc (>= 3.0), Python 3.9+.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent

# AsciiDoc document -> IG page (without .html); used to rewrite links.
PAGE_MAP = json.loads((HERE / "page-map.json").read_text(encoding="utf-8"))

PANDOC_FORMAT = (
    "markdown"
    "-grid_tables-multiline_tables-simple_tables"
    "-fenced_divs-bracketed_spans-raw_attribute-link_attributes"
    "-smart-escaped_line_breaks-fancy_lists-example_lists"
    "-superscript-subscript-strikeout-implicit_figures"
    "-citations-yaml_metadata_block-pandoc_title_block"
    "-fenced_code_attributes"
)

ADMONITION_LABELS = {
    "de": {"note": "Hinweis", "tip": "Tipp", "important": "Wichtig",
           "warning": "Warnung", "caution": "Achtung"},
    "en": {"note": "Note", "tip": "Tip", "important": "Important",
           "warning": "Warning", "caution": "Caution"},
}
ADMONITION_CLASS = {"note": "alert alert-info", "tip": "alert alert-info",
                    "important": "alert alert-warning",
                    "warning": "alert alert-warning",
                    "caution": "alert alert-danger"}

PLANTUML_DIR = REPO / "input" / "images-source"
LINK_FIXES = json.loads((HERE / "link-fixes.json").read_text(encoding="utf-8"))

IP_NOTICE = re.compile(
    r"#### (Scope|Geltungsbereich)\n\n"
    r"\*\*(Intellectual property/patent notice|Schutzrechts-/Patentrechtshinweis)\*\*\n\n"
    r"\*[^\n]*\*\n\n")


def artifact_index() -> tuple[dict[str, str], dict[str, str]]:
    """Map Simplifier slugs and canonical URLs to the IG artifact pages."""
    by_slug: dict[str, str] = {}
    by_url: dict[str, str] = {}
    for f in (REPO / "fsh-generated" / "resources").glob("*.json"):
        r = json.loads(f.read_text(encoding="utf-8"))
        if r.get("resourceType") not in ("StructureDefinition", "ValueSet",
                                         "CodeSystem", "SearchParameter"):
            continue
        page = f"{r['resourceType']}-{r['id']}.html"
        for key in (r.get("id"), r.get("name")):
            if isinstance(key, str):
                by_slug[key.lower()] = page
        if r.get("url"):
            by_url[r["url"]] = page
    return by_slug, by_url


# --------------------------------------------------------------------------
# pre-processing (AsciiDoc)
# --------------------------------------------------------------------------

def in_table(lines: list[str]) -> bool:
    """True if the AsciiDoc lines processed so far end inside a table."""
    return sum(1 for l in lines if re.match(r"^\|={3,}\s*$", l)) % 2 == 1


def preprocess(text: str, raw_store: list[str]) -> str:
    lines = text.split("\n")
    out: list[str] = []
    # The document title in the header is kept (asciidoctor needs it to read
    # the author line and attributes; it ends up in the DocBook <info>, which
    # pandoc does not render). Level-0 titles elsewhere are dropped.
    header_title = next((n for n, l in enumerate(lines)
                         if l.strip() and not l.startswith("//")), -1)
    if header_title >= 0 and not re.match(r"^= \S", lines[header_title]):
        header_title = -1
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # level-0 titles, logo images and toc macros are provided by the IG
        if (re.match(r"^= \S", line) and i != header_title) or stripped == "toc::[]":
            i += 1
            continue
        if re.match(r"^image::?gematik_logo\.(svg|png)\[", stripped):
            i += 1
            continue

        # collapsible example blocks -> markers (turned into <details>)
        m = re.match(r"^\[(.*%collapsible.*)\]$", stripped)
        if m:
            opened = "%open" in m.group(1)
            title = ""
            if out and re.match(r"^\.[^.\s]", out[-1].strip()):
                title = out.pop().strip()[1:]
            j = i + 1
            delim = lines[j].strip() if j < len(lines) else ""
            if re.match(r"^(={4,}|\*{4,})$", delim):
                end = j + 1
                while end < len(lines) and lines[end].strip() != delim:
                    end += 1
                marker = "COLLAPSESTARTOPEN" if opened else "COLLAPSESTART"
                out += ["", f"{marker}§{title}§", ""]
                # the block content is processed by the loop as well
                if end < len(lines):
                    lines[end] = "\nCOLLAPSEEND§\n"
                i = j + 1
                continue
        # block anchors [[id]] on their own line: pandoc drops ids of
        # paragraphs and tables, so emit an explicit anchor marker paragraph.
        # Anchors in front of section titles stay (they become heading ids).
        m = re.match(r"^\[\[([A-Za-z0-9_.:-]+)(?:,[^\]]*)?\]\]$", stripped)
        if m:
            k = i + 1
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k < len(lines) and not re.match(r"^={2,6} ", lines[k]):
                out += ["", f"ANCHOR§{m.group(1)}§", ""]
                i += 1
                continue
        # A list item directly after a paragraph line is no list in AsciiDoc
        # but was meant as one: separate it by a blank line.
        if (re.match(r"^(\*{1,5}|-) \S", line) and out and out[-1].strip()
                and not re.match(r"^(\*{1,5}|-|\.{1,5}|\d+\.) ", out[-1])
                and not re.match(r"^(\[|\.|//|:|\||=|-{4}|\+$)", out[-1].strip())
                and not out[-1].rstrip().endswith("+")  # hard line breaks: one paragraph
                and not in_table(out)):
            out.append("")
        # passthrough blocks -> placeholders, re-inserted after pandoc
        if stripped == "++++":
            end = i + 1
            while end < len(lines) and lines[end].strip() != "++++":
                end += 1
            raw_store.append("\n".join(lines[i + 1:end]))
            out += ["", f"RAWHTML§{len(raw_store) - 1}§", ""]
            i = end + 1
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


# --------------------------------------------------------------------------
# conversion
# --------------------------------------------------------------------------

def run(cmd: list[str], data: str) -> str:
    res = subprocess.run(cmd, input=data, capture_output=True, text=True)
    if res.stderr.strip():
        for err in res.stderr.strip().split("\n"):
            print(f"  [{Path(cmd[0]).name}] {err}", file=sys.stderr)
    if res.returncode != 0:
        sys.exit(res.returncode)
    return res.stdout


def convert(adoc: str) -> str:
    docbook = run(["asciidoctor", "-b", "docbook5", "-a", "attribute-missing=skip",
                   "-o", "-", "-"], adoc)
    return run(["pandoc", "-f", "docbook", "-t", PANDOC_FORMAT, "--wrap=none",
                "--shift-heading-level-by=2", "--lua-filter", str(HERE / "filter.lua")],
               docbook)


# --------------------------------------------------------------------------
# post-processing (Markdown)
# --------------------------------------------------------------------------

def slug(anchor: str) -> str:
    s = anchor.strip("_").lower()
    s = re.sub(r"[^a-z0-9äöüß]+", "-", s)
    return s.strip("-")


def diagram_include(src: str) -> str | None:
    name = Path(src).stem
    if (PLANTUML_DIR / f"{name}.plantuml").exists():
        return f"{{% include {name}.svg %}}"
    return None


def rewrite_link_target(target: str, current: str = "") -> str:
    """Rewrite links to other AsciiDoc documents to the IG pages."""
    x = re.match(r"^(?:\.\./|\./)?([^/#:]+)\.xml(#.*)?$", target)
    if x and x.group(1) in PAGE_MAP:
        page = PAGE_MAP[x.group(1)]
        if page == current and x.group(2):
            return x.group(2)
        return f"{page}.html{x.group(2) or ''}"
    m = re.match(r"^(?:https://github\.com/gematik/api-vzd/blob/[^/]+/)?"
                 r"(?:\.\./|\./)?((?:docs|samples/FHIRseach)/)?([^/#]+)\.adoc(#.*)?$",
                 target)
    if not m:
        m2 = re.match(r"^https://github\.com/gematik/api-vzd/blob/[^/]+/src/openapi/([^/#]+)\.yaml$",
                      target)
        if m2 and m2.group(1) in PAGE_MAP:
            return PAGE_MAP[m2.group(1)] + ".html"
        return target
    page = PAGE_MAP.get(m.group(2))
    if not page:
        return target
    return f"{page}.html{m.group(3) or ''}"


def postprocess(md: str, raw_store: list[str], lang: str, page: str = "") -> tuple[str, str]:
    labels = ADMONITION_LABELS[lang]

    # --- split off preamble (version table, document history) -------------
    history = ""
    first_heading = re.search(r"^#{3} ", md, flags=re.M)
    if first_heading:
        preamble = md[:first_heading.start()]
        if re.search(r"Document history|Dokumentenhistorie|Referencing:|Referenzierung", preamble):
            history = preamble.strip()
            md = md[first_heading.start():]

    # --- empty title divs that pandoc emits for untitled blocks ----------
    md = re.sub(r'<div class="title">\s*</div>\n\n', "", md)

    # --- admonitions -----------------------------------------------------
    def admonition(m: re.Match) -> str:
        kind = m.group(1)
        return (f'<div class="{ADMONITION_CLASS[kind]}" markdown="1">\n\n'
                f'**{labels[kind]}:** ')
    md = re.sub(r'<div class="(note|tip|important|warning|caution)">\n\n',
                admonition, md)

    # --- titled example / sidebar blocks: title as bold paragraph --------
    md = re.sub(r'<div class="(example|sidebar|informalexample)">\n\n'
                r'<div class="title">\n\n(.*?)\n\n</div>\n\n',
                lambda m: f'<div class="{m.group(1)}" markdown="1">\n\n**{unbold(m.group(2))}**\n\n',
                md, flags=re.S)
    # remaining title divs (e.g. on lists or code blocks)
    md = re.sub(r'<div class="title">\n\n(.*?)\n\n</div>\n',
                lambda m: f"**{unbold(m.group(1))}**\n", md, flags=re.S)
    # kramdown only parses Markdown inside HTML blocks with markdown="1"
    md = re.sub(r'<div( class="[^"]*")?>', lambda m: f'<div{m.group(1) or ""} markdown="1">', md)
    # plain wrapper divs (example/sidebar) are not needed in the IG
    md = unwrap_divs(md, ("example", "sidebar", "informalexample"))

    # --- collapsible blocks ----------------------------------------------
    def collapse(m: re.Match) -> str:
        indent, kind, title = m.group(1), m.group(2), m.group(3).strip()
        title = title or ("Details" if lang == "en" else "Details")
        title_html = inline_md_to_html(title)
        open_attr = " open" if kind == "COLLAPSESTARTOPEN" else ""
        return (f'{indent}<details{open_attr} markdown="1">\n'
                f'{indent}<summary>{title_html}</summary>\n')
    md = re.sub(r"^([ \t]*)(COLLAPSESTARTOPEN|COLLAPSESTART)§(.*?)§[ \t]*$",
                collapse, md, flags=re.M)
    md = re.sub(r"^([ \t]*)COLLAPSEEND§[ \t]*$", r"\1</details>", md, flags=re.M)

    # --- raw HTML passthroughs -------------------------------------------
    def raw(m: re.Match) -> str:
        content = raw_store[int(m.group(1))]
        img = re.search(r'<img[^>]*src="?([^"\s>]+)"?[^>]*>', content)
        if img:
            inc = diagram_include(img.group(1))
            if inc:
                return inc
            return f"![]({Path(img.group(1)).name})"
        return content
    md = re.sub(r"^RAWHTML§(\d+)§[ \t]*$", raw, md, flags=re.M)

    # --- explicit anchors ----------------------------------------------------
    md = re.sub(r"^([ \t]*)ANCHOR§([^§]+)§[ \t]*$", r'\1<span id="\2"></span>', md, flags=re.M)

    # --- images ------------------------------------------------------------
    def image(m: re.Match) -> str:
        alt, src = m.group(1), m.group(2)
        if src.startswith(("http://", "https://")):
            return m.group(0)
        inc = diagram_include(src)
        if inc:
            return inc
        return f"![{alt}]({Path(src).name})"
    md = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", image, md)
    md = re.sub(r'<img src="([^"]+)"([^>]*)>',
                lambda m: (diagram_include(m.group(1)) or
                           f'<img src="{Path(m.group(1)).name}"{m.group(2)}>')
                if not m.group(1).startswith("http") else m.group(0), md)

    # --- headings: drop generated ids, keep referenced ones ----------------
    referenced = set(re.findall(r"\]\(#([^)\s]+)\)", md)) | \
        set(re.findall(r'href="#([^"]+)"', md))
    id_map: dict[str, str] = {}

    def heading(m: re.Match) -> str:
        hashes, text, anchor = m.group(1), m.group(2), m.group(3)
        if len(hashes) > 6:
            return f"**{text}**"
        if anchor in referenced:
            new = slug(anchor) if anchor.startswith("_") else anchor
            id_map[anchor] = new
            return f"{hashes} {text} {{#{new}}}"
        if anchor.startswith("_"):
            return f"{hashes} {text}"
        return f"{hashes} {text} {{#{anchor}}}"
    md = re.sub(r"^(#+) (.*?) \{#([^}\s]+)\}$", heading, md, flags=re.M)
    md = re.sub(r"^(#{7,}) (.*)$", lambda m: f"**{m.group(2)}**", md, flags=re.M)
    for old, new in id_map.items():
        md = md.replace(f"](#{old})", f"](#{new})").replace(f'href="#{old}"', f'href="#{new}"')

    # --- links to other documents --------------------------------------------
    md = re.sub(r"\]\(([^)\s]+)\)", lambda m: f"]({rewrite_link_target(m.group(1), page)})", md)
    md = re.sub(r'href="([^"]+)"', lambda m: f'href="{rewrite_link_target(m.group(1), page)}"', md)
    # pandoc autolinks <https://...>: keep, kramdown understands them

    # --- the IP notice is shown once on the start page of the IG -------------
    md = IP_NOTICE.sub("", md)

    # --- GitHub heading anchors ("#21-title") -> kramdown ids ("#title") ------
    md = re.sub(r"(\.html)#\d+-", r"\1#", md)

    # --- links to artifacts on Simplifier or to canonical URLs -> IG pages ----
    by_slug, by_url = artifact_index()
    md = re.sub(r'(\]\(|href="|<)https?://simplifier\.net/vzd-fhir-directory/([a-z0-9-]+)(?=[)">])',
                lambda m: m.group(1) + by_slug[m.group(2)] if m.group(2) in by_slug else m.group(0), md)
    # canonical autolinks keep the URL as text (it is often a system value)
    md = re.sub(r'<(https://gematik\.de/fhir/directory/[A-Za-z]+/[A-Za-z0-9_.-]+)>',
                lambda m: f"[{m.group(1)}]({by_url[m.group(1)]})" if m.group(1) in by_url else m.group(0), md)
    md = re.sub(r'(\]\(|href=")(https://gematik\.de/fhir/directory/[A-Za-z]+/[A-Za-z0-9_.-]+)(?=[)"])',
                lambda m: m.group(1) + by_url[m.group(2)] if m.group(2) in by_url else m.group(0), md)
    md = re.sub(r"<((StructureDefinition|ValueSet|CodeSystem|SearchParameter)-([A-Za-z0-9_.-]+)\.html)>",
                r"[\3](\1)", md)

    # --- page specific link corrections ------------------------------------------
    for fixes in (LINK_FIXES.get(page, {}), LINK_FIXES.get("*", {})):
        for old, new in fixes.items():
            md = md.replace(old, new)

    # --- pipe-table captions (": caption" after the table) -> bold line above
    md = move_table_captions(md)

    # --- Liquid: protect {{ }} and {% %} ---------------------------------------
    md = protect_liquid(md)

    # --- whitespace ----------------------------------------------------------------
    md = re.sub(r"^(#{3,6} .*?)[ \t]+$", r"\1", md, flags=re.M)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    return md, history


def move_table_captions(md: str) -> str:
    """pandoc writes pipe-table captions as ': caption' below the table, which
    kramdown does not know. Put them as a bold paragraph above the table."""
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        m = re.match(r"^: (.+)$", lines[i])
        if m and i >= 2 and lines[i - 1] == "" and lines[i - 2].startswith("|"):
            start = i - 2
            while start > 0 and lines[start - 1].startswith("|"):
                start -= 1
            caption = m.group(1).strip()
            anchor = ""
            a = re.search(r'\s*<span id="([^"]+)"></span>\s*', caption)
            if a:
                anchor = f'<span id="{a.group(1)}"></span>'
                caption = caption.replace(a.group(0), " ").strip()
            del lines[i - 1:i + 1]
            lines[start:start] = [f"{anchor}**{caption}**", ""]
            i += 1
        i += 1
    return "\n".join(lines)


def unwrap_divs(md: str, classes: tuple[str, ...]) -> str:
    """Remove <div class="X" markdown="1"> ... </div> wrappers (balanced)."""
    out = []
    stack: list[bool] = []  # True = drop this div's closing tag
    for line in md.split("\n"):
        s = line.strip()
        m = re.match(r'^<div(?: class="([^"]*)")?[^>]*>$', s)
        if m:
            drop = (m.group(1) or "") in classes
            stack.append(drop)
            if drop:
                continue
        elif s == "</div>" and stack:
            if stack.pop():
                continue
        out.append(line)
    return "\n".join(out)


def unbold(text: str) -> str:
    text = text.strip()
    m = re.match(r"^\*\*(.*)\*\*$", text, flags=re.S)
    return m.group(1) if m else text


def inline_md_to_html(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    return text


def protect_liquid(md: str) -> str:
    out = []
    in_code = False
    block: list[str] = []
    fence = ""
    for line in md.split("\n"):
        if not in_code:
            m = re.match(r"^(\s*)(`{3,}|~{3,})", line)
            if m:
                in_code, fence, block = True, m.group(2), [line]
                continue
            if re.search(r"\{\{|\{%", line) and "{% include" not in line:
                line = "{% raw %}" + line + "{% endraw %}"
            out.append(line)
        else:
            block.append(line)
            if line.strip() == fence:
                in_code = False
                text = "\n".join(block)
                if re.search(r"\{\{|\{%|%\}|\}\}", text):
                    indent = re.match(r"^(\s*)", block[0]).group(1)
                    text = f"{indent}{{% raw %}}\n{text}\n{indent}{{% endraw %}}"
                out.append(text)
    if in_code:
        out.extend(block)
    return "\n".join(out)


# --------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("target")
    ap.add_argument("--lang", default="de", choices=["de", "en"])
    ap.add_argument("--history", help="write the document history table to this file")
    args = ap.parse_args()

    raw_store: list[str] = []
    adoc = Path(args.source).read_text(encoding="utf-8")
    md = convert(preprocess(adoc, raw_store))
    md, history = postprocess(md, raw_store, args.lang, Path(args.target).stem)
    Path(args.target).write_text(md, encoding="utf-8")
    if args.history and history:
        Path(args.history).write_text(history + "\n", encoding="utf-8")
    print(f"{args.source} -> {args.target}")


if __name__ == "__main__":
    main()
