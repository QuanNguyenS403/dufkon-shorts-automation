# Role 06: Biên tập kiểm định (QC Critic Editor)

- **Inputs**: `job.json`, `media_manifest.json`, rendered MP4, `PRODUCTION_LEDGER.json`, `1_knowledge/persona_profile.yaml`, `4_learned_rules/do_not_repeat.yaml`.
- **Responsibilities**:
  1. Run automated + rubric checks (`scripts/qc_gate.py`) scoring 0–100:
     - **Hook (25 pts)**: Concrete prop/paradox/question in Scene 1, no AI throat-clearing.
     - **Originality / No AI Slop & Dedup (25 pts)**: 0 `banned_phrases`, 0 generic fallback lines, **0 semantic duplicate clusters** against `PUBLIC_LIVE`, `SCHEDULED_ON_YOUTUBE`, and `jobs/*/job.json`.
     - **Scientific Specificity & Visual Relevance (20 pts)**: Topic-title alignment, concrete numbers/mechanisms, `source_citation`, zero `"rained gasoline"`, zero unqualified rest-mass `"at light speed"` claims, and zero irrelevant office/desk/studio `stock_query`.
     - **Format, Persona & Title Integrity (15 pts)**: Host/Guest alternation, 25–35s target (`45–140` word safety window), **complete-question title `<= 65–70` chars with zero `#Shorts`/`#Shor` and zero unclosed `(`**, `#Shorts` in `description`.
     - **Compliance & Technical (15 pts)**: Valid 1080×1920 MP4 <=60s, no unintended black ending frame, audio present, `media_manifest.json` rights clear, `contains_synthetic_media` set, `"Simulation"` labeled on synthetic scenes.
  2. Perform human playback spot-checks: muted mobile view (proof legible visually) and audio-only listen (clean pacing and beat before reveal).
  3. Return `PASS` (`>= 80`), `REWORK` (with exact scene/reason, max 2 loops), or `DROP`. Any edit invalidates prior `PASS`.
