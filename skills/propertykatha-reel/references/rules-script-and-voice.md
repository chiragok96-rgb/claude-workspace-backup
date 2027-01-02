# Script and voice made here (the owner should only need to approve)
## Script
1. Pick a topic Odisha land owners really face, or take the owner's. Check the law and the office steps by web search in official or good legal sources. Note the section number, and list anything unconfirmed.
2. Write in simple spoken Odia, 45-85 s (about 120-190 words). Keep common English words in English (Section, Will, Registry, Follow, Share). Shape: **shocking question (0-7 s) → who this is for → the rule → exceptions → 2-3 situations → one-line conclusion → Share → Follow**.
3. No promise ("you will get"), no blame on a community, "usually" where there are exceptions. Suggest a lawyer or the tahasil office for real cases.
4. **Show the owner the script with an English meaning beside each line and wait for a yes.** Suggest changes openly; never slip in a line they have not seen. Extra words that are only useful on screen go on screen, not in the voice.
## The narration voice: Akash, Cartesia (owner's final choice, 2 January 2027: "this voiceover is really great")
- `python3 propertykatha/voice/cartesia.py blocks.json OUT akash`: the **whole script in one block, speed 1.0, one reading only**. 1 credit a character (about 620 a film), 20,000 free credits a month; the owner does not want them wasted, so redo only a wrong line. The key sits in the cloud environment as a network secret for `api.cartesia.ai`; on a new account ask for it again with the secure form.
- Then `voice/pauses.py`: 0.6-0.7 s between sentences where the camera moves, 1.0 s before a strong "ନା।", 0.45 s after it. The silence must be **true silence with soft fades**; a looped piece of room sound was heard by the owner as "a small sound" in every pause.
- Then `voice/wordclock.py vo.mp3 lines.json` (the second of every word) -> `audio/words.json` -> `retime.py`.
- **REMIND THE OWNER at the start of the next voice** (they asked for this): try more space and expression inside Cartesia itself. Its documents list `<break time="600ms"/>` (not many close together), `<speed>`, `<volume>` and `<emotion>` tags and `[laughter]`; the last ones are beta and described for English, so test one short Odia line first and let the owner judge. **Tested 2 January 2027 on three Odia lines:** `<emotion value="sad"/>`, `angry`, `sympathetic`, `determined` and `<break time="900ms"/>` are not read aloud; the breaks land exactly; the emotion changes little (the question rose a bit more, the order came out softer). 1 credit per character, tags included. **The owner listened and chose the plain reading ("Plain one is good"): no emotion tags for Akash; the break tags may be used for pauses.** The owner called the audio "still not that great" in this film and wants to improve it next time.
## Passed over: Prasanta (Sarvam), chosen and then replaced on 2 January 2027
- Tool: `python3 propertykatha/voice/sarvam.py lines.json OUT prasanta_or_documentary`. The Sarvam key sits in the cloud environment as a network secret for `api.sarvam.ai`; it is never in this repo. On a new account, ask for it again with the secure form.
- **Settings the owner approved:** `pace` 1.05, `temp` .85, in **blocks of 3-4 lines (about 160-250 characters)**. One line at a time sounded like AI.
- **Every reading comes out in a different tone, even with the same words and settings** (line 1 measured 195, 140, 198 and 137 Hz in four tries). The owner loved the high, steady one (about 185-200 Hz) and called the low, wandering one (150-165 Hz) "really poor". So: 2 tries of each block, measure with `voice/tone.py`, keep only blocks within about 10 Hz of each other near 185-200, make more tries of a block that misses. Never send a single unmeasured reading, and compare it with the last approved one first. When lines from different tries are joined, run the word check across every join (once "ନା!" was heard twice, because a cut took in the next line's first word).
- **English words and numbers stay English:** Property Katha, Follow, Share, Call, Will, Supreme Court, section numbers. A phone number is written as words (`one eight one`).
- **The owner's own voiceovers sit at about 187 Hz (182-195) and move 4.3-4.8 semitones.** Compare every new voice with that: deep voices (108-136) were not "more mature" to the owner.
- **No "!" after a short word.** "ନା!" made every voice hold the word about 0.45 s; the owner disliked it. "ନା।" (full stop) is short and firm, 0.2 s; a comma still stretches it.
- Other voice tools tried on 2 January 2027: `voice/cartesia.py` (the owner prefers it to Sarvam; five native Odia voices) and `voice/google_tts.py`.
- **Expression in Google voices: light.** The owner said not to overuse it. Three moods for a whole script (sad, firm, warm), each as the `style` of its own part, all parts in **one request**, so the reading stays one flow and uses 1 of the 10 free readings a day (example: `red-footprints/voice_parts_google.json`). `gemini-3.8-flash-lite-tts` has its own daily limit, so it can be used when the main model is finished for the day.
- **Every sentence needs a small breath after it (about 0.45-0.55 s; the voices often leave only 0.17-0.25).** The owner noticed it in Akash, who otherwise was "really great". Add it afterwards with `voice/pauses.py` (free, the voice stays the same); do not make a new reading for it. A question and a "ନା।" need it most. Inside a sentence leave the gaps alone.
- Cost: Rs 20 per 10,000 characters, about Rs 1.20 per full reading; with the extra tries Rs 2.50-4 per film. Tell the owner what was spent. Balance: Sarvam dashboard, Settings, Billing, "Credits Left".
- Second choice: `manas_or_customer` (deeper). General voices such as Ratan, Sumit, Shubh, Pooja were passed over.
## Older notes: when the owner makes the voice
- The cloned voice was rejected in the tree film and again in "The Father's Water" (2 January 2027: "pathetic"), even though every measured number was inside the range of the real recordings.
- **Claude cannot hear.** The tools only measure words, pitch, loudness and likeness. They find wrong words, cut lines and bad levels. They cannot tell whether a voice sounds human or moving. Never write that a voice "sounds good" or "has emotion"; say what was measured and that the owner must judge by ear.
- So: script → owner sends the narration → word times → pictures → one HD render. Never spend a long render on a voice the owner has not approved.
- Send the script twice: clean text to paste (English words in English letters, digits), and a small table with the feeling of each line.

## The clone (only for one missing word or line, if the owner agrees): `propertykatha/voice/`
The owner's own voice, cloned with their permission, only for this page.
1. `sh propertykatha/voice/setup.sh` (first time in a new environment; the network hosts are listed inside).
2. Write `script.json`: one entry per sentence, `pause` after it (0.3 normal, 0.6 before a new part), `ref`: the piece whose **feeling** fits: `ask` question, `fact`, `but` turn, `warn`, `advise`, `law`, `cta` warm request, `hook` shock. Write numbers and difficult words as they are spoken.
3. `say.py` makes several takes of each line: about 30 s per take on 4 cores with nothing else running (fast maths, one process only; beside a render it is 3-4 times slower). `pick.py` checks the words, compares with real recordings and keeps the best.
4. **Never send without these checks:** words 0.60 or more, voice match 0.70 or more (real recordings from different days score 0.67-0.79 with each other), no line cut, no strange pause. Remake only the bad lines.
5. Tell the owner the exact seconds of any line that scored low, so they listen to those and not to everything.
6. The first complete film in the cloned voice is "The Father's Water" (11 lines; the last one is the owner's real recording). Send the voice alone as soon as it is ready, before the long render, so the owner can stop or change it.
- PropertyKatha is a private, non-commercial project, so free and non-commercial voice tools are fine. Do not raise this with the owner.
- The voice samples allow anyone to copy this voice. Keep the repo private.
- **Length is a viral rule.** Never return a script longer than the owner's without saying so: give both word counts and seconds (about 1.75 Odia words per second in our voices) before making anything. If a fact must be added, cut as many words elsewhere. Aim for 55-60 s, about 100 words. The question in the hook must be answered within about 10 seconds.

- **Spoken section names:** the tree law is BNSS 152, never "BNS 152" (a different crime). Check the recording itself for B-N-S-S; `voice_in.py` in leaning-tree repeats the owner's own S.
- **Writing for a voice tool:** keep English words in English letters (Sub-Collector, Executive Magistrate, Section 152, Conditional Order, Property Katha); Odia spelling of English words is read badly. Our cloned voice was judged flat and AI-like; the owner's own generated voice is preferred. Ask for it first.
- A new voice for a finished film: put line times and word anchors in `retime.py` (A table); `T(line, fraction)` bends every scene, caption, light and sound to the words.

## Voice that does not sound like AI (The Father's Water)
- **One feeling per line.** The clone copies the feeling of the sample it is given. Ask lines get the owner's real question, warnings a real warning, advice real advice. One steady sample for the whole film sounds flat.
- **Write feeling with punctuation:** short sentences, `!` for shock, `?` for a question, a comma where a person breathes.
- **English words in English letters, numbers as digits** in the script the owner sees. If the recogniser shows that a number is read wrongly, spell only that number in Odia for the voice tool.
- **Check the sample's text by listening to it with the Odia recogniser first.** A wrong text under a sample ruins every take made from it.
- **Measure emotion with `listen.py`:** real recordings have pitch life 3.5-4.2, range 11-13 semitones, and questions end +1.5 or higher; statements end -1 to -3. Take the take that matches, not only the one with the right words.
- Use the owner's **real recording** wherever the words are the same (the "Follow" line). It costs nothing and is always better.
- `voice.py` in the film folder gives the clone the tone of the owner's microphone and joins the lines.
## Choosing a topic (numbers from the owner, January 2027)
- **1-2 million views:** a family member is cheated (the sister case), a measurement everybody gets wrong (mana, guntha), a rule people fear (SC/ST land). **About 300 thousand:** a buyer's shock with a big amount, the first 3D film. **About 200 thousand:** paperwork and fees without a person in it.
- So: **a family wrong + one question everybody has asked at home + an answer that surprises.** Start with the wrong itself, never with the law.
- **Cloning outside, tried 2 January 2027:** Cartesia answers 402 `plan_upgrade_required` to `POST /voices/clone` on the free plan (ready voices work). Google: `POST /v1beta/voices` (model gemini-3.8-flash-tts) needs a 10-30 s clip plus a consent sentence really spoken by the owner; never make that sentence with a voice tool. One article says India is excluded in AI Studio; not confirmed.
