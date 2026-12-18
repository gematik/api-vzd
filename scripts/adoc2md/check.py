#!/usr/bin/env python3
"""Compare structure counts of AsciiDoc sources and converted IG pages.

Counts headings, tables and code blocks in each source document and in the
IG page it was converted to, and lists the headings that are missing on the
page. Used to check that the conversion did not lose content.

Usage:
    python3 scripts/adoc2md/check.py SOURCE.adoc PAGE.md [SOURCE.adoc PAGE.md ...]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def strip_inline(text: str) -> str:
    text = re.sub(r"\{#[^}]*\}", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[*_`\\]|\[\[[^\]]*\]\]", "", text)
    text = re.sub(r"https?://\S+\[([^\]]*)\]", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("&amp;", "&")
    return re.sub(r"\s+", " ", text).strip().lower()


def adoc_counts(text: str) -> dict:
    headings, tables, code = [], 0, 0
    in_listing = False
    in_comment = False
    delim = ""
    for line in text.split("\n"):
        s = line.rstrip()
        if in_comment:
            in_comment = s != "////"
            continue
        if s == "////":
            in_comment = True
            continue
        if in_listing:
            if s == delim:
                in_listing = False
            continue
        if re.match(r"^(-{4,}|\.{4,})$", s):
            in_listing, delim = True, s
            code += 1
            continue
        if s.startswith("//"):
            continue
        m = re.match(r"^(={2,7}) (.*)$", s)
        if m:
            headings.append(strip_inline(m.group(2)))
        if re.match(r"^\|={3,}$", s):
            tables += 1
    return {"headings": headings, "tables": (tables + 1) // 2, "code": code}


def md_counts(text: str) -> dict:
    headings, tables, code = [], 0, 0
    in_code = False
    fence = ""
    for line in text.split("\n"):
        s = line.strip()
        if in_code:
            if s == fence:
                in_code = False
            continue
        m = re.match(r"^(`{3,}|~{3,})", s)
        if m:
            in_code, fence = True, m.group(1)
            code += 1
            continue
        m = re.match(r"^#{3,6} (.*)$", s)
        if m:
            headings.append(strip_inline(m.group(1)))
        elif re.match(r"^\*\*[^*].*\*\*$", s):
            headings.append(strip_inline(s))  # deep headings become bold paragraphs
        if re.match(r"^\|[-:| ]+\|$", s):
            tables += 1
        tables += len(re.findall(r"<table\b", s))
        code += len(re.findall(r"<pre\b", s))  # code blocks inside HTML tables
    return {"headings": headings, "tables": tables, "code": code}


def main(args: list[str]) -> int:
    rc = 0
    for src, page in zip(args[::2], args[1::2]):
        a = adoc_counts(Path(src).read_text(encoding="utf-8"))
        m = md_counts(Path(page).read_text(encoding="utf-8"))
        missing = [h for h in a["headings"] if h not in m["headings"]]
        ok = not missing and a["tables"] <= m["tables"] and a["code"] <= m["code"]
        rc |= 0 if ok else 1
        print(f"{'OK ' if ok else '!! '} {Path(src).name} -> {Path(page).name}: "
              f"headings {len(a['headings'])}/{len(m['headings'])}, "
              f"tables {a['tables']}/{m['tables']}, code {a['code']}/{m['code']}")
        for h in missing:
            print(f"      missing heading: {h}")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
