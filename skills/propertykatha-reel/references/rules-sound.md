# Sound rules (the owner calls this the most important part)
1. **The voice always wins.** Music about 13-15 dB under it, effects lower still. `mix.py` has a voice guard (effects at least 11 dB, music at least 9 dB under every spoken word). Run `python3 tools/check_mix.py` after every mix: it must say "voice on top everywhere: ok".
2. **Never one whoosh for every transition.** Each camera move gets its own sound, chosen from what passes the camera (list `JOURNEY` in `score.py`): cloth, leaves, page, footsteps, heavy door air, low breath, rising light. Two neighbours must never be alike; the checker prints "TOO ALIKE". A sound may return only after several others.
3. **Quiet and slow by default.** Moves sit about 18-24 dB under the voice. Vary pitch, length, direction and pan. Sad move: a low breath or nothing. Happy move: light and rising.
4. **Do not decorate everything.** An action gets a sound only if the viewer sees it. At most one hard hit in the film (the warning word); then half a second of near silence, which makes it stronger.
5. **Music follows the meaning**, with real recorded instruments:

| Moment | Music |
|---|---|
| Family, memory, loss | soft piano or harp, solo cello, slow |
| Dispute, fraud, question ("controversial") | harp stops, low string pulse, quiet tremolo, no melody |
| Warning word | one hit, then a held breath |
| Law, documents, steps | light plucked strings, few notes, one small bell for each item |
| Solution | warmth returns, flute or violin takes the tune |
| Whole island | full strings, the only big moment, light drums |
| Follow card | the tune resolves; ends on a complete chord |

6. One short melody per film, belonging to its main person or object. It starts alone, breaks at the problem, and is whole at the end.
7. Drums only where the picture asks. Never under a sad line.
8. Final file: -14 LUFS, peak at or below -1.5 dB. Claude cannot hear like a person: it measures. Ask the owner to listen once on a phone speaker.
- **First syllables:** the music must step down about a quarter second before a word starts, not when it starts (`mix.py` in `fathers-water`, line with `i:i+28`). Without it the swell of the wide shot covered "ଏହି Video".
- **A new voice changes the balance:** after swapping the narration run `check_mix.py` again. The owner's own recording needed music and effects about 2 dB lower (-8.3 / -9.8) than the cloned one. A single warning exactly where a word ends into a pause is a false alarm; look at it in 0.1 s steps.
- **A big hit on the first letter of a word** (the door slam on "ଚାଲିଯା!"): step the effects back about 8 dB for 0.2 s with `"soft":[[from,to,dB]]` in `film.json` (`mix.py` in `red-footprints/`; add it again after `retime.py`).
- **The owner said: "the voiceover is very low compared to our previous video"** (Red Footprints, first version). The loudness number was the same (-14), but Akash is a deep voice and phones play little under 400 Hz: on a phone he was 3.5 dB quieter. `mix.py` now matches the tone of any narration to the approved films (`tone()`, after the compressor) and lifts soft word endings. **Always compare the phone level** (sound above 450 Hz, while speaking) of the new film with the last approved one; it must be within 0.5 dB (about -16.3). Music -8, effects -8.5.
- **The music under the whole film must stay even.** The owner asked for "the background score that is throughout the audio" to be fixed in Red Footprints: it was nearly missing for 7 s, strong from 0:14, and one note (D, 587 Hz) rang through the film. `film.json`: `"even": .65` and `"ring": [[587.3,-6],[293.7,-3.5]]` (used by `mix.py`). Check: no note above about 12% of the music's energy, level within about 8 dB from start to end, except the last chord.
- **Kite String score** (`propertykatha/kite-string/score.py`): threes instead of fours (harp, light pluck, hand drum) feel like wind; the music is cut in a tenth of a second with the string and comes back behind the word "No". Measured good: one note never above 9% of the music, level within 6 dB, phone level of the voice -16.
- Cloth in wind (`cloth()`) at a different speed and side for each move keeps one idea without repeating one sound.
