; CisneWave-16 - Copyright (C) 2026 Gorek-DMG
; SPDX-License-Identifier: GPL-3.0-or-later
; CisneWave-16 - startup and interrupt handlers (NASM, 80186 / V30MZ)
bits 16
cpu 186
segment _TEXT class=CODE public align=16 use16

global _start
global vblank_isr_
global hblank_isr_
global get_cs_
extern appmain_
extern driver_tick_
extern _frame_count
extern _pcm_on, _pcm_off, _pcm_end, _pcm_step, _pcm_frac
extern _bpm, _tick_acc, _tick_pending, _in_tick
%ifdef PROFILE
extern _prof_lines
%endif

_start:
    cli
    cld
    xor ax, ax
    mov ds, ax
    mov es, ax
    mov ss, ax
    mov sp, 0x2000          ; stack in the unused screen-2 map area (0x1800-0x1FFF)
    xor di, di              ; clear internal RAM 0x0000-0x3FFF
    mov cx, 0x2000
    rep stosw
    call appmain_
.hang:
    hlt
    jmp .hang

get_cs_:
    mov ax, cs
    ret

; VBlank (vector base + 6): frame counter only
vblank_isr_:
    push ax
    push ds
    xor ax, ax
    mov ds, ax
    inc word [_frame_count]
    mov al, 0x40
    out 0xB6, al
    pop ds
    pop ax
    iret

; HBlank timer (vector base + 7), fires every line = 12 kHz.
; 1) feeds one PCM sample to channel 2 (WAVE 2) voice port
; 2) advances the tempo accumulator: one sequencer tick every 30000/BPM lines
; 3) runs the sequencer tick with interrupts re-enabled, so PCM keeps flowing
; The common path touches only AX and reads variables through SS (always 0 here),
; so it never reloads DS: this runs 12,000 times a second.
hblank_isr_:
    push ax
%ifdef PROFILE
    inc word [ss:_prof_lines]       ; free-running line counter for CPU measurements
%endif
    cmp byte [ss:_pcm_on], 0
    je .nopcm
    push bx
    push es
    mov ax, 0x2000                  ; ROM data bank window (port $C2)
    mov es, ax
    mov bx, [ss:_pcm_off]
    mov al, [es:bx]
    out 0x89, al
    mov al, [ss:_pcm_frac]
    add al, [ss:_pcm_step]
    mov [ss:_pcm_frac], al
    mov al, [ss:_pcm_step+1]
    adc al, 0
    xor ah, ah
    add bx, ax
    mov [ss:_pcm_off], bx
    cmp bx, [ss:_pcm_end]
    jb .pcmok
    mov byte [ss:_pcm_on], 0
    mov al, 0x80
    out 0x89, al
.pcmok:
    pop es
    pop bx
.nopcm:
    mov ax, [ss:_tick_acc]
    add ax, [ss:_bpm]
    cmp ax, 30000
    jb .store
    sub ax, 30000
    inc byte [ss:_tick_pending]
.store:
    mov [ss:_tick_acc], ax
    mov al, 0x80
    out 0xB6, al
    cmp byte [ss:_tick_pending], 0
    jne .wanttick
    pop ax
    iret
.wanttick:
    cmp byte [ss:_in_tick], 0
    jne .out
    mov byte [ss:_in_tick], 1
    pusha
    push ds
    push es
.tick:
    dec byte [ss:_tick_pending]
    xor ax, ax                      ; C code expects DS = DGROUP = 0
    mov ds, ax
    cld
    sti
    call driver_tick_
    cli
    cmp byte [ss:_tick_pending], 0
    jne .tick
    mov byte [ss:_in_tick], 0
    pop es
    pop ds
    popa
.out:
    pop ax
    iret
