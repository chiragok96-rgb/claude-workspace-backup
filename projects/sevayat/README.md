# Sevayat — realistic MPFB2 character (first build, 2026-12-05)

A Puri Jagannath temple servitor, built to test the `zack-3d-short` skill's MPFB2 pipeline
in this container. **Standalone**: nothing here touches the Srimandir film's `build.py`,
`people2.py` or the climbing sevayat figurine.

## Build
```bash
/home/user/lemomo-ai/lemo-opuscar/.venv/bin/python -I scripts/paint_skin.py        # PIL venv: skin map
/home/user/bpyenv/bin/python -I scripts/sevayat.py <out_dir> <samples> <width> <views>
/home/user/lemomo-ai/lemo-opuscar/.venv/bin/python -I scripts/sheet.py <out_dir> sheet.jpg
```
`views`: `front,q34,side,back,upper,face`. Writes `/home/user/sevayat/renders/sevayat.blend`.
Build + cloth sims take ~75 s; the six-view turnaround at 48 spp / 640 px takes ~6 min on CPU.

## What comes from where
| Part | Source |
|---|---|
| body, skin shader, eyes, teeth, tongue, hair, eyebrows, lashes, rig (163 bones) | MPFB2 2.0.18 + the two CC0 MakeHuman asset packs |
| skin colour | `paint_skin.py` blends MPFB's light- and dark-skinned male diffuse maps (K=0.66) and warms them |
| dhoti, gamuchha | our own geometry, draped with Blender cloth simulation against the body |
| waist roll, sacred thread, tulsi kanthi, chandan tilak | our own code, projected onto the posed body |
| pose | `doc_pose.py` from the skill (`relaxed_hands`, `pose_arms`) |

## Decisions worth keeping
- **Race sliders are face shape, not colour.** MPFB's `asian` axis gives East-Asian features and
  read wrong for an Odia man. Caucasian 0.62 / African 0.28 / Asian 0.10 for the shape; all of the
  colour comes from the blended skin map.
- **Measure the silhouette from vertex groups, not raycasts.** Casting at the whole body put the
  dhoti and the thread around the hanging arms. `Sil` bins posed vertices of named body parts.
- **Hand-shaped cloth folds read as a bucket.** Both garments are pinned cloth sims; the dhoti
  starts already pleated at the waist so the simulation has folds to relax into.
- **Curve-bevel decals look like glued macaroni.** The tilak is squashed on Y (`flat=(1,0.34,1)`).
- **AgX lifts and desaturates**, so cotton starts at 0.685 and the look is `AgX - Medium High Contrast`.
