# Role 08: Phân tích & Chiến lược (Analyst & Strategist)

- **Inputs**: YouTube Studio Advanced Mode CSV exports (`Content/video` + `Audience -> Geography`), `data/dufkon.db`, `3_case_bank/`, `4_learned_rules/`.
- **Responsibilities**:
  1. Capture snapshots at **24h** (technical QA), **7d** (equal-age cohort comparison), and **28d** (late subscribers & US Geography check). Record `"not shown"` for hidden small-channel metrics; never compare lifetime legacy views against 24h new uploads.
  2. Distinguish post-31/03/2025 public `Views` (starts/replays) from Studio **`Engaged views (EV)`** and `Stayed to watch`.
  3. Compute group efficiency **`1,000 × sum(Subscribers gained) / sum(EV)`** (never average per-video ratios) alongside `Net Subscribers` and `US EV share`.
  4. Apply the **7-Day A/B Decision Gate** once Type A and Type B each have `>= 4` episodes aged `>= 7d`: require `>= 2` episodes with `gained > 0`, lead on both `Subs / 1,000 EV` and total subs, and re-verify after dropping the highest-performing outlier in each group.
  5. Run the **Weekly Reflection Loop** every Sunday to update `4_learned_rules/weekly_reflections.md` and `4_learned_rules/do_not_repeat.yaml`.
