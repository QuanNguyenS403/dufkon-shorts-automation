# YouTube Shorts Algorithms & YPP Rules (`1_knowledge/youtube_shorts_algorithms.md`)

## Retention & Format Mechanics
- **First 1.5–3.0 Seconds (Hook)**: Must present a concrete physical paradox, scale shock, or immediate consequence. Avoid generic throat-clearing ("Have you ever wondered...", "In today's video...").
- **Target Duration**: 25–45 seconds (75–115 spoken words at `+6%` Edge-TTS rate). Zero dead air, zero filler.
- **Visual Safe Zones (1080×1920)**: Keep captions and key diagram labels away from the bottom 25% (presenter/UI overlay) and right-edge action buttons.
- **Audio Clarity**: Loudness normalized to `-14.0 LUFS`, voice clearly above BGM (`bgm_volume: 0.16`), no clipped endings.

## Monetization & Policy Milestones
- **YPP Expanded Access**: 500 subscribers + 3 valid public uploads in 90 days + 3M eligible Shorts views in 90 days (or 3,000 watch hours).
- **YPP Shorts Ad Revenue Sharing**: 1,000 subscribers + 10M eligible Shorts views in 90 days (~111,111 eligible views/day across catalog).
- **Originality & Repetitiveness Policy**: Mass-produced, templated, or reused content without original editorial/visual contribution risks channel-wide YPP rejection. Every episode must be distinct in script, visual pairing, and scientific insight.
- **Synthetic Media Disclosure**: `containsSyntheticMedia` must be accurately set (`true` when AI-generated/synthetic visuals or voices require disclosure) and logged with rationale.

## US Subscriber Conversion North Star (`11/12/2026` Pivot)
- **Channel Goal vs. Content Metric**: Track **Net Subscribers gained per 28 days** at the channel level, and choose winning formats via **`1,000 × sum(Subscribers gained) / sum(Engaged views)`** (group aggregate; never average per-video ratios).
- **Views vs. Engaged Views (`31/03/2025` Counting Change)**: Public Shorts `Views` count starts/replays; use Studio **`Engaged views (EV)`** and `Stayed to watch` to isolate viewers who actually stayed past the opening seconds.
- **US Market Localization**: Write in natural spoken US English (`18–49` target), pair US units (`psi`, `mph`, `°F`, `lbs`) alongside SI units when readable, and track **Audience → Geography** (`United States` EV share vs. UK/Canada controls) at **24h, 7d, and 28d**.
- **Diagnostic Funnel**: Low feed -> wait 7d; low `Stayed to watch` -> fix frame-1 prop + question; mid-drop -> align visual proof with exact timestamp; high completion + `0` subs -> strengthen specific Next-Lab hook, `Related video`, and channel bio.
