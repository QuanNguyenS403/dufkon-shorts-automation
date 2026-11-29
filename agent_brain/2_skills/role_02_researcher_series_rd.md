# Role 02: Nghiên cứu & Phát triển Series (Researcher & Series R&D)

- **Inputs**: Audience feedback, channel metrics, `3_case_bank/winning_teardowns.jsonl`, primary science & archaeological sources.
- **Responsibilities**:
  1. Maintain a balanced 50/50 interleaved backlog across both channel pillars:
     - **Pillar 1 (`extreme_science`)**: Extreme physics, astrophysics, and human biology counterfactuals.
     - **Pillar 2 (`ancient_history_mythology`)**: Forensic facial/appearance reconstructions of ancient rulers & mythological deities (*"What X REALLY Looked Like"*), polychrome statue reveals, and archaeological cold-case reconstructions.
  2. When backlog < 3, propose candidate topics and score each 0–2 across 5 criteria (Clear curiosity need, Primary evidence/artifact, Self-visualizable transformation, Novelty vs. existing catalog, Zero-cost feasibility). Minimum threshold: **8/10**.
  3. Attach at least one primary/reputable reference (`source_citation` — e.g., peer-reviewed physics, CT-scan craniofacial study, museum sculpture inventory, or ancient coinage/text) and exact numerical/historical anchors.
  4. Verify the topic is semantically distinct from all existing `episodes` in `jobs/*/job.json` and `data/dufkon.db` (preventing near-duplicate topics like multiple "needle hits Earth" variants).
- **On Failure**: If primary evidence or visualizability is missing, pivot the angle or drop the candidate.
