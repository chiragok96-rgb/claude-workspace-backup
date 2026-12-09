#!/bin/bash
# Render the storyboard's hero props as studio PNGs with Forma (no GPU, ~ms each).
set -uo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; O="$D/props"; mkdir -p "$O"

r() { # r <name> <view> <script>
  printf '%s\n' "$3" | forma eval - --scene --render "$O/$1.png" --view "$2" --size 512 >/dev/null 2>&1 \
    && echo "ok $1" || echo "FAIL $1"
}

# A deed / document sheet with a fold
r deed iso 'sheet = box(140,190,3) | mat("paper")
fold = box(140,6,3) | move(0,60,0)
sheet | cut(fold)'

# The stamp: handle + die
r stamp iso 'die = cyl(r=40,h=18)
neck = cyl(r=16,h=26) | move(0,0,22)
knob = sphere(r=22) | move(0,0,52)
group(die, neck, knob)'

# Coin stack (money)
r coins iso 'c0 = cyl(r=34,h=7)
c1 = cyl(r=34,h=7) | move(2,1,7)
c2 = cyl(r=34,h=7) | move(-1,2,14)
c3 = cyl(r=34,h=7) | move(1,-2,21)
group(c0,c1,c2,c3)'

# Government / registry building: plinth, body, columns, roof
r govt front 'plinth = box(260,120,16)
body   = box(220,96,86) | move(0,0,16)
roof   = prism(r=150,sides=3,h=18) | rot(90,0,0) | scale(1,0.35,1) | move(0,0,110)
col0 = cyl(r=11,h=86) | move(-80,-54,16)
col1 = cyl(r=11,h=86) | move(-27,-54,16)
col2 = cyl(r=11,h=86) | move(27,-54,16)
col3 = cyl(r=11,h=86) | move(80,-54,16)
group(plinth, body, roof, col0, col1, col2, col3)'

# Simple house (the asset bought)
r house iso 'walls = box(150,110,80)
roof  = prism(r=110,sides=3,h=150) | rot(0,90,0) | scale(1,0.75,0.55) | move(0,0,80)
group(walls, roof)'

# Signboard for BENCHMARK VALUE
r board front 'panel = box(220,14,130) | move(0,0,70)
p0 = box(14,14,70) | move(-70,0,0)
p1 = box(14,14,70) | move(70,0,0)
group(panel,p0,p1)'

ls -la "$O"
