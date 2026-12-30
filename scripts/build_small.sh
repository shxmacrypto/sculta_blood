#!/bin/bash
# The smallest build: scripts/build_small.sh [ENTRY] [OUT]. See docs/size.md. Needs Python 3.
set -e
cd "$(dirname "$0")/.."
source env.sh
entry=${1:-sculta.cli.main}
out=${2:-out/sculta.exe}
mkdir -p out
export SMALL_CC_CLANG="$BLOOD_CC" SMALL_CC_PY="$(cygpath -m "$PWD")/scripts/small_cc.py"
rev=$(sha256sum < scripts/small_cc.py | cut -c1-16)
MSYS2_ARG_CONV_EXCL="-Wl,;-D" "$BLOOD_CC" -O1 -D_CRT_SECURE_NO_WARNINGS -DREV="\"$rev\"" -Wl,/Brepro scripts/small_cc_launch.c -o out/small-clang.exe
export BLOOD_CC="$(cygpath -w "$PWD")\\out\\small-clang.exe"
blood build "$entry" -o "$out" --release --opt z --lto full
ls -l "$out"
