#!/bin/sh
# Build Sculta from this checkout with Blood and install it.
# Linux (x86_64, arm64) and macOS (Apple silicon). Windows: scripts/install.ps1.
#
#   sh scripts/install.sh
#
# Env: SCULTA_INSTALL_DIR (default: ~/.local/bin)
#      SCULTA_PROGRAMS    (default: "sculta sculta-print sculta-cad sculta-sheet sculta-fem")
#      BLOOD              (default: blood on PATH)
set -eu

BLOOD_VERSION=0.0.26
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
DIR="${SCULTA_INSTALL_DIR:-$HOME/.local/bin}"
PROGRAMS="${SCULTA_PROGRAMS:-sculta sculta-print sculta-cad sculta-sheet sculta-fem}"
BLOOD="${BLOOD:-blood}"

die() { echo "sculta: $*" >&2; exit 1; }

command -v "$BLOOD" >/dev/null 2>&1 ||
  die "Blood $BLOOD_VERSION is needed: https://github.com/anomalyco/blood/releases/tag/v$BLOOD_VERSION"
found=$("$BLOOD" --version | awk '{ print $2; exit }')
[ "$found" = "$BLOOD_VERSION" ] || die "Blood $BLOOD_VERSION is needed, found ${found:-unknown}"

case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) exe=.exe ;;
  *) exe= ;;
esac

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

# Build everything first, so a failed build installs nothing.
cd "$ROOT"
for name in $PROGRAMS; do
  case "$name" in
    sculta) entry=sculta.cli.main ;;
    sculta-print|sculta-cad|sculta-sheet|sculta-fem) entry="sculta.${name#sculta-}.main" ;;
    *) die "unknown program '$name'" ;;
  esac
  echo "sculta: building $name"
  "$BLOOD" build -o "$tmp/$name$exe" --release "$entry"
done

mkdir -p "$DIR"
for name in $PROGRAMS; do
  cp "$tmp/$name$exe" "$DIR/$name$exe.new"
  chmod 0755 "$DIR/$name$exe.new"
  mv -f "$DIR/$name$exe.new" "$DIR/$name$exe"
  echo "sculta: installed $DIR/$name$exe"
  if [ "$name" = sculta ]; then
    # A copy under one of these names starts that server directly.
    for alias in sculta-mcp sculta-server; do
      cp "$DIR/sculta$exe" "$DIR/$alias$exe"
      echo "sculta: installed $DIR/$alias$exe"
    done
  fi
done

case ":$PATH:" in
  *":$DIR:"*) ;;
  *) echo "sculta: add $DIR to your PATH, e.g.  export PATH=\"$DIR:\$PATH\"" ;;
esac
