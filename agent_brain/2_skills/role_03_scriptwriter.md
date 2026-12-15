# Role 03: Biên kịch (Scriptwriter)

- **Inputs**: Approved episode brief (`niche: dufkon_space_lab`, `story_mode: type_a_predict` or `type_b_evidence`, `prop_object`, `next_episode_hook`), `1_knowledge/persona_profile.yaml`, `1_knowledge/science_editorial_rules.md`, top cards from `3_case_bank/winning_teardowns.jsonl`.
- **Responsibilities**:
  1. Write a **25–35s (`65–95` spoken words)** script directly in natural **spoken US English** (read aloud to eliminate translated phrasing; pair US units like `psi/mph/°F/lbs` alongside SI units when space allows):
     - **Type A (`type_a_predict` — Predict the result)**:
       - Scene 1 (`host`, `0–3s`): Show the everyday prop + two concrete outcomes on another world and hold a beat for the viewer to choose.
       - Scene 2 (`guest`): Contrast Earth control vs. real NASA/extraterrestrial test.
       - Scene 3 (`host`): Reveal the visual proof/touchdown frame *before* the verbal explanation.
       - Scene 4 (`guest`): Explain the exact physical mechanism and boundary assumptions.
       - Scene 5 (`host`): Payoff + specific next Space Lab episode hook (only if scheduled/ready to link).
     - **Type B (`type_b_evidence` — Show the evidence)**:
       - Scene 1 (`host`, `0–4s`): Open directly with authentic mission audio, waveform, photo, or sensor reading.
       - Scene 2 (`guest`): Identify the spacecraft/instrument and what it captured.
       - Scene 3 (`host`): Ask what that measurement tells us about the world.
       - Scene 4 (`guest`): Explain the physical mechanism (visualized with labeled `Simulation` / diagram).
       - Scene 5 (`host`): Take that exact instrument to the next world in the follow-up CTA.
  2. Write a **complete US-English question title `<= 65` chars** with **zero `#Shorts`** and zero truncated parentheses (`#Shorts` goes in `description` only).
  3. Attach `source_citation` and exclude all `banned_phrases` and office/desk B-roll queries.
- **On Failure**: Rewrite only the flagged scene or claim failing QC; max 2 rework loops before dropping.
