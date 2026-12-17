/* CisneWave-16 - Copyright (C) 2026 Gorek-DMG
   SPDX-License-Identifier: GPL-3.0-or-later */
/* Lets src/cisnewave.c compile on a PC. Memory is one flat 1 MB array, as the V30MZ sees it;
   port writes land in an array the trace reads after every tick. */
#include <stdint.h>

#define __far
extern unsigned char host_mem[0x100000];
extern unsigned char host_port[0x100];
extern unsigned short host_pcm_start;   /* last PCM sample offset written by the driver */
#define MK_FP(s, o) ((void *)(host_mem + (((unsigned long)(s)) << 4) + (unsigned long)(o)))
#define FP_SEG(p) 0
static inline int outp(unsigned port, int v) { host_port[port & 0xFF] = (unsigned char)v; return v; }
static inline unsigned outpw(unsigned port, unsigned v) { host_port[port & 0xFF] = (unsigned char)v; host_port[(port + 1) & 0xFF] = (unsigned char)(v >> 8); return v; }
static inline int inp(unsigned port) { return (port & 0xFF) == 0x91 ? 0x80 : 0; }   /* headphones in: full volume range */
static inline void _disable(void) {}
static inline void _enable(void) {}
#define cpu_halt() ((void)0)
