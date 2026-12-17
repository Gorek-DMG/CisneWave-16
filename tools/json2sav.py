#!/usr/bin/env python3
# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
"""CisneWave-16 song converter: readable JSON <-> cartridge save (.ram or .sav).
A save holds up to 4 songs, one per 32 KB slot (128 KB). Saves from 32 KB builds hold slot 1 only.
Usage: json2sav.py song.json [song2.json ...] out.ram   |   json2sav.py in.ram song.json [slot]"""
import json, sys
FX = 'ACDEGHKLNOPRSTVWFB'   # stored index order: F and B were added in v3
OLD_FX = {'A':'C','B':'S','C':'K','D':'P','E':'D','F':'H','G':'L','N':'N','O':'W','P':'O','R':'R','T':'T','V':'E','W':'V'}
HDR, ROWS, CHAINS, PHRASES, INSTRS, TABLES, GROOVES, WAVES, SONG_END = 0x0, 0x40, 0x440, 0x1440, 0x4440, 0x4640, 0x5240, 0x5340, 0x5440
IKEYS = ['type','wave','vol','atk','dec','sus','pan','tbl','tspd','anim','aspd','swp','swt','tap','rate']
BLANK_I = dict(type=0, wave=0, vol=15, atk=0, dec=3, sus=8, pl=15, pr=15, tbl=-1, tspd=1, anim=0, aspd=4, swp=0, swt=4, tap=0, rate=2)
def default_waves():
    """The 16 waves a new song starts with."""
    import math
    rnd = lambda x: int(math.floor(x + 0.5))            # JavaScript Math.round for x >= 0
    clamp = lambda v: max(0, min(15, v))

    def gen(name):
        w = []
        for i in range(32):
            a = 2 * math.pi * i / 32
            v = {'SINE': lambda: 7.5 + 7.5 * math.sin(a), 'TRIANGLE': lambda: i if i < 16 else 31 - i,
                 'SAW': lambda: i >> 1, 'SQUARE': lambda: 15 if i < 16 else 0, 'PULSE 25': lambda: 15 if i < 8 else 0,
                 'PULSE 12': lambda: 15 if i < 4 else 0, 'PULSE 75': lambda: 15 if i < 24 else 0,
                 'ORGAN': lambda: 7.5 + 7.5 * (math.sin(a) * 0.62 + math.sin(2 * a) * 0.3 + math.sin(3 * a) * 0.18),
                 'HALF SINE': lambda: 15 * abs(math.sin(a / 2))}[name]()
            w.append(clamp(rnd(v)))
        if name == 'ORGAN':
            w = op(w, 'NORMALIZE')
        return w

    def op(s, name):
        if name == 'SMOOTH':
            return [rnd((s[(i + 31) & 31] + 2 * s[i] + s[(i + 1) & 31]) / 4) for i in range(32)]
        if name == 'MIRROR':
            return [s[31 - i] for i in range(32)]
        if name == 'OCTAVE UP':
            return [s[(i * 2) & 31] for i in range(32)]
        if name == 'NORMALIZE':
            mn, mx = min(s), max(s)
            return [rnd((v - mn) * 15 / (mx - mn)) for v in s] if mx > mn else list(s)
        raise ValueError(name)

    ws = [gen(n) for n in ['SQUARE', 'PULSE 25', 'PULSE 12', 'TRIANGLE', 'SAW', 'SINE', 'ORGAN', 'PULSE 75', 'HALF SINE']]
    ws.append(op(op(gen('SQUARE'), 'SMOOTH'), 'SMOOTH'))
    ws.append(op(gen('SAW'), 'MIRROR'))
    ws.append(op(gen('SQUARE'), 'OCTAVE UP'))
    ws.append([15 if i < 12 else 0 for i in range(32)])
    ws.append([[15, 10, 5, 0][i >> 3] for i in range(32)])
    ws.append([clamp(rnd(7.5 + 5 * math.sin(2 * math.pi * i / 32) + 2.5 * math.sin(8 * math.pi * i / 32))) for i in range(32)])
    seed, noise = 7, []
    for i in range(32):
        seed = (seed * 75 + 74) % 65537
        noise.append(seed & 15)
    ws.append(noise)
    return ws
def blank_image():
    b = bytearray(0x8000)
    b[0:4] = b'CW16'; b[4] = 2; b[5] = 128; b[6] = 0; b[7] = 0; b[8] = 0; b[9] = 0; b[10] = 0; b[11] = 12
    for i in range(1024): b[ROWS+i] = 0xFF
    for c in range(128):
        for s in range(16): b[CHAINS+c*32+s] = 0xFF; b[CHAINS+c*32+16+s] = 0
    for p in range(128):
        for r in range(16):
            o = PHRASES+p*96+r*6; b[o:o+6] = bytes([0,0xFF,0xFF,0,0xFF,0])
    for t in range(32):
        for r in range(16):
            o = TABLES+t*96+r*6; b[o:o+6] = bytes([0xFF,0,0xFF,0,0xFF,0])
    for i in range(32): put_instr(b, i, BLANK_I)
    for g in range(16):
        b[GROOVES+g*16:GROOVES+g*16+16] = bytes([6,6]+[0]*14)
    b[GROOVES+16:GROOVES+18] = bytes([7,5]); b[GROOVES+32:GROOVES+34] = bytes([8,4])
    for w, s in enumerate(default_waves()): put_wave(b, w, s)
    return b
def put_instr(b, i, d):
    o = INSTRS+i*16
    vals = [d['type'], d['wave'], d['vol'], d['atk'], d['dec'], d['sus'], (d['pl']<<4)|d['pr'], 0xFF if d['tbl']<0 else d['tbl'],
            d['tspd'], d['anim'], d['aspd'], d['swp'] & 0xFF, d['swt'], d['tap'], d['rate'], 0]
    b[o:o+16] = bytes(vals)
def put_wave(b, w, s):
    for j in range(16): b[WAVES+w*16+j] = (s[2*j] & 15) | ((s[2*j+1] & 15) << 4)
def fxb(f, v, v1):
    if not f: return 0xFF, 0
    if v1:
        n = OLD_FX.get(f)
        if not n: return 0xFF, 0
        return FX.index(n), ((int(v) & 15) << 4) if f == 'V' else int(v) & 255
    return FX.index(f), int(v) & 255
NAMEC = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-.!?'   # characters a song name can hold

def json_to_sav(o):
    if o.get('app') not in ('cisnewave-16', 'wonder-sound-dj', 'cisne'): raise SystemExit('not a CisneWave-16 song')
    v1 = o.get('v') == 1
    b = blank_image()
    b[5] = max(40, min(255, o.get('tempo', 128))); b[6] = o.get('groove', 0) & 15; b[7] = o.get('transpose', 0) & 0xFF
    b[8] = o.get('out', 0) & 1; b[9] = o.get('pal', 0) % 7; b[10] = o.get('orient', 0) & 1; b[11] = o.get('mvol', 12) & 15; b[12] = o.get('spk', 0) & 3
    name = ''.join(c for c in str(o.get('name', '')).upper() if c in NAMEC)[:8]
    b[14:22] = name.ljust(8).encode('ascii') if name else bytes(8)
    for r in o.get('rows', []):
        for c in range(4): b[ROWS+r[0]*4+c] = 0xFF if r[c+1] < 0 else r[c+1]
    for k, st in o.get('chains', {}).items():
        for j, (p, t) in enumerate(st[:16]): b[CHAINS+int(k)*32+j] = 0xFF if p < 0 else p; b[CHAINS+int(k)*32+16+j] = t & 0xFF
    for k, rows in o.get('phrases', {}).items():
        for j, x in enumerate(rows[:16]):
            c1, w1 = fxb(x[2], x[3], v1); c2, w2 = fxb(x[4], x[5], v1)
            b[PHRASES+int(k)*96+j*6:PHRASES+int(k)*96+j*6+6] = bytes([x[0], 0xFF if x[1] < 0 else x[1], c1, w1, c2, w2])
    for k, rows in o.get('tables', {}).items():
        for j, x in enumerate(rows[:16]):
            c1, w1 = fxb(x[2], x[3], False); c2, w2 = fxb(x[4], x[5], False)
            b[TABLES+int(k)*96+j*6:TABLES+int(k)*96+j*6+6] = bytes([0xFF if x[0] < 0 else x[0], x[1] & 0xFF, c1, w1, c2, w2])
    for i, d in enumerate(o.get('instr', [])[:32]):
        dd = dict(BLANK_I); dd.update({k: d[k] for k in d if k in BLANK_I}); put_instr(b, i, dd)
    for g, gv in enumerate(o.get('grooves', [])[:16]): b[GROOVES+g*16:GROOVES+g*16+16] = bytes((list(gv)+[0]*16)[:16])
    for w, h in enumerate(o.get('waves', [])[:16]): put_wave(b, w, [int(c, 16) for c in h])
    return b
def sav_to_json(b):
    if b[0:4] not in (b'CW16', b'WSDJ'): raise SystemExit('not a CisneWave-16 save')
    s8 = lambda v: v - 256 if v > 127 else v
    o = dict(app='cisnewave-16', v=3, tempo=b[5], groove=b[6], transpose=s8(b[7]), out=b[8], pal=b[9], orient=b[10], mvol=b[11], spk=b[12] & 3,
             rows=[], chains={}, phrases={}, tables={}, instr=[], grooves=[], waves=[])
    name = bytes(c for c in b[14:22] if c).decode('ascii', 'replace').rstrip()
    if name: o['name'] = name
    for r in range(256):
        cells = [-1 if b[ROWS+r*4+c] == 0xFF else b[ROWS+r*4+c] for c in range(4)]
        if any(c >= 0 for c in cells): o['rows'].append([r]+cells)
    for c in range(128):
        ph = b[CHAINS+c*32:CHAINS+c*32+16]
        if any(p != 0xFF for p in ph): o['chains'][str(c)] = [[-1 if ph[j] == 0xFF else ph[j], s8(b[CHAINS+c*32+16+j])] for j in range(16)]
    f = lambda c: FX[c] if c < len(FX) else ''
    for p in range(128):
        rows = [b[PHRASES+p*96+j*6:PHRASES+p*96+j*6+6] for j in range(16)]
        if any(r[0] or r[1] != 0xFF or r[2] != 0xFF or r[4] != 0xFF for r in rows):
            o['phrases'][str(p)] = [[r[0], -1 if r[1] == 0xFF else r[1], f(r[2]), r[3], f(r[4]), r[5]] for r in rows]
    for t in range(32):
        rows = [b[TABLES+t*96+j*6:TABLES+t*96+j*6+6] for j in range(16)]
        if any(r[0] != 0xFF or r[1] or r[2] != 0xFF or r[4] != 0xFF for r in rows):
            o['tables'][str(t)] = [[-1 if r[0] == 0xFF else r[0], s8(r[1]), f(r[2]), r[3], f(r[4]), r[5]] for r in rows]
    for i in range(32):
        x = b[INSTRS+i*16:INSTRS+i*16+16]
        o['instr'].append(dict(type=x[0], wave=x[1], vol=x[2], atk=x[3], dec=x[4], sus=x[5], pl=x[6] >> 4, pr=x[6] & 15,
                               tbl=-1 if x[7] == 0xFF else x[7], tspd=x[8], anim=x[9], aspd=x[10], swp=s8(x[11]), swt=x[12], tap=x[13], rate=x[14]))
    for g in range(16): o['grooves'].append(list(b[GROOVES+g*16:GROOVES+g*16+16]))
    for w in range(16):
        o['waves'].append(''.join('%X%X' % (b[WAVES+w*16+j] & 15, b[WAVES+w*16+j] >> 4) for j in range(16)))
    return o
SLOT = 0x8000          # one song slot; the ROM uses 4 slots in 128 KB of SRAM

def usage():
    sys.exit("usage: json2sav.py SONG.json [SONG2.json ...] OUT.ram   (up to 4 songs, one per slot)\n"
             "       json2sav.py IN.ram OUT.json [SLOT]                 (SLOT 1-4, default 1)")

if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) < 2: usage()
    if args[0].lower().endswith('.json'):
        songs, dst = args[:-1], args[-1]
        if len(songs) > 4: usage()
        img = bytearray(4 * SLOT)
        for n, src in enumerate(songs):
            img[n * SLOT:(n + 1) * SLOT] = json_to_sav(json.load(open(src)))
        open(dst, 'wb').write(img)
        print('wrote', dst, '-', len(songs), 'song' + ('s' if len(songs) > 1 else ''), 'in 128 KB')
    else:
        src, dst = args[0], args[1]
        n = int(args[2]) if len(args) > 2 else 1
        if not 1 <= n <= 4: usage()
        data = open(src, 'rb').read()[(n - 1) * SLOT:n * SLOT]
        if len(data) < 0x5440 or data[:4] not in (b'CW16', b'WSDJ'):
            sys.exit(f'slot {n} of {src} holds no song')
        json.dump(sav_to_json(data), open(dst, 'w'), separators=(',', ':'))
        print('wrote', dst)
