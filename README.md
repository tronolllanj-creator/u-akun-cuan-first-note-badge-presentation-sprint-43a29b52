[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/tronolllanj-creator/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/rank.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/tronolllanj-creator/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

# FIRST NOTE Badge Presentation

A pure-stdlib Python program that renders the **FIRST NOTE badge stamp** as a single 1024×1024 PNG.

## Layout

- **Stamp** (centered at 512, 395): concentric gold/navy rings with “FIRST NOTE”, a music-note glyph, and “SYMPHONY • PRELUDE”.
- **Name**: `inisialt` centered at y=636, scale 9, white.
- **Prelude Pass**: `#0427` centered at y=748, scale 6, goldLight.
- **Melody label**: “MY 8-NOTE MELODY” centered at y=826, scale 4, muted.
- **Staff & 8 notes**: 5 staff lines (y=880..936, gap 14) with 8 quarter notes for the melody `C E G A G E D C` (pitches `[0,2,4,5,4,2,1,0]`), each with a white note head, stem, and letter label (C4, E4, …) at y=962, cream.

All colours, positions, and font rendering follow the exact spec in the shared design (palette: bg #0D1226, card #161E3A, gold #D4AF37, goldLight #F0D26E, cream #F5EEDC, muted #9690BE, white #FFFFFF, staffLine #787FA0).

## How to run

```bash
python3 main.py
```

The program writes `entry.png in $MAKEFUN_OUTPUT_DIR` to `$MAKEFUN_OUTPUT_DIR` (defaults to `/output`). It also writes a copy to `/output/entry.png` if the env dir differs.

## Gate

- Output is a **single whole PNG**.
- Dimensions **exactly 1024×1024**.
- File size **≤ 1 MiB (1,048,576 bytes)**.
- Deterministic: identical bytes on every run.

The program uses only the Python standard library (no Pillow, numpy, network, randomness, or date/time).
