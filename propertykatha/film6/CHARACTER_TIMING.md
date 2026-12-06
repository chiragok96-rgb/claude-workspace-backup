# Video 5 — where each character belongs

Pasted artwork only; nothing is drawn on the plate. 30 fps, 2208 frames, 73.6 s.
`fade in` / `fade out` are the half-second ramps — match them with opacity so nobody pops.
`full` is the span where the character is at 100%.

| who | tag | appears | fade in | full | fade out | gone | frames (full) |
|---|---|---|---|---|---|---|---|
| Grandfather | GF | 1st | 0.35 – 0.85 s | 0.85 – 12.80 s | 12.80 – 13.30 s | 13.30 s | 26 – 384 |
| Grandfather | GF | 2nd | 21.00 – 21.50 s | 21.50 – 23.70 s | 23.70 – 24.10 s | 24.10 s | 645 – 711 |
| Father | F | 1st | 1.50 – 2.00 s | 2.00 – 12.80 s | 12.80 – 13.30 s | 13.30 s | 60 – 384 |
| Father | F | 2nd | 24.40 – 24.90 s | 24.90 – 33.50 s | 33.50 – 34.00 s | 34.00 s | 747 – 1005 |
| Broker | B | only | 4.00 – 4.50 s | 4.50 – 12.80 s | 12.80 – 13.30 s | 13.30 s | 135 – 384 |
| Architect | AR | 1st | 33.60 – 34.20 s | 34.20 – 40.20 s | 40.20 – 40.70 s | 40.70 s | 1026 – 1206 |
| Architect | AR | 2nd | 61.90 – 62.40 s | 62.40 – 68.70 s | 68.70 – 69.20 s | 69.20 s | 1872 – 2061 |
| Amin (ଅମିନ) | AM | only | 56.60 – 57.10 s | 57.10 – 61.30 s | 61.30 – 61.80 s | 61.80 s | 1713 – 1839 |

## Who is on screen together
- **0.35 – 13.30 s** — grandfather, then father joins at 1.5, then broker at 4.0. All three leave together at 13.3.
- **21.00 – 24.10 s** — grandfather alone (the maana line).
- **24.40 – 34.00 s** — father alone (his two guntha).
- **33.60 – 40.70 s** — architect alone (length and width). He overlaps the father for 0.4 s at 33.6–34.0.
- **56.60 – 61.80 s** — amin alone (measuring).
- **61.90 – 69.20 s** — architect returns to the end of the CTA.
- Nobody is on screen 13.30–21.00, 40.70–56.60, or after 69.20 (the logo end card).

## Placing them
`placement_marks.csv` has every frame: `frame, time, who, feet_x, feet_y, head_x, head_y, height_px`
in 1080x1920. Anchor the base of the artwork on `feet_x, feet_y` and scale it to `height_px`.
The camera moves continuously, so position and size change on every frame.
