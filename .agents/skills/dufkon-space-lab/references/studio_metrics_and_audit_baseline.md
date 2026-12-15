# Dufkon Space Lab — Audit Baseline (11/12/2026) & YouTube Studio Analytics Playbook

## 1. Public Channel Baseline (`11/12/2026`)
- **Snapshot:** `3` total channel subscribers, `35` public Shorts, `~12,000` displayed views (`1 N` ≈ `1,000`).
- **Distribution:** Median `181` views/Short; `13/35` under `100` views; `10/35` reached `>= 600` views (Venus, Rogue Planet, Needle ~1,000; Black Hole 939 & 823).
- **Structural Defects Identified:**
  1. **5 duplicate visible title pairs (`10/35` public videos)** plus additional duplicates in the scheduled backlog.
  2. **13/35 titles truncated at `69–70` characters** ending mid-word/tag (`#Shor`, `(Metallic`, `(Structural & Huma`, `#`).
  3. **Generic channel bio** (`"Tìm hiểu thêm về kênh này"`) failing to tell US viewers what the next Short delivers.

### Four Inspected Short Pages
| Video | Observed Snapshot | Required Fix / Measurement |
|---|---|---|
| [Venus (`T5d7QMiqMqc`)](https://www.youtube.com/shorts/T5d7QMiqMqc) | `36s`, `22` likes, `0` comments. Pressure explanation showed two people sitting behind a desk with English text overlay. | Replace desk footage with **two pressure gauges on the same scale** (Venus ~`93×` Earth sea level per [NASA Venus Facts](https://science.nasa.gov/venus/venus-facts/)). Check retention curve at transition. |
| [Mariana Trench (`GbNgOQBAqpY`)](https://www.youtube.com/shorts/GbNgOQBAqpY) | `6` likes, `0` comments. Final frame showed black background with generic closing question (`"could human technology ever prevent..."`). | Verify source file vs. export glitch; retain ocean cross-section and end with a concrete visualizable follow-up question. |
| [Needle (`IAe4BF9P0jk`)](https://www.youtube.com/shorts/IAe4BF9P0jk) | `14` likes, `0` comments. Player reported no toggleable closed captions. | Verify caption track vs. burned-in text; align title speed (`< 100% c`) with physics premise. |
| [Gamma-Ray Burst (`XVEujs71KWU`)](https://www.youtube.com/shorts/XVEujs71KWU) | `3` likes, `0` comments. Hashtag truncated to `#Shor`. | Fix title generator so `#Shorts` is never placed or sliced inside `title`. |

### Five Studio Side-by-Side Comparison Pairs
1. **Needle at Light Speed:** `476` (`6386ZQiVYHo`) vs. `~1,000` (`IAe4BF9P0jk`) + `99% Speed of Light` `102` (`Bv87HOx6xcc`) — compare first 3s hook, publish date, and relativistic assumption.
2. **See Through Walls With Sound:** `2` (`ARcFl_23_Kc`) vs. `80` (`FXVGcUNLv5g`) — check `Shown in feed` before rewriting hook.
3. **Gamma-Ray Burst 1,000 Light-Years:** `186` (`yYs2sREt-W0`) vs. `457` (`XVEujs71KWU`) — compare retention and actual subscribers gained.
4. **Mariana Trench 10-Meter Drain:** `43` (`qL4nBbT4iTs`) vs. `~1,000` (`GbNgOQBAqpY`) — compare traffic source and render quality at equal age.
5. **Fall Into a Black Hole:** `939` (`dGJyI4AWhgk`) vs. `823` (`oQ3hyk5x4wU`) — strong view appeal; test if either generated subscribers, then iterate with a fresh angle (e.g., two observers watching clocks).

---

## 2. YouTube Studio Export & Metrics Protocol

**North Star Metrics:**
- **Channel Business Goal:** **Net Subscribers gained per 28 days** (`Subscribers gained - Subscribers lost`).
- **Content Selection Formula:** **`1,000 × sum(Subscribers gained) / sum(Engaged views)`** (group aggregate; leave blank if `EV == 0`; never average per-video ratios because tiny-EV videos skew averages).
- *Note:* Channel total `3` subscribers is NOT the numerator for video-level conversion; always use Studio video-attributed `Subscribers gained`.

### Studio CSV Extraction Steps
1. Open **YouTube Studio** (`dufkonltd@gmail.com`) → **Analytics → Content → Shorts → Advanced mode**.
   - Dimension: **Content/video**, same date window, export CSV. Join separate exports on `Video ID` if a metric cannot combine in one view. [Content Report](https://support.google.com/youtube/answer/12220281) · [Advanced Mode](https://support.google.com/youtube/answer/9717005)
2. Record snapshots per episode at **`24h`** (technical check), **`7d`** (equal-age comparison), and **`28d`** (late subscribers & US Geography). Separate organic vs. paid if ads ever run.
3. Open **Audience → Geography** (or Geography in Advanced mode). Track **United States** vs. Rest/UK/Canada + `Returning viewers`. Only compute US subscriber conversion rate when both numerator (`Subs gained`) and denominator (`EV`) come from the same country & date window (`"not shown"` if small-channel privacy thresholds hide data: [Data Limits](https://support.google.com/youtube/answer/9101241)).
4. **Post-31/03/2025 Metric Distinction:** Public Shorts `Views` count starts/replays; **`Engaged views (EV)`** filter early swipes and measure viewers who stayed past the opening seconds. ([Shorts View Counting Change](https://support.google.com/youtube/thread/333869549?hl=en))

### Required Tracking Fields
- **Identity & Creative:** `video_id`, `published_at`, `story_mode` (`A`/`B`), `prop_object`, `duration_s`, `opening_hook`, `cta_text`, `age_days`.
- **Funnel:** `shown_in_feed`, `traffic_source` (isolate `Shorts Feed`), `stayed_to_watch_pct`, `engaged_views`, `avg_view_duration`, `avg_pct_viewed`, `biggest_drop_timestamp_s`.
- **Conversion & Efficiency:** `subscribers_gained`, `subscribers_lost`, `net_subscribers`, `us_ev_share_pct`, `production_minutes`, `ai_asset_cost_vnd`.

---

## 3. Diagnostic Matrix & A/B Decision Rules

| Observed Signal | Next Episode Action |
|---|---|
| Low `Shown in feed` | Wait full `7d` window; check public visibility, Studio restrictions, and traffic source before altering hook. |
| Strong feed impressions, low `Stayed to watch` vs. same-length peers | Redesign frame 1 so the everyday prop and concrete question appear together; keep explanation unchanged to isolate variable. |
| Strong initial hold, retention drops before answer | Align exact spoken phrase with visual at the drop timestamp; cut throat-clearing or reveal visual proof earlier. |
| High completion to answer, `0` subscribers across episodes | Test a **specific next-episode Space Lab hook**, attach `Related video`, sharpen channel bio, and replace weak visuals. |
| High `Subs / 1,000 EV` on tiny volume (e.g., `1` sub / `50 EV` = `20/1,000`) | Produce `2` more episodes of the same pattern before scaling cadence. |
| One storytelling type (`A` or `B`) wins across multiple episodes AND leads `Subs / 1,000 EV` | Allocate `2/3` of next month's slots to the winning type and `1/3` to controlled experiments; factor in net subs & production hours. |

### 7-Day Decision Gate (Minimum `4` Episodes per Group)
When both Type A and Type B have at least **4 episodes aged `>= 7` days**:
1. A group is a scaling candidate only if **at least 2 episodes** gained subscribers AND it leads in **both aggregate `Subs / 1,000 EV` and total `Subscribers gained`**.
2. **Outlier Sensitivity Check:** Drop the single highest-performing episode from each group and recompute. If ranking flips or the gap narrows to `<= 1` subscriber, mark `"inconclusive"` and run `2` more A/B pairs.
3. If both groups remain at `0` subscribers despite healthy `EV`, audit the top `5` highest-EV openings and top `5` endings, change **one variable**, and test again.

---

## 4. Appendix · 35 Public Shorts Snapshot (`11/12/2026`)

| # | Video ID | Displayed Title | Views |
|---:|---|---|---:|
| 1 | `6386ZQiVYHo` | What If A Needle Hit Earth At Light Speed? | 476 |
| 2 | `IAe4BF9P0jk` | What If A Needle Hit Earth At Light Speed? | ~1,000 |
| 3 | `ARcFl_23_Kc` | What If You Could See Through Walls With Sound? | 2 |
| 4 | `Iu_n1XJQXTE` | What If Light Moved at the Speed of Sound? | 184 |
| 5 | `a-eAlrwfiVc` | What If Earth Had Rings Like Saturn? | 79 |
| 6 | `FXVGcUNLv5g` | What If You Could See Through Walls With Sound? | 80 |
| 7 | `_G2UGXZ8Bro` | What If It Rained Gasoline on Titan? 🌧️🧊 #Shorts | 710 |
| 8 | `pM7KyaovmZY` | What If One Gram of Antimatter Dropped in Your City? | 674 |
| 9 | `00l3KpApDNg` | What If Earth Had Giant Rings Like Saturn? | 112 |
| 10 | `twJxJMbkvqA` | What Happens If Time Stops For Everyone But You? (Physics Explains) | 211 |
| 11 | `WDMskU04FYg` | What If Yellowstone Erupted Today? | 151 |
| 12 | `TNf64bODNdo` | The Quantum Bubble That Can Delete Reality Instantly | 181 |
| 13 | `T5d7QMiqMqc` | What Happens on Venus Without a Spacesuit? 🌋 | ~1,000 |
| 14 | `E1PLlGkpAUI` | What If Earth's Gravity Suddenly Doubled Right Now? (Structural & Huma | 262 |
| 15 | `yYs2sREt-W0` | What If A Gamma-Ray Burst Hit Earth From 1,000 Light-Years Away? #Shor | 186 |
| 16 | `qL4nBbT4iTs` | What If A 10-Meter Drain Opened At The Bottom Of The Mariana Trench? # | 43 |
| 17 | `XVEujs71KWU` | What If A Gamma-Ray Burst Hit Earth From 1,000 Light-Years Away? #Shor | 457 |
| 18 | `GbNgOQBAqpY` | What If A 10-Meter Drain Opened At The Bottom Of The Mariana Trench? # | ~1,000 |
| 19 | `dGJyI4AWhgk` | What Happens If You Fall Into a Black Hole? #Shorts | 939 |
| 20 | `OL_neHGj6nQ` | What If A Rogue Planet Entered Our Solar System? (Gravitational Catast | ~1,000 |
| 21 | `pssnsDhAaI0` | What Would You See If You Fell Inside Jupiter's Atmosphere? (Metallic | 22 |
| 22 | `MQfUBewDgyY` | What If A Teaspoon of Neutron Star Landed On Earth? (Massive Gravitati | 801 |
| 23 | `Bv87HOx6xcc` | What If A Sewing Needle Hit Earth At 99% The Speed Of Light? (Relativi | 102 |
| 24 | `M9lyuv1pEN8` | What Happens When Matter Reaches Absolute Zero? (Superfluids & Quantum | 636 |
| 25 | `rythM03i7ns` | What If The Earth's Core Suddenly Froze Solid? (Loss of Magnetic Shiel | 390 |
| 26 | `oQ3hyk5x4wU` | What Happens If You Fall Into a Black Hole? #Shorts | 823 |
| 27 | `84La9xrDpdY` | What If All Oxygen Disappeared For Just 5 Seconds? (Concrete Collapse | 46 |
| 28 | `8aaZnVgNDE8` | What If The Sun Just Turned Off For 24 Hours? | 82 |
| 29 | `SJDGoICO76o` | The Deadliest Star In The Universe: What A Magnetar Would Do To Earth? | 59 |
| 30 | `tkOHse5M3xM` | What If Earth Stopped Spinning for 1 Second? | 181 |
| 31 | `ViiwCQhNU4I` | What Actually Happens When Lightning Strikes An Airplane? (Faraday Shi | 18 |
| 32 | `jVqiVT4H49k` | What Happens If You Don't Sleep for 11 Days? | 2 |
| 33 | `1T7rliOWtgA` | What Happens to Your Body in the Mariana Trench? | 40 |
| 34 | `iBe7_YBvpOM` | What If the Moon Vanished Right Now? | 27 |
| 35 | `-HDcafQhDxY` | What Happens to Your Brain in 60 Seconds of Zero Gravity? 🧠 | 23 |
