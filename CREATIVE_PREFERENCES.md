# CREATIVE_PREFERENCES.md — owner taste, standing rules, what works, what was rejected
_Read when: concepting a new film, reviewing feedback, choosing styles or fonts._

## Who the owner is
Odia creator, publishes **vertical 9:16 Instagram Reels** about Odia culture and Jagannath lore. Supplies their own Odia VO + transcript.
Best performers: Panchuka (most), Radha Pada Darshan (2nd), Kartika Wind (3rd). Treat these as the taste benchmark.
Goal every time: **virality**. "Nobody should be able to scroll away."

## Communication glossary
*jabardasti* = forced/shoehorned | *achha* = okay | *dware dware* = door to door | *ekdum* = totally
Strong language = emphasis, not anger. Map frame-by-frame feedback to exact timestamps.

## Owner's taste (in their words)
"classy, posh, clean, beautiful, aesthetic — not random things" · "smoothest possible transitions, especially between different styles" ·
"every transition must be seamless … like a single camera is moving" · "make it cute and clean and classic, not at all childlike or bad" ·
"the font, the color, everything, the whole vibe should be clean, posh, beautiful" · "we must improve in every iteration"

## 16 standing creative rules (always apply)

1. **No bias toward owner's or any AI's opinion.** Judge independently. Keep what is best; say when a request would make it worse.
2. **No jabardasti.** Never force a metaphor, style or transition. "If and only if it is more beautiful, then do it; otherwise leave it."
3. **Hook is everything.** Grab attention in the first 10 s (aim for 20 s). First frames must be premium, not childish.
4. **One continuous camera.** No cuts, no plain dissolves, no side swipes. Every scene becomes the next through a physical carrier (thread, light, shadow, steam, footsteps, doorway, eye, dust).
5. **Metaphor for every line** (word-by-word sync): face must appear on the word "Jagannath", door slams on the verb, crow on the exact word.
6. **Mix styles per line** (chosen for beauty and meaning). Never one style for a whole film; never copy a previous film's look.
7. **Captions:** clean, posh, never overlapping. Use Cormorant Garamond 600 (50 px) + one gold italic accent word (`#f0c672`, 56 px), soft dark shadow, fade 0.3 s in / 0.28 s out / rise 10 px. No rounded sticker fonts; no childish display fonts. Rap films: no captions unless owner asks. For Odia in the picture: Noto Sans Oriya 2.x (not Serif Oriya 1.051 — it mis-renders conjuncts).
8. **People must read as people.** No black blobs, no cartoon characters, correct anatomy. Deities dignified (subtle expressions, push in).
9. **Sound matters as much as picture.** Background score + SFX on every beat; VO always on top.
10. **Storyboard vs video:** deliver storyboard only when asked; otherwise deliver a finished, rendered, muxed video.
11. **Be honest about flaws** in every delivery — what is weak, what was deliberately kept and why.
12. **Delivery protocol:** stills check → render → pop scan → mux −14 LUFS → gate → two-pass encode → SendUserFile → honest summary → backup + push.
13. **Cloud only.** Never install on the owner's computer.
14. **Never delete or overwrite their work.** New versions go next to old ones.
15. **Cheapest model that keeps the best quality.** Reuse scenes/code instead of rebuilding.
16. **Privacy.** Keep owner's email/personal details private; never send to external services.

## Dhanu Yatra lessons (2026-12-21)
- The owner TESTS independence: he plants bad ideas and leaves out problems on purpose. Audit every frame myself, reject weak suggestions with a reason, and say what I changed beyond his list.
- Every word or phrase must read with the sound off and no English: show it physically (words leaving lips, a fine stamped on a scroll, a name written then destroyed).
- No scene may hold still for more than 1 s; even a "still" frame needs a live action that happens on its cue word (the shackle breaks, it is not already broken).
- Krishna is never a child figure or a cape; a feather alone does not read as Krishna, it needs the mukuta/bansuri context. Flags and chakra emblems read as childish.

## What the owner explicitly liked (do more of this)
- Panchuka: ink river → palm-leaf calendar; ink restraint + one vermilion accent
- Radha Pada Darshan: one red thread carries the whole film (watercolour → jhoti)
- Harihara: stained glass → shadow puppet
- Kartika Wind: gold wind threads weaving ikat; scissors cut on "kholibe"; crow returns on the exact word; gold line continuous from Rashtrapati Bhavan into the map
- Danga: window changing per festival; boita sinking; train with real wheels and readable city names
- Manabasa v7: 56 clay-pot towers with Odia counter; sunrise sweep face→shadow; push into gold doorway; Balabhadra's gentle anger when he speaks; Lakshmi becomes her own shadow puppet; aerial rows → palm-leaf lines; lamp flame → hearth fire loop

## What was rejected (never repeat)

**Looks:**
- Single-style films (monotonous)
- Code-drawn cartoon characters (bali-toon, "childish")
- Rounded sticker fonts; toy-like stacks ("abacus"); candy colours; eyeball-like top-down heads
- Food drawn literally (childish; use a metaphor or authentic object instead)
- Repetitive devices: same visual trick every line (rice swirls in Manabasa v2 = "worst video")
- Black silhouettes where you can't tell gender; over-large noses; hands facing wrong way

**Transitions:**
- Plain crossfades between unrelated scenes ("hundreds of cuts" feeling)
- Side swipes ("jabardasti")
- Hard pops
- White flash as a cut
- Light flickers that snap on instantly (ramp them)

**Sync:**
- Even 0.1–0.4 s early is noticed and rejected

**Text:**
- Odia text spelled incompletely (ନ in ଓଡ଼ିଶା cut off; truncated city names)
- ALL-CAPS captions; full narration as subtitles; white/dark band behind captions that hides the picture

**Per film:**
- Danga: big moons + small rotating moons (simplify); Diwali SFX the owner adds themselves
- Manabasa: 56 diyas don't say bhoga; multiple cuts in "first morsel" shot
- Plot·RoW: loupe must frame the full phrase (magnification ~1.3–1.5), caption colour adapts to luminance behind it

## Prathamashtami lessons (2026-11-29)
- v1 storyboard rejected as "pathetic": one flat-vector figure style for the whole film, code-drawn hands/sleeves, captions over busy picture.
  Owner: figures are allowed, but never as the whole film; the test is "beautiful, classy, posh, clean, premium, not cluttered, viral-worthy".
- Before building, render ONE hero frame per medium and judge it harshly next to Panchuka/Radha Pada; drop media that don't hold up.
- Real objects at hero scale → three.js PBR (brass, cloth, basket) instead of canvas gradients. A Odia village wall (geru red + white rice-paste chita
  frieze) instantly made the 3D still-life feel Odia and premium; a plain orange wall read as a stock render.
- Avoid one hue for the whole film: give each section its own palette (pearl dawn, vivid appliqué, gold sunset, lamp-lit night).
- Pipili appliqué (chandua) is a new Odia medium that suits Jagannath material; keep it uncluttered (few motifs, spaced figures).

## Prathamashtami lessons, round 2 (2026-11-29)
- The owner's observations about past films (lightbox, Radha Pada, Panchuka) are **inspiration, never a template**. Copying one look across frames = rejected.
- Use **8–9 media per film**, each scene on its own base. Never stage one scene behind a foreground object (v4 "wall behind the scale" = rejected).
- Each handoff: find a **physical object in the outgoing scene** that becomes the incoming scene (not light alone). The morph may start inside the next phrase.
- Nothing static, nothing overdone: continuous motion, clean, posh.
- Give each medium its own caption look (dark ink on light paper, cream on dark), never paint dark floors under everything.
- Judge independently: the owner's latest sentence is not a spec; weigh it against the whole body of approved work.

## Transition vocabulary (the "Panchuka standard")
Physical carriers only: thread, light bloom, shadow, push through a doorway, eye pupil, 2.5D tilt, dust/rice wipe, pull-back where
one shape becomes another. A crossfade is acceptable only on the same object at the same position/scale (figure → its puppet),
or hidden inside a motivated light bloom. Dust wipe is fine once; never repeat the same device line after line.

## What actually reads as "cartoonish" in Srimandir — measured on v5 frames, 2026-12-05
The owner's note was "the film looks artificial/cartoonish versus the reference". Looking at finished
frames rather than guessing, the cause is four specific objects, not the lighting or the grade:
- **The Nandighosa canopy is a bulbous onion/egg dome** in dark red and yellow. The real chariot canopy
  is a *tapered cone*, nearly straight-sided, closer to a tent than a dome. This is the single most
  cartoonish object in the film and it sits on screen for ~8 s at the Rath Yatra.
- **The deity figure on the chariot has large round googly eyes** and reads as a toy. Rule 11 asks for
  dignified deities: the Jagannath face wants to be stylised-flat and symmetrical, matte, no specular
  highlight in the eye, and it should be small/distant or silhouetted rather than legible as a cartoon.
- **The Bada Danda town buildings are flat grey boxes with black rectangle windows.** No roofline, no
  depth in the openings, no material variation. They read as placeholder architecture.
- **Flat untextured panels** on the chariot deck — single colour, no cloth or grain.
What is already right and must not be "fixed": the temple colours (dark khaki Rekha Deula body, white
dome, white Natamandapa/Bhogamandapa with red-and-yellow edge lining), the figure humans, the climbing
sevayat, and the burnt-in caption style.

## Crowd framing
Bare-chested male figures are correct for Puri. But in a **dark, tightly packed, waist-up** framing the
mass of bare torsos reads as nudity (the Rosaghara doorway shot in v5). Either light the foreground or
frame wide enough that the dhoti is in shot. Do not re-dress the figures — the garments are there.


## The pacing law (measured 2026-12-16 — why some films went viral and one did not)
Boita Bandana and Manabasa Gurubara use nearly the same figures, palette and engines, yet
Boita reached and Manabasa did not. Sampling all four films 4x/second and counting large
picture-changes and frame-to-frame motion shows the difference is **tempo, not drawing**:

| film | result | big picture-changes per minute | median motion |
|---|---|---|---|
| BaliJatra v2 | viral | **12.0** | 0.026 |
| Radha Pada Darshan | viral | **12.2** | 0.018 |
| Boita Bandana | viral | **20.1** | 0.014 |
| Manabasa Gurubara | **failed** | **29.0** | **0.033** |

Saturation is the same in all four (0.62 / 0.62 / 0.64 / 0.62). Edge density ("busyness") is
HIGHER in the two best films than in Manabasa. So neither palette nor the number of elements
explains it. Manabasa simply **changes its picture 2.4x more often** and is the most restless
frame to frame.

**The law: about ONE major visual change every 5 seconds. Roughly 12 per minute.**
A 48 s film is 8-10 held moments, not 19. Serve the voiceover's phrases INSIDE a continuing
move - the camera travels, a carrier becomes the next thing, objects enter and leave frame -
never by replacing the picture when a new phrase starts. One phrase does NOT equal one beat.

This is what "one shot, no cut" means in numbers, and a beat plan can be judged against it
before a single frame is drawn.

## The rule book (2026-12-18) — these apply to every film, not just Dhanu

1. **The first frame and the last frame must be the same image.** The reel loops; the join must be
   invisible. Decide the closing framing before building the opening. (Missed on Dhanu 48 s —
   the film opens on the sanctum and closes on it, but not on the same frame.)
2. **Kill and discard before showing.** Judge your own render first. If it is bad, it does not get
   sent — it gets rebuilt or dropped.
3. **A question is not a work order.** When asked "is this an issue?", measure, answer, and change
   nothing unless asked to change it.
4. **Never fade anything in.** A thing is revealed by the camera arriving, by occlusion, by being
   drawn, or by walking in through a door that is already there. Nothing is ever drawn into
   existence by alpha.
5. **Nothing ever ceases to exist on screen.** What leaves must leave — out of frame, behind
   something, or over the horizon.
6. **No element is already waiting in the sky.** If it belongs to a line, it is made on that line.
7. **Do not overdo.** When the thing is refined, add nothing. Fix only what was asked.

## Konark feedback (2026-12-21), owner's words condensed
- **Caption system is fixed across films.** Major Odia key words go on top in premium style, and only on the big beats. Everything else is a concise English subtitle at the bottom in Cormorant, with a gold italic accent. Don't invent a new caption style per film; reuse `srimandir/finish.py` (`draw_line`, `name_label`, `subtitle`).
- **The monument must look like the real one when the viewer googles it.** For Konark that means: a very wide, long, high platform that people stand on; the 3 m wheels nearly filling the platform wall; the three-tier jagamohana with terraces. Check the real proportions before modelling.
- **The bar is the finished Srimandir film.** A storyboard below that level is "pathetic". Detail and refinement are the point of using Blender.

## Konark v6 feedback (2026-12-25): fill the world, and bring people back, fully clothed
- **Supersedes the 2026-12-21 "no CG humans" rule.** The owner now wants realistic people doing tasks. The safety reason still stands, so:
  - Every figure is covered from neck to ankle: long sleeves, dhoti or saree, waist cloth, turban or veil.
  - Tops are only white, indigo or green. Rust, salmon, tan or pink next to the chest reads as bare skin from far away.
  - Test one figure close, at mid distance and at the smallest size before filling a scene. No nude-looking statues.
- **The Jagamohana IS Konark.** Match the owner's picture: measure its outline and compare renders side by side from the same angle before anything else.
- **No minimal frames.** Every frame needs a working world: people with tasks, stones, tools, boats, palms, sea, sky, birds.
- **Show the stacking** stone by stone (scaffold, rope teams, timber cranes), as in the Puri film.
- **The sea was beside the temple** and later moved away. Ancient scenes: sea next to the platform. Today: gone.

## Konark v3 feedback (2026-12-21): (superseded 2026-12-25, see above) NO CG humans that can read as unclothed
- The owner: every CG person (crowds, workers, terrace musicians, niche statues, Dharmapada) looked **naked**. In a religious film that is a real safety risk ("they will attack me at my home").
- **Rule:** never put base-mesh/metaball humans in a frame, not even far away or as "stone statues".
  - Turn human beats into metaphors: lamps for artisans, one flame for a person.
  - Where real people are needed, give the owner a clean plate plus a green-screen brief (clothing that covers chest and shoulders, light direction, scale). He shoots and composites them himself.
- The temple must read as massive and squat (fat jagamohana about 29 m wide), in real weathered khondalite: grey-brown with black patina rising up the towers, not beige.

## 2026-12-21 Dhanu Yatra full film
- Captions over light picture (gold coin, sepia photo, shadow-play screen) need a soft dark glow behind each line: a blurred ellipse, rgba(10,6,3,.5), blur 26. On dark picture it is invisible. Now built into `caption()` in `dhanuyatra/kit.js`.
- Abir and colour powder drawn as flat blobs reads as childish balloons. A stage curtain falling and rising is a classier carrier for "festival".
- A solid shadow of a peacock feather reads as a balloon. Cut its rings thin, like a translucent leather puppet, so the eye pattern survives in shadow.
- Shadow play hides the flatness of vector human figures. Use it wherever people must act.

## Real photos before building (owner rule, 2026-12-23)
- Before modelling any real thing (temple part, statue, boat, lamp), look at real photos of it first. If they can't be reached, ask the owner to send them. Do not build from memory.
- Photos are for study only; never put them in the film.

## Konark film (owner, 2026-12-25)
- Every spoken phrase gets its own picture (ordinary temple, chariot of the sun, stone by river, 24 wheels, 7 horses, sundial).
- Everything that falls, stacks or walks has its own film-like sound, under a real score.
- People must move and be dressed as Odia karigars, fully clothed. Dharmapada is a 12-year-old. The Dharmapada night colouring is the benchmark.
- End with an on-screen question in Odia (which temple next) that does not break the loop.

## Konark film v1 feedback (owner, 2026-12-26)
- The same idea must behave the same way everywhere: if one temple melts into sand, every temple melts into sand.
- Whatever the voice names must be seen from an angle that shows it (stones on the boat = side view, coming to the shore).
- "Not one shot" is said even for a covered cut (cloth wiping the lens). Keep the camera truly continuous.
- Someone must be doing the work: horses are carved by hammering men, not revealed by themselves.
- No growling or buzzing sounds. Sounds should be beautiful, fit the situation, and may be religious (bells, conch, flute, mardala).
- Top titles: elegant, premium, glowing gold (Anek Odia wide + Cinzel, `titles.py`). Plain fonts were called "very simple". Bottom subtitles are liked as they are.
- Spelling: ରେଖା ଦେଉଳ (with ଖା).
