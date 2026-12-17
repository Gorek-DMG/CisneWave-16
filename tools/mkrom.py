# CisneWave-16 - Copyright (C) 2026 Gorek-DMG
# SPDX-License-Identifier: GPL-3.0-or-later
import sys
def build(code_path, out_path, data_bank=None, rom_banks=8, save=0x03, color=1, flags=0x04):
    code = open(code_path,'rb').read()
    assert len(code) <= 0xFFF0, f'code too big: {len(code)}'
    bank = bytearray(b'\xff'*0x10000)
    bank[:len(code)] = code
    rom = bytearray(b'\xff'*0x10000*rom_banks)
    if data_bank is not None:
        d = open(data_bank,'rb').read(); assert len(d) <= 0x10000
        rom[0x10000*(rom_banks-2):0x10000*(rom_banks-2)+len(d)] = d
    rom[-0x10000:] = bank
    hdr = bytearray(16)
    start = 0  # _start at F000:0000
    hdr[0:5] = bytes([0xEA, start & 0xFF, start >> 8, 0x00, 0xF0])
    hdr[5] = 0x00; hdr[6] = 0x00; hdr[7] = color; hdr[8] = 0x01; hdr[9] = 0x00
    hdr[10] = {8:0x02, 16:0x03, 2:0x00, 4:0x01}[rom_banks]
    hdr[11] = save; hdr[12] = flags; hdr[13] = 0x00
    rom[-16:] = hdr
    cs = sum(rom[:-2]) & 0xFFFF
    rom[-2] = cs & 0xFF; rom[-1] = cs >> 8
    open(out_path,'wb').write(rom)
    print(out_path, len(rom), 'bytes, code', len(code), 'checksum %04x' % cs)
if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
