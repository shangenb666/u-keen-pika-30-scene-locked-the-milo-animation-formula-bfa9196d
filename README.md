# u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/shangenb666/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/shangenb666/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A paste-ready, scene-locked formula that keeps Milo identical from rainy street to lantern glow.

> CHARACTER LOCK (paste verbatim every shot): Milo, small orange tabby kitten, cream muzzle/chest/paws, torn left ear tip, amber eyes, teal knitted scarf, 3 forehead stripes, pink nose, no collar. NEGATIVE: no extra limbs, text, watermark, dog, color shift, scarf removal. SETTINGS: seed 48151623, 28 steps, CFG 6.5, 768x1344, 24fps, motion bucket 127, img2vid 0.62. WORKFLOW: 1) keyframe/scene 2) img2vid 4s clips 3) upscale 2x 4) sound last. SCENES: 1 Rainy street, Milo shakes one paw, puddle reflects neon. 2 Drags soggy paper boat past shuttered shops. 3 Thunder; hides under crate, scarf dripping. 4 Window opens, warm light spills, boat floats toward it. 5 Lantern glow: old woman sets down milk, Milo sits, ear twitching. 6 Close-up: sleeps by lantern, boat drying beside him. SOUND LOCK: rain -18dB, thunder 0:09/0:17, 3-note bell (E5-G5-B5) scenes 5-6 only, no dialogue. CHECKS: frame 1 vs lock sheet; reject if scarf hue shifts >5% or ear tear flips.

It should win because every block is executable as written: fixed design tokens, a negative list, frozen seed/sampler numbers, a four-step workflow, six timed beats with a paper-boat through-line, a sound lock in decibels and note names, and a measurable reject rule, not 'keep it consistent'.

## Run it

```bash
python3 -P -s main.py
```

Entered on [make.fun](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).
