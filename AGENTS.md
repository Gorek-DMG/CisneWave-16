# Working on CisneWave-16

A guide for anyone changing the code, person or AI agent. It assumes no earlier context. For what the program does from a player's point of view, read [docs/MANUAL.md](docs/MANUAL.md) first: it is the specification of every screen, button and command.

## Quick start

    WATCOM=/path/to/open-watcom sh build.sh     # build/cisnewave-16.ws
    sh test.sh                                  # sound driver and save repair tests, no emulator

`build.sh` needs Open Watcom v2 (the workflow pins the 2026-12-05 build), NASM and Python 3. `test.sh` needs gcc and Python 3. GitHub Actions runs both on every push (`.github/workflows/build.yml`), and when a release is published it attaches the ROM built from that tag.

To try the ROM, open it in Mednafen. Mednafen always emulates a WonderSwan Color, so the ROM runs there in colour mode; `sh build.sh mono` builds `build/cisnewave-16-mono.ws`, which ignores the colour hardware and behaves like a mono WonderSwan. The save lives in Mednafen's `sav` folder as `cisnewave-16.<md5 of the ROM>.sav`, so it changes name whenever the ROM changes. Default keys: X pad on W A S D, Y pad on the arrow keys, A on keypad 3, B on keypad 2, Start on Enter. `tools/json2sav.py` turns a JSON song into a save to load there.

## Repository

    src/cisnewave.c        everything in C: sound driver, screens, editing, input, saves (one file)
    src/crt0.asm           startup and the two interrupt handlers
    tools/gen.py           generates build/tables.h (note table, font, sine, wave shapes) and
                           build/data.bin (the blank song and the PCM drum kit)
    tools/font.py          the 5 x 7 screen font
    tools/mkrom.py         ROM layout, header and checksum
    tools/json2sav.py      JSON song <-> save; its blank_image() is the blank song in the ROM
    tools/hosttrace/       compiles the sound driver for a PC and prints the sound registers per tick
    tests/coverage/        test song (make.py writes coverage.json), its reference trace, damage.py
    docs/MANUAL.md         user manual; docs/img holds the README images

## Map of src/cisnewave.c

The file is split by banner comments, `/* ==== name */`. In order:

| Section | What is there |
| --- | --- |
| (top) | Types, save offsets (`O_*`, `H_*`), instrument field indices (`I_*`), command indices (`FX_*`), screens (`SC_*`, `SC_COUNT`), `VERSION`, `is_color` |
| helpers | `bset`, `fcopy`, clamps, and the text formatters `fhex1`, `fhex2`, `fdec`, `fsgn`, `fnote`, `fcat` |
| song data | `song_valid`, `new_song`, the four save slots (`map_slot`, `probe_slots`), emptiness checks, `clear_song` |
| sound driver | `Chan` state per channel, `sdma_start` / `sdma_stop` (drum kit through sound DMA on colour hardware), `apply_fx` (every command), `trigger`, `process_row`, `table_step`, `voice_tick` (envelope, pitch, registers), `seq_tick`, `driver_tick`, `start_play`, `stop_play` |
| UI state | Cursors and indices for every screen, messages (`say`) |
| display | Tile map writes (`put`, `cell`, `info`), `flush`, vertical layout, palettes (`PIDX`, `MONO`, `THEME`, `apply_display`), the wave graph and instrument preview tiles |
| selection, clipboard, undo | Block selection, copy, paste, transpose, undo snapshots, free-number search, usage counts |
| field tables | `IFIELDS` (INSTR) and `PFIELDS` (PROJECT): label, offset, range, step and format of each field |
| screens | `draw_song` … `draw_project`, `draw_scope`, `draw_screen` |
| editing | Insert, delete, change value (`edit_at`), clone, wave generate and transform, `tap_action` |
| input | Key reading, repeat, double tap, chords, orientation remap (`poll_input`) |
| damaged saves | `sanitize_song`: brings every byte of a loaded song back into range |
| init and main loop | `apply_speaker`, `copy_song`, `open_slot`, `hw_init` (colour detection), `appmain` |

## Rules that bite

1. **No initialised globals.** `static u16 x = 5;` fails at link time (wlink E2169): the data segment is not stored in the ROM. Give globals their value in `appmain` or where they are first used. Constant tables are fine as `static const`: `-zc` puts them in the code segment.
2. **One 64 KB code segment.** Code and constant data share it, and `build.sh` prints the size (about 40 KB in v0.7). RAM is 16 KB in all: the C globals must fit in 0x0100–0x0FBF, and about 250 bytes of that were left in v0.7 (see `_BSS` in `build/code.map`).
3. **No C library.** The build uses `-zl`. Use the helpers in the file. The formatters return one of 6 rotating 12-byte buffers: use the result at once, and never hold more than 6.
4. **Song data is far memory.** Every song byte is reached through `SR` (segment `sr_seg`) and the macros `ROWP`, `CHP`, `PHR`, `INS`, `TBR`, `GRV`, `WAV`. Change the SRAM bank (port `$C1`) or `sr_seg` only through `map_slot`, with interrupts off, as `open_slot` does.
5. **The sound driver runs inside an interrupt.** The HBlank timer fires 12,000 times a second. Each time it feeds one PCM sample, and every 30000/BPM lines it runs `driver_tick` with interrupts enabled again and DS = 0. So the main loop can be interrupted in the middle of an edit. Variables shared with the handlers are `volatile`. When the UI changes something the driver is reading, such as stopping, starting or switching song, it does so with `_disable()` / `_enable()`. Keep `driver_tick` fast: its worst tick measured about a third of the time between ticks at 168 BPM.
6. **The interrupt's common path is hand-tuned.** `hblank_isr_` in `crt0.asm` touches only AX and reads variables through SS (always 0), so it never reloads DS. Keep it that way, because every cycle there is paid 12,000 times a second.
7. **Colour or mono, decided at run time.** `hw_init` reads port `$A0`; on a WonderSwan Color or SwanCrystal it turns colour mode on (port `$60`) and sets `is_color`. Everything colour-only must check it: palette RAM at 0xFE00, the colour palettes 3–6, the sound DMA ports `$4A`–`$52` (only reachable in colour mode). The screen uses eight palettes, listed in `PIDX`; all of them are opaque (0–3 and 8–11), which keeps colour 0 drawn in both modes. A new UI element that needs its own colour gets a `P_*` slot, a `MONO` row and a `THEME` entry in each colour theme.
8. **Shared tiles.** Tiles 256–415 hold the WAVE graph and, on the SCOPE screen, the four scope lanes (256–383). Whoever draws there invalidates the other: `draw_graph` clears `scope_ok`, `draw_scope` clears `gvalid`. Tiles 416–460 are the instrument preview.
9. **Two orientations.** The screen is 28 × 18 tiles horizontally and 18 × 28 vertically, with the panel moved underneath. Draw through `put`, `cell` and `info` so both work, and check every UI change in both.
10. **Saves must keep loading.** Never move an offset. Commands are stored by index in the order `A C D E G H K L N O P R S T V W F B`: append new commands at the end (before `FX_COUNT`) and update `FXL`, `FX_ALPHA`, `FXNAME`, `FXH1`, `FXH2`, the `FX` string in `tools/json2sav.py` and the manual. New song data goes into the free space listed below, and `sanitize_song` must learn its valid range.
11. **The sound must not change by accident.** `test.sh` compares every sound register on every tick with a reference. Integer arithmetic in the driver is exact on purpose, so that the comparison can be exact.

## Save format

The cartridge holds four songs in 128 KB of SRAM: one per 32 KB slot, two per 64 KB bank. Slots 1 and 2 are bank 0, at segments 0x1000 and 0x1800; slots 3 and 4 are bank 1, at the same segments. In a save file, slot n starts at (n − 1) × 0x8000. A 32 KB cart mirrors itself, and `probe_slots` then reports one slot.

Each slot:

| Offset | Size | Contents |
| --- | --- | --- |
| 0x0000 | 64 | Header (below) |
| 0x0040 | 1,024 | Song: 256 rows × 4 chain numbers |
| 0x0440 | 4,096 | Chains: 128 × (16 phrase numbers, 16 signed transposes) |
| 0x1440 | 12,288 | Phrases: 128 × 16 steps × (note, instrument, command 1, value 1, command 2, value 2) |
| 0x4440 | 512 | Instruments: 32 × 16 bytes, in `I_*` order; byte 15 unused |
| 0x4640 | 3,072 | Tables: 32 × 16 rows × (volume, signed transpose, command 1, value 1, command 2, value 2) |
| 0x5240 | 256 | Grooves: 16 × 16 tick counts, 0 ends the pattern |
| 0x5340 | 256 | Waves: 16 × 16 bytes, two 4-bit samples per byte, low nibble first |
| 0x5440 | 2,048 | Clipboard |
| 0x5C40 | 2,112 | Undo buffer |
| 0x6480 | 6,784 | Free |
| 0x7F00 | 192 | Free; the profile build writes SCOPE timings at 0x7F00 |
| 0x7FC0 | 64 | Free; the profile build writes its measurements here |

Empty is `0xFF` for chain, phrase, instrument, table, command and table volume, and `0` for a note. Notes run from 1 (C-1) to 96 (B-8).

Header: bytes 0–3 `CW16` (`WSDJ` from the first test builds is converted on load), 4 layout version (2), 5 tempo, 6 groove, 7 transpose (signed), 8 output, 9 palette (0–2 grey, 3–6 colour), 10 orientation, 11 volume, 12 speaker gain, 13 the slot to open at power-on (read from slot 1 only), 14–21 the song's name (characters from `NAMEC`, 0 or space for blank), 22–63 free.

`tools/json2sav.py` holds the same layout in Python and the JSON format, which keeps only the parts that are not empty.

## Testing

`sh test.sh` does two things:

1. Plays `tests/coverage/coverage.json` for 4000 ticks through the driver compiled for a PC and compares every sound register, every tick, with `tests/coverage/trace.txt.gz`. The test song uses all 18 commands, the three instrument types, the PCM kit at four rates, all eight noise tones, sweeps, tables with counted loops and chance, and groove and tempo changes. Its reference was checked against an independent implementation of the engine and matched on every field.
2. Runs `sanitize_song` on that healthy song, which must change nothing, and on a save filled with random bytes from `tests/coverage/damage.py`, which must be fixed in one pass.

When a change to the sound is intended, check it by ear in the emulator, then regenerate the reference and say so in the commit:

    sh test.sh || true
    gzip -9nc build/trace.txt > tests/coverage/trace.txt.gz

`test.sh` does not cover the screens or the buttons, and it runs the mono path of the driver (`is_color` is 0 there). After a UI change, go through the affected screens in Mednafen in both orientations, with a colour palette and with the mono ROM, and add, delete, copy, paste and undo on each one you touched. Also open PROJECT and switch SONG to check the slots.

For speed: `sh build.sh profile` builds `build/cisnewave-16-profile.ws`, which writes the worst and mean driver tick, redraw times and idle time per frame to offsets 0x7FC0–0x7FFF of the current slot. Read them from the emulator's save file.

## Releasing

1. Set `VERSION` near the top of `src/cisnewave.c`; it shows on the PROJECT screen and holds at most 10 characters.
2. Add the release to `CHANGELOG.md`.
3. Update `docs/MANUAL.md` and the version line at its top, and the README if a feature or screen changed. The images in `docs/img` are screenshots of the ROM in Mednafen.
4. Push, wait for the workflow to pass, then create the GitHub release with a new tag. The workflow attaches `cisnewave-16.ws`. Keep that file name: flash carts name the save after the ROM.
