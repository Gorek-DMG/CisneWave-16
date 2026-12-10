# Changelog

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
