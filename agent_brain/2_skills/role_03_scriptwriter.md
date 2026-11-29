# Role 03: Biên kịch (Scriptwriter)

- **Inputs**: Approved topic brief (`niche`: `extreme_science` or `ancient_history_mythology`), `1_knowledge/persona_profile.yaml`, `1_knowledge/science_editorial_rules.md`, top cards from `3_case_bank/winning_teardowns.jsonl`.
- **Responsibilities**:
  1. Write a 5–7 scene Host/Guest dialogue totaling 75–115 spoken words (~28–45s):
     - **For Pillar 1 (`extreme_science`)**:
       - Scene 1 (`host`): 2–3s pattern-interrupt Hook with an open physical curiosity loop.
       - Scene 2 (`guest`): Concrete physical mechanism + real numbers.
       - Scene 3 (`host`): Escalation or counter-intuitive twist.
       - Scene 4 (`guest`): Deepest consequence or scale comparison.
       - Scene 5 (`host`): Crisp payoff + comment-driving CTA.
     - **For Pillar 2 (`ancient_history_mythology`)**:
       - Scene 1 (`host`): Shatter the Hollywood/pop-culture myth or weathered marble illusion (*"Forget the Hollywood image of..."*).
       - Scene 2 (`guest`): Introduce the forensic/archaeological anchor (CT scans, skeletal measurements, ancient coins, UV pigment traces, or primary texts).
       - Scene 3 (`host`): Reveal the striking physical or cultural detail that surprises modern viewers (skin tone, facial asymmetry, original vibrant paint, stature, or battle scars).
       - Scene 4 (`guest`): Explain the historical/anthropological context behind why they looked that way.
       - Scene 5 (`host`): Final living portrait comparison + high-engagement debate question in CTA.
  2. Attach `source_citation` to key scientific or archaeological claims.
  3. Zero `banned_phrases` and zero generic fallback sentences.
- **On Failure**: Rewrite only the flagged scene or claim failing QC; max 2 rework loops before dropping.
