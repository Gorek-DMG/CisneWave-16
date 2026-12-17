# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes coverage.json, the song test.sh plays through the sound driver.

It is test data, not music: every command, every instrument type and every hardware mode is
used at least once, in phrases and in tables, together with chain transposes, counted loops,
chance, groove and tempo changes and channels that loop on blocks of different lengths."""
import json, os

NAMES = ['C-', 'C#', 'D-', 'D#', 'E-', 'F-', 'F#', 'G-', 'G#', 'A-', 'A#', 'B-']
def N(s): return NAMES.index(s[:2]) + 12 * (int(s[2]) - 1) + 1
def step(note=None, ins=-1, c1='', v1=0, c2='', v2=0): return [N(note) if note else 0, ins, c1, v1, c2, v2]
def phrase(steps): return [steps.get(i, step()) for i in range(16)]
def trow(vol=-1, tsp=0, c1='', v1=0, c2='', v2=0): return [vol, tsp, c1, v1, c2, v2]
def table(rows): return rows + [trow()] * (16 - len(rows))

def I(**k):
    d = dict(type=0, wave=0, vol=15, atk=0, dec=3, sus=8, pl=15, pr=15, tbl=-1, tspd=1, anim=0, aspd=4,
             swp=0, swt=4, tap=0, rate=2)
    d.update(k); return d

instr = [
    I(atk=2, dec=3, sus=8, pl=15, pr=8, tbl=0, tspd=1),    # 00 wave, attack, arpeggio table
    I(wave=1, anim=2, aspd=2, dec=0),                        # 01 wave animation
    I(type=2, rate=2, dec=0),                                # 02 PCM 12K
    I(type=2, rate=1, dec=0, pl=8),                          # 03 PCM 6K
    I(type=2, rate=3, dec=0, pr=8),                          # 04 PCM 24K
    I(type=2, rate=0, dec=0),                                # 05 PCM 4K
    I(type=1, vol=12, dec=1, sus=0, tap=3),                  # 06 noise
    I(wave=3, swp=-20, swt=2, dec=2, sus=10),                # 07 sweep down
    I(wave=4, swp=16, swt=1, tbl=2, tspd=2),                 # 08 sweep up, table with kill
    I(wave=5, vol=11, dec=0, tbl=1, tspd=3),                 # 09 table with loops, chance and commands
] + [I() for _ in range(22)]

tables = {
    0: table([trow(15, 0), trow(13, 3), trow(11, 7, 'H', 0x00)]),
    1: table([trow(12, 0, 'W', 2), trow(-1, 12, 'R', 0x13), trow(10, 0, 'V', 0x34),
              trow(-1, 7, 'H', 0x21), trow(9, 0, 'B', 0x86, 'O', 0xF6), trow(-1, -12, 'P', 0x82),
              trow(8, 0, 'N', 5, 'F', 0xFE), trow(-1, 0, 'H', 0x24)]),
    2: table([trow(15, 0), trow(12, -5, 'S', 0xF0), trow(9, 0, 'K', 0x01)]),
}

ph = {
    # WAVE 1: pitch and envelope commands
    0: phrase({0: step('C-4', 0, 'C', 0x37), 2: step('E-4', -1, 'V', 0x24), 4: step('G-4', 1, 'F', 0x03),
               6: step('A-4', 1, 'P', 0x02), 8: step('C-5', 0, 'L', 0x08), 10: step('B-4', -1, 'D', 0x03),
               11: step('A-4', -1, 'K', 0x05), 12: step('G-4', 9, 'E', 0xA2), 14: step('F-4', 0, 'O', 0xF4, 'W', 0x05)}),
    # WAVE 1: retrigger, chance, tables and hops
    1: phrase({0: step('D-4', 0, 'R', 0xF3), 1: step('F-4', -1, 'H', 0x00), 2: step('A-4', 0, 'R', 0x12),
               3: step('C-5', -1, 'B', 0x08), 4: step('E-4', 9, 'E', 0x90, 'R', 0xF2), 6: step('G-4', 0, 'A', 0x01),
               7: step('A-4', -1, 'B', 0x03), 8: step('B-4', 0, 'A', 0x20), 10: step('C-5', -1, 'H', 0x31),
               12: step('D-5', 0, 'P', 0x81), 14: step('E-5', -1, 'H', 0x04)}),
    # WAVE 1: groove and tempo
    2: phrase({0: step('C-4', 0, 'G', 0x01), 4: step('E-4', -1, 'T', 0x90), 8: step('G-4', -1, 'G', 0x03),
               12: step('C-5', -1, 'T', 0x84, 'G', 0x00)}),
    # WAVE 2: the PCM kit at four rates, plus a wavetable note on the PCM channel
    3: phrase({0: step('C-4', 2), 2: step('C#4', 3), 4: step('D-4', 4), 6: step('D#4', 5), 8: step('E-4', 2, 'R', 0x02),
               10: step('F-3', 2, 'E', 0x80), 11: step('F#5', 4), 12: step('G-4', 3, 'B', 0x0C), 13: step('G#4', 2),
               14: step('A-4', 0, 'C', 0x47), 15: step('C-4', 2, 'D', 0x02)}),
    # WAVE 3: hardware sweep from instruments and from S
    4: phrase({0: step('C-3', 7), 4: step('C-4', 8), 6: step('G-3', 7, 'S', 0x10), 8: step('C-3', 0),
               10: step('E-3', 7, 'S', 0xF8), 12: step('A-2', 7, 'L', 0x10), 14: step('C-3', 8, 'S', 0x00)}),
    # WAVE 4: every noise tone, plus a wavetable note on the noise channel
    5: phrase({0: step('C-6', 6, 'N', 0), 2: step('C-6', 6, 'N', 1), 4: step('C-6', 6, 'N', 2), 6: step('C-6', 6, 'N', 3),
               8: step('C-6', 6, 'N', 4), 10: step('C-6', 6, 'N', 5), 12: step('C-6', 6, 'N', 6, 'R', 0x01),
               13: step('C-6', 6, 'N', 7, 'B', 0x88), 14: step('E-4', 0, 'V', 0x46), 15: step('C-6', 6, 'K', 0x02)}),
}
chains = {0: [[0, 0], [0, 5]], 1: [[3, 0]], 2: [[4, 0], [4, -2], [4, 3]], 3: [[5, 0], [5, 0]],
          4: [[1, 0], [2, -3]], 5: [[0, -12], [1, 12]]}
rows = [[0, 0, 1, 2, 3], [1, 4, 1, 2, 3], [2, 5, -1, 2, 3], [4, 4, 1, -1, 3]]   # WAVE 2 and 3 loop on shorter blocks
grooves = [[6, 6] + [0] * 14, [7, 5] + [0] * 14, [8, 4] + [0] * 14, [4, 4, 8] + [0] * 13] + [[6, 6] + [0] * 14 for _ in range(12)]
song = dict(app='cisnewave-16', v=3, tempo=150, groove=0, transpose=2, out=0, pal=0, orient=0, mvol=12, spk=0,
            rows=rows, chains={str(k): v for k, v in chains.items()}, phrases={str(k): v for k, v in ph.items()},
            tables={str(k): v for k, v in tables.items()}, instr=instr, grooves=grooves)

used = {r[2] for p in ph.values() for r in p if r[2]} | {r[4] for p in ph.values() for r in p if r[4]} \
     | {r[2] for t in tables.values() for r in t if r[2]} | {r[4] for t in tables.values() for r in t if r[4]}
missing = [c for c in 'ACDEGHKLNOPRSTVWFB' if c not in used]
assert not missing, missing
json.dump(song, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coverage.json'), 'w'), separators=(',', ':'))
print('coverage.json: all 18 commands used')
