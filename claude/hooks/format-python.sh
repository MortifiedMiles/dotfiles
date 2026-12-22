#!/usr/bin/env bash
# PostToolUse hook: format and autofix Python after an edit. Never blocks.
set -uo pipefail

INPUT=$(cat)
FILE=$(printf '%s' "$INPUT" | python3 -c \
  'import sys,json; print((json.load(sys.stdin).get("tool_input") or {}).get("file_path") or "")' \
  2>/dev/null) || exit 0

[ -n "$FILE" ] || exit 0
[ -f "$FILE" ] || exit 0

case "$FILE" in
  *.py)
    if command -v ruff >/dev/null 2>&1; then
      ruff format --quiet -- "$FILE" || true
      ruff check --fix --quiet -- "$FILE" || true
    fi
    ;;
esac
exit 0
