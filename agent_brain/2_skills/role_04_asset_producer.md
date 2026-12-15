# Role 04: Sản xuất tư liệu (Asset Producer)

- **Inputs**: Locked `job.json` scenes (`stock_query`, `flow_prompt`, `niche`), `1_knowledge/science_editorial_rules.md`.
- **Responsibilities**:
  1. Route media acquisition by pillar:
     - **Primary (`dufkon_space_lab` / planetary science)**: Prioritize **`nasa -> wikimedia -> pexels -> pixabay`** so authentic spacecraft footage, mission imagery, and planetary archives precede generic stock.
     - **Legacy `extreme_science`**: Prioritize `pexels -> pixabay -> nasa -> wikimedia` (use `nasa -> wikimedia` first whenever planetary/spacecraft keywords appear).
     - **Legacy `ancient_history_mythology`**: Prioritize `wikimedia -> pexels -> pixabay`.
  2. **Inspect NASA asset credits**: Reject any NASA library item whose `description` or `secondary_creator` carries third-party copyright restrictions (`Copyright`, `All Rights Reserved`, `Getty`, `Reuters`, `AP Photo`).
  3. Record every downloaded asset in `jobs/<id>/media_manifest.json` (`source_provider`, `source_url`, `license_name`, `commercial_allowed`, `checksum_sha256`, `matched_query`).
  4. Never substitute irrelevant `"deep space galaxy"` or office/desk/meeting B-roll for planetary physics explanations.
- **On Failure**: If rights are unresolved or no relevant visual exists, mark `HOLD_RIGHTS` or `REWORK` and replace only the missing scene asset.
