# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![Best AI Video Formula for Animation — Lock Character, Sound & Quality](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/AndryXSad/ai-video-formula-animation-01/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/AndryXSad/ai-video-formula-animation-01/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that locks one character, one sound, and one look across every scene — applied scene by scene to "Milo the Orange Cat and the Rain Lantern". Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

## The formula

> LOCK-3 FORMULA — AI ANIMATION VIDEO
> 1. CHARACTER SHEET (paste verbatim every prompt): 'Milo, small orange tabby cat, big green eyes, blue knitted scarf, round face, short legs.' Ref: milo_ref.png (front/side/3/4). Seed 4242 fixed; drift → redo keyframe, never seed.
> 2. TEMPLATE: [CHAR] [ACTION] [SETTING] [LIGHT] [CAMERA], same order every scene.
> 3. TOOLCHAIN: Midjourney keyframes → Kling 2.1 image-to-video 5s → ElevenLabs voice → CapCut edit.
> 4. SOUND LOCK: Milo = ElevenLabs clone 'Milo-warm' (stab. 45, sim. 80). Rain loop -18dB; one piano track 72bpm, same file all scenes.
> 5. QUALITY LOCK: 9:16 1080x1920, 24fps, Pixar-style 3D, soft warm light, static/slow push-in camera, low motion.
> 6. MILO SCENES: S1 Milo walks alone in gentle rain, lantern unlit (wide). S2 lantern glows warm gold, rain turns to sparkles (close-up). S3 Milo shares light with friends under one umbrella (group).
> 7. CARRY-OVER: last frame of N = first frame of N+1; re-paste sheet+seed+ref every prompt; QC vs ref.

993 characters. The three locks: character (sheet + fixed seed 4242 + reference image), sound (one cloned voice, one rain loop, one piano track), quality (9:16, 24fps, one style, locked camera) — carried scene to scene by chaining the last frame of each scene into the next.

## How it works

`main.py` (Python 3 standard library only, no dependencies) writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Deterministic: the same text on every run.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
