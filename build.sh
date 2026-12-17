#!/bin/sh
# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
# Builds build/cisnewave-16.ws. Needs Open Watcom v2, NASM and Python 3.
set -e
cd "$(dirname "$0")"
WATCOM=${WATCOM:-/opt/watcom}
case "$(uname -s)" in
  Darwin) WBIN=$WATCOM/bino64 ;;
  *) WBIN=$WATCOM/binl64 ;;
esac
export WATCOM PATH=$WBIN:$PATH INCLUDE=$WATCOM/h
# ./build.sh profile  -> build/cisnewave-16-profile.ws, writes CPU use to the end of SRAM
# ./build.sh mono     -> build/cisnewave-16-mono.ws, ignores colour hardware (Mednafen always emulates a Color)
DEF=""; ASMDEF=""; OUT=cisnewave-16
if [ "$1" = profile ]; then DEF="-dPROFILE"; ASMDEF="-DPROFILE"; OUT=cisnewave-16-profile; fi
if [ "$1" = mono ]; then DEF="-dFORCE_MONO"; OUT=cisnewave-16-mono; fi     # test build: acts as a mono WonderSwan
mkdir -p build
python3 tools/gen.py      # build/tables.h + build/data.bin (blank song + PCM kit)
nasm -f obj $ASMDEF src/crt0.asm -o build/crt0.obj
wcc -1 -mc -s -zl -zc -ox -zq -w3 $DEF -i=build src/cisnewave.c -fo=build/cisnewave.obj
cat > build/link.lnk << 'L'
format raw bin
name build/code.bin
option nodefaultlibs, quiet, map=build/code.map, start=_start
order clname DATA segaddr=0x0000 offset=0x0100 noemit clname BSS noemit clname CODE segaddr=0xF000 offset=0x0000
file build/crt0.obj, build/cisnewave.obj
L
wlink @build/link.lnk 2>&1 | grep -v W1014 || true
python3 tools/mkrom.py build/code.bin build/$OUT.ws build/data.bin
