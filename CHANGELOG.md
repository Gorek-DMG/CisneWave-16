# Changelog

## v1.0.0 – 17 December 2026

The first stable release, tested on a SwanCrystal with a Nileswan.

- Without headphones, VOLUME above C plays as C: with every channel at full volume the built-in speaker distorts above that.
- The PROJECT screen shows V1.0.0.

Everything since v0.4.0, in short: four songs per cartridge with names, copy and clear; colour palettes and sound DMA drums on the WonderSwan Color and SwanCrystal; the live SCOPE screen; damaged saves repaired instead of hanging; notes heard as you edit them; a sound driver test on every build; and a guide for changing the code in `AGENTS.md`.

## v0.7.0-beta – 17 December 2026

- Colour on the WonderSwan Color and SwanCrystal: four colour palettes, SWAN, CRYSTAL, NIGHT and CANDY, next to the three grey ones.
- On the Color and SwanCrystal the drum kit is played by the sound DMA, at the exact rate and with every sample, 24 kHz included.
- New SCOPE screen: the four channels' waveforms, live.
- Songs can have a name (PROJECT > NAME), shown on the SONG screen.
- PROJECT > COPY TO copies the whole song over another slot.
- CLEAR ALL and COPY TO ask with `A=ERASE` and `A=COPY` before doing anything.
- While stopped, changing a note's instrument or any instrument field plays the note, as writing a note already did.
- `tools/json2sav.py` keeps the song name and the colour palettes.
- The ROM header now says the game supports colour.
- `build.sh mono` builds a test ROM that behaves like a mono WonderSwan.

## v0.6.0-beta – 17 December 2026

- A damaged save no longer risks hanging the console. Every value of a song is checked when it is opened and brought back into range, and the screen says REPAIRED when something was fixed.
- The PROJECT screen shows the version.
- `test.sh` is back: it checks the sound driver tick by tick with a new test song that uses every command, and checks the save repair.
- `AGENTS.md`: a guide for changing the code.

## v0.5.0 – 10 December 2026

- Four songs on one cartridge. The new SONG field on the PROJECT screen switches between them instantly, and the clipboard comes along, so phrases and chains can be copied from one song to another.
- The ROM now asks for 128 KB of save memory. Carts that give it only 32 KB keep working with one song.
- CisneWave-16 opens the song you were last working on.
- `tools/json2sav.py` builds a save from up to four JSON songs and reads any one song back out.
- Saves from v0.4 open as song 1.

## v0.4.0 – 10 December 2026

First public release.

- A four-channel tracker for the WonderSwan, WonderSwan Color and SwanCrystal, played with the console's eleven buttons: PROJECT, SONG, CHAIN, PHRASE, INSTR, TABLE, WAVE and GROOVE screens.
- Every sound feature of the hardware: wavetables on all four channels, an 8-bit PCM drum kit on WAVE 2 (4K to 24K), the hardware pitch sweep on WAVE 3 and the noise generator with 8 tones on WAVE 4.
- 18 commands, including notes that play by chance (B), finetune (F), counted loops in phrases and tables (H) and retriggers that fade or rise for echoes and rolls (R).
- Horizontal and vertical play, with the screen rotated and the buttons remapped.
- Block editing: select, copy, cut, paste, clone, transpose and undo.
- Starts from an empty song. Every edit is saved straight to the cartridge's 32 KB SRAM.
- Built-in speaker gain on the PROJECT screen, 100% by default so the speaker never distorts.
- User manual in `docs/MANUAL.md`.
- `tools/json2sav.py` turns saves into readable JSON and back.

Saves from earlier test builds are converted when the ROM loads them.
