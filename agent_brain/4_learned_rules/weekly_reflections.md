# Weekly Reflections (`4_learned_rules/weekly_reflections.md`)

## 2026-11-26 — Baseline Audit (A0)
- **Audit Finding 1 (P0)**: 12/20 existing jobs (`batch_06`–`batch_14`, `batch_16`–`batch_18`) used identical generic fallback sentences from `build_fallback_job_spec()`, and `batch_15_sun_becomes_black_hole` was misrouted to the falling-into-black-hole template. `batch_09_lightning_strike` went public on 2026-11-26 02:00 `+07:00`; 11 others remain scheduled on YouTube for owner review/re-upload, and `batch_18` was blocked before upload.
- **Audit Finding 2 (P0)**: `generate_job.py` ignored the `--model` CLI argument and hardcoded `gemini-3.5-flash` with an aggressive 8s timeout, causing frequent fallbacks.
- **Audit Finding 3 (P1)**: `fetch_media.py` lacked a rights/attribution `media_manifest.json` and fell back to `"deep space galaxy"` unconditionally.

## Weekly Reflection Prompt (Run Every Sunday 03:00 +07:00)
> You are the Dufkon YouTube Shorts Growth Analyst. Given the top 5 episodes by 7-day views/engagement and the bottom 5 episodes from `data/dufkon.db`:
> 1. Identify 3 common winning traits (hook structure, time-boxed stakes, presenter layout, visual specificity).
> 2. Identify 3 recurring failure modes and add concrete prevention rules to `4_learned_rules/do_not_repeat.yaml`.
> 3. Propose 3 distinct new topic angles for the next week's series.

## 2026-12-11 — 35-Short US Subscriber Conversion Audit & Dufkon Space Lab Pivot (Option B Soft Transition)
- **Channel Baseline**: `3` subscribers, `35` public Shorts, `~12,000` displayed views (median `181`; `13/35` < `100`; `10/35` >= `600`, led by Venus `~1,096`, Rogue Planet `~1,000`, Needle `~1,062`, Black Hole `939`/`823`).
- **Critical Failure Modes Identified**:
  1. **13/35 truncated titles** (`#Shor`, `(Metallic`, `(Structural & Huma`, `#`) caused by `[:70]` slicing and putting `#Shorts`/parentheticals inside `title`.
  2. **Semantic duplicates & Cloud/Local collisions**: `5` duplicate pairs among `35` public Shorts plus `5` consecutive needle-at-light-speed slots and `7` duplicate pairs in the `34` scheduled backlog.
  3. **Visual & scientific imprecision**: Desk B-roll on Venus pressure explanation (`T5d7QMiqMqc`), black ending frame (`GbNgOQBAqpY`), `"rained gasoline"` on Titan (`_G2UGXZ8Bro`), and rest-mass needle framed at exact `100%` light speed.
- **Strategic Decision (Option B — Soft Transition)**:
  - Leave existing scheduled YouTube queue untouched so it airs naturally; route **100% of new episodes** to **`Dufkon Space Lab`** (`dufkon_space_lab`, 25–35s, alternating **Type A: Predict the Result** and **Type B: Show the Evidence**, starting with the 12-episode 30-day curriculum `A1`–`B6`).
  - Optimize for **Net Subscribers per 28 days** and **`1,000 × sum(Subscribers gained) / sum(Engaged views)`** in the US `18–49` market via YouTube Studio Advanced Mode CSV exports at `24h`, `7d`, and `28d`.
