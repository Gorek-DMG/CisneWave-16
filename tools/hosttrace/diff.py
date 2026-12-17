#!/usr/bin/env python3
# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
"""usage: diff.py trace.txt reference.txt [timeline.json]
Compares two register traces field by field and reports where they first disagree."""
import json, sys
from collections import Counter, defaultdict

FIELDS = ['tempo'] + [f'W{c + 1}.{k}' for c in range(4) for k in ('on', 'div', 'vol', 'extra', 'wave')]


def parse(line):
    parts = line.split(' | ')
    head = parts[0].split()
    out = {'tempo': head[1]}
    for c, p in enumerate(parts[1:]):
        f = p.split()
        out[f'W{c + 1}.on'], out[f'W{c + 1}.div'], out[f'W{c + 1}.vol'] = f[0], f[1], f[2]
        rest = f[3:]
        out[f'W{c + 1}.extra'] = next((x for x in rest if x[0] in 'vsn'), '')
        out[f'W{c + 1}.wave'] = next((x for x in rest if x[0] == 'w'), '')
    return out


a = [parse(l) for l in open(sys.argv[1])]
b = [parse(l) for l in open(sys.argv[2])]
tl = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
n = min(len(a), len(b))
if n == 0 or len(a) != len(b):
    print(f'trace lengths differ: {len(a)} and {len(b)} ticks')
    sys.exit(1)
count, first, small = Counter(), {}, Counter()
for t in range(n):
    for k in FIELDS:
        if a[t][k] != b[t][k]:
            near = False
            if k.endswith('.div'):
                near = abs(int(a[t][k]) - int(b[t][k])) <= 1
            if k.endswith('.vol'):
                x, y = int(a[t][k], 16), int(b[t][k], 16)
                near = abs((x >> 4) - (y >> 4)) <= 1 and abs((x & 15) - (y & 15)) <= 1
            (small if near else count)[k] += 1
            if not near and k not in first:
                first[k] = t
print(f'{n} ticks compared')
print('exact match on every field' if not count and not small else '')
for k in FIELDS:
    if count[k] or small[k]:
        print(f'  {k:10s} {count[k]:5d} ticks differ, {small[k]:5d} differ by one step', end='')
        if k in first:
            t = first[k]
            print(f'  first at tick {t}: got {a[t][k]!r}, expected {b[t][k]!r}', end='')
        print()
sys.exit(0 if not count and not small else 1)
