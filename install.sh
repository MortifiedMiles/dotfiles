#!/usr/bin/env bash
# Link this repository's Claude Code configuration into ~/.claude.
#
# Idempotent: re-running reports "ok" for links already in place. Anything real that
# would be overwritten is backed up, never deleted. Individual files are linked rather
# than whole directories, so configuration synced from claude.ai keeps working alongside.
#
# Override the target for a dry run:  CLAUDE_DIR=/tmp/test ./install.sh
set -euo pipefail

DOTFILES="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$DOTFILES/claude"
DEST="${CLAUDE_DIR:-$HOME/.claude}"
STAMP="$(date +%Y%m%d-%H%M%S)"

[ -d "$SRC" ] || { echo "error: $SRC not found" >&2; exit 1; }

link() {
  local src="$1" dest="$2" label="${2#"$DEST"/}"
  if [ -L "$dest" ]; then
    [ "$(readlink "$dest")" = "$src" ] && { printf '  ok         %s\n' "$label"; return; }
    rm "$dest"
  elif [ -e "$dest" ]; then
    mv "$dest" "$dest.backup-$STAMP"
    printf '  backed up  %s -> %s.backup-%s\n' "$label" "$label" "$STAMP"
  fi
  ln -s "$src" "$dest"
  printf '  linked     %s\n' "$label"
}

echo "Linking Claude config into $DEST"
mkdir -p "$DEST"/{rules,skills,agents,hooks}

for file in CLAUDE.md settings.json; do
  [ -e "$SRC/$file" ] && link "$SRC/$file" "$DEST/$file"
done

for dir in rules skills agents hooks; do
  [ -d "$SRC/$dir" ] || continue
  for item in "$SRC/$dir"/*; do
    [ -e "$item" ] || continue
    link "$item" "$DEST/$dir/$(basename "$item")"
  done
done

chmod +x "$SRC/hooks"/* 2>/dev/null || true

echo
echo "Done. Verify inside Claude Code with:"
echo "  /status        - confirms settings.json loaded"
echo "  /context all   - lists the memory files in context"
echo "  claude doctor  - reports any rejected settings or hook entries"
