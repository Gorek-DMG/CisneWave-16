#!/bin/sh
# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
# Tests the ROM's sound driver and save repair on a PC. Needs gcc and Python 3, no emulator.
#  1. Plays tests/coverage/coverage.json for 4000 ticks and compares every sound register after
#     every tick with tests/coverage/trace.txt.gz.
#  2. Checks that the repair leaves a healthy song alone and fixes a damaged save in one pass.
set -e
cd "$(dirname "$0")"
mkdir -p build
python3 tools/gen.py > /dev/null                     # build/tables.h and build/data.bin
gcc -O1 -w -Itools/hosttrace -Ibuild -o build/trace tools/hosttrace/trace.c
python3 tests/coverage/make.py > /dev/null
python3 tools/json2sav.py tests/coverage/coverage.json build/coverage.ram > /dev/null
./build/trace build/coverage.ram build/data.bin 4000 > build/trace.txt
gzip -dc tests/coverage/trace.txt.gz > build/trace_ref.txt
echo "sound driver:"
python3 tools/hosttrace/diff.py build/trace.txt build/trace_ref.txt
healthy=$(./build/trace build/coverage.ram build/data.bin repair)
python3 tests/coverage/damage.py build/damaged.ram
damaged=$(./build/trace build/damaged.ram build/data.bin repair)
echo "save repair: healthy song changed $healthy, damaged save changed $damaged"
[ "$healthy" = "0 0" ] || { echo "FAIL: the repair changed a healthy song"; exit 1; }
case "$damaged" in "0 0"|*" "[1-9]*) echo "FAIL: the damaged save was not repaired in one pass"; exit 1 ;; esac
echo "all tests passed"
