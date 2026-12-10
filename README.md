# CisneWave-16

A four-channel music tracker for the WonderSwan, WonderSwan Color and SwanCrystal. Songs are written on the console with its eleven buttons and saved to the cartridge.

| # | Channel | Type |
| --- | --- | --- |
| 01 | WAVE 1 | Wavetable |
| 02 | WAVE 2 | Wavetable / PCM |
| 03 | WAVE 3 | Wavetable / Sweep |
| 04 | WAVE 4 | Wavetable / Noise |

**Download** the ROM, `cisnewave-16.ws`, from the [Releases page](../../releases/latest). The [user manual](docs/MANUAL.md) explains every screen, button and command, with recipes.

## Run it

Copy `cisnewave-16.ws` to a flash cartridge or open it in an emulator (Mednafen, ares). The ROM is 512 KB, mono mode, and declares 32 KB of battery SRAM. It starts from an empty song, and every edit is written straight to the cartridge, so the song is still there next time.

Keep the file name when you update: flash carts name the save after the ROM. Saves from earlier test builds (signature `WSDJ`) are converted on load.

## First sound

From the empty song, with the console held horizontally:

1. On the SONG screen, tap A twice on row 00 under WAVE 1. Chain 00 appears.
2. Press Y2 to open it, then tap A twice. Phrase 00 appears.
3. Press Y2 to open the phrase and tap A on a step to put a note there (C-4, instrument 00). Hold A and use the X pad to change it: left and right by a semitone, up and down by an octave.
4. Press Start. On PHRASE and CHAIN it loops what you are editing; on SONG it plays the song from the cursor.

Every instrument starts as a plain square wave. Press Y2 from the phrase to shape instrument 00. The [manual](docs/MANUAL.md) takes it from there.

## Controls

| Action | Horizontal | Vertical |
| --- | --- | --- |
| Move cursor | X pad | Y pad |
| Insert / edit (hold and move) | A | X3 |
| Listen, delete (B + A), modifiers | B | X4 |
| Previous / next screen | Y4 / Y2 | X1 + left / right |
| Previous / next number | Y1 / Y3 | X1 + up / down |
| Play / stop | Start | X2 or Start |
| Select, paste, clone, undo | B + Y1, Y3, Y2, Y4 | X4 + X1 + up, down, right, left |
| Mute, solo, normal | B + Start | X4 + X2 |

Switch orientation on the PROJECT screen (ORIENT).

## Screens and commands

Eight screens: PROJECT, SONG (256 rows of chains per channel), CHAIN (16 phrases with transposes), PHRASE (16 steps: note, instrument, two commands), INSTR, TABLE (per-tick volume, transpose and commands), WAVE (32 × 4-bit samples) and GROOVE (ticks per step).

| Cmd | Name | Effect |
| --- | --- | --- |
| A | Table | Start table xx; 20 or more stops it |
| B | MayBe | Phrase: play the note with a chance of y in 15. Table: hop to row y with a chance of x in 15. Reproducible on every play |
| C | Chord | Arpeggio: note, +x, +y semitones every tick |
| D | Delay | Play the note xx ticks late |
| E | Envelope | Volume x; non-zero y replaces the decay speed |
| F | Finetune | Shift pitch xx sixteenths of a semitone (80–FF down) |
| G | Groove | Switch the channel to groove xx |
| H | Hop | Phrase: H0y next phrase at row y; Hxy loop back to row y x times. Table: loop to row y, forever or x times |
| K | Kill | Cut the note after xx ticks |
| L | Slide | Glide into the note at speed xx |
| N | Noise | WAVE 4 noise tone 0–7 |
| O | Output | Left volume x, right volume y |
| P | Pitch bend | xx sixteenths of a semitone per tick (80–FF down) |
| R | Retrigger | Repeat every y ticks; x raises (1–7) or lowers (9–F) the volume each time, for rolls and echoes |
| S | Sweep | WAVE 3 hardware sweep amount |
| T | Tempo | Tempo xx BPM in hex |
| V | Vibrato | Speed x, depth y |
| W | Wave | Wave x for this note |

## Backing up songs

`tools/json2sav.py` turns a cartridge save into readable JSON and back, so songs can be kept in version control or shared as text:

    python3 tools/json2sav.py cisnewave-16.sav my-song.json
    python3 tools/json2sav.py my-song.json cisnewave-16.sav

## Build

Needs [Open Watcom v2](https://github.com/open-watcom/open-watcom-v2) (16-bit C compiler; releases use the 2026-12-05 build), NASM and Python 3.

    WATCOM=/path/to/open-watcom sh build.sh            # build/cisnewave-16.ws
    WATCOM=/path/to/open-watcom sh build.sh profile    # build/cisnewave-16-profile.ws

The profile ROM writes CPU use (worst and mean sequencer tick, screen redraw time, idle loops per frame) to the last 64 bytes of SRAM, where it can be read from the emulator's save file.

## Releases

Every push and pull request is built by GitHub Actions (`.github/workflows/build.yml`). To publish a version:

1. Add its notes to `CHANGELOG.md` and push.
2. On GitHub, open Releases, choose Draft a new release, create a tag such as `v0.4.0`, paste the notes and publish.
3. The workflow builds the ROM from that tag and attaches `cisnewave-16.ws` to the release.

## Layout

    src/            ROM source: cisnewave.c (driver and UI), crt0.asm (startup, interrupts)
    tools/          gen.py (tables, font, drum kit), mkrom.py (header), json2sav.py
    docs/           MANUAL.md
    build.sh        ROM build

## Memory map

| Area | Address |
| --- | --- |
| Interrupt vectors | 0x0000 (vector base 0x08: VBlank 0x0E, HBlank timer 0x0F) |
| C globals | 0x0100–0x0FBF |
| Wave RAM | 0x0FC0 |
| Screen map | 0x1000 |
| Stack | 0x1800–0x1FFF |
| Tiles | 0x2000: font, rotated font, wave graph, instrument preview |
| Song (cartridge SRAM) | segment 0x1000; clipboard at 0x5440, undo at 0x5C40 |
| Blank song and PCM kit (ROM) | bank selected with port $C2 = 0xFE, read at segment 0x2000 |

The HBlank timer fires every line (12 kHz): it feeds one PCM sample to WAVE 2 and runs a sequencer tick every 30000/BPM lines, with interrupts re-enabled so samples keep flowing.

## Known limits

- Mono mode only: the three palettes are grey shade sets.
- PCM is fed by the CPU at 12 kHz on every model; 24K samples skip every other byte.
- The built-in speaker defaults to 100% gain (PROJECT > SPEAKER); higher settings can wrap around and distort with several channels.
- Tested in Mednafen; reports from real consoles are welcome.

## License

Copyright (C) 2026 Gorek-DMG

CisneWave-16 is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [LICENSE](LICENSE) for details.

The license covers the program. Songs you make with CisneWave-16 are yours.
