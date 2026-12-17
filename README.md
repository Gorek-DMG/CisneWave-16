<p align="center">
  <img src="docs/img/hero.png" alt="CisneWave-16, a four-channel music tracker for the WonderSwan, with its WAVE screen in the NIGHT colour palette">
</p>

<p align="center">
  <a href="../../releases/latest"><img src="https://img.shields.io/github/v/release/Gorek-DMG/CisneWave-16?label=release&color=ff7a59" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-7adec8" alt="License: GPL-3.0"></a>
  <img src="https://img.shields.io/badge/runs%20on-WonderSwan%20%C2%B7%20Color%20%C2%B7%20SwanCrystal-cfd6ba" alt="Runs on WonderSwan, WonderSwan Color and SwanCrystal">
</p>

<p align="center">
  <b><a href="../../releases/latest">Download the ROM</a></b> &nbsp;·&nbsp; <a href="docs/MANUAL.md">User manual</a> &nbsp;·&nbsp; <a href="CHANGELOG.md">Changelog</a>
</p>

**CisneWave-16** is a music tracker that runs on the WonderSwan itself. You write songs with the console's eleven buttons, using its four sound channels, and every edit is saved straight to the cartridge. No computer in the loop.

<p align="center">
  <img src="docs/img/tour.gif" alt="CisneWave-16 in the SWAN colour palette, playing a song while moving through every screen, writing notes during playback and showing the live SCOPE">
  <br><sub>The ROM in Mednafen, as on a WonderSwan Color or SwanCrystal: playing, moving through the screens, writing notes without stopping the music, and the live SCOPE.</sub>
</p>

## Four channels, every hardware trick

<p align="center"><img src="docs/img/channels.png" alt="The four channels: WAVE 1 wavetable, WAVE 2 wavetable or PCM, WAVE 3 wavetable or sweep, WAVE 4 wavetable or noise"></p>

All four channels play 32-sample wavetables you draw yourself, and three of them have a second voice:

| # | Channel | Type | What it adds |
| --- | --- | --- | --- |
| 01 | WAVE 1 | Wavetable | The plainest channel, made for leads |
| 02 | WAVE 2 | Wavetable / PCM | A built-in 8-bit drum kit: kick, snare, hats, clap, tom, bell, crash |
| 03 | WAVE 3 | Wavetable / Sweep | The hardware pitch sweep, for zaps, drops and risers |
| 04 | WAVE 4 | Wavetable / Noise | The noise generator with 8 tones, from hiss to metallic |

## Nine screens

<table>
<tr>
<td width="50%" valign="top"><img src="docs/img/song.png" alt="SONG screen"><br><b>SONG</b>: 256 rows, one chain per channel. Each column loops on its own block, so a 2-row drum loop can run against an 8-row melody.</td>
<td width="50%" valign="top"><img src="docs/img/chain.png" alt="CHAIN screen"><br><b>CHAIN</b>: Up to 16 phrases in order, each with its own transpose.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/img/phrase.png" alt="PHRASE screen"><br><b>PHRASE</b>: 16 steps of note, instrument and two commands. The panel shows the real hardware divider, the frequency and the tuning error in cents.</td>
<td width="50%" valign="top"><img src="docs/img/instr.png" alt="INSTR screen"><br><b>INSTR</b>: Wave, envelope, panning, table, wave animation, hardware sweep, noise tone and PCM rate, with a live preview of the shape.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/img/table.png" alt="TABLE screen"><br><b>TABLE</b>: Rows that run tick by tick while a note plays: volume, transpose and two commands. Arpeggios, echoes and drum rolls live here.</td>
<td width="50%" valign="top"><img src="docs/img/wave.png" alt="WAVE screen"><br><b>WAVE</b>: Draw the 32 samples of a wave, or generate and transform one: sine, saw, pulses, organ, smooth, mirror, octave up.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/img/groove.png" alt="GROOVE screen"><br><b>GROOVE</b>: Ticks per step, for straight time or swing.</td>
<td width="50%" valign="top"><img src="docs/img/scope.png" alt="SCOPE screen"><br><b>SCOPE</b>: The four channels' waveforms, live, with the note and instrument each one is playing.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/img/project.png" alt="PROJECT screen"><br><b>PROJECT</b>: Tempo, transpose, palette, orientation, speaker gain, and the four songs: switch, name, copy or clear them.</td>
<td width="50%" valign="top"></td>
</tr>
</table>

## Hold it your way

<p align="center"><img src="docs/img/vertical.png" alt="SONG, CHAIN, PHRASE and SCOPE screens with the console held vertically, in the NIGHT palette"></p>

Horizontal or vertical: the screen turns and the buttons are remapped, with the same screens and commands. Three grey palettes work on every model; on a WonderSwan Color or SwanCrystal four colour palettes give every part of the screen its own colour.

<p align="center"><img src="docs/img/palettes.png" alt="The PROJECT screen in all seven palettes: NORMAL, INVERT, SOFT, and the colour palettes SWAN, CRYSTAL, NIGHT and CANDY"></p>

## Features

- 18 commands: arpeggios, slides, pitch bends, vibrato, finetune, delays, retriggers that fade into echoes or rise into rolls, counted loops, notes that play by chance, tempo and groove changes.
- Tables that run per tick, so one instrument can arpeggiate, echo and change wave on its own.
- Block editing: select, copy, cut, paste, clone, transpose and undo. The clipboard travels between songs.
- Four songs per cartridge: switch instantly, give each one a name, copy one over another.
- Hear every note and instrument change as you make it.
- On WonderSwan Color and SwanCrystal: colour palettes, and the drum kit played by the sound DMA at its exact rate, 24 kHz included.
- A damaged save is repaired when it opens instead of hanging the console.
- Starts from an empty song, and opens the song you were last working on.
- `tools/json2sav.py` turns saves into readable JSON and back.

## Run it

Copy `cisnewave-16.ws` to a flash cartridge or open it in an emulator (Mednafen, ares). The ROM is 512 KB, runs on every model (in colour on a WonderSwan Color or SwanCrystal), and declares 128 KB of battery SRAM: four songs, switched on the PROJECT screen (a 32 KB cart still works with one). It starts from an empty song, and every edit is written straight to the cartridge, so the song is still there next time.

Keep the file name when you update: flash carts name the save after the ROM, as `cisnewave-16.ram` on the Nileswan or `.sav` elsewhere. Both are the same raw SRAM image. Saves from earlier test builds (signature `WSDJ`) are converted on load.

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

## Commands

Every phrase step and table row holds two of them.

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

    python3 tools/json2sav.py cisnewave-16.ram my-song.json 2            # song 2 to JSON
    python3 tools/json2sav.py a.json b.json c.json d.json cisnewave-16.ram   # up to four songs

## Build

Needs [Open Watcom v2](https://github.com/open-watcom/open-watcom-v2) (16-bit C compiler; releases use the 2026-12-05 build), NASM and Python 3.

    WATCOM=/path/to/open-watcom sh build.sh            # build/cisnewave-16.ws
    WATCOM=/path/to/open-watcom sh build.sh profile    # build/cisnewave-16-profile.ws
    WATCOM=/path/to/open-watcom sh build.sh mono       # build/cisnewave-16-mono.ws, acts as a mono WonderSwan

The profile ROM writes CPU use (worst and mean sequencer tick, screen redraw time, idle loops per frame) to the end of the current song's slot, where it can be read from the emulator's save file. Mednafen always emulates a WonderSwan Color, so the mono ROM is the way to try the grey-only, CPU-fed path there.

## Test

    sh test.sh

Needs gcc and Python 3, no emulator. It compiles the ROM's sound driver for a PC, plays the test song in `tests/coverage` (every command, instrument type and hardware mode) and compares every sound register on every tick with a reference trace. It also checks that a damaged save is repaired and a healthy one is left alone.

Changing the code? Start with [AGENTS.md](AGENTS.md): a map of the source, the rules that are easy to break, the save format and the release steps.

## Releases

Every push and pull request is built and tested by GitHub Actions (`.github/workflows/build.yml`). To publish a version:

1. Add its notes to `CHANGELOG.md` and push.
2. On GitHub, open Releases, choose Draft a new release, create a tag such as `v0.4.0`, paste the notes and publish.
3. The workflow builds the ROM from that tag, runs the tests and attaches `cisnewave-16.ws` to the release.

## Layout

    src/            ROM source: cisnewave.c (driver and UI), crt0.asm (startup, interrupts)
    tools/          gen.py (tables, font, drum kit), mkrom.py (header), json2sav.py, hosttrace/
    tests/          test song, its reference trace, damaged-save generator
    docs/           MANUAL.md and the README images
    build.sh        ROM build
    test.sh         tests
    AGENTS.md       guide for changing the code

## Memory map

| Area | Address |
| --- | --- |
| Interrupt vectors | 0x0000 (vector base 0x08: VBlank 0x0E, HBlank timer 0x0F) |
| C globals | 0x0100–0x0FBF |
| Wave RAM | 0x0FC0 |
| Screen map | 0x1000 |
| Stack | 0x1800–0x1FFF |
| Tiles | 0x2000: font, rotated font, wave graph and SCOPE (shared), instrument preview |
| Colour palettes | 0xFE00, on the Color and SwanCrystal only |
| Songs (cartridge SRAM) | four 32 KB slots: SRAM bank 0 and 1 (port $C1), segments 0x1000 and 0x1800. Each slot: song, clipboard at 0x5440, undo at 0x5C40 |
| Blank song and PCM kit (ROM) | bank selected with port $C2 = 0xFE, read at segment 0x2000 |

The HBlank timer fires every line (12 kHz): it feeds one PCM sample to WAVE 2 and runs a sequencer tick every 30000/BPM lines, with interrupts re-enabled so samples keep flowing.

## Known limits

- On the mono WonderSwan the CPU feeds the drum kit at 12 kHz, so 24K samples skip every other byte. The Color and SwanCrystal use the sound DMA and play every sample.
- The built-in speaker is small: without headphones VOLUME is held at C, and the speaker gain should stay at its default, 100%.
- Tested in Mednafen and on a SwanCrystal with a Nileswan. Reports from a mono WonderSwan are welcome.

## License

Copyright (C) 2026 Gorek-DMG

CisneWave-16 is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [LICENSE](LICENSE) for details.

The license covers the program. Songs you make with CisneWave-16 are yours.
