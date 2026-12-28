#!/bin/sh
# Refuses anything but our own text: run by the pre-commit and pre-push hooks.
# Usage: guard.sh <file list on stdin, one per line, repo-relative>
root=$(git rev-parse --show-toplevel) || exit 1
fail=0
while IFS= read -r f; do
  [ -n "$f" ] || continue
  case "$f" in
    README.md|LICENSE|LICENSE.md|.gitignore|.gitattributes|subtitles/*.txt|tools/*.py|tools/*.sh) ;;
    *) echo "guard: $f: only README, LICENSE, subtitles/*.txt and tools/*.py|sh belong here"; fail=1; continue ;;
  esac
  p="$root/$f"
  [ -f "$p" ] || continue
  if [ "$(wc -c < "$p")" -gt 204800 ]; then echo "guard: $f: over 200 KB (text files only)"; fail=1; fi
  if LC_ALL=C grep -q -P '\x00' "$p" 2>/dev/null; then echo "guard: $f: binary data"; fail=1; fi
  [ "$f" = tools/guard.sh ] || if LC_ALL=C grep -q -a -E 'TEXTE_F|XPR[0-9]|\.xbe|\.xpr' "$p"; then echo "guard: $f: looks like game data"; fail=1; fi
done
[ "$fail" = 0 ] || { echo "guard: refused (no game material in this repository)"; exit 1; }
python3 "$root/tools/check.py" > /dev/null || { python3 "$root/tools/check.py"; echo "guard: fix the translation files first"; exit 1; }
