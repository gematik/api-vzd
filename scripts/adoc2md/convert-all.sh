#!/usr/bin/env bash
# Converts all documents listed in documents.tsv into OUTDIR (default: a
# temporary folder) and runs the structure check. Sources prefixed with
# "<branch>:" are read from that git branch (origin/<branch>).
#
# The AsciiDoc files in this branch are only pointers to the IG now. To convert
# the AsciiDoc documents of another branch (e.g. develop), set SOURCE_REF to a
# git ref that still contains them:
#   SOURCE_REF=origin/develop scripts/adoc2md/convert-all.sh /tmp/out
# Usage: scripts/adoc2md/convert-all.sh [OUTDIR]
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "$here/../.." && pwd)"
out="${1:-$(mktemp -d)}"
work="$(mktemp -d)"
mkdir -p "$out/history"
check_args=()
while IFS=$'\t' read -r src page lang; do
  [[ -z "$src" || "$src" == \#* ]] && continue
  if [[ "$src" == *:* ]]; then
    branch="${src%%:*}"; path="${src#*:}"
    git -C "$root" show "origin/$branch:$path" > "$work/$(basename "$path")"
    src_file="$work/$(basename "$path")"
  elif [[ -n "${SOURCE_REF:-}" ]]; then
    git -C "$root" show "$SOURCE_REF:$src" > "$work/$(basename "$src")"
    src_file="$work/$(basename "$src")"
  else
    src_file="$root/$src"
  fi
  python3 "$here/adoc2md.py" "$src_file" "$out/$page.md" --lang "$lang" \
    --history "$out/history/$page.md"
  check_args+=("$src_file" "$out/$page.md")
done < "$here/documents.tsv"
python3 "$here/check.py" "${check_args[@]}" || true
echo "Output: $out"
