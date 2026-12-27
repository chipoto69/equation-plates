# Skill: cinetic-studio motion & delivery review (Stargazer trial 2026-12-27)

Use when directing, rendering, or QA-checking short films, launch cuts, or plate trailers (`public/hero.mp4`, `trailer/`, fframes / `metanomicon-lab` films) with coding agents.

## Install (global agent skill + local Python venv)
```bash
# Global skill (Codex / Claude Code):
npx skills add Leonxlnx/cinetic --skill cinetic-studio
# Local Python tools (needs python3 >= 3.10 + ffmpeg/ffprobe):
python3 -m venv .venv-cinetic
.venv-cinetic/bin/pip install numpy scipy skia-python uharfbuzz opencv-python-headless
```
No API keys or telemetry required. Works with your own renderer or the bundled Skia + FFmpeg scripts (`graphic.py`, `motion.py`, `sound.py`, `review.py`).

## Delivery QA on any exported film (zero-project)
```bash
python3 /path/to/cinetic-studio/scripts/review.py public/hero.mp4 \
  --web --auto --html --out /tmp/hero-proof
# Add --silent if the film intentionally has no audio track.
```

## Outputs to inspect
- `/tmp/hero-proof/report.json` — codec, Rec.709 tags, SAR, audio LUFS/sample rate, low-motion runs, doubled frames, largest-change frames
- `/tmp/hero-proof/overview.png` + `strip-*.png` — contact sheet and cut-point strips
- `/tmp/hero-proof/index.html` — interactive review page

## Proven on box (2026-12-27)
- Upstream `evals/test_*.py`: 132/132 tests passed in 7.6s.
- `review.py --web --auto --html` on `public/hero.mp4` (1920×1080, 60fps, 10.5s, 630 frames) generated `overview.png`, 3 transition strips (frames 31, 294, 340), `delta.csv`, and caught 7 delivery issues: unspecified `color_primaries`/`color_transfer`, `color_space=smpte170m` (expected `bt709`), unspecified `1:1` SAR, and a silent `44100 Hz` AAC track (expected `48000 Hz` or `--silent` without audio).
