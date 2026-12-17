/* CisneWave-16 - Copyright (C) 2026 Gorek-DMG
   SPDX-License-Identifier: GPL-3.0-or-later */
/* usage: trace song.ram data.bin ticks > trace.txt
          trace song.ram data.bin repair
   Runs the ROM's sound driver from song row 0 of slot 1 and prints the sound registers after every
   tick. With "repair" it runs the damaged-save repair on slot 1 twice instead and prints how many
   bytes each pass changed: "0 0" for a healthy song, "N 0" for a damaged one. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define HOST_TRACE 1
unsigned char host_mem[0x100000];
unsigned char host_port[0x100];
unsigned short host_pcm_start;
#include "../../src/cisnewave.c"
unsigned get_cs(void) { return 0; }
void vblank_isr(void) {}
void hblank_isr(void) {}
int main(int argc, char **argv) {
    FILE *f; long ticks, t; int c, i;
    if (argc < 4) { fprintf(stderr, "usage: trace song.sav data.bin ticks\n"); return 1; }
    f = fopen(argv[1], "rb"); fread(host_mem + 0x10000, 1, 0x8000, f); fclose(f);
    f = fopen(argv[2], "rb"); fread(host_mem + 0x20000, 1, 0x10000, f); fclose(f);
    sr_seg = 0x1000;
    if (!strcmp(argv[3], "repair")) { unsigned a = sanitize_song(), b = sanitize_song(); printf("%u %u\n", a, b); return 0; }
    ticks = atol(argv[3]);
    host_mem[0x10000 + H_MVOL] = 15;           /* compare volumes before the master volume */
    host_mem[0x10000 + H_OUT] = 0;
    prevCh = NONE; rng = 0xACE1;
    reset_chans();
    s_row = 0; start_play(0);
    for (t = 0; t < ticks; t++) {
        driver_tick();
        printf("%ld T%d", t, ptempo);
        for (c = 0; c < 4; c++) {
            unsigned en = (host_port[0x90] >> c) & 1;
            unsigned f16 = host_port[0x80 + c * 2] | (host_port[0x81 + c * 2] << 8);
            unsigned voice = c == 1 && ((host_port[0x90] >> 5) & 1);
            printf(" | %u %4u %02X", en, en && !voice ? f16 : 0, en && !voice ? host_port[0x88 + c] : 0);
            if (c == 1) {
                int k, kit = -1;
                for (k = 0; k < 8; k++) if (pcm_on && pcm_off == KIT_OFF[k]) kit = k;
                printf(" v%u:%d:%X", (host_port[0x90] >> 5) & 1, kit, pcm_on ? pcm_step : 0);
            }
            unsigned sw = (host_port[0x90] >> 6) & 1, nz = (host_port[0x90] >> 7) & 1;
            if (c == 2) printf(" s%u:%d:%u", sw, sw ? (signed char)host_port[0x8C] : 0, sw ? host_port[0x8D] : 0);
            if (c == 3) printf(" n%u:%u", nz, nz ? host_port[0x8E] & 7 : 0);
            if (en && !voice && !(c == 3 && nz)) { printf(" w"); for (i = 0; i < 16; i++) printf("%02X", host_mem[0x0FC0 + c * 16 + i]); }
        }
        printf("\n");
        /* advance the PCM pointer the way 12 kHz HBlank lines would, so pcm_on matches */
    }
    return 0;
}
