# Odia/South-Asian skin for the sevayat: blend MPFB's light-skinned and dark-skinned male
# diffuse maps (same hm08 UV layout) and warm the result. Run with the PIL venv:
#   /home/user/lemomo-ai/lemo-opuscar/.venv/bin/python scripts/paint_skin.py
import os, numpy as np
from PIL import Image
D = "/root/.config/blender/5.0/extensions/.user/user_default/mpfb/data/skins"
LIGHT = f"{D}/middleage_caucasian_male/middleage_lightskinned_male_diffuse.png"
DARK  = f"{D}/middleage_african_male/middleage_darkskinned_male_diffuse.png"
OUT   = "/home/user/sevayat/tex/skin_odia_diffuse.png"
K     = 0.66          # how far toward the dark map
WARM  = (1.010, 0.930, 0.850)
SAT   = 1.10

a = Image.open(LIGHT).convert("RGB"); b = Image.open(DARK).convert("RGB")
print("light", a.size, "dark", b.size)
if a.size != b.size: b = b.resize(a.size, Image.LANCZOS)
A = np.asarray(a, np.float32) / 255.0
B = np.asarray(b, np.float32) / 255.0
C = A * (1.0 - K) + B * K
C *= np.array(WARM, np.float32)
g = C.mean(axis=2, keepdims=True)
C = g + (C - g) * SAT
C = np.clip(C, 0.0, 1.0)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
Image.fromarray((C * 255.0 + 0.5).astype(np.uint8)).save(OUT)
print("WROTE", OUT, Image.open(OUT).size, "mean RGB", (C.reshape(-1,3).mean(axis=0)*255).round(1))
