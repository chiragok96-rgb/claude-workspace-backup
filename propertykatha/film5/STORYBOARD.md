# Video 4 — "ଦୁଇ କିଣାଳି" / THE DOUBLE SALE
Storyboard for approval · VO `film5/vo.mp3` 57.55 s · film 61.2 s · 1080×1920 · 30 fps
All times below are **measured from the voiceover** (Whisper, `film5/asr_chunks.txt`) — not estimated.

---

## THE ONE IDEA: THE GHOST PLOT

One signature image carries the whole film: **the same plot of land existing twice.**
A gold boundary lights up around the land — then a *second, identical gold boundary* lights up
half a metre behind it, offset, slightly transparent. A ghost of the same land.
Two owners. One plot. It can only resolve into one.

The ghost appears at 6.5 s (the shock), splits the frame at 13.7 s (two buyers),
and is *killed* at 22.2 s when the Registered Sale Deed's red seal burns the ghost outline away
and the real gold boundary snaps hard onto one side.

Everything else — tokens, papers, money — serves that image. No humans anywhere:
the two buyers are **brass tokens** (କିଣାଳି ୧ / କିଣାଳି ୨), the seller is a **shadow** that
leaves the frame at 12.8 s and never returns.

---

## ACT 1 — THE ADVANCE (0.0 – 8.5 s) · Blender Cycles, dusk aerial

| # | Time | Line | Visual | Style |
|---|------|------|--------|-------|
| 1 | 0.14–1.73 | **ପଚିଶ ଲକ୍ଷର Plot ପାଇଁ**<br><span>FOR A ₹25 LAKH PLOT</span> | **Hook.** Symmetrical top-down-ish push over a real bare plot at dusk, warm low sun. Its true boundary ignites gold, corner by corner, in 0.5 s. A brass "₹25,00,000" plate rests on the centre of the land and the camera pushes straight into it. | Blender Cycles (reuse `film2/land.py` terrain, gate open, no house) |
| 2 | 1.88–3.35 | **ପାଞ୍ଚ ଲକ୍ଷ Advance ଦେଲେ**<br><span>THEY PAID ₹5 LAKH ADVANCE</span> | The ₹25 L plate splits: a **fifth of it breaks off** as a smaller brass plate and slides to the buyer's token (କିଣାଳି ୧, left). The remaining 4/5 stays dark and unpaid — a visible debt. | Cycles + brass-token overlay |
| 3 | 3.82–5.22 | **Registry ଦିନ ଜଣାପଡ଼ିଲା—**<br><span>ON REGISTRY DAY THEY FOUND OUT</span> | Hard cut to a **glass registry counter**: a cold, clean marble-and-glass bay, a single token sliding a file across. Light flash builds. | three.js glass studio — style break #1 |
| 4 | 5.50–8.47 | **ସେଇ Plot ଆଉ ଜଣଙ୍କ ନାଁରେ Register ହେଇସାରିଛି**<br><span>THAT PLOT IS ALREADY REGISTERED IN SOMEONE ELSE'S NAME</span> | The flash becomes the plot again (**push-in becomes the next scene**, no cut) — and now the **ghost boundary** lights up behind the real one, offset, with a *second* name plate already on it. The buyer's token is standing on land that is already gone. | Cycles + ghost outline |

**Transition out:** the ghost outline peels off the ground and flies up as a sheet of paper → becomes beat 5.

---

## ACT 2 — THE BETRAYAL (8.9 – 15.65 s) · low-poly + Cycles

| # | Time | Line | Visual | Style |
|---|------|------|--------|-------|
| 5 | 8.94–10.65 | **ବିକାଳି ଅଧିକ ଟଙ୍କା ପାଇ**<br><span>THE SELLER GOT A BIGGER OFFER</span> | **Style break #2: paper-cut / low-poly.** Flat layered-paper world, warm cream and terracotta. A seller **shadow** (no face, no body — just a cast shadow) holds one plot card. Two cash stacks rise beside it; the taller one tilts the shadow toward it. | three.js paper-cut, flat ortho |
| 6 | 10.88–12.79 | **ଲୁଚାଇ ଆଉ ଜଣଙ୍କୁ ବିକିଦେଇଥିଲେ**<br><span>HE SECRETLY SOLD IT TO ANOTHER</span> | The shadow **slides the same plot card a second time**, under the table, into darkness. The card leaves two copies behind. Shadow exits frame right and never returns. | paper-cut |
| 7 | 13.75–15.65 | **Plot ରେ ଦୁଇ କିଣାଳି ମୁହାଁମୁହିଁ**<br><span>TWO BUYERS FACE OFF ON ONE PLOT</span> | Wet-edge wash back to the real land — now shot **low and symmetrical from the boundary line**. Two brass tokens, left and right, perfectly mirrored, facing each other across the centre. The real gold boundary and the ghost boundary both lit. This is the poster frame. | Blender Cycles (hero) |

---

## ACT 3 — WHICH PAPER WINS (16.0 – 32.1 s) · teak desk macro + Cycles

| # | Time | Line | Visual | Style |
|---|------|------|--------|-------|
| 8 | 16.02–17.44 | **ଜଣଙ୍କ ହାତରେ Agreement**<br><span>ONE HOLDS AN AGREEMENT</span> | Macro on teak: a **thin, translucent tracing-paper** agreement, light passing through it, edges soft, unstamped. Beautiful but weightless — it *looks* like it floats. | three.js teak desk (reuse `film4/legal.js` desk + lighting) |
| 9 | 17.89–19.47 | **ଆରଜଣଙ୍କ ହାତରେ Sale Deed**<br><span>THE OTHER HOLDS A SALE DEED</span> | Slide across the desk to a **thick, heavy, embossed deed** — deckled edge, a raised red registry seal, ink signatures that catch the light. It lands with weight; the desk shakes a little. | teak desk |
| 10 | 19.90–20.90 | **ଆଉ ଜମି ତାଙ୍କର,**<br><span>AND THE LAND IS THEIRS</span> | Push-in on the red seal until it fills frame → the seal becomes the sun over the land (**seal = sun** transition). | desk → Cycles |
| 11 | 21.16–23.37 | **ଯାହାଙ୍କ ହାତରେ Registered Sale Deed**<br><span>WHOEVER HOLDS THE REGISTERED SALE DEED</span> | **The payoff.** On the land: the red seal's light sweeps across both boundaries — the **ghost outline burns away to nothing**, and the real gold boundary snaps hard onto the deed-holder's token. The agreement-holder's token is left standing on plain, unlit dirt. | Blender Cycles (hero) |
| 12 | 23.93–25.97 | **କାରଣ Agreement ଆଉ Advance,**<br><span>BECAUSE AN AGREEMENT AND AN ADVANCE…</span> | **Style break #3: glass studio.** A tall glass gate labelled `ମାଲିକ / OWNER`. The tracing-paper agreement and the brass advance plate float up to it. | three.js glass studio |
| 13 | 26.17–27.45 | **ଆପଣଙ୍କୁ ମାଲିକ କରେନି**<br><span>DO NOT MAKE YOU THE OWNER</span> | They hit the glass and **stop dead**. No violence — just a soft, final *tick* and a ripple. They hang there. The gate never opens. | glass studio |
| 14 | 28.54–29.29 | **ବାକି ରହିଲା—**<br><span>WHAT'S LEFT IS…</span> | Light decays to near-dark. One lonely file folder slides into frame. | desk, dim |
| 15 | 29.57–32.09 | **ଟଙ୍କା ଫେରସ୍ତ ପାଇଁ ବର୍ଷ ବର୍ଷର Case**<br><span>YEARS AND YEARS OF CASE TO GET THE MONEY BACK</span> | The folder becomes a **stack**, then a corridor of stacks receding into the dark, each with a year embossed on its spine — and the ₹5 L brass plate sits on top, slowly greying over. Dust drifts. | paper-cut / desk hybrid, cold grade |

---

## ACT 4 — THE THREE SHIELDS (32.45 – 49.2 s) · premium gold-on-dark instructional

A clear tonal switch: the panic ends, the advice begins. Warmer, calmer, gold accents,
each shield arriving on its own clean plate so it's screenshot-able.

| # | Time | Line | Visual | Style |
|---|------|------|--------|-------|
| 16 | 32.45–33.74 | **ବଡ଼ Advance ଦେଲେ,**<br><span>IF YOU PAY A BIG ADVANCE</span> | The brass advance plate returns, now large and lit. **Shield 1 of 3** marker appears. | teak desk, warm |
| 17 | 33.95–36.01 | **Agreement for Sale ବି Register କରନ୍ତୁ**<br><span>GET THE AGREEMENT FOR SALE REGISTERED TOO</span> | The thin tracing-paper agreement from beat 8 **thickens** as a registry seal presses into it — translucent → opaque, weightless → heavy. Same prop, transformed. The best beat in the film. | teak desk |
| 18 | 36.31–37.52 | **ପରେ କେହି କିଣିଲେ ବି,**<br><span>EVEN IF SOMEONE BUYS IT LATER</span> | A second, later deed slides in to cover it — | teak desk |
| 19 | 37.70–39.32 | **ଆପଣଙ୍କ ଦାବି ଆଗରେ ରହିବ**<br><span>YOUR CLAIM STAYS AHEAD</span> | — and the registered agreement **stays on top**, lifting above it, gold-edged. A small `1` / `2` priority numbering fades in. | teak desk |
| 20 | 39.65–42.39 | **Registry ପୂର୍ବରୁ ନୂଆ EC ବାହାର କରନ୍ତୁ**<br><span>GET A FRESH EC BEFORE REGISTRY · SHIELD 2</span> | **Style break #4: the ledger scroll.** A long encumbrance certificate unrolls vertically, rows of entries scrolling past like a strip of film. Fictional generic format — no government logo, no real URL. | three.js, paper + ink |
| 21 | 42.57–45.40 | **ଜମି ଆଗରୁ ବିକା ହୋଇଛି କି, ଦେଖାଯିବ**<br><span>IT SHOWS IF THE LAND WAS ALREADY SOLD</span> | The scroll stops. One row lights **red** and the ghost boundary from Act 1 flickers up *inside that row* — the thing you'd have caught. Callback. | ledger |
| 22 | 45.83–48.12 | **Advance ସବୁବେଳେ Bank Transfer ରେ**<br><span>ALWAYS PAY THE ADVANCE BY BANK TRANSFER · SHIELD 3</span> | **Style break #5: neon rail.** Dark field, a single clean luminous line carries a payment token from A to B, leaving a bright permanent trace behind it. The trace is the point: proof. | three.js neon |
| 23 | 48.38–49.22 | **Cash ରେ ନୁହେଁ**<br><span>NOT IN CASH</span> | Beside it, a cash stack moves the same distance and **leaves no trace at all** — then quietly dissolves to dust. | neon |

---

## ACT 5 — CTA (49.7 – 61.2 s)

| # | Time | Line | Visual | Style |
|---|------|------|--------|-------|
| 24 | 49.72–52.27 | **ଆପଣଙ୍କ ଚିହ୍ନା କେହି ଏମିତି ଫସିଛନ୍ତି କି?**<br><span>HAS ANYONE YOU KNOW BEEN TRAPPED LIKE THIS?</span> | Pull back: the two brass tokens from beat 7, now small and still on the dark plot, lit only by a comment-field glow rising from below. | desk/dark |
| 25 | 52.52–53.35 | **Comment ରେ କୁହନ୍ତୁ**<br><span>TELL US IN THE COMMENTS</span> | A single clean comment line types itself in — no emoji, no sticker. | overlay |
| 26 | 53.71–55.95 | **ଜମି କିଣୁଥିବା ବନ୍ଧୁଙ୍କୁ ପଠାନ୍ତୁ**<br><span>SEND THIS TO A FRIEND BUYING LAND</span> | Send icon (reuse `compose.send_icon`), the plot card flying out of frame. | overlay |
| 27 | 56.03–57.24 | **ଆଉ Follow କରନ୍ତୁ**<br><span>AND FOLLOW</span> | PropertyKatha end card rises (reuse `compose.end_card`), gold on deep ink. | end card |
| — | 57.3–61.2 | *(silence)* | End card holds, then the **last 16 frames dissolve into frame 0** so the reel loops seamlessly into the hook. | — |

---

## CAPTIONS

- Odia hero line in the premium sans, one **gold** English label underneath in small spaced caps.
- Hero band **y 360–430**; when the action is high in frame, the caption drops to **y 1420**.
  Nothing between y 0–250 and y 1470–1920. Verified per beat before encode, as on video 3.
- Red label colour only on the betrayal and the "not in cash" lines; gold on the three shields.
- Line-level timing exactly as the table above. Long lines split into two sub-phrases on the
  measured pause (e.g. beat 1 at 1.73 s, beat 11 at 22.2 s) so no caption ever runs ahead of the voice.
- No childish/display fonts, no stickers, no emoji.

## SCORE (original, synced)

- 0.0–8.5 s — low tanpura drone + a single struck brass bowl per money beat. Sparse, confident.
- 8.9–15.65 s — tabla enters at 8.94 on the betrayal; pulse doubles at 13.75 for the face-off.
- 16.0–23.4 s — pulse drops out for the two papers (space for the deed's weight); one **deep hit on 22.2** as the seal burns the ghost.
- 23.9–32.1 s — minor shift, filter closing, pulse slowing into the case corridor. Coldest point of the film at 31 s.
- 32.45 s — **key change to major**: the advice section. Clean, warm, ascending motif that resolves on each shield.
- 45.83 s — bright arpeggio on the neon rail.
- 49.7 s — strip back to drone + one melodic line for the CTA; end card chord at 57.3, decaying to the loop point.
- Foley: brass clacks, the deed's thud, the glass tick, the seal press, paper rustle, dust. Mixed −14 LUFS, true peak −2 dBTP.

## PRODUCTION PLAN

- **Blender Cycles (hero land only):** 0.0–8.5 s and 13.75–23.4 s ≈ 545 frames. Split across
  **12 Haiku helper sessions** (~45 frames each, ~1.5 h) — same `helper*.sh` → `render-heir-pN` pattern as video 3.
- **three.js (everything else):** 23.9–61.2 s plus the glass/paper-cut/neon/ledger inserts ≈ 1300 frames,
  rendered locally in ~25 min with 3 workers. Reuses `film4/legal.js` desk, materials and lighting.
- **Reused as-is:** `film2/compose.py` (grade, caption Block, wet-edge, send_icon, end_card),
  the overlay/projection system (`ov4.py` + `CAMDUMP` camera matrices), the mix/loudness chain.
- **Deliverables:** full mix, NoMusic, VoiceOnly, cover JPEG (cover frame = beat 7 face-off, ~14.2 s).
- Pop scan + caption-overlap check before encode.

## HONEST RISKS

1. The 10.88 s "sold it twice in secret" beat is the hardest to read without a human figure.
   The shadow + duplicated card should carry it, but it may need a second pass.
2. Act 4 is four instructional beats in a row — the real risk to retention. The agreement
   *thickening* (beat 17) and the no-trace cash (beat 23) are there to keep it visual, not a lecture.
3. 61 s is long for a reel. Every beat is load-bearing; if you want it under 50 s, the cut
   would be Act 3's beats 12–13 (the glass gate), since beat 11 already makes the point.
