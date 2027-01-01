# Script and voice made here (the owner should only need to approve)
## Script
1. Pick a topic Odisha land owners really face, or take the owner's. Check the law and the office steps by web search in official or good legal sources. Note the section number, and list anything unconfirmed.
2. Write in simple spoken Odia, 45-85 s (about 120-190 words). Keep common English words in English (Section, Will, Registry, Follow, Share). Shape: **shocking question (0-7 s) → who this is for → the rule → exceptions → 2-3 situations → one-line conclusion → Share → Follow**.
3. No promise ("you will get"), no blame on a community, "usually" where there are exceptions. Suggest a lawyer or the tahasil office for real cases.
4. **Show the owner the script with an English meaning beside each line and wait for a yes.** Suggest changes openly; never slip in a line they have not seen. Extra words that are only useful on screen go on screen, not in the voice.
## Voice: `propertykatha/voice/`
The owner's own voice, cloned with their permission, only for this page.
1. `sh propertykatha/voice/setup.sh` (first time in a new environment; the network hosts are listed inside).
2. Write `script.json`: one entry per sentence, `pause` after it (0.3 normal, 0.6 before a new part), `ref`: `hook`, `steady` or `explain`, whichever feeling fits. Write numbers and difficult words as they are spoken.
3. `say.py` makes several takes of each line (about 4-5 minutes per line and take on 4 cores when nothing else runs, 20 minutes beside a render; two processes at most: `0/2` and `1/2`). `pick.py` checks the words, compares with real recordings and keeps the best.
4. **Never send without these checks:** words 0.60 or more, voice match 0.70 or more (real recordings from different days score 0.67-0.79 with each other), no line cut, no strange pause. Remake only the bad lines.
5. Tell the owner the exact seconds of any line that scored low, so they listen to those and not to everything.
6. A full film in the cloned voice has not been made yet (only one 5 s line in "Mother's Sari"). For the first one, send the voice alone and get a yes before the pictures.
- The voice model (OmniVoice) is licensed for **non-commercial** use. If the page starts earning or selling, change the model or buy a licence first.
- The voice samples allow anyone to copy this voice. Keep the repo private.
- **Length is a viral rule.** Never return a script longer than the owner's without saying so: give both word counts and seconds (about 1.75 Odia words per second in our voices) before making anything. If a fact must be added, cut as many words elsewhere. Aim for 55-60 s, about 100 words. The question in the hook must be answered within about 10 seconds.

- **Spoken section names:** the tree law is BNSS 152, never "BNS 152" (a different crime). Check the recording itself for B-N-S-S; `voice_in.py` in leaning-tree repeats the owner's own S.
- **Writing for a voice tool:** keep English words in English letters (Sub-Collector, Executive Magistrate, Section 152, Conditional Order, Property Katha); Odia spelling of English words is read badly. Our cloned voice was judged flat and AI-like; the owner's own generated voice is preferred. Ask for it first.
- A new voice for a finished film: put line times and word anchors in `retime.py` (A table); `T(line, fraction)` bends every scene, caption, light and sound to the words.
