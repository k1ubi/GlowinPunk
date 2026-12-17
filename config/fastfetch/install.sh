#!/usr/bin/env bash
# Installs the GlowinPunk neon fastfetch theme to ~/.config/fastfetch.
# Run from anywhere: bash config/fastfetch/install.sh
# An existing config.jsonc is backed up first.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${XDG_CONFIG_HOME:-$HOME/.config}/fastfetch"

mkdir -p "$DEST"
if [ -f "$DEST/config.jsonc" ]; then
  cp "$DEST/config.jsonc" "$DEST/config.jsonc.bak.$(date +%Y%m%d-%H%M%S)"
  echo "Backed up existing config.jsonc"
fi
cp "$SRC"/config*.jsonc "$SRC"/logo*.ansi "$SRC/build.py" "$DEST/"
echo "Installed to: $DEST"
echo "Try it: fastfetch   (add 'fastfetch' to your shell rc to run it on every new terminal)"
