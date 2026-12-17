# CisneWave-16 user manual

CisneWave-16 is a music tracker for the WonderSwan, WonderSwan Color and SwanCrystal. You write songs on the console with its own buttons, using the four sound channels of the hardware, and the song is saved on the cartridge as you work.

This manual covers version 1.0.

## Contents

1. [What you need](#1-what-you-need)
2. [Your first sound](#2-your-first-sound)
3. [Buttons](#3-buttons)
4. [How a song is built](#4-how-a-song-is-built)
5. [The four channels](#5-the-four-channels)
6. [Reading the screen](#6-reading-the-screen)
7. [The nine screens](#7-the-nine-screens)
8. [Editing](#8-editing)
9. [Playing and mixing](#9-playing-and-mixing)
10. [Commands](#10-commands)
11. [Recipes](#11-recipes)
12. [Saving and moving songs](#12-saving-and-moving-songs)
13. [Sound output](#13-sound-output)
14. [Troubleshooting](#14-troubleshooting)
15. [Quick reference](#15-quick-reference)

## 1. What you need

Download `cisnewave-16.ws` from the Releases page of the CisneWave-16 repository on GitHub.

**On a console.** Copy it to a flash cartridge. The ROM asks for 128 KB of save memory, which holds four songs; a cart that gives it only 32 KB still works with one song. The Nileswan gives the full 128 KB. Any WonderSwan model works; on a WonderSwan Color or SwanCrystal it runs in colour. Stereo needs headphones through a headphone adapter; the built-in speaker is mono.

**In an emulator.** Open the ROM in Mednafen or ares. Your songs are kept in the emulator's save file for the ROM.

## 2. Your first sound

CisneWave-16 starts with an empty song: no notes, no chains, no phrases. Every instrument starts as a plain square wave, so a note sounds as soon as you place it. With the console held horizontally:

1. **Make a chain.** On the SONG screen, put the cursor on row 00 under WAVE 1 and tap A twice. `00` appears: chain 00, newly made.
2. **Open it.** Press Y2 (next screen). You are on CHAIN 00. Tap A twice: phrase 00 appears on step 0.
3. **Write notes.** Press Y2 again to open PHRASE 00. Tap A on a step to place a note (C-4 with instrument 00). Move down with the X pad and tap A again on other steps. To change a note, hold A and press the X pad: left and right move a semitone, up and down an octave.
4. **Listen.** Press Start. On PHRASE it loops the phrase; press Start again to stop. Go back to SONG with Y4 twice and press Start to play the whole song from the cursor.
5. **Shape the sound.** From PHRASE, press Y2 to open instrument 00 and change its wave, volume or envelope while the phrase loops.

## 3. Buttons

CisneWave-16 uses five controls: **CURSOR** (four directions), **A**, **B**, **NAV** (four directions) and **START**. How they map to the console depends on how you hold it. Change orientation on the PROJECT screen (ORIENT).

| Control | Horizontal | Vertical |
| --- | --- | --- |
| CURSOR | X pad | Y pad |
| A | A | X3 |
| B | B | X4 |
| NAV | Y pad | Hold X1 + Y pad |
| START | Start | X2 or Start |

Holding a direction repeats it after about a quarter of a second. A double tap means two taps of A within about a third of a second.

Horizontal is the recommended way to play: changing screen takes one button. Vertical gives a taller screen (18 × 28 characters instead of 28 × 18) with the side panel underneath, at the cost of a two-button chord to change screen.

## 4. How a song is built

A song is a stack of small parts, each of which fits on one screen:

| Part | Holds | How many |
| --- | --- | --- |
| Song | 256 rows. Each row has one chain number per channel | 1 |
| Chain | Up to 16 phrases in order, each with a transpose | 128 (00–7F) |
| Phrase | 16 steps. Each step has a note, an instrument and two commands | 128 (00–7F) |
| Instrument | Sound settings: type, wave, envelope, pan, table and more | 32 (00–1F) |
| Table | 16 rows run once per tick (or slower) while a note plays: volume, transpose, two commands | 32 (00–1F) |
| Wave | 32 samples of 4 bits, the shape a wavetable channel plays | 16 (0–F) |
| Groove | How many ticks each phrase step lasts | 16 (00–0F) |

**Time.** The player runs 24 ticks per beat. With the default groove (6 ticks, 6 ticks) a phrase step is a sixteenth note, so a phrase of 16 steps is one bar of 4/4. Tempo runs from 40 to 255 BPM.

**How the song plays.** Each channel walks down its own column of the song. When it reaches an empty cell it jumps back to the first row of its block, the run of filled cells it was playing. Columns don't need the same length: a 2-row drum loop can play against an 8-row melody. A chain ends at its first empty step, and every phrase is 16 steps long unless an H command cuts it short.

**Reusing parts.** The same chain can appear on several rows and channels, and the same phrase in several chains. Chain transposes let one bass phrase follow a chord progression without copying it.

## 5. The four channels

All four channels play 32-sample wavetables. Three of them also have a special mode, which is why the screen names them this way:

| # | Channel | Type | Extra mode |
| --- | --- | --- | --- |
| 01 | WAVE 1 | Wavetable | None: the plainest channel, good for leads |
| 02 | WAVE 2 | Wavetable / PCM | Plays 8-bit samples: the built-in drum kit |
| 03 | WAVE 3 | Wavetable / Sweep | Hardware pitch sweep, for zaps, drops and risers |
| 04 | WAVE 4 | Wavetable / Noise | Noise generator with 8 tones, for hats, snares and effects |

An instrument's TYPE decides which mode it uses. A WAVE instrument plays on any channel. A NOISE instrument only sounds on WAVE 4 and a PCM instrument only on WAVE 2; anywhere else they stay silent.

## 6. Reading the screen

The top row is a map of the nine screens, **P S C H I T W G O**: PROJECT, SONG, CHAIN, PHRASE (H), INSTR, TABLE, WAVE, GROOVE and SCOPE (O). The current one is highlighted. On the right of the same row are a play indicator and the selected channel (C1 to C4), which is the channel used for previews and for loops on CHAIN and PHRASE. Held vertically, the play indicator sits next to the tempo instead.

The side panel (on the right when horizontal, underneath when vertical) shows:

- the tempo;
- a level meter for each channel, with MUTE or SOLO when set;
- where you are and what the cursor is on;
- short messages such as `NEW 00`, `A=ERASE` or `EMPTY ROW`.

The PROJECT panel also shows the version of the ROM, such as `V1.0.0`, how many songs the cartridge holds, and whether the console is running in COLOR or MONO.

## 7. The nine screens

The screens sit in a ring. NAV right goes to the next screen and NAV left to the previous one. NAV up and down change the number of the chain, phrase, instrument, table, wave or groove being shown.

NAV right follows what is under the cursor: on a song cell it opens that chain, on a chain step that phrase, on a phrase step its instrument, and on an instrument its table.

### PROJECT

| Field | Values | What it does |
| --- | --- | --- |
| TEMPO | 40–255 | Beats per minute |
| GROOVE | 00–0F | Groove every channel starts with |
| TRANSPOSE | −24 to +24 | Semitones added to every note except PCM drums |
| OUTPUT | STEREO, MONO | MONO plays each channel at the same level on both sides |
| PALETTE | NORMAL, INVERT, SOFT; on a WonderSwan Color or SwanCrystal also SWAN, CRYSTAL, NIGHT, CANDY | The grey palettes work on every model. The colour palettes give text, highlights, the cursor, what is playing and the graphs their own colours. A song set to a colour palette shows in NORMAL on a mono WonderSwan |
| ORIENT | HORIZ, VERT | How you hold the console |
| VOLUME | 0–F | Master volume. Without headphones, values above C play as C, because the built-in speaker distorts above that with every channel at full volume |
| SPEAKER | 100%, 200%, 400%, 800% | Built-in speaker gain. Keep 100% (see [Sound output](#13-sound-output)) |
| SONG | 1 to 4 | Which of the four songs you are working on. Hold A and press left or right to switch. Switching is instant and keeps every song as it is; an empty slot opens as a new empty song. The clipboard comes along, so you can copy a phrase or chain from one song and paste it into another. On a 32 KB cart this reads 1 OF 1 |
| NAME | 8 characters | The song's name, shown here and on the SONG screen. Press left or right to pick a character, hold A and press left or right to change it (up and down jump ten), B + A to clear it |
| COPY TO | SONG 1 to 4 | Copies the whole current song, name and settings included, over another slot. Choose the slot with A + left or right, then tap A twice: the first tap shows `A=COPY` |
| CLEAR ALL | Tap A twice | Erases the current song's chains and phrases. Keeps instruments, tables, grooves and waves. The first tap shows `A=ERASE`; the second, within about two and a half seconds, erases. It can't be undone |

Below the fields, CHAINS, PHRASES and TABLES count how many are in use.

### SONG

256 rows of four columns, one per channel. Each cell holds a chain number or `--`. Sixteen rows show at a time and the list scrolls. The column headers show 1 to 4, or M and S for muted and soloed channels.

### CHAIN

Sixteen steps of two columns: the phrase number and its transpose in semitones (−48 to +48). The chain plays its phrases in order and ends at the first empty step. PCM drums ignore the transpose.

### PHRASE

Sixteen steps of six columns:

| Column | Meaning |
| --- | --- |
| Note | C-1 to B-8, or `---` for no note |
| Instrument | 00–1F. Left empty, the channel keeps the instrument it had |
| Command 1 and value | A letter and a hex value, such as `C37` |
| Command 2 and value | A second command on the same step |

The panel shows the real hardware divider for the note, its frequency in Hz and the tuning error in cents. The WonderSwan's 11-bit divider is accurate to a few cents up to C-6, and drifts more above about C-7.

### INSTR

| Field | Values | Meaning |
| --- | --- | --- |
| TYPE | WAVE, NOISE, PCM | Which mode the instrument uses (see [The four channels](#5-the-four-channels)) |
| WAVE | 00–0F | The wave it plays (WAVE type) |
| VOLUME | 0–F | Peak envelope volume |
| ATTACK | 0–F | Rise from silence to the peak, in steps of 2 ticks. 0 is instant |
| DECAY | 0–F | Drops one volume step every n ticks. 0 holds the volume |
| SUSTAIN | 0–F | Volume where the decay stops |
| PAN LEFT, PAN RIGHT | 0–F each | Volume on each side. The hardware sets each side with 4 bits, so panning is gradual, not just left or right |
| TABLE | 00–1F or `--` | Table started on every note |
| TBL SPEED | 1–F | Ticks per table row. 1 is full speed |
| WAVE ANIM | 0–F | Loops through the next n waves after the base wave. Over waves 0, 1 and 2 this gives a moving pulse width |
| ANIM SPD | 1–F | Ticks each wave frame lasts |
| SWEEP | −128 to +127 | WAVE 3 only: what the hardware adds to the pitch divider at every sweep step. Positive rises, negative falls, 0 is off |
| SWP STEP | 00–1F | WAVE 3 only: length of each sweep step, (value + 1) / 375 seconds |
| NOISE | 0–7 | WAVE 4 only: the noise generator's tone, from hiss to metallic |
| PCM RATE | 4K, 6K, 12K, 24K | WAVE 2 only: sample playback rate. 12K is the kit's natural pitch |

Fields that don't apply to the TYPE are greyed out. A new instrument is a square wave (wave 00) at volume F with decay 3 and sustain 8.

**The drum kit.** A PCM instrument plays the built-in kit, and the note's name picks the sample in any octave:

| Note | C | C# | D | D# | E | F | F# | G |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sample | Kick | Snare | Closed hat | Open hat | Clap | Tom | Bell | Crash |

G# to B are silent. Change PCM RATE, or use the W, P and L commands, to bend the kit's pitch.

### TABLE

A table runs while a note plays, one row every TBL SPEED ticks. Each row has four parts:

| Column | Meaning |
| --- | --- |
| Volume | 0–F sets the envelope volume when the table reaches the row. `-` leaves it alone |
| Transpose | Semitones added to the note while the row is active. Rows of 0, 3, 7 make an arpeggio |
| Command 1 and 2 | Any command, applied when the table reaches the row |

After row F the table loops to row 0. An H command sends it elsewhere: H0y loops to row y forever, Hxy loops x times and then moves on. An H on a row that points to itself holds the table there. A table starts from row 0 with every note, from the instrument's TABLE field or from an A command.

### WAVE

The top of the screen is a graph of the 32 samples. Below it are three rows:

- **Editor.** Hold A and press up or down to change the sample under the cursor. Hold A and press left or right to drag that value across neighbouring samples.
- **Generate.** Hold A and move to pick a shape, then tap A to replace the wave: SINE, TRIANGLE, SAW, SQUARE, PULSE 25, PULSE 12, PULSE 75, ORGAN, HALF SINE, NOISE or EMPTY.
- **Transform.** Pick and tap A: INVERT, MIRROR, ROTATE, SMOOTH, OCTAVE UP (doubles the frequency) or NORMALIZE (stretches to full range).

B + NAV left undoes a generate or transform. Wave edits are heard at once, even while the song plays.

The 16 waves start as:

| Wave | Shape | Wave | Shape |
| --- | --- | --- | --- |
| 0 | Square | 8 | Half sine |
| 1 | Pulse 25% | 9 | Soft square |
| 2 | Pulse 12.5% | A | Reverse saw |
| 3 | Triangle | B | Square, one octave up |
| 4 | Saw | C | Pulse 37.5% |
| 5 | Sine | D | Four steps |
| 6 | Organ | E | Sine with an overtone |
| 7 | Pulse 75% | F | Fixed noise |

### GROOVE

Up to 16 tick counts (1–F). Each phrase step takes the next count and the pattern repeats from the top at the first 0. Groove 00 is 6 6 (straight sixteenths), 01 is 7 5 and 02 is 8 4 (two strengths of swing). The others start as 6 6. Use the PROJECT GROOVE field to set the starting groove, and the G command to switch a channel mid-song.

### SCOPE

The four channels side by side, live: each lane draws the 32 samples its channel is playing, scaled by its level, with the note and instrument above. WAVE 2 shows the drum sample as it plays, WAVE 4 the noise. Nothing here is edited; it is for watching and for checking that each channel does what you expect. Start still plays and stops.

## 8. Editing

| To | Do |
| --- | --- |
| Insert | Tap A on an empty field. It puts in the last value you used there: last chain, phrase, note, instrument, command |
| Make a new chain, phrase, instrument or table | Tap A twice. It takes the first unused number |
| Change a value | Hold A and press CURSOR: left and right by 1, up and down by a bigger step (16 for hex numbers, an octave for notes) |
| Delete | B + A |
| Listen | Tap B on PHRASE, INSTR, TABLE or WAVE. While the song is stopped you also hear a note whenever you write or change it, change its instrument, or change a field on INSTR |
| Choose the preview channel | B + CURSOR left or right (WAVE 1 to 4) |
| Page up or down | B + CURSOR up or down |
| Select a block | B + NAV up. Do it again to select the whole screen |
| Copy, cut | While selecting: tap A to copy, B + A to cut |
| Transpose a block | While selecting: hold A and move. Notes in a phrase, transposes in a chain or table, samples in a wave |
| Paste | B + NAV down |
| Clone | B + NAV right: copies the chain, phrase or instrument under the cursor to a free number and puts the copy in its place |
| Undo | B + NAV left: undoes the last block operation (delete, cut, paste, clone, wave generate or transform, block transpose) |
| Cancel a selection | Tap B |

Single value changes are not in the undo history. CLEAR ALL can't be undone, because the cartridge has no room for a second copy of the song.

## 9. Playing and mixing

- **Start** plays the song from the song cursor's row. On CHAIN and PHRASE it loops that chain or phrase on the selected channel (C1 to C4 at the top right). If the song row is empty, the panel says `EMPTY ROW`.
- **B + Start** cycles a channel through mute, solo and normal: the column under the cursor on SONG, or the selected channel elsewhere. Only one channel can be soloed.
- To loop a phrase on another channel, choose it first with B + CURSOR left or right. A drum phrase needs WAVE 2, a noise phrase WAVE 4.
- Everything can be edited while the song plays, and changes are heard on the next tick.

## 10. Commands

Each phrase step and each table row holds two commands. A command is a letter and a two-digit hex value, written `xy` or `xx` below. Hold A on the letter and move to choose the command.

| Cmd | Name | What it does | Lasts |
| --- | --- | --- | --- |
| A | Table | Starts table xx on the current note, replacing the instrument's table. 20 or more stops the table | Until the next note |
| B | MayBe | In a phrase: the note plays with a chance of y in 15 (F always, 8 about half the time, 0 never). In a table: hops to row y with a chance of x in 15. The dice restart with every play, so a song sounds the same each time | This step |
| C | Chord | Cycles the note, the note + x and the note + y semitones every tick. C47 is major, C37 minor | Until the next note |
| D | Delay | Plays the step's note xx ticks late. Ignored in tables | This step |
| E | Envelope | Sets the volume to x. A non-zero y replaces the decay speed. Also sets where an R echo starts | Until the next note |
| F | Finetune | Shifts the pitch xx sixteenths of a semitone: 01–7F up, 80–FF down. The same line on two channels with F03 and FFD sounds like a chorus | Until the next note |
| G | Groove | Switches the channel to groove xx | Until changed |
| H | Hop | In a phrase: H0y ends the phrase and the next one starts at row y; Hxy jumps back to row y x times, then plays on. In a table: H0y loops to row y forever, Hxy loops x times | At once |
| K | Kill | Silences the note xx ticks after the step starts | This note |
| L | Slide | Glides from the previous note to this one at speed xx instead of restarting it. Ignored in tables | This note |
| N | Noise | WAVE 4 only: noise tone 0–7 | Until the next note |
| O | Output | Left volume x, right volume y. OF0 plays on the left only | Until the next note |
| P | Pitch bend | Bends xx sixteenths of a semitone per tick: 01–7F up, 80–FF down | Until the next note |
| R | Retrigger | Restarts the note every y ticks. x changes the volume at each repeat: 1–7 louder, 9–F quieter. RF3 is a fading echo, R12 a rising roll, R00 stops. From a phrase each repeat restarts the instrument's table; from a table it does not | Until the next note |
| S | Sweep | WAVE 3 only: starts the hardware sweep with amount xx, 01–7F up, 80–FF down. The step length comes from the instrument | Until the next note |
| T | Tempo | Sets the tempo to xx BPM in hex: 82 is 130, A8 is 168 | Until changed |
| V | Vibrato | Speed x, depth y | Until the next note |
| W | Wave | Plays wave x for this note | Until the next note |

Tables apply their commands at the moment they reach the row, so a table can retrigger, bend or change wave in rhythm with itself. Counted H loops can be nested, and their counters restart with every note.

## 11. Recipes

Hex values are written as on screen.

**A drum beat on WAVE 2.** Make instrument 01, set TYPE to PCM and DECAY to 0. In a phrase, put C-3 (kick) with instrument 01 on steps 0 and 8, C#3 (snare) on 4 and C, D-3 (closed hat) on the odd steps. Put its chain in the WAVE 2 column. For a roll at the end of a bar, put R02 on the last snare.

**Noise hats on WAVE 4.** Instrument TYPE NOISE, VOLUME C, DECAY 1, SUSTAIN 0. Use NOISE 0 for hiss and higher values for metallic tones, or change it per step with N. Put the chain in the WAVE 4 column. E with a low x gives quieter offbeats: E60.

**An arpeggio with a command.** Put C37 (minor) or C47 (major) next to a held note. The chord cycles every tick for the classic handheld sound. Use a slower instrument table if you want each note to last longer.

**An arpeggio with a table.** In table 00, set row 0 transpose to 00, row 1 to 03, row 2 to 07 and put H00 on row 2. Set an instrument's TABLE to 00 and TBL SPEED to 2. Every note with that instrument now arpeggiates.

**Echo.** Put RF6 next to a lead note: the note repeats every 6 ticks (a sixteenth at the default groove), one volume step quieter each time. Use the step's other command slot for E to choose the level the echo starts from: EA0 and RF6 start at A and fade from there. For a ping-pong echo, copy the phrase to a second channel, add D06 to its notes so they land a step later, and pan the two apart with OF0 on one and O0F on the other.

**A falling zap or laser on WAVE 3.** Instrument WAVE type, SWEEP −10 (shown as -010), SWP STEP 01, DECAY 2. Play short high notes in the WAVE 3 column. A positive SWEEP rises instead. Use S per step to vary the amount without a new instrument.

**A moving pulse width.** Instrument on wave 00 (square) with WAVE ANIM 2 and ANIM SPD 3. It cycles waves 0, 1 and 2 (square, 25% and 12.5% pulse), which sounds like a pulse-width sweep.

**Swing.** Set PROJECT GROOVE to 01 (7 5) for the whole song, or put G01 on step 0 of the phrases that should swing. Put it on every channel at the same step so they stay in time.

**Variation without more phrases.** B (MayBe) on ghost notes, such as B08 on extra snares, makes a part vary from bar to bar while the song still plays the same each time. H loops like H30 repeat the first rows of a phrase without copying them.

**A thicker lead.** Play the same chain on WAVE 1 and WAVE 3 with F03 on one and FFD on the other, and pan them apart with O.

## 12. Saving and moving songs

**On the console** your songs live in the cartridge's save memory and every edit is written there at once. There is nothing to save by hand. CisneWave-16 opens the song you were last working on. To back songs up, copy the save file from the flash cart or the emulator to a computer.

**Save file names.** The save sits next to the ROM with the same name and its own extension: `cisnewave-16.ram` on the Nileswan, `.sav` on most other carts and emulators. The contents are the same, so renaming is all it takes to move a save between them.

**Backing up as text.** `tools/json2sav.py` in the repository turns a save into a readable JSON file and back (it needs Python 3):

    python3 tools/json2sav.py cisnewave-16.ram my-song.json 2           # song 2 of a save to JSON
    python3 tools/json2sav.py a.json b.json c.json d.json cisnewave-16.ram   # up to four songs into one save

The slot number is optional and defaults to 1. A save made from JSON files replaces every song on the cart, so convert the songs you want to keep first. Saves from version 0.4 hold one song, which opens as song 1.

**Updating the ROM.** Keep the file name `cisnewave-16.ws` so a flash cart keeps using the same save. Mednafen names saves after the ROM's checksum, so after an update copy the old `.sav` to the new name in its `sav` folder.

**Starting from scratch.** CLEAR ALL empties the song but keeps your instruments, tables, grooves and waves. To reset everything, delete the save file. The next start creates an empty song.

## 13. Sound output

- **Headphones** give stereo and the full range. Panning (PAN LEFT/RIGHT, O) is only heard on headphones.
- **The built-in speaker** is mono and small. Set OUTPUT to MONO if a part is panned hard to one side, so it isn't quieter on the speaker.
- **SPEAKER gain.** The speaker adds left and right and keeps 8 bits without limiting, so a loud mix at high gain wraps around and distorts badly. Keep the default, 100%.
- **Volume on the speaker.** Even at 100%, the small speaker itself distorts when all four channels play at full volume with VOLUME above C (tested on a SwanCrystal). So without headphones CisneWave-16 plays VOLUME D, E and F as C; with headphones the whole range works. Raise it only for quiet songs with few channels.
- **The drum kit** on a WonderSwan Color or SwanCrystal is played by the sound DMA, at exactly 4, 6, 12 or 24 kHz and with every sample. On the mono WonderSwan the CPU feeds it at 12 kHz, so 24K samples skip every other byte and sound a little rougher.

## 14. Troubleshooting

| Problem | Fix |
| --- | --- |
| No sound at all | Check PROJECT VOLUME and the console's volume switch. On the speaker, set OUTPUT to MONO if parts are panned |
| Start does nothing on SONG | The panel says `EMPTY ROW`: move the song cursor to a row with chains |
| A note is silent | NOISE instruments only sound on WAVE 4 and PCM only on WAVE 2. Check the instrument's VOLUME, PAN and SUSTAIN, and whether the channel shows M |
| A phrase loops on the wrong channel | Pick the channel with B + CURSOR left or right before pressing Start |
| High notes sound out of tune | The hardware divider loses resolution above about C-7. The PHRASE panel shows the error in cents |
| Distortion on the console speaker | PROJECT SPEAKER back to 100%. If it still distorts, turn some instruments or channels down: VOLUME is already held at C on the speaker |
| The song isn't kept after a restart | The cartridge or emulator needs save memory for the ROM. Check its settings and the save file's name |
| The screen says REPAIRED when a song opens | The save had damaged data, for example after the cart's battery ran flat. CisneWave-16 put every value back into range so the song can't hang the console. Check the song and make a backup |
| SONG shows 1 OF 1 | The cart gives the ROM only 32 KB of save memory, enough for one song |
| Drums sound too high or too low | PCM RATE: 12K is the natural pitch |

## 15. Quick reference

Holding the console horizontally.

| | |
| --- | --- |
| X pad | Move |
| A | Insert; hold and move to change; tap twice for new |
| B | Listen; B + A delete; B + left/right channel; B + up/down page |
| Y pad | Y4/Y2 previous/next screen; Y1/Y3 previous/next number |
| Start | Play or stop |
| B + Start | Mute, solo, normal |
| B + Y1 / Y3 / Y2 / Y4 | Select / paste / clone / undo |

Vertical: X3 is A, X4 is B, X2 is Start, and NAV is X1 held with the Y pad.

## License

CisneWave-16 is free software by Gorek-DMG, released under the GNU General Public License, version 3 or later (see `LICENSE`). The license covers the program. Songs you make with it are yours.
