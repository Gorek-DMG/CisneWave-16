# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
"""usage: damage.py out.ram [seed]
Writes a 128 KB save whose four slots look like songs but hold random bytes, with tempo 0 and
grooves that start with 0: the worst a flat battery could leave behind."""
import random, sys
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
img = bytearray(random.getrandbits(8) for _ in range(4 * 0x8000))
for s in range(4):
    img[s * 0x8000:s * 0x8000 + 5] = b'CW16\x02'
img[5] = 0                                    # tempo 0
img[13] = 0                                   # open slot 1
for g in range(16):
    img[0x5240 + g * 16] = 0                  # every groove starts with 0
open(sys.argv[1], 'wb').write(img)
