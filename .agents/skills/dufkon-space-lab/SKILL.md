---
name: dufkon-space-lab
description: >-
  End-to-end editorial, production, channel-packaging, and YouTube Studio subscriber-conversion
  analytics workflow for the Dufkon Space Lab YouTube Shorts series targeting US English viewers.
  Activate this skill whenever planning topics, fact-checking science claims, writing Type A/B
  scripts, auditing titles/duplicates/visual proofs, packaging the @dufkon channel, or analyzing
  YouTube Studio CSV metrics (Subscribers gained per 1,000 Engaged Views) in d:\Youtube.
---

# Dufkon Space Lab — US Subscriber Conversion Workflow

Use this skill to execute the **Dufkon Space Lab** strategy: turning passive Shorts viewers in the US/English market into actual channel subscribers via repeatable extraterrestrial object experiments (**25–35s**, alternating **Type A: Predict the Result** and **Type B: Show the Evidence**).

## Reference Files (Load on Demand)
- **30-Day 12-Episode Schedule, NASA Sources, US Audience Benchmarks & Ready Storyboards (`A1` & `B1`):** [curriculum_30d_and_storyboards.md](./references/curriculum_30d_and_storyboards.md)
- **11/12/2026 35-Short Audit Baseline, Studio CSV Schema & A/B Decision Rules:** [studio_metrics_and_audit_baseline.md](./references/studio_metrics_and_audit_baseline.md)

## Step 1: Episode Brief & Two-Tier Deduplication
Before generating `job.json`, lock an 8-field episode brief:
1. **Core English Question (`<= 65 chars`, complete sentence, no `#Shorts`, no truncated parentheses)**
2. **Everyday Prop / Instrument** (`hammer`, `feather`, `microphone`, `thermometer`, `pressure gauge`, `compass`, `flashlight`, `probe`)
3. **Extraterrestrial Condition vs. Earth Control**
4. **Common Viewer Misconception** (what makes the prediction non-obvious)
5. **Verified Answer & Primary Scientific Source** (NASA fact sheet / peer-reviewed paper)
6. **Visual or Audible Proof Mechanism** (if no concrete visual or measurement proves the answer, keep in draft)
7. **Storytelling Type**: `A` (*Predict the result*) or `B` (*Show the evidence*)
8. **Specific Next-Episode Hook** (only mention if scheduled or ready to link via `Related video`)

**Two-Tier Dedup Check:**
- Query `PRODUCTION_SCHEDULE.md`, `PRODUCTION_LEDGER.json`, `jobs/*/job.json`, and `data/dufkon.db` by semantic triad (`object + condition + outcome`). Reject near-duplicates (e.g., multiple needle-at-light-speed or Earth-has-rings variants) unless the new episode tests a visibly distinct physical question and proof.
- Before calling `upload_video.py`, reconcile live YouTube channel uploads (`python scripts/schedule_batch.py --sync-only`) so interrupted runs never create duplicate video IDs.

## Step 2: Scientific Verification & US-Localized Scripting
- **Verify physical terminology & boundary assumptions first:**
  - Never equate Titan's liquid methane/ethane rain to commercial `"gasoline"`.
  - Never state a rest-mass object travels *at* `100%` light speed without an explicit relativistic approximation (`99% c`), matching title to narration math.
  - Explicitly state key boundary assumptions (e.g., airborne sound across lunar vacuum vs. solid vibration; global lunar magnetic field vs. local crustal anomalies; equal takeoff velocity in jump comparisons).
- **Write directly in natural spoken US English (25–35s / ~65–95 words):**
  - Read aloud to eliminate translated phrasing. Open immediately with the prop + condition at `0–3s`.
  - Pair US-familiar units (`psi`, `mph`, `°F`, `lbs`) alongside scientific SI units (`bar/MPa`, `km/s`, `K/°C`) when screen space permits clarity.
  - Leave a natural beat after the `0–3s` setup in Type A so viewers mentally lock their guess.
  - **Ending Conversion Rule:** Ban generic comment-bait endings (*"Tell us what you think below"*). Rotate 3–4 prop-carryover / value-anchored subscribe CTA variants across episodes instead of repeating an identical 7-word phrase.

## Step 3: Evidence-First Visual & Audio Assembly (9:16)
- Write a 1-sentence functional spec per scene (e.g., *"freeze-frame horizontal line proving hammer and feather touch lunar soil on the exact same frame"*).
- **Ban irrelevant human/office B-roll** during physical explanations (never show generic people behind desks when explaining planetary pressure/temperature).
- **Output Frame & Fullscreen Evidence Default:** Every rendered Short MUST be vertical **`9:16`** at **`1080 x 1920` px (Full HD)** (`SAR=1:1`, `DAR=9:16`). Keep `presenter_layout` locked to `fullscreen` (`allow_unsynced_presenter: false`) to prevent lip-sync drift. Frame non-9:16 media inside the safe box (`900x1080` at `y=220–1300`) over a blurred `1080x1920` backdrop without destructive center-cropping, keep subtitles inside `MarginL=60, MarginR=165, MarginV=500`, and place any `end_card_overlay` in `y ≈ 220–420px` (last `3.5s`) so it never collides with captions or YouTube UI.
- **Separate Archival Evidence vs. Simulation:**
  - Label realistic AI/CGI reconstructions with `"Simulation"` or `"Illustration"` on-screen, and set `contains_synthetic_media: true`.
  - Verify per-file credits on NASA assets for third-party copyright restrictions; record source ID, author/license, clip timestamp, and reviewer in `media_manifest.json`.
- **Audio Clarity:** Mute or duck BGM completely during authentic mission audio (e.g., Perseverance Mars microphone recordings) and display an on-screen waveform so muted viewers still grasp the evidence. Keep captions out of the right-side button zone and bottom title overlay.

## Step 4: Pre-Publish Quality Review
Run `python scripts/qc_gate.py --job jobs/<job_id>` AND verify:
1. Title ends cleanly with `?` or complete word (`<= 65 chars`, zero `#Shor`, `#Shorts`, or unclosed `(`).
2. Final 2 seconds of rendered MP4 have **no unintended black frame** and no generic fallback CTA.
3. Pass two playback checks: **(a) Muted mobile view** (visual proof answers the question without audio) and **(b) Audio-only listen** (natural pacing, crisp beat before reveal).
4. Confirm `qc_gate.py` reads `ledger.get("videos", [])` (not `"records"`) and `build_fallback_job_spec()` is disabled for `dufkon_space_lab`.
5. Confirm `qc_gate.py` verifies exact `1080x1920` (`9:16`, `SAR=1:1`, `DAR=9:16`) and rejects any `split`/`hybrid` unsynced presenter layout.

## Step 5: Channel Packaging & Episode Chaining (`@dufkon`)
- **Banner:** `What would happen on another world?`
- **Channel Bio:** `We take ordinary objects to extraordinary worlds. Make a prediction, watch the test, and see what the science says.`
- **Homepage Layout:** Feature playlist `Dufkon Space Lab`, set a 3-step (*Predict – Watch – Understand*) Short as channel trailer, and connect sequential prop episodes (`A1 -> B1 -> A2`) using YouTube Studio's **Related video** link when available.
- **Publishing Cadence & Timing:** Schedule Space Lab pilots at `18:00 America/New_York` (`06:00 +07:00`), `3` episodes/week, and pin a primary-source NASA/mission comment immediately after publish until Studio confirms `>= 3` episodes with `Subscribers gained > 0` and `>= 0.7–1.0 subs / 1,000 EV`.

## Step 6: YouTube Studio Analytics & Decision Loop (24h / 7d / 28d)
1. Export CSV from **YouTube Studio → Analytics → Content → Shorts → Advanced mode** (by `Content/video`, same date window) + **Audience → Geography** (`United States` vs. `UK`/`Canada`/Rest).
2. Log snapshots at **24h** (technical check), **7d** (equal-age cohort comparison), and **28d** (long-tail & US geography check). Distinguish post-31/03/2025 public Shorts `Views` (starts/replays) from `Engaged views (EV)`.
3. Compute group efficiency: **`1,000 × sum(Subscribers gained) / sum(Engaged views)`** (never average per-video ratios). Follow the diagnostic matrix and 4-episode outlier-trimmed decision rules in [studio_metrics_and_audit_baseline.md](./references/studio_metrics_and_audit_baseline.md).
