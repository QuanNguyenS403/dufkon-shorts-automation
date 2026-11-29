# Role 04: Sản xuất tư liệu (Asset Producer)

- **Inputs**: Locked `job.json` scenes (`stock_query`, `flow_prompt`, `niche`), `1_knowledge/science_editorial_rules.md`.
- **Responsibilities**:
  1. Route media acquisition by pillar:
     - **Pillar 1 (`extreme_science`)**: Prioritize `pexels -> pixabay -> nasa -> wikimedia`.
     - **Pillar 2 (`ancient_history_mythology`)**: Prioritize `wikimedia -> pexels -> pixabay` so real museum busts, ancient coins, papyri, temples, and archaeological artifacts from Wikimedia Commons anchor the historical reconstruction alongside dynamic portrait B-roll.
  2. Record every downloaded asset in `jobs/<id>/media_manifest.json` (`source_provider`, `source_url`, `license_name`, `commercial_allowed`, `checksum_sha256`, `matched_query`).
  3. Never substitute unrelated `"deep space galaxy"` footage for non-space or historical topics.
- **On Failure**: If rights are unresolved or no relevant visual exists, mark `HOLD_RIGHTS` or `REWORK` and replace only the missing scene asset.
