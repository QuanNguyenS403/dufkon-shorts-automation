# Báo Cáo Chiến Lược Chuyển Đổi Người Đăng Ký Kênh YouTube Shorts `Dufkon` (`@dufkon`)
## Nghiên Cứu Dữ Liệu Nội Bộ, Tranh Biện Đa Chiều & Cẩm Nang Thuyết Phục Người Xem Đăng Ký Theo Chuẩn `Dufkon Space Lab`

**Kênh mục tiêu:** `Dufkon` (`@dufkon` · `UCVEH1Fr34ceSw4FY27i656A` · `dufkonltd@gmail.com`)  
**Ngày chốt dữ liệu thực địa (`d:\Youtube`):** `2026-12-15T14:37:31+07:00`  
**Thị trường trọng tâm:** Mỹ (nhóm 18–49 tuổi thích câu đố khoa học; Anh và Canada là thị trường đối chứng)  
**Ngôn ngữ báo cáo:** Tiếng Việt cho toàn bộ phân tích, tranh biện và khuyến nghị · Tiếng Anh Mỹ (`US English`) cho toàn bộ mẫu lời thoại, tiêu đề, CTA, nhãn hiển thị, bình luận ghim và hồ sơ kênh

---

## Tóm Tắt Điều Hành (Executive Summary)

1. **Bẫy "Có Lượt Xem Nhưng Không Có Người Đăng Ký" bắt nguồn từ cấu trúc kênh, không phải do chủ đề thiếu sức hút:** Tại thời điểm `2026-12-15`, kênh `Dufkon` có `43` Shorts `PUBLIC_LIVE` đạt tổng cộng `17.475` lượt xem (`median = 186,0`, `mean = 406,4`, `max = 1.217`; `16/43` video đạt `>= 600` lượt xem và chiếm `80,97%` tổng lượt xem). Tuy nhiên, mốc kiểm toán `2026-12-11` (`35` Shorts, `~12.000` lượt xem) chỉ ghi nhận **`3` người đăng ký**. Nguyên nhân trực diện nằm ở 4 đứt gãy cấu trúc:
   - **`0 / 43` Shorts đang phát công khai** có lời kêu gọi đăng ký (`subscribe`/`follow`) trong lời thoại; **`40 / 68`** kịch bản cục bộ kết thúc bằng câu hỏi bình luận chung chung (*"Tell us what you think below"*), vốn chỉ tạo ra tổng cộng **`3` bình luận trên `17.475` lượt xem** (`0,017%`).
   - **`12 / 43`** video công khai là mẫu dựng dự phòng kém chất lượng (`fallback-slop`, đạt từ `18` đến `1.013` lượt xem, `median = 144,0`), kết hợp với **`13 / 35`** tiêu đề bị cắt cụt giữa từ ở mốc kiểm toán `11/12` (`#Shor`, `(Metallic`, `(Structural & Huma`) và nhiều lỗi hình ảnh/khoa học làm suy giảm niềm tin ngay khi người xem cân nhắc bấm đăng ký.
   - **Tắc nghẽn chuyển đổi sang `Dufkon Space Lab`:** Dù chiến lược `mission_version: 2026-12-11.v3` (Phương án B — Chuyển tiếp mềm) và `12` tập `A1`–`B6` đã được viết trong `scripts/continuous_producer.py`, đến `2026-12-15` vẫn có **`0` tập `dufkon_space_lab` trong `jobs/`, `PUBLIC_LIVE` hay `SCHEDULED_ON_YOUTUBE`**. Lý do kỹ thuật: `32` video cũ đang hẹn giờ sẵn (`16,0 ngày` đến `2026-12-31`) vượt ngưỡng `--target-buffer-days 14` (`28` slot), khiến daemon tính `deficit = -4 <= 0` và bỏ qua sản xuất mới.
   - **Rủi ro loãng tệp khán giả & chính sách YPP (`Inauthentic Content`):** Hàng đợi `32` video chờ phát trộn lẫn `18` video lịch sử cổ đại (`hist_*`, chiếm `56,25%`), `10` video khoa học viễn tưởng (`31,25%`) và `4` `yt_remote_*` (`12,50%`), chứa ít nhất **`8` cụm trùng lặp / gần trùng lặp** (bao gồm `3` cặp trùng đề tài giữa máy cục bộ và GitHub runner `hist_09`, `hist_10`, `hist_12` phát cách nhau 7–17 giờ — có `render_hash` và `script_hash` khác nhau trong `qc_report.json` nhưng bị `PRODUCTION_LEDGER.json` ghi trùng `mp4_size_mb` do `*_local/upload_receipt.json` bỏ sót hậu tố `_local` trong `job_id` — cùng biến thể thứ `10` về cây kim bay tốc độ ánh sáng `batch_62` vào `30/12`).
2. **Định hướng chiến lược tối ưu:** Tập trung **100% sản xuất mới vào `Pure Dufkon Space Lab` trong 30 ngày đầu (`A1`–`B6`)** để xác lập bản sắc *"Bộ thí nghiệm vật dụng đời thường ngoài Trái Đất"* cho người xem Mỹ `18–49`, đồng thời **cô lập/loại bỏ `ancient_history_mythology` khỏi `@dufkon`** (tránh tái diễn cú tụt tương tác như `hist_01_cleopatra_real_face` chỉ đạt `139` lượt xem và `0` lượt thích). Sau khi có ít nhất nhiều tập độc lập mang về `Subscribers gained > 0` và đạt chuẩn chuyển đổi, mở rộng có kiểm soát sang **hệ sinh thái "Comparative Extreme Lab" (Không gian + Đối chứng Trái Đất cực hạn)** và **cầu nối Shorts → Video tổng hợp / Lab Breakdown (`Related video`)**.
3. **Thay đổi cơ chế thuyết phục cốt lõi:** Ngừng kết thúc video bằng câu hỏi bình luận sáo rỗng hoặc lời xin đăng ký chung chung. Chuyển sang cơ chế **"Chuỗi Bằng Chứng & Vật Dụng Mang Theo" (Evidence-First + Open-Loop Prop Carryover)**: mở đầu `0–3s` bằng vật dụng cụ thể + câu hỏi nhị phân buộc não người xem đặt cược, trình bày bằng chứng đo lường trước lời giải (`3–23s`), và khép lại ở `23–35s` bằng lời hứa mang chính vật dụng/thiết bị đó sang thế giới kế tiếp gắn với `Related video` và lý do đăng ký rõ ràng.

---

## Phần I. Chẩn Đoán Hiện Trạng Kênh `Dufkon` & Khoảng Trống Dữ Liệu (R1)

### 1.1 Bức tranh định lượng từ dữ liệu thực địa `d:\Youtube` (`2026-12-15`)

Toàn bộ số liệu dưới đây được kiểm chứng trực tiếp từ `PRODUCTION_LEDGER.json`, `PRODUCTION_SCHEDULE.md`, `jobs/*/job.json`, `scripts/*.py` và cơ sở dữ liệu `data/dufkon.db` tại mốc `2026-12-15T14:37:31+07:00`:

| Chỉ số kiểm toán | Giá trị xác thực | Diễn giải & Hàm ý chuyển đổi người đăng ký |
|---|---:|---|
| **Tổng job đã tạo & render MP4** | `75 / 75` | `68` job cục bộ (`jobs/*/job.json`) + `7` `yt_remote_*` trên kênh; `0` job mồ côi chưa lên lịch. |
| **Video `PUBLIC_LIVE`** | `43` | `42` khoa học (`32` `extreme_science`, `7` `science_human_limits` gồm `batch_01`–`05` + `moon_disappears` + `pilot_01_zero_gravity`, `3` `yt_remote_*`) + `1` `ancient_history_mythology` (`hist_01`, phát `15/12 02:00 +07:00`). |
| **Tổng lượt xem `PUBLIC_LIVE` (`43` video)** | `17.475` | `min = 2`, **`median = 186,0`**, `mean = 406,4`, `max = 1.217`. Phân hóa cực mạnh: `14/43 < 100` views (`3,46%` tổng views) vs. `16/43 >= 600` views (`80,97%` tổng views). |
| **Tập con `42` video phi-lịch sử (`PUBLIC_LIVE`)** | `17.336` | **`median = 187,0`**, `mean = 412,8`, `140` lượt thích (`0,81%`), `3` bình luận. |
| **Lượt thích & Bình luận (`43` video)** | `140` likes / `3` comments | Tỷ lệ thích `0,80%`; tỷ lệ bình luận **`0,017%`** (cả `3` bình luận đều nằm trên nhóm video cây kim tốc độ ánh sáng: `32oyM8eII54`, `RPCMWpP3OyE`, `yCivqAh4vW8`). |
| **Người đăng ký kênh (mốc `2026-12-11`)** | `3` | Tại mốc `35` video & `~12.000` lượt xem (`median = 181`), hiệu suất quy đổi thô chỉ ở mức `~0,25` sub / `1.000` views (dưới ngưỡng trung bình ngành). |
| **Video chứa CTA đăng ký bằng lời nói** | **`0 / 43` live** | Chỉ `2 / 68` file `job.json` cục bộ (`hist_12` & `_local`, phát `26/12`) có chữ `"subscribe"` ở cảnh cuối; **`40 / 68`** dùng câu mồi bình luận chung chung. |
| **Video `fallback-slop` đang công khai** | **`12`** | Gồm `batch_06`–`batch_14`, `batch_16`–`batch_18`; đạt `3.579` views (`median = 144,0`, từ `18` views ở `batch_09` tới `1.013` views ở `batch_08`). |
| **Video `SCHEDULED_ON_YOUTUBE`** | **`32`** (`16,0 ngày`) | Kín lịch đến `2026-12-31T02:00:00+07:00`: `18` `hist_*` (`56,25%`), `10` `extreme_science` (`31,25%`), `4` `yt_remote_*` (`12,50%`). |
| **Tập `dufkon_space_lab` đã tạo** | **`0`** | `0` trong `jobs/`, `0` `PUBLIC_LIVE`, `0` `SCHEDULED_ON_YOUTUBE`; `0/68` file `job.json` có trường `story_mode` hoặc `prop_object`. |

#### Phân tầng hiệu suất trên `43` Shorts `PUBLIC_LIVE`

| Phân nhóm | Số video | Tổng Views | Tỷ trọng Views | Median Views | Likes (Like/View) | Comments | Thời lượng TB (Median) |
|---|---:|---:|---:|---:|---:|---:|---|
| **Nhóm Top (`>= 600` views)** | `16` | `14.150` | `80,97%` | `892,5` | `122` (`0,86%`) | `3` | `31,81s` (`30,6s`) |
| **Nhóm Trung bình (`100–599` views)** | `13` | `2.720` | `15,57%` | `181,0` | `12` (`0,44%`) | `0` | `30,40s` (`30,8s`) |
| **Nhóm Đáy (`< 100` views)** | `14` | `605` | `3,46%` | `41,5` | `6` (`0,99%`) | `0` | `31,29s` (`31,0s`) |
| **Nhóm 12 video `Fallback-Slop`** | `12` | `3.579` | `20,48%` | `144,0` | `26` (`0,73%`) | `0` | `30,22s` (`30,3s`) |

#### Phân tích 3 ca điển hình lý giải vì sao có view nhưng không có subscriber

1. **`batch_19_venus_terraforming` (`T5d7QMiqMqc` — `1.102` views, `22` likes = `2,00%` like/view, cao nhất kênh):**
   - *Điểm thắng:* Mở đầu `0–3s` bằng rủi ro cơ thể tức thì (*"If you stepped onto the surface of Venus right now, you wouldn't even have time to gasp"*), leo thang bằng thông số vật lý quy đổi đơn vị Mỹ (`93 bar`, `900 degrees Fahrenheit`), và khép lại bằng câu hỏi định hướng chuỗi thế giới (*"Which planetary body should we drop you on next?"*).
   - *Điểm gãy khiến mất chuyển đổi:* `media_manifest.json` cho thấy `fetch_media.py` khi tìm cụm `"extreme pressure"` đã kéo về clip **`ksc_071005_114_hire-12~mobile.mp4`** (cảnh 2 nhân viên NASA ngồi nói chuyện sau bàn làm việc!) ở Cảnh 2, kèm ảnh ngoại hành tinh `Gliese_486_b` ở Cảnh 1 & 3 và ảnh sự kiện 1874 ở Cảnh 5. Người xem thích ý tưởng nhưng cảm thấy thiếu tính xác thực hình ảnh và thiếu nút neo sang tập kế tiếp.
2. **Cụm "Cây kim tốc độ ánh sáng" (`batch_29` `1.066v`, `yCivqAh4vW8` `933v/1c`, `RPCMWpP3OyE` `852v/1c`, `32oyM8eII54` `680v/1c`):**
   - *Điểm thắng:* Kết hợp vật dụng siêu quen thuộc (**chiếc kim khâu < 1 gram**) với nghịch lý năng lượng tương đối tính (*xuyên thủng hay phát nổ?*), tạo ra toàn bộ `3/3` bình luận của cả kênh (nhờ câu hỏi *"Tell us which object we should accelerate next!"* trên `RPCMWpP3OyE`).
   - *Điểm gãy:* Có tới **`10` biến thể** kim/hạt cát trùng ý nghĩa (`batch_62` vẫn còn xếp lịch ngày `30/12`), khiến khán giả gặp lại cùng một tiền đề bị tự cạnh tranh nguồn cấp (`vPxTZONEWqI` tụt xuống `78` views); đồng thời **`4/4` video top** nói sai/mâu thuẫn giữa tiêu đề `Light Speed` (bỏ qua giới hạn `< 100% c`) và lời dẫn (`batch_29`: `99,999999%`; `batch_37_needle` & `batch_37_sewing`: `99,9%`; `batch_32`: `99%`), và không có `1` lời CTA đăng ký hay liên kết `Related video` nào.
3. **`hist_01_cleopatra_real_face` (`ooum-w2AnM0` — `139` views, `0` likes, `0` comments):**
   - *Điểm gãy kép:* Phát `2026-12-15 02:00 +07:00` dưới `category_id: "27"` (Education) ngay sau chuỗi `42` video vật lý vũ trụ (`category_id: "28"`), gây sốc phân phối đối tượng. Tệ hơn, `fetch_media.py` kéo nhầm poster phim câm năm 1926 (`Broken_Hearts_of_Hollywood.jpg`) cho Cảnh 1 và tượng Hy Lạp thế kỷ IV TCN không phải Cleopatra cho Cảnh 4.

### 1.2 Những lỗ hổng kỹ thuật trực tiếp chặn chuyển đổi trong `d:\Youtube`

Kiểm tra chéo mã nguồn `scripts/` và `data/dufkon.db` cho thấy 5 lỗi hệ thống âm thầm phá vỡ phễu chuyển đổi:
- **`scripts/continuous_producer.py` (dòng `925–937`):** Công thức `deficit = (14 * 2) - 32 = -4 <= 0` khóa chết việc sản xuất `dufkon_space_lab` suốt 16 ngày còn lại của tháng 12/2026 trừ khi chạy `--force-produce` hoặc tăng `--target-buffer-days >= 17` hoặc được người dùng phê duyệt dọn hàng đợi trùng/lệch ngách.
- **`scripts/qc_gate.py` (dòng `235` & `333`):** Dòng `235` đọc `ledger.get("records", [])` trong khi `PRODUCTION_LEDGER.json` lưu danh sách video dưới khóa **`"videos"`**! Lỗi này làm bộ lọc chống trùng lặp ngữ nghĩa **bỏ qua toàn bộ `7` video `yt_remote_*`**, trực tiếp gây ra `4` vụ đụng độ lịch phát sóng từ `19/12` đến `22/12` (Caesar, White Dwarf, Ramesses II, Nefertiti). Ngoài ra, `qc_gate.py` chưa kiểm tra `story_mode`, `prop_object`, câu mồi `next_episode_hook`, lỗi `100% c` trong phần lời thoại (`batch_36` nói *"exact speed of light"*), cũng như chưa cấm câu kết mồi bình luận chung chung.
- **`scripts/assemble_short.py` & `scripts/generate_audio.py`:** Chưa có bộ vẽ nhãn `"Simulation"`/`"Illustration"`, chưa tạo sóng âm thanh trực quan cho chế độ tắt tiếng (`Type B`), chưa ngắt nhạc nền BGM (`bgm_volume: 0.16`) khi phát âm thanh tàu vũ trụ thật, chưa kiểm tra khung hình đen 2 giây cuối (`GbNgOQBAqpY`), và đang xoay ngẫu nhiên layout MC AI (`fullscreen 40% / hybrid 40% / split 20%`) bằng cách lặp video có sẵn (`-stream_loop -1`) không khớp khẩu hình TTS.
- **`scripts/fetch_media.py`:** `search_nasa()` chỉ tìm `("video", "image")`, bỏ qua `"audio"` (chặn nguồn âm thanh Mars Perseverance của tập `B1`), và không lọc từ khóa `"interview"`, `"press"`, `"conference"`, `"desk"`, dẫn đến B-roll bàn làm việc xuất hiện giữa lời giải áp suất sao Kim.
- **`scripts/upload_video.py` & `scripts/schedule_batch.py`:** Không xuất checklist gắn `Related video` sau khi upload (do YouTube Data API v3 không hỗ trợ thiết lập `relatedVideo`), không lưu `subscriberCount` kênh và không nạp CSV Studio vào `data/dufkon.db`.

### 1.3 Bảng Đăng Ký Khoảng Trống Dữ Liệu (Data Gaps Register — Không Bịa Đặt Số Liệu)

Các chỉ số dưới đây **chưa tồn tại trong `d:\Youtube`** tại thời điểm `2026-12-15` và bắt buộc phải ghi nhận là khoảng trống dữ liệu thay vì suy đoán:

| Hạng mục thiếu dữ liệu | Hiện trạng xác thực trong `d:\Youtube` | Hành động bắt buộc để khép kín |
|---|---|---|
| **Tệp CSV từ YouTube Studio** | `0` file `.csv` trong toàn bộ `d:\Youtube`. | Xuất CSV từ **YouTube Studio → Analytics → Content → Shorts → Advanced mode** (theo `Content/video`) + **Audience → Geography**. |
| **Bảng SQLite `metric_snapshots`, `events`, `assets`** | Cả `3` bảng đều có **`0` dòng** trong `data/dufkon.db` (bảng `channels` vẫn ghi `mission_version: 2026-11-26.v1`). | Viết script nạp CSV Studio vào `metric_snapshots` tại các mốc `24h`, `7d`, `28d` và cập nhật `mission_version: 2026-12-11.v3`. |
| **Tổng `subscriberCount` sau `11/12/2026`** | Mốc `11/12` là `3` subscribers (`35` video, `~12.000` views); `PRODUCTION_LEDGER.json` không ghi `subscriberCount` tại `15/12` (`43` video, `17.475` views). | Chạy `python scripts/analytics_report.py` hoặc kiểm tra Studio Overview và ghi log hàng ngày. |
| **`Subscribers gained / lost` theo từng video** | YouTube Data API v3 `videos().list` không trả về số sub tăng/giảm theo video. | Lấy trực tiếp từ cột `Subscribers gained` / `Subscribers lost` trong CSV Studio Advanced Mode. |
| **`Engaged views (EV)` hậu `31/03/2025`** | Ledger chỉ lưu public `views` (tính cả lượt tự phát/lặp tức thì). | Xuất cột `Engaged views` trong Studio Advanced Mode để tính chuẩn `1.000 × sum(Subs gained) / sum(EV)`. |
| **`Shown in feed` & `Stayed to watch %`** | Không có trong API công khai. | Xuất từ Studio Shorts Analytics để phân tách lỗi bìa/1s đầu (`Stayed to watch`) khỏi lỗi giữa video. |
| **`Average View Duration (AVD)` & Điểm rơi tụt người xem** | Không có trong workspace. | Theo dõi tỷ lệ giữ chân từng giây trên các tập Top (`>= 600v`) vs. tập Đáy (`< 100v`). |
| **Tỷ trọng khán giả Mỹ (`US %`) & `Traffic source`** | Chưa đo được tỷ lệ EV từ Mỹ so với Anh/Canada/nước khác. | Xuất **Audience → Geography** cùng khung ngày để kiểm soát đúng tệp mục tiêu US `18–49`. |
| **CTR của `Related video`** | `0` Shorts đang gắn `Related video`. | Gắn thủ công trong Studio ngay khi `A1` → `B1` lên sóng và theo dõi lượt chuyển tiếp. |

---

## Phần II. Tổng Hợp Nghiên Cứu Ngoài Hệ Thống (External Evidence Grounding)

1. **Thay đổi cách đếm `Views` vs. `Engaged views` trên YouTube Shorts (31/03/2025):**
   - Theo thông báo chính thức của YouTube (*"A change to how we count views on Shorts"*, YouTube Help Community, 03/2025: `https://support.google.com/youtube/thread/333869549/a-change-to-how-we-count-views-on-shorts?hl=en`), từ `31/03/2025`, chỉ số `Views` hiển thị công khai đếm **mỗi lần video bắt đầu phát hoặc phát lại** (không cần ngưỡng thời gian tối thiểu), trong khi chỉ số tương tác thực chất cũ được đổi tên thành **`Engaged views` (EV)** trong Studio Advanced Mode. **Điều kiện bật kiếm tiền YPP và chia doanh thu quảng cáo Shorts tiếp tục dựa trên `Engaged views`, không dựa trên `Views` thô.**
   - Trong phễu phân tích chính thức (*"Understand YouTube Shorts analytics"*, YouTube Help: `https://support.google.com/youtube/answer/12942217?hl=en&co=YOUTUBE._YTVideoType%3Dshorts` và Creator Essentials: `https://www.creatoressentials.com/glossary/shorts-engaged-views/`), thuật toán đánh giá theo thứ tự: `Shown in feed` → `Stayed to watch` (tỷ lệ ở lại qua những giây đầu) → `Average view duration` / `Average % viewed` → tín hiệu hài lòng (thích, bình luận, chia sẻ, khảo sát).
   - *Hệ quả cho Dufkon:* `17.475` views hiện tại có thể chứa lượng lớn lượt phát 1–2 giây đầu trước khi bị quẹt qua; chỉ khi xuất được `EV` và `Stayed to watch %`, kênh mới biết được độ hấp dẫn thực sự.

2. **Kỷ luật giây đầu tiên & cấu trúc kể chuyện của YouTube Shorts Deep Dive:**
   - Trong bài phân tích chính thức cùng Trưởng nhóm sản phẩm Shorts Todd Sherman và nhà sáng tạo Jenny Hoyos (*"YouTube Shorts Deep Dive"*, YouTube Official Blog: `https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/`), YouTube nhấn mạnh: phải loại bỏ phần rào đón, đặt điểm neo thị giác và sự tò mò ngay trong **giây đầu tiên (0–1s)**, và đưa **kết quả/bằng chứng** trước phần giải thích dài dòng để giữ nhịp xem trọn vẹn.

3. **Chuẩn chuyển đổi Subscriber từ Shorts & Nguyên nhân "Nhiều View nhưng 0 Sub":**
   - Tổng hợp dữ liệu phân tích nhà sáng tạo 2025–2026 từ Retensis (*"YouTube Shorts Statistics 2026"*: `https://retensis.com/blog/youtube-shorts-statistics-2026`), OverSeerOS (*"YouTube Subscriber Conversion Rate"*: `https://www.overseeros.com/blog/youtube-subscriber-conversion-rate`), và Fluxnote (*"YouTube Shorts to Subscribers Strategy 2026"*: `https://fluxnote.io/guides/youtube-shorts-to-subscribers-strategy-2026`) cho thấy Shorts có tỷ lệ chuyển đổi trên mỗi 1.000 lượt xem thấp hơn đáng kể so với video dài (mặt bằng chung video dài/hỗn hợp đạt `~1,9` sub / `1.000` views theo OverSeerOS):
     - **Dưới chuẩn:** `< 0,3` sub / `1.000` views (`< 0,03%`) — trùng khớp với mức `~0,25` (`3` subs / `~12.000` views) ở mốc kiểm toán `11/12` của Dufkon.
     - **Mức lành mạnh của Shorts:** **`0,5 – 1,0` sub / `1.000` views** (`0,05% – 0,10%`).
     - **Mức xuất sắc của Shorts:** **`> 1,0 – 2,0+` subs / `1.000` views** (`> 0,10% – 0,20%+`).
   - Lý do tâm lý: Shorts là luồng lướt thụ động, người xem hiếm khi bấm vào trang kênh nếu video chỉ giải quyết xong một mẩu kiến thức rời rạc ("đố vui một lần rồi thôi"). Các lời xin đăng ký chung chung (*"Subscribe for more"*) gây phản xạ quẹt bỏ tức thì; ngược lại, **vòng lặp mở gắn với định dạng chuỗi thí nghiệm nhất quán** giúp người xem nhận ra lý do phải theo dõi tập sau.

4. **Liên kết `Related video` và giới hạn của YouTube Data API v3:**
   - Theo hướng dẫn chính thức (*"Add a related video to your Short"*, YouTube Help: `https://support.google.com/youtube/answer/14075157?hl=en` và *"YouTube Related Videos Traffic Guide"*, YouTube Official Blog: `https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/`), `Related video` (yêu cầu bật *Advanced Features*) đặt một liên kết bấm trực tiếp ngay dưới `@handle` trong trình phát Shorts di động, dẫn thẳng tới một Short khác, video dài hoặc livestream trên cùng kênh.
   - **Giới hạn kỹ thuật sống còn:** Theo Google Issue Tracker (`https://issuetracker.google.com/issues/590414025`), YouTube Data API v3 (`videos.insert` / `videos.update`) **chưa hỗ trợ** gán `relatedVideo` tự động qua code. Mọi chuỗi nối tập `A1 → B1 → A2` phải có bước gắn tay trong YouTube Studio sau khi `upload_video.py` đẩy video lên.

5. **Chính sách YPP "Inauthentic Content" (15/07/2025) & Nhãn Nội dung Tổng hợp:**
   - Từ `15/07/2025`, YouTube đổi tên chính sách *"repetitious content"* thành **"Inauthentic Content"** (*"Response to creator questions about YPP policies - July 2025"*, YouTube Help Community, 07/2025: `https://support.google.com/youtube/thread/356734251/response-to-creator-questions-about-ypp-policies-july-2025?hl=en`; *YouTube Channel Monetization Policies*: `https://support.google.com/youtube/answer/1311392?hl=en`). Nội dung dùng AI vẫn được bật kiếm tiền nếu có giá trị biên tập riêng biệt, nhưng **kênh sản xuất hàng loạt theo khuôn mẫu lặp lại, biến thể tối thiểu** (như `12` video `fallback-slop`, `10` video cây kim tốc độ ánh sáng và `3` cặp trùng đề tài local/GitHub của Dufkon) đối mặt nguy cơ bị từ chối khi xét duyệt ngưỡng YPP (`500` subs + `3M` valid Shorts views cho Fan Funding hoặc `1.000` subs + `10M` valid Shorts views / `4.000` giờ xem cho doanh thu quảng cáo, theo `https://support.google.com/youtube/answer/72851?hl=en`).
   - Về tính minh bạch AI (*"New disclosures and labels for generative AI content on YouTube"*: `https://support.google.com/youtube/thread/264550152/new-disclosures-and-labels-for-generative-ai-content-on-youtube?hl=en`), cần giữ `containsSyntheticMedia: true` đối với mô phỏng chân thực nhưng đồng thời dán nhãn chữ `"Simulation"` / `"Illustration"` trên khung hình để không làm xói mòn uy tín khoa học.

6. **Quy mô tệp khán giả khoa học Mỹ & Anh:**
   - **Pew Research Center (20/11/2025, `n = 5.511` người trưởng thành Mỹ):** **`84%` người lớn Mỹ** dùng YouTube (nền tảng số 1), đạt **`95%` ở nhóm 18–29 tuổi** và **`91%` ở nhóm 30–49 tuổi** (`https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/`), với `48%` truy cập hàng ngày (Pew 28/02/2025: `https://www.pewresearch.org/short-reads/2025/02/28/5-facts-about-americans-and-youtube/`).
   - **Pew Research Space Survey (07/2023, tr. 17):** **`47%`** người lớn Mỹ tham gia ít nhất một hoạt động liên quan đến vũ trụ trong 12 tháng qua và **`26%`** xem ảnh kính thiên văn không gian (`https://www.pewresearch.org/science/wp-content/uploads/sites/16/2023/07/PS_2023.07.20_Space_FINAL.pdf#page=17`).
   - **Ofcom Online Nations 2025 (05/2025, tr. 34):** YouTube tiếp cận **`94%` người lớn dùng Internet tại Anh** (`https://www.ofcom.org.uk/siteassets/resources/documents/research-and-data/online-research/online-nation/2025/online-nations-report-2025.pdf#page=34`), xác nhận hiệu quả dùng một pipeline tiếng Anh Mỹ thống nhất phục vụ Mỹ (chính) + Anh & Canada (đối chứng).

---

## Phần III. Đánh Giá Ngách Nội Dung, Hướng Tăng Trưởng & Giá Trị Cốt Lõi Cho Người Đăng Ký (R1)

### 3.1 So sánh 4 hướng đi chiến lược cho `@dufkon`

Để trả lời câu hỏi mở trong yêu cầu gốc (*giữ chặt ngách `Dufkon Space Lab` hiện tại hay mở rộng sang các hướng lân cận*), bảng dưới đây đối chiếu trực diện 4 phương án dựa trên dữ liệu thực địa `d:\Youtube` và bằng chứng thị trường:

| Tiêu chí đánh giá | Hướng 1: **Pure `Dufkon Space Lab`** *(Định hướng `2026-12-11.v3`)* | Hướng 2: **Comparative Extreme Lab** *(Space Lab + Thí nghiệm Trái Đất cực hạn)* | Hướng 3: **Đa trụ cột cũ** *(`extreme_science` + `ancient_history_mythology`)* | Hướng 4: **Cầu nối Shorts → Long-Form / Chuỗi Lab** *(Phát triển từ Hướng 1/2)* |
|---|---|---|---|---|
| **Mô tả phạm vi** | Đưa 8 vật dụng quen thuộc (`hammer`, `feather`, `mic`, `thermometer`, `pressure gauge`, `compass`, `flashlight`, `probe`) ra các thiên thể, dùng Trái Đất làm đối chứng (`25–35s`, Type A/B). | Giữ phương pháp thử nghiệm vật dụng/cảm biến nhưng cho phép đối chiếu cả môi trường cực hạn trên Trái Đất (rãnh Mariana `1.086 bar`, lồng Faraday sét đánh, áp suất lò hơi, buồng chân không). | Duy trì song song giả định thảm họa (`batch_*`) và tái dựng lịch sử cổ đại (`hist_*` — hiện chiếm `18/32` slot chờ phát). | Shorts 30s đóng vai trò phễu đỉnh ("Đoán → Xem chứng cứ") nối qua `Related video` sang tập Shorts kế tiếp hoặc video dài `3–8 phút` ("Season 1 Complete Lab Breakdown"). |
| **(a) Tính nhất quán thuật toán** | **Rất cao (9,5/10).** Một tệp khán giả duy nhất: người Mỹ `18–49` thích câu đố vật lý không gian; `category_id: "28"` đồng nhất. | **Cao (8,5/10)** nếu khóa chặt *một phương pháp luận* (vẫn là dụng cụ đo + Trái Đất đối chứng), vì top view hiện tại của kênh có `batch_39` Mariana Trench (`1.003v`) và `GbNgOQBAqpY` (`1.046v`). | **Thấp / Gãy vỡ (2/10).** Minh chứng sống: `hist_01` tụt còn `139v / 0 likes` ngay khi phát sau `42` video khoa học; trộn `category 27` & `28` làm thuật toán phân phối nhiễu. | **Rất cao (9/10).** Chuỗi `Related video` kéo thời gian phiên xem (*session duration*), tín hiệu mạnh nhất thúc đẩy thuật toán đề xuất quay lại kênh. |
| **(b) Lý do đáng xem (Worth Watching)** | Rõ ràng ngay giây đầu: thấy búa/lông vũ/mic/áp kế quen thuộc đặt trong bối cảnh sao Hỏa, Mặt Trăng, sao Kim + bằng chứng NASA thật. | Mạnh về biên độ bất ngờ: rãnh Mariana (`1.003v`) hay sét đánh lồng Faraday gần gũi hơn với trải nghiệm hàng ngày, dễ mở rộng đề tài sau tập 20+. | Bị loãng giữa "giả sử thảm họa CGI" và "mặt thật Cleopatra/Gladiator", dễ bị gắn mác kênh AI tổng hợp tạp nham. | Tăng độ sâu cho khán giả muốn xem cách tính toán chi tiết, toàn bộ dữ liệu NASA hoặc chuỗi thí nghiệm liền mạch không bị cắt 30s. |
| **(c) Giá trị dài hạn khi Subscribe** | **Sắc nét nhất:** *"Theo dõi bộ dụng cụ di động du hành qua các thế giới"*. Người xem biết chính xác tập sau chiếc mic/áp kế sẽ đi đâu. | **Tốt khi đã có thương hiệu Lab**, nhưng giai đoạn 0→1 dễ bị nhầm với kênh khoa học đại cương giống hàng trăm đối thủ. | **Gần như bằng 0:** Người thích sử học không muốn xem hố đen; người mê vật lý quẹt bỏ video La Mã. | **Cao nhất ở tầng giữ chân dài hạn:** Chuyển người xem vãng lai thành người hâm mộ trung thành (`returning viewers`) và cộng thêm Watch Hours cho YPP. |
| **(d) Lợi thế bằng chứng & nguồn NASA** | **Cực mạnh:** Kho lưu trữ Apollo, Perseverance, Cassini, LRO miễn phí bản quyền (`public domain`) rất dễ kiểm chứng và tạo khác biệt với *What If* thuần CGI. | Tốt nhưng đòi hỏi thêm nguồn NOAA/USGS/phòng thí nghiệm vật lý và lọc kỹ để tránh lặp lại lỗi B-roll bàn giấy của `fetch_media.py`. | **Yếu & rủi ro bản quyền:** Nguồn Wikimedia cho `hist_*` dính lỗi ảnh sai ngữ cảnh (`Broken_Hearts_of_Hollywood.jpg`) và dễ đụng bản quyền ảnh bảo tàng. | Tận dụng lại toàn bộ tài nguyên NASA, đồ họa và câu chuyện đã kiểm chứng từ 4–6 Shorts để dựng video tổng hợp chi phí biên thấp. |
| **(e) Rủi ro chính** | Sau 24–36 tập quanh Hệ Mặt Trời, đề tài vật dụng thuần túy có thể bị thu hẹp nếu không mở rộng sang ngoại hành tinh/cực hạn Trái Đất. | Nếu nới lỏng quy chuẩn vật dụng đo, dễ trượt lại về dạng *"What If thảm họa chung chung"* như `batch_08`–`batch_14`. | **Nguy cơ chết kênh & trượt YPP `Inauthentic Content`** do `18` `hist_*` và `8+` cụm trùng lặp. | Sản xuất video dài tốn nhân lực hơn; nếu chưa tối ưu `Stayed to watch` ở Shorts, video dài ít có lưu lượng đổ vào. |

### 3.2 Phán quyết chiến lược ưu tiên cho `@dufkon`

- **Giai đoạn 1 (Ngày 1–30 — Bắt buộc tập trung 100% vào Hướng 1: `Pure Dufkon Space Lab`):** Khóa chặt danh tính kênh quanh **`12` tập `A1`–`B6`** sử dụng đúng bộ 8 vật dụng và tư liệu NASA thật. Giai đoạn kênh còn `3` subscribers cần độ nét tối đa để thuật toán YouTube định vị đúng cụm người xem Mỹ `18–49` thích câu đố khoa học có bằng chứng, thay vì cố ôm nhiều chủ đề.
- **Giai đoạn 2 (Từ Ngày 31+ sau khi đạt ngưỡng kiểm chứng — Mở rộng có điều kiện sang Hướng 2 & Hướng 4):**
  - *Hướng 2 (`Comparative Extreme Lab`):* Chỉ mở thêm các tập cực hạn Trái Đất (như rãnh Mariana `1.086 bar` hoặc sét đánh) **dưới dạng tập đối chứng gắn chung một dụng cụ đo** với tập không gian (ví dụ: dùng cùng một chiếc *pressure gauge* đo đáy Mariana `1.086 bar` rồi mang sang bề mặt sao Kim `93 bar` hoặc lõi sao Mộc).
  - *Hướng 4 (`Shorts-to-Long-Form Bridge`):* Sau khi hoàn tất `6` hoặc `12` tập đầu, ghép thành video tổng hợp 4–6 phút (`"We Tested 6 Everyday Objects Across the Solar System — Full Lab Breakdown"`) và dùng `Related video` dưới mỗi Short để gom người xem về danh sách phát/video tổng hợp.
- **Loại bỏ dứt khoát Hướng 3 (`ancient_history_mythology`) khỏi `@dufkon`:** Lịch sử cổ đại là một ngách tốt (minh chứng qua case `858K` views trong `winning_teardowns.jsonl`), nhưng **tuyệt đối không thể sống chung trên cùng một kênh với thí nghiệm vật lý NASA**. Nếu muốn làm lịch sử cổ đại, phải tách sang một kênh độc lập sau này, không để `18` video `hist_*` tiếp tục làm nhiễu hồ sơ khán giả của `@dufkon`.

### 3.3 Định nghĩa Giá trị Cốt Lõi: Vì sao đáng xem & Vì sao đáng Subscribe

- **(a) Vì sao mỗi Short của `Dufkon` đáng xem ngay (`Worth Watching` — giải quyết trong 30 giây):**
  1. **Đặt cược nhận thức tức thì (Instant Cognitive Stake):** Thay vì mở đầu bằng lý thuyết hàn lâm trừu tượng, mỗi video đưa ra một vật dụng quen thuộc mà bộ não người xem tưởng mình đã hiểu rõ (`hammer`, `microphone`, `compass`, `bathroom scale`) đặt vào một điều kiện cực đoan, buộc người xem tự đoán kết quả trong `0–3s`.
  2. **Bằng chứng thật đi trước lời giải (Evidence-First Payoff):** Khán giả không phải nghe AI đọc lại Wikipedia; họ *nghe* gió sao Hỏa từ micro thật của tàu Perseverance, *thấy* vạch đóng băng cùng khung hình của búa và lông vũ Apollo 15, và thấy con số đo song song bằng đơn vị Mỹ (`psi`, `°F`, `lbs`) trước khi cơ chế vật lý được giải thích ngắn gọn.
  3. **Tôn trọng 30 giây của người xem (Zero-Fluff Pacing):** Không chào hỏi dài dòng, không B-roll người ngồi bàn giấy vô nghĩa, không cắt cụt tiêu đề, không lỗi vật lý ngây ngô (`gasoline` trên Titan hay vật có khối lượng đạt `100% c`).

- **(b) Đăng ký kênh `Dufkon` mang lại giá trị dài hạn gì (`Ongoing Subscriber Value` — lý do giữ chân sau 30 giây):**
  1. **"Bộ Thí Nghiệm Di Động Xuyên Hệ Mặt Trời" (Serialized Experiment Kit):** Người xem không đăng ký vì "thêm một video fact ngẫu nhiên", mà để theo dõi **cùng một bộ dụng cụ quen thuộc** đi qua các thế giới ngày càng khắc nghiệt hơn (*chiếc micro vừa nghe tiếng gió sao Hỏa ở `B1` sẽ mang lên Mặt Trăng ở `A2`; chiếc áp kế chịu `93×` áp suất Trái Đất trên sao Kim ở `B5` sẽ đối chứng với đáy đại dương/sao Mộc*).
  2. **Trò chơi tự kiểm chứng trực giác khoa học (Recurring Prediction Benchmark):** Người xem quay lại từng tập mới (`Type A`) để thử xem trực giác Trái Đất của mình đoán đúng hay sai bao nhiêu lần khi bước ra ngoài khí quyển.
  3. **Chuỗi xem liền mạch có kiểm chứng nguồn NASA (`A1 → B1 → A2` & Lab Breakdown):** Đăng ký kết hợp playlist `Dufkon Space Lab` và nút `Related video` mở ra một thư viện thí nghiệm liên hoàn, không trùng lặp và có thể tin cậy tuyệt đối cho người yêu khoa học Mỹ `18–49`.

---

## Phần IV. Tranh Biện Đa Chiều Trên 5 Trục Chiến Lược Cốt Lõi (R2)

Dưới đây là phần tranh biện sòng phẳng giữa các lập trường đối nghịch trên cả **5 trục quyết định** mà `Dufkon` phải giải quyết ngay, kèm bảng đánh đổi và quy tắc phân thắng thua bằng số liệu YouTube Studio trong `7–28` ngày.

---

### Trục 1: Ranh giới ngách nội dung — *Pure `Dufkon Space Lab`* vs. *Expanded Extreme Lab (Không gian + Trái Đất cực hạn)* vs. *Đa trụ cột (`Space + Ancient History`)*

- **Các lập trường cạnh tranh:**
  - **Phe A (Thuần túy `Pure Space Lab`):** Giới hạn `100%` tập mới vào vật dụng đời thường trên các thiên thể ngoài Trái Đất (`A1`–`B6`).
  - **Phe B (Mở rộng có kiểm soát `Comparative Extreme Lab`):** Cho phép xen kẽ thí nghiệm vật dụng trên Trái Đất cực hạn (đáy Mariana `1.086 bar`, sét đánh lồng Faraday, buồng chân không NASA) ngay cạnh các hành tinh.
  - **Phe C (Giữ song song `Space + Ancient History`):** Tận dụng cả ngách lịch sử cổ đại (`hist_*`) vì tổng thị trường ngách lịch sử lớn và đã có sẵn kịch bản.
- **Lập luận ủng hộ:**
  - *Ủng hộ Phe A:* Tạo bản sắc một câu duy nhất (*"Ordinary objects on extraordinary worlds"*). Với kênh chỉ có `3` subscribers (mốc `11/12`), thuật toán YouTube cần chuỗi tín hiệu đồng nhất tuyệt đối để nhận diện cụm khán giả Mỹ `18–49` mê vũ trụ (`47%` người lớn Mỹ tương tác với chủ đề không gian theo Pew 2023).
  - *Ủng hộ Phe B:* Dữ liệu `PUBLIC_LIVE` cho thấy trong `5` video trên `1.000` views của Dufkon, có tới **`2` video thuộc về đáy rãnh Mariana** (`GbNgOQBAqpY` `1.046v`, `9CSMUKjAigI` `1.003v`). Bổ sung Trái Đất cực hạn giúp tăng nguồn video/thí nghiệm thật và giữ được cầu nối quen thuộc cho người xem phổ thông.
  - *Ủng hộ Phe C:* Cho rằng giữ nhiều trụ cột giúp giảm rủi ro cạn đề tài và tận dụng `18` video `hist_*` đã sản xuất xong.
- **Phản biện & Rủi ro thất bại:**
  - *Rủi ro Phe A:* Có thể chạm trần tốc độ mở rộng đề tài sau ~30–40 tập quanh các hành tinh/mặt trăng quen thuộc nếu không mở rộng sang ngoại hành tinh hoặc phòng lab Trái Đất.
  - *Rủi ro Phe B:* Nếu mở quá sớm khi chưa có tệp subscriber lõi từ `Space Lab`, khán giả dễ lẫn kênh với hàng trăm kênh *"What If"* chung chung (`batch_09` sét đánh máy bay chỉ đạt `18` views; `batch_01` Mariana đạt `40` views).
  - *Rủi ro Phe C (Thất bại đã xảy ra):* `hist_01_cleopatra_real_face` tụt thảm hại xuống `139` views và **`0` likes** ngay khi phát sau `42` video khoa học. Hai tệp khán giả (`category 27` vs `28`) triệt tiêu tỷ lệ `Stayed to watch` của nhau và phá hủy lý do bấm Subscribe.

| Phương án Trục 1 | Độ nét định vị Sub | Hiệu suất thuật toán 0→1K sub | Nguồn tư liệu thật | Nguy cơ trượt mục tiêu |
|---|---|---|---|---|
| **Phe A: Pure `Space Lab`** | Rất cao | Tối ưu nhất | NASA Public Domain cực dồi dào | Hẹp dần sau ~35 tập |
| **Phe B: `Extreme Lab` (Space + Earth)** | Trung bình–Khá | Tốt nếu giữ chặt bộ dụng cụ | NASA + NOAA/USGS | Dễ trượt về What-If tạp nham |
| **Phe C: `Space + Ancient History`** | Vỡ nát | Kém (`hist_01`: `139v/0l`) | Lỗi Wikimedia (`Broken_Hearts`) | Tự hủy tỷ lệ `Returning viewers` |

- **Quy tắc quyết định kiểm chứng trong `7–28` ngày (Studio Decision Rule):**
  - Chạy **Phe A thuần túy** cho `12` tập `A1`–`B6`. Đo tại ngày `28`: nếu `Pure Space Lab` đạt tỷ lệ chuyển đổi gộp **`>= 0,8` sub / `1.000 EV`** và **`>= 4` tập có `Subscribers gained > 0`** trong khi tỷ trọng khán giả Mỹ (`US EV %`) ổn định hoặc tăng, **giữ nguyên Phe A** thêm `12` tập nữa trước khi mở thí điểm `2` tập đối chứng Mariana/Trái Đất cực hạn theo kiểu Phe B. Nếu `12` tập Space Lab đạt `EV` tốt nhưng `< 2` tập có `Subs gained > 0` sau khi đã tối ưu CTA, chuyển sang thử nghiệm Phe B (`3` cặp đối chứng Trái Đất–Hành tinh) ở tháng thứ 2. **Loại bỏ vĩnh viễn Phe C khỏi `@dufkon`.**

---

### Trục 2: Xử lý khủng hoảng hàng đợi `16` ngày (`32` video chờ phát đến `31/12/2026`)

- **Các lập trường cạnh tranh:**
  - **Phe A (Tuân thủ cứng Option B — Để trôi hết `32` video cũ đến `31/12`):** Không chạm vào bất kỳ video nào đã lên lịch trên YouTube Studio, chờ sang `01/01/2027` mới phát `Space Lab`.
  - **Phe B (Thanh lọc có chọn lọc & Phát `Space Lab` ngay — Cần sự phê duyệt của người dùng theo `GEMINI.md` §4.1):** Xin phép chủ kênh gỡ/chuyển `Unlisted` hoặc thay thế nhóm video độc hại nhất trong hàng đợi (`3` cặp trùng đề tài local vs. GitHub runner `hist_09/10/12`, `4` cặp đụng độ `yt_remote_*` ngày `19–22/12`, biến thể kim thứ `10` `batch_62`, và xem xét cô lập `18` `hist_*`) hoặc dùng `--force-produce` để chen/đẩy `Space Lab` lên sóng ngay lập tức.
- **Lập luận ủng hộ:**
  - *Ủng hộ Phe A:* Tránh xóa/hủy lịch tự động (tuân thủ nguyên tắc an toàn `GEMINI.md` §4.1), không lãng phí công sức `32` video đã upload, giữ nhịp phát `2` video/ngày liên tục.
  - *Ủng hộ Phe B:* Nếu giữ nguyên Phe A, kênh `@dufkon` sẽ mất trắng **16 ngày liên tiếp cuối năm** để phát **`18` video lịch sử cổ đại (`56,25%` hàng đợi)**, **`3` cặp trùng đề tài phát cách nhau 7–17 giờ** (`hist_09`, `hist_10`, `hist_12` — tuy khác `render_hash`/`script_hash` và dung lượng thực tế trong `qc_report.json`, nhưng Ledger ghi trùng `mp4_size_mb` `42,95` / `34,95` / `49,35` MB do `*_local/upload_receipt.json` thiếu hậu tố `_local`), và **`4` ngày đụng hàng `yt_remote_*`** (`19–22/12`). Điều này vừa gây sốc thuật toán khiến người xem mới rời bỏ kênh (như `hist_01` vừa chứng minh), vừa phơi bày kênh trước án phạt **"Inauthentic Content"** của YPP (`07/2025`), vừa khiến chiến lược `Dufkon Space Lab` bị "đóng băng" dù đã viết xong từ `11/12`.
- **Phản biện & Rủi ro thất bại:**
  - *Rủi ro Phe A:* Đánh mất 2 tuần vàng mùa nghỉ lễ Mỹ, làm tệp khán giả trên kênh biến thành tệp lịch sử cổ đại thay vì khoa học không gian trước khi tập `A1` kịp lên sóng.
  - *Rủi ro Phe B:* Thao tác xóa/đổi lịch hàng loạt mà không thông qua chủ kênh vi phạm trực diện `GEMINI.md` §4.1 (*"Không tự ý xóa hay gỡ lịch các video đã lên lịch sẵn trên YouTube trừ khi người dùng yêu cầu trực tiếp"*). Ngoài ra, xóa quá nhiều video đã lên lịch có thể làm hụt nhịp đăng nếu `A1`–`B6` chưa sản xuất kịp.

| Phương án Trục 2 | Rủi ro vi phạm `GEMINI.md` | Nguy cơ dính lỗi YPP trùng lặp | Thời điểm `Space Lab A1` lên sóng | Độ sạch dữ liệu Studio 28 ngày |
|---|---|---|---|---|
| **Phe A: Giữ nguyên toàn bộ `32` slot cũ** | Bằng `0` | **Rất cao** (`3` cặp trùng đề tài local/runner + `4` cặp `yt_remote`) | Sau `31/12/2026` (trễ `16` ngày) | Bị nhiễu nặng bởi `18` `hist_*` |
| **Phe B: Trình người dùng phê duyệt lọc trùng + chen `Space Lab` ngay** | Bằng `0` nếu **chờ người dùng duyệt** | **Giảm > 85%** (dọn sạch `7–8` cụm trùng) | **Trong 24–48 giờ** | Sạch sẽ, đo được `Space Lab` ngay |

- **Quy tắc quyết định kiểm chứng trong `7–28` ngày (Studio Decision Rule):**
  - *Hành động đề xuất:* Tổng hợp danh sách **`10`–`12` slot trùng lặp nghiêm trọng** (`hist_09_local`, `hist_10_local`, `hist_12_local`, `4` slot `yt_remote_*` đụng `19–22/12`, `batch_62` kim tốc độ ánh sáng, và tùy chọn hoãn/chuyển `Private` nhóm `hist_*`) để **trình người dùng phê duyệt thủ công** theo `GEMINI.md` §4.1 trước khi thực thi. Nếu được duyệt dọn nhóm trùng lặp + dùng slot trống cho `A1`–`B6`, so sánh `Stayed to watch %` và `Subs / 1.000 EV` của `6` tập `Space Lab` đầu tiên (`7d`) với nhóm `extreme_science` cùng tuần. Nếu tỷ lệ hoàn thành & `Stayed to watch` của `Space Lab` cao hơn rõ rệt (`>= +5` điểm phần trăm) hoặc có tập `Subs gained > 0`, trình người dùng phương án thanh lý nốt phần `hist_*` còn lại trước `25/12`.

---

### Trục 3: Cơ chế kêu gọi Subscribe trong Shorts `25–35s` — *CTA trực diện (Lời + Hình)* vs. *Vòng lặp mở neo giá trị (Không xin xỏ)* vs. *Không CTA (Chỉ tối ưu Loop)*

- **Các lập trường cạnh tranh:**
  - **Phe A (CTA trực diện — Lời nói + Hình ảnh cuối video):** Nói thẳng từ `"Subscribe"` kèm đồ họa nút đăng ký/thẻ tập tiếp theo trong `3–5s` cuối (`25–30s`).
  - **Phe B (Vòng lặp mở neo giá trị — Value-Anchored Open Loop):** Không dùng từ ngữ van nài (`"Please subscribe to support"`), mà gắn chặt hành động đăng ký/theo dõi với **lợi ích cụ thể ở tập sau** (*"Now we're taking that exact microphone to the Moon — subscribe so you don't miss what it picks up"* hoặc dẫn trực tiếp vào `Related video`).
  - **Phe C (Zero-CTA Pure Loop):** Tuyệt đối không nhắc Subscribe ở cuối để ép câu kết quay vòng liền mạch về giây `0`, tối đa hóa `Average % Viewed > 100%`.
- **Lập luận ủng hộ:**
  - *Ủng hộ Phe A:* Nhắc người xem bấm nút là cần thiết vì trên Shorts di động, bộ não đang ở chế độ lướt tự động. Workspace chứng minh việc **không có CTA (`0/43` live Shorts nói subscribe)** cộng với `40/68` câu mồi bình luận sáo rỗng dẫn tới thảm cảnh `3` subscribers trên `~12.000` views.
  - *Ủng hộ Phe B:* Dữ liệu ngành Shorts 2025–2026 (Fluxnote, OverSeerOS) chỉ ra lời kêu gọi trần trụi làm tăng tỷ lệ quẹt bỏ ở `3` giây cuối (làm sụt `AVD`), trong khi CTA neo giá trị giải thích **đăng ký thì được xem thí nghiệm gì tiếp theo**, đánh trúng động cơ tò mò.
  - *Ủng hộ Phe C:* Giữ `AVD` và `Replays` cao nhất nhằm đẩy `Shown in feed` bùng nổ; kỳ vọng thuật toán phân phối rộng sẽ tự mang lại sub thụ động.
- **Phản biện & Rủi ro thất bại:**
  - *Rủi ro Phe A:* Nếu CTA dài dòng, giả tạo hoặc chen vào khi chưa giải xong đáp án, người xem quẹt bỏ ngay trước `25s`, làm rớt `Average % Viewed` và khóa phân phối feed.
  - *Rủi ro Phe B:* Nếu hẹn tập tiếp theo (`"Next, watch..."`) nhưng tập đó chưa lên lịch hoặc quên gắn `Related video`, khán giả bấm vào trang kênh không thấy video đó → mất niềm tin ngay lập tức (*vi phạm Chốt chặn 6 trong `GEMINI.md`*).
  - *Rủi ro Phe C:* Dufkon đã vô tình chạy gần giống kịch bản "không lời kêu gọi subscribe" suốt `43` video (`0/43` spoken subscribe CTA) — và kết quả là **`~0,25` sub / `1.000` views** (`3` subs / `12.000` views), chứng minh **chỉ có lượt xem thụ động hoàn toàn không đủ chuyển đổi thành subscriber** ở kênh mới.

| Phương án Trục 3 | Tác động lên `AVD` & Loop | Tác động lên `Subs / 1.000 EV` | Rủi ro phản tác dụng | Điều kiện bắt buộc |
|---|---|---|---|---|
| **Phe A: CTA trực diện cứng** | Nguy cơ tụt `2–4s` cuối | Trung bình (dễ bị lờ đi) | Nghe giống xin xỏ | Phải rất ngắn (`<= 2s`) |
| **Phe B: CTA neo giá trị + Vòng lặp mở** | Bảo toàn `AVD`, kích thích bấm `Related video` | **Cao nhất** (rõ giá trị nhận lại) | Mất uy tín nếu tập hứa chưa tồn tại | Tập kế tiếp phải có lịch / `Related video` |
| **Phe C: Không CTA** | Tốt cho replay | **Thấp nhất** (đã thất bại trên `43` Shorts) | "Có view không có sub" | Chỉ hợp kênh lớn đã có thương hiệu |

- **Quy tắc quyết định kiểm chứng trong `7–28` ngày (Studio Decision Rule):**
  - Chạy thử nghiệm đối đầu trực tiếp trong `12` tập `Space Lab`:
    - **Nhóm Test 1 (`4` tập đầu, ví dụ `A1`, `B1`, `A2`, `B2`):** Dùng **Phe B (Value-Anchored Open Loop + `Related video`)** với cụm CTA đúng `3–4` giây cuối.
    - **Nhóm Test 2 (`4` tập giữa hoặc cặp song song):** So sánh phiên bản **nhắc chữ `Subscribe` trong câu mở vòng lặp** vs. **chỉ đẩy sang `Related video` + nhãn trên màn hình `Follow next test ↓`**.
  - **Tiêu chí thắng tại ngày 14 (`7d` đủ tuổi):** Nếu Phe B không làm tụt điểm rơi giữ chân ở `3s` cuối quá `5%` so với mốc giải xong đáp án (`~23s`) VÀ đạt **`>= 0,7` sub / `1.000 EV`** (gấp ~3 lần nền `11/12`), khóa Phe B làm chuẩn cho `qc_gate.py`.

---

### Trục 4: Tần suất & Cấu trúc định dạng — *2 Shorts/ngày tự động (`14/tuần`)* vs. *`3` Shorts/tuần chọn lọc (`Space Lab Pilot`)* vs. *Hybrid Shorts + Long-Form / Playlist*

- **Các lập trường cạnh tranh:**
  - **Phe A (`2` Shorts/ngày tự động = `14/tuần`, cấu hình `channel_policy.json` hiện tại):** Tận dụng tối đa lịch `02:00` và `19:00 +07:00` để lấy số lượng bù xác suất trúng thuật toán.
  - **Phe B (`3` Shorts/tuần chọn lọc tại `18:00 America/New_York` theo `channel_mission.yaml`):** Giảm sản lượng xuống `3` tập/tuần để kiểm chứng thủ công từng khung hình NASA, âm thanh và câu chữ trước khi scale.
  - **Phe C (`Hybrid`: `3–5` Shorts/tuần + `1` video tổng hợp `3–6` phút mỗi 2–4 tuần):** Dùng Shorts làm phễu khám phá và video tổng hợp làm đích đến của `Related video` & Playlist.
- **Lập luận ủng hộ:**
  - *Ủng hộ Phe A:* Nhịp `2/ngày` đã đưa kênh từ `0` lên `75` video và tạo ra `16` video đạt `636–1.217` views chỉ trong chưa đầy 3 tuần; càng nhiều vé số trong feed càng dễ gặp video bùng nổ.
  - *Ủng hộ Phe B:* Chính `channel_mission.yaml` (`2026-12-11.v3`) và `GEMINI.md` §2 đã ghi rõ nguyên tắc sống còn: **"Không tăng tần suất đăng vượt mức hiện tại khi chưa chứng minh được nhiều tập cùng mang về người đăng ký"**. Nhịp `2/ngày` chạy tự động trước đó đã đẩy ra `12` video `fallback-slop`, `13` tiêu đề cắt cụt và `8+` cụm trùng lặp. Với `incremental_cash_cap_vnd_per_month: 0`, dồn công sức vào `3` tập cực sạch mỗi tuần (`18:00` giờ New York = `06:00 +07:00` sáng hôm sau, khớp giờ tan làm tại Mỹ) sẽ tăng chất lượng `Stayed to watch` và `Subs / 1.000 EV`.
  - *Ủng hộ Phe C:* Shorts khó giữ chân người đăng ký trung thành nếu thiếu điểm neo dài hơn `35s`; video tổng hợp 6–12 thí nghiệm (`3–6 phút`) giúp tăng Watch Hours cho mục tiêu `4.000` giờ YPP và biến người xem Shorts thành người xem kênh thực thụ.
- **Phản biện & Rủi ro thất bại:**
  - *Rủi ro Phe A:* Tái phát sản xuất rác hàng loạt, làm cạn đề tài nhanh (`10` video cây kim trong 2 tuần) và tăng nguy cơ trượt YPP `Inauthentic Content`.
  - *Rủi ro Phe B:* Nếu thuật toán cần dữ liệu mẫu lớn hơn, `3` tập/tuần có thể mất `4` tuần mới thu đủ `12` điểm dữ liệu (`A1`–`B6`).
  - *Rủi ro Phe C:* Kéo giãn sức sản xuất trong khi `d:\Youtube` đang ưu tiên pipeline 9:16; nếu làm video dài cẩu thả trước khi Shorts ổn định sẽ không có traffic mồi.

| Phương án Trục 4 | Kiểm soát chất lượng hình ảnh/vật lý | Khả năng gom tệp Mỹ `18–49` | Rủi ro vi phạm YPP | Tiến độ thu thập dữ liệu `7d` |
|---|---|---|---|---|
| **Phe A: `14` Shorts/tuần (tự động)** | Thấp (dễ lọt lỗi `fetch_media`) | Trung bình (giờ `02:00 +07:00` = `14:00 EST`) | **Cao** (nguy cơ lặp template) | Nhanh nhất về lượng |
| **Phe B: `3` Shorts/tuần (Space Lab Pilot)** | **Rất cao** (kiểm chứng tay + `qc_gate`) | **Cao** (căn đúng `18:00 EST` tối Mỹ) | **Rất thấp** | Đủ `4` cặp A/B sau ~`19–28` ngày |
| **Phe C: Hybrid (`3–5` Shorts + `1` Long/tháng)** | Cao nếu tái sử dụng cảnh Shorts chuẩn | **Rất cao** (tạo session duration dài) | **Thấp** (tăng giá trị biên tập gốc) | Chậm hơn ở tuần 1–2, bền từ tuần 4 |

- **Quy tắc quyết định kiểm chứng trong `7–28` ngày (Studio Decision Rule):**
  - Áp dụng **Phe B (`3` tập/tuần `Space Lab` vào `18:00 America/New_York`, tức cập nhật `config/channel_policy.json` `daily_slots` từ `["02:00", "19:00"]` sang khung `["06:00"]` `+07:00` cho 3 ngày thử nghiệm/tuần)** trong `28` ngày đầu. Tuyệt đối **không mở lại `2/ngày`** cho đến khi đạt đủ cả 3 điều kiện cổng mở rộng: (1) có ít nhất `4` tập `Type A` và `4` tập `Type B` đủ `>= 7` ngày tuổi, (2) ít nhất `3` tập độc lập có `Subscribers gained > 0`, và (3) tỷ lệ gộp `Subs / 1.000 EV >= 0,7` (sau khi loại bỏ 1 tập outlier cao nhất mỗi nhóm mà thứ hạng vẫn giữ nguyên). Khi đạt cổng, nâng lên `5–7` Shorts/tuần và xuất bản tập tổng hợp đầu tiên theo Phe C (`6` thí nghiệm đầu tiên ghép thành video `16:9` `4–5` phút gắn `Related video`).

---

### Trục 5: Độ tin cậy hình ảnh & Persona — *MC AI chia màn hình (`Andrew` + `Ava`)* vs. *Bằng chứng NASA / Dụng cụ đo làm trung tâm (+ nhãn `Simulation`)*

- **Các lập trường cạnh tranh:**
  - **Phe A (Giữ MC AI chia màn hình `split`/`hybrid` `60%` trọng số như `channel_policy.json`):** `assemble_short.py` tiếp tục chèn clip MC AI (`assets/presenters/pool/`) ở phía dưới (`700px`) hoặc xen kẽ.
  - **Phe B (Evidence-First — Toàn màn hình bằng chứng NASA/dụng cụ đo, tối giản hoặc bỏ MC AI không khớp khẩu hình, bắt buộc dán nhãn `Simulation`):** Dành `100%` không gian `1080×1920` cho vật dụng đối chứng, biểu đồ đo lường, sóng âm thanh và tư liệu NASA gốc; chỉ giữ giọng đọc `Andrew` (`+6%`) sạch sẽ.
- **Lập luận ủng hộ:**
  - *Ủng hộ Phe A:* Thống kê thô trên `43` video `PUBLIC_LIVE` cho thấy nhóm `hybrid` (`n=8`, `median = 301,5` views) và `split` (`n=2`, `median = 557,0` views) có trung vị cao hơn `fullscreen` (`n=21`, `median = 181,0` views). Sự hiện diện của khuôn mặt người tạo cảm giác "có người dẫn chương trình" quen thuộc.
  - *Ủng hộ Phe B:* Các clip MC AI trong `assemble_short.py` hiện đang chạy **`-stream_loop -1` không khớp khẩu hình (zero lip-sync)** với giọng Edge-TTS! Với khán giả Mỹ `18–49` vốn nhạy cảm với nội dung AI ("AI slop") khi xem chủ đề khoa học, một khuôn mặt AI nhép miệng sai nhịp trong lúc giải thích dữ liệu NASA sẽ phá hủy độ tin cậy chuyên môn (*"Nếu MC là giả, số liệu NASA có thật không?"*). Hơn nữa, `split` ngốn mất `700px` chiều cao (`36,5%` màn hình) khiến đồ họa hai áp kế hoặc điểm chạm búa-lông vũ bị thu nhỏ khó đọc trên điện thoại.
- **Phản biện & Rủi ro thất bại:**
  - *Rủi ro Phe A:* Khán giả Mỹ nhận ra avatar AI lặp lại và không khớp miệng, để lại ấn tượng kênh spam AI; diện tích `1220px` trên cùng quá chật cho so sánh `Earth vs. Moon/Venus` song song.
  - *Rủi ro Phe B:* Nếu `fetch_media.py` tiếp tục kéo nhầm ảnh/video (như bàn làm việc KSC ở `batch_19`) mà không có MC gánh khung hình, video `fullscreen` biến thành slideshow ảnh rời rạc (`median = 181` trước đây).

| Phương án Trục 5 | Diện tích hiển thị bằng chứng khoa học | Niềm tin người xem Mỹ `18–49` | Rủi ro "Uncanny Valley" / AI Slop | Chi phí kiểm soát kỹ thuật |
|---|---|---|---|---|
| **Phe A: MC AI `split`/`hybrid` không lip-sync** | Hẹp (`1220px` ở mode `split`) | Trung bình–Thấp nếu lộ miệng lệch | **Cao** (`-stream_loop` lặp vô tận) | Thấp (đã có sẵn) |
| **Phe B: Evidence-First (`100%` màn hình) + Nhãn `Simulation`** | **Tối đa (`1920px`)** cho dual-gauge/vạch chạm | **Cao nhất** (tôn trọng tư liệu NASA & đồ họa) | **Gần như bằng 0** | Trung bình (phải sửa `fetch_media.py` + thêm lớp overlay) |

- **Quy tắc quyết định kiểm chứng trong `7–28` ngày (Studio Decision Rule):**
  - Áp dụng **Phe B (Evidence-First Fullscreen + Nhãn `Simulation`/`Illustration` + Khối hiển thị sóng âm/áp kế)** làm mặc định cho `8` tập `Space Lab` đầu (`A1`–`B4`), có thể giữ `1` nhánh kiểm chứng `A/B` nhỏ (`2` tập `fullscreen 100%` đối đầu với `2` tập gắn khung phụ `picture-in-picture` tĩnh hiển thị ảnh tư liệu NASA / dụng cụ đo — chỉ kiểm chứng lại layout `hybrid` có người dẫn nếu pipeline được tích hợp công cụ lip-sync thật). Nếu Phe B đạt **`Stayed to watch %` cao hơn và tỷ lệ bình luận/người đăng ký tích cực hơn** (không xuất hiện bình luận nghi ngờ AI giả mạo), **loại bỏ hoàn toàn avatar AI không lip-sync** khỏi chuỗi `Space Lab`.

---

## Phần V. Cẩm Nang Thuyết Phục Người Xem Đăng Ký Theo Từng Chặng Hành Trình (R2 — Playbook Đầy Đủ)

> **Quy ước kiểm định bắt buộc:** Mọi chiến thuật đánh số (`1` đến `16`) dưới đây đều gắn chặt với 5 phần chứng minh bắt buộc: **(1) Cơ chế thực thi**, **(2) Mẫu lời thoại / CTA tiếng Anh Mỹ**, **(3) Vì sao đáng xem ngay**, **(4) Giá trị dài hạn khi Subscribe** (tuyệt đối không xin đăng ký chung chung), và **(5) Rủi ro & Chỉ số kiểm chứng**. Toàn bộ tiêu đề mẫu tiếng Anh đều là câu hỏi trọn ý `<= 65` ký tự, không chứa `#Shorts` hay dấu ngoặc dở.

---

### Chặng 1: `0–3s` Mở Đầu & Chứng Minh Đáng Xem Ngay (Entry & Frame-1 Contract)

#### Chiến thuật 1: Khung hình đôi đặt cược nhị phân ở giây `0–1` (`Type A: Predict the Result`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Trong `generate_job.py` (`story_mode == "type_a_predict"`), Scene 1 dài đúng `3,0–3,5s`, đặt **vật dụng quen thuộc** và **thiên thể đích** ngay từ khung hình đầu tiên (`frame 1`), chừa một nhịp ngắt `0,5s` trước khi giải thích để não khán giả kịp chọn đáp án.
   - Trong `assemble_short.py`, khóa layout chia đôi trái/phải hoặc cận cảnh vật dụng có nhãn chữ ngắn tối đa 2–3 từ, không dùng câu rào đón *"What would actually happen to our reality..."*.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Title (`A1`, `49 chars`):** `Which Hits the Moon First, a Hammer or a Feather?`
   - **Spoken Hook (`0–3s`):**
     > "On the Moon, which lands first: this steel hammer, or this feather? Lock your guess."
   - **On-Screen Label (`0–3s`):** `MOON VACUUM TEST · HAMMER vs. FEATHER`
   - **Title (`A4`, `33 chars`):** `Would a Compass Work on the Moon?`
   - **Spoken Hook (`0–3s`):**
     > "Take an ordinary hiking compass onto the Moon. Does the needle lock north, or spin wild?"
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Loại bỏ `100%` phần mào đầu vô nghĩa; ngay giây thứ 1 người xem nhìn thấy đúng 2 lựa chọn trực quan và một câu hỏi dễ hiểu như trò chơi trí tuệ (`cognitive stake`), biết chắc video sẽ trả lời dứt khoát trong chưa tới `30` giây.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Xây dựng thói quen *"Đoán nhanh – Kiểm chứng thật"* lặp lại ở mọi tập `Type A`: đăng ký kênh đồng nghĩa với việc nhận bài kiểm tra trực giác vật lý mới 3 lần mỗi tuần với bộ dụng cụ quen thuộc trên những thế giới lạ lùng hơn.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Nếu nhịp dừng để đoán quá dài (`> 1,2s` im lặng hoàn toàn), người xem tưởng video bị lag và quẹt bỏ. Giữ khoảng lặng đúng `0,4–0,6s` kèm chuyển động nhẹ của vật dụng.
   - *Chỉ số kiểm chứng:* **`Stayed to watch %`** trong YouTube Studio Shorts Analytics (mục tiêu cải thiện rõ rệt so với nhóm đáy `< 100` views; theo dõi điểm rơi giây `0–3s`).

#### Chiến thuật 2: Mở màn bằng âm thanh / phép đo thật từ tàu vũ trụ (`Type B: Show the Evidence`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Trong `generate_job.py` (`story_mode == "type_b_evidence"`), Scene 1 (`0–4s`) phát thẳng tín hiệu/hình ảnh thật do NASA ghi nhận trước khi giải thích tên tàu hay công thức vật lý.
   - Trong `fetch_media.py` + `audio_fx.py`, bổ sung tải `"audio"` từ NASA (`Perseverance` SuperCam), **tắt hoàn toàn BGM (`bgm_volume = 0.0`)** trong Scene 1 và dùng `assemble_short.py` vẽ dải sóng âm thanh (`showwaves`) để khán giả đang tắt tiếng trên điện thoại vẫn "nhìn thấy" âm thanh ngay lập tức.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Title (`B1`, `35 chars`):** `What Did a Microphone Hear on Mars?`
   - **Spoken Hook (`0–4s`):**
     > "Listen closely. This is real wind recorded by a microphone on Mars."
   - **On-Screen Label (`0–4s`):** `REAL NASA AUDIO · MARS PERSEVERANCE MIC` *(kèm thanh sóng âm trực tiếp)*
   - **Title (`B5`, `41 chars`):** `What Does a Pressure Gauge Read on Venus?`
   - **Spoken Hook (`0–4s`):**
     > "On Earth, this pressure gauge sits at 14.7 psi. Drop it onto Venus, and watch the needle bury past 1,350."
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Khán giả nhận ngay "bằng chứng sơ cấp thật" (real mission audio/sensor) ngay giây đầu tiên — thứ mà các kênh AI tổng hợp đọc kịch bản suông không thể cung cấp nếu thiếu nghiên cứu nguồn NASA.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Khẳng định bản sắc kênh tư liệu thực nghiệm: người đăng ký theo dõi kênh để liên tục được tiếp cận các bản ghi, hình ảnh tàu thăm dò và phép đo chính xác từ NASA được chuyển hóa thành trải nghiệm dễ hiểu trong `30` giây.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Hơn một nửa người xem Shorts lướt ở chế độ tắt tiếng; nếu không có sóng âm trực quan và nhãn `REAL NASA AUDIO`, họ sẽ không hiểu chuyện gì đang xảy ra và quẹt ngay.
   - *Chỉ số kiểm chứng:* **`Stayed to watch %`** + tỷ lệ giữ chân qua giây thứ 5 (`AVD` trên nhóm `Type B` đạt `>= 25s` với thời lượng `30s`).

#### Chiến thuật 3: Khóa tiêu đề câu hỏi US-English trọn vẹn & Khử trùng lặp ngữ nghĩa (`Title & Feed Integrity`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Sửa `generate_job.py` và `qc_gate.py` để ép mọi tiêu đề là **1 câu hỏi tiếng Anh Mỹ tự nhiên `<= 65` ký tự**, kết thúc bằng dấu `?`, **cấm tuyệt đối `#Shorts`** trong `title` (`#Shorts` chỉ nằm ở `description`), cấm dấu ngoặc đơn hoặc tag bị cắt (`#Shor`, `(Metallic`).
   - Vá lỗi dòng `235` của `qc_gate.py` (`ledger.get("videos", [])` thay vì `"records"`) và kích hoạt khóa ngữ nghĩa 3 thành phần (`object + condition + outcome`) trên toàn bộ `PUBLIC_LIVE` + `SCHEDULED_ON_YOUTUBE` + `jobs/`.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Chuẩn đạt (`<= 65 chars`):**
     - `What Fills Titan's Lakes?` (`25 chars`)
     - `Which Way Would the Sun Rise on Venus?` (`38 chars`)
     - `Where Would a Probe Land on Jupiter?` (`36 chars`)
     - `Why Does a Sunset Look Blue on Mars?` (`36 chars`)
   - **Cấm xuất bản (lỗi cũ của kênh):**
     - `What If A Gamma-Ray Burst Hit Earth From 1,000 Light-Years Away? #Shor` *(cắt cụt)*
     - `What If It Rained Gasoline on Titan? 🌧️🧊 #Shorts` *(sai khoa học + chứa `#Shorts`)*
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Tiêu đề sạch, cụ thể bằng 1 câu hỏi trọn ý khiến người xem cảm thấy đây là một kênh sản xuất nghiêm túc, được biên tập bởi con người cẩn trọng, không phải trang trại video tự động xả lỗi kỹ thuật lên feed.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Loại bỏ hoàn toàn hiện tượng lặp lại cùng một chủ đề (như `10` video cây kim tốc độ ánh sáng), đảm bảo mỗi khi thông báo video mới hiện lên trong tab *Subscriptions*, người đăng ký luôn nhận được một thí nghiệm mới thật sự.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Câu hỏi quá ngắn (`< 20` ký tự) đôi khi thiếu bối cảnh hấp dẫn; cần giữ trọng tâm ở **`25–55` ký tự** chứa rõ *vật thể/hiện tượng + thiên thể*.
   - *Chỉ số kiểm chứng:* Tỷ lệ lỗi tiêu đề/trùng lặp trước xuất bản **`= 0%`**; điểm `qc_gate` `>= 80/100`; không còn tập nào tụt xuống `< 100` views do tự cạnh tranh feed (`vPxTZONEWqI` `78v`, `ARcFl_23_Kc` `5v`).

---

### Chặng 2: `3–23s` Tín Hiệu Tin Cậy & Bằng Chứng Giữa Video (Mid-Video Proof & Credibility)

#### Chiến thuật 4: Đối chiếu Trái Đất làm chuẩn đo & Đưa bằng chứng trước lời giải (`Visual Proof-Before-Explanation`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Trong `generate_job.py`, bắt buộc Scene 2 (`3–11s`) thiết lập đối chứng Trái Đất quen thuộc, và Scene 3 (`11–20s`) **chiếu bằng chứng thị giác đóng băng/đồng hồ đo** *trước* khi MC đọc câu giải thích cơ chế vật lý ở Scene 4.
   - Trong `assemble_short.py`, thêm bộ dựng đồ họa phủ lớp (*overlay*) đơn giản qua FFmpeg/Pillow: vạch ngang đóng băng khoảnh khắc chạm đất (`A1`), đồng hồ đo song song cùng thang chia (`B5`), hoặc thước đo chiều cao cú nhảy (`A5`).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Episode `A1` (`3–23s`):**
     > "Here on Earth, air slows the feather way down. Apollo 15 dropped both on the Moon. Watch the lunar dust—same frame. With almost no air in the way, gravity pulls both at the exact same rate."
   - **On-Screen Proof Overlay (`A1`):** `EARTH: AIR DRAG` | `MOON: SAME FRAME TOUCHDOWN`
   - **Episode `B5` (`4–22s`):**
     > "Sea level on Earth is 14.7 psi. On Venus, crushing carbon dioxide pushes that gauge to 1,350 psi—like diving 3,000 feet underwater—while temperatures hit 900 degrees Fahrenheit."
   - **On-Screen Proof Overlay (`B5`):** `EARTH: 14.7 PSI` vs. `VENUS: 1,350 PSI (93x) · 900°F`
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Quy đổi đơn vị Mỹ quen thuộc (`psi`, `°F`, `feet`, `lbs`) đặt cạnh đơn vị khoa học (`bar`, `MPa`, `°C`) và cho người xem *tự nhìn thấy* vạch chạm hoặc kim đồng hồ trước khi nghe lý giải giúp hiểu ngay lập tức mà không cần kiến thức vật lý nâng cao.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Thiết lập **"chuẩn đo kiểm chứng của phòng thí nghiệm Dufkon"**: người xem đăng ký vì biết mọi câu hỏi đều có mốc đối chứng Trái Đất rõ ràng để tự cảm nhận độ khắc nghiệt của vũ trụ.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Chồng quá nhiều chữ lên khung hình lấn vào vùng nút bấm bên phải (`160px` phải) hoặc vùng tiêu đề phía dưới (`380px` dưới). Phải giữ mọi đồ họa đo lường nằm gọn trong vùng an toàn trung tâm `9:16`.
   - *Chỉ số kiểm chứng:* Tỷ lệ giữ chân giữa video tại giây `10–22s` trong Studio (giảm mạnh đường tụt dốc ở cảnh giải thích) và tăng tỷ lệ Like/View vượt mức nền `0,80%` hiện tại (hướng tới `>= 2,0%` như `batch_19`).

#### Chiến thuật 5: Tiêu diệt B-roll bàn giấy & Gắn nhãn minh bạch `Simulation` vs. `NASA Archive`
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Trong `fetch_media.py`, bổ sung danh sách từ khóa cấm (`"interview"`, `"press"`, `"conference"`, `"briefing"`, `"desk"`, `"panel"`, `"portrait"`, `"hollywood"`) khi lọc tiêu đề/mô tả NASA & Wikimedia; đồng thời viết hàm kiểm tra khớp chủ thể (ví dụ: video sao Kim không được phép kéo ảnh ngoại hành tinh `Gliese_486_b` nếu không chú thích so sánh).
   - Trong `assemble_short.py`, mọi cảnh AI tạo từ Gemini Imagen/Veo hoặc hoạt họa vật lý **bắt buộc gắn huy hiệu góc trên trái** `SIMULATION` (hoặc `ILLUSTRATION`), trong khi tư liệu tàu vũ trụ gắn nguồn rõ ràng (`NASA / JPL-Caltech` hoặc `NASA APOLLO 15`), giữ nguyên `contains_synthetic_media: true` trong `upload_video.py`.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **On-Screen Badges:**
     - Cảnh thật Apollo 15 / Perseverance / LRO: `NASA ARCHIVE · APOLLO 15 (1971)` | `NASA/JPL-CALTECH · PERSEVERANCE`
     - Cảnh tái dựng AI (ví dụ: thả búa/lông vũ trên Trái Đất đối chứng hoặc tàu lặn vào sao Mộc): `SIMULATION · BASED ON NASA DATA`
   - **Spoken Transparency Line (`B3` — Jupiter Probe):**
     > "NASA's Galileo probe plunged into Jupiter in 1995. This simulation shows what sensors tracked: there is no solid ground—just gas crushing smoothly into scorching liquid metal."
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Chấm dứt thảm họa thị giác như cảnh hai nhân viên ngồi bàn giấy trong `batch_19` (`T5d7QMiqMqc`); phân định rạch ròi giữa **dữ liệu thật** và **mô phỏng minh họa** khiến khán giả trưởng thành tin vào tính trung thực khoa học của video ngay lập tức.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Tạo "hào uy tín" (trust moat) tách biệt hoàn toàn `Dufkon` với biển kênh AI giật tít sai sự thật trên Shorts: người đăng ký tin rằng kênh này không bao giờ đánh tráo ảnh AI thành ảnh NASA thật.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Lọc quá gắt trong `fetch_media.py` có thể trả về ít kết quả video từ kho NASA, buộc phải rơi về Gemini simulation; cần ghi nhật ký `media_manifest.json` rõ tỷ lệ nguồn thật vs. mô phỏng để kiểm duyệt tay trước khi phát.
   - *Chỉ số kiểm chứng:* **`0` lỗi sai lệch B-roll** khi kiểm duyệt chéo `media_manifest.json`; **`0` cảnh báo vi phạm chính sách Synthetic Media** trong Studio; tăng **`Subscribers gained`** trên các tập có chứng cứ thật (`Type B`).

#### Chiến thuật 6: Khóa biên khoa học & Chính xác vật lý Mỹ trước khi xuất TTS (`Scientific Precision Gate`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Mở rộng `validate_science_and_visual_precision()` trong `scripts/qc_gate.py` để quét **toàn bộ trường `narration`** (không chỉ `title` như hiện tại), chặn tuyệt đối các lỗi đã phát hiện:
     - Gọi mưa/hồ trên Titan là `"gasoline"` (bắt buộc: `"liquid methane and ethane"`).
     - Nói vật có khối lượng di chuyển *"at the exact speed of light"* (`batch_36`) hoặc *"100% the speed of light"* (bắt buộc: `"99.9% the speed of light"`).
     - Thiếu giả định biên ở các tập nhảy/âm thanh/từ trường (`A2`: âm thanh qua chân không vs. rung động qua vật rắn; `A4`: không có từ trường lưỡng cực toàn cầu vs. dị thường vỏ cục bộ; `A5`: cùng vận tốc rời đất; `A6`: trọng lượng vs. khối lượng).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Episode `B2` (Titan — Sửa lỗi `"gasoline"` của `batch_25`):**
     > "Titan's lakes aren't water—and they aren't gasoline either. At minus 290 degrees Fahrenheit, it actually rains liquid methane and ethane."
   - **Episode `A2` (Moon Sound — Khóa giả định biên):**
     > "In open lunar vacuum, a ringing bell makes zero airborne sound. Only solid vibrations traveling straight through your boots or helmet reach your ears."
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Ngăn khán giả am hiểu khoa học (nhóm bình luận rất gắt trên Shorts Mỹ) bắt bẻ lỗi ngây ngô rồi quẹt bỏ; ngược lại, sự chính xác khiến họ nể phục và ở lại xem hết video.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Người đăng ký yên tâm đây là nguồn kiến thức giải trí có kiểm chứng nguồn NASA chuẩn xác (có thể chia sẻ cho bạn bè/con cái mà không sợ học kiến thức sai).
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Nhồi quá nhiều điều kiện biên khiến câu thoại vượt `95` từ (`> 35s`). Chỉ giữ **1 mệnh đề điều kiện biên ngắn `5–8` từ** đủ chuẩn xác.
   - *Chỉ số kiểm chứng:* Tỷ lệ lỗi khoa học hậu xuất bản `= 0`; theo dõi tỷ lệ bình luận tích cực/tranh luận chuyên môn trên mỗi `1.000 EV` và **giảm `Subscribers lost` về `0`**.

---

### Chặng 3: `23–35s` Cơ Chế Chuyển Đổi Ở Phần Kết (Ending Conversion Mechanics)

#### Chiến thuật 7: CTA Neo Giá Trị & Chuyển Tiếp Vật Dụng (`Prop-Carryover Subscribe CTA`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Cấm `100%` các câu kết mồi bình luận sáo rỗng (`"Tell us what you think below"`, `"Drop your thoughts"`, `"Could human technology ever prevent..."`) trong `generate_job.py` và `qc_gate.py`.
   - Bắt buộc Scene 5 (`23–30s`) thực hiện quy trình 2 bước trong tối đa `12–16` từ: **(1) Chuyển chính vật dụng của tập này sang thế giới ở tập sau** (hoặc chuyển thiết bị mới ở tập kế tiếp), và **(2) Gắn hành động `Subscribe` trực tiếp với kết quả của phép thử kế tiếp đó**.
   - Quy định cứng (`GEMINI.md` §3.6): Chỉ được phép đọc tên tập tiếp theo khi tập đó đã được sản xuất/lên lịch hoặc sẵn sàng gắn `Related video`.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Type A Ending (`A1` → `B1`, kết nối sang Mars Mic):**
     > "Next, we drop a real microphone on Mars—subscribe to hear what thin air does to sound."
   - **Type B Ending (`B1` → `A2`, mang chính chiếc Mic sang Mặt Trăng):**
     > "Now let's take that exact microphone to the Moon. Could it hear a bell ring there? Subscribe to test your guess next."
   - **Type A Ending (`A2` → `B2`, sang Titan):**
     > "Next, our probe splashes into Titan's −290°F methane lakes—subscribe to see what survives."
   - **Type B Ending (`B5` → `A6`, từ Áp kế sao Kim sang Cân nặng sao Hỏa):**
     > "Surviving Venus's pressure is brutal—next, step onto a bathroom scale on Mars. Subscribe to see how much you lose."
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Kết thúc video bằng một lời giải trọn vẹn nhưng lập tức mở ra một câu đố mới giàu tính hình ảnh, giữ nhịp cảm xúc phấn khích đến giây cuối cùng thay vì tụt hứng bởi câu hỏi xã giao vô thưởng vô phạt.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Biến nút **Subscribe** từ một lời xin ân huệ thành **"chiếc vé xem phần thí nghiệm tiếp theo của cùng bộ dụng cụ"**. Người xem hiểu chính xác trong 1 giây: *"Bấm Subscribe = tập sau sẽ thấy chiếc mic này kêu thế nào trên Mặt Trăng"*.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Nếu người xem không thấy video kế tiếp ngay khi bấm vào kênh hoặc `Related video` bị bỏ quên, cảm giác bị "treo đầu dê" sẽ làm họ hủy đăng ký.
   - *Chỉ số kiểm chứng:* **`Subs / 1.000 EV`** (mục tiêu chuyển từ `~0,25` lên **`>= 0,8–1,2`**) + tỷ lệ giữ chân ở `23–30s` trong Studio (không tụt đứng quá `5%` khi câu CTA bắt đầu).

#### Chiến thuật 8: Thẻ đồ họa cuối 3,5 giây tách hướng UI & Tránh va chạm phụ đề (`26–30s Visual End-Card`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Trong `assemble_short.py` + `generate_audio.py`, cần xử lý rõ xung đột vị trí: `generate_audio.py` (dòng `349–350`) đang đặt phụ đề `viral_highlight` (`HookFull` / `DefaultFull`) ở `MarginV=430` (`y ≈ 1490px` đẩy lên trên). Nếu đặt `end_card_overlay` ở vùng dưới trong lúc Scene 5 vẫn đang đọc thoại, thẻ đồ họa sẽ đè thẳng lên phụ đề! Giải pháp bắt buộc: đặt `end_card_overlay` trong **dải an toàn nửa trên (`y ≈ 220–420px`)** hoặc **tạm ẩn/hạ `MarginV` phụ đề ở `3,5s` cuối** (`duration - 3.5s` đến `duration`).
   - Tách bạch 2 chỉ dẫn hướng theo đúng giao diện Shorts di động: mũi tên **`↙` góc dưới trái** trỏ về nút `Related video` ngay dưới `@dufkon` (chỉ tới tập kế tiếp, ví dụ ở `A1` = `Lab #1` thì `Related video` dẫn tới `B1` = `Lab #2`), còn mũi tên **`→` cạnh phải** trỏ về nút **Subscribe**.
   - Đồng thời thêm hàm `check_trailing_black_frames()` (tương tự `detect_leading_black_offset()`) để cắt hoặc chặn render nếu `2` giây cuối có khung hình đen (`GbNgOQBAqpY` defect).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **On-Screen End Overlay (`26–30s` trên `A1` [Lab #1], đặt ở dải an toàn `y ≈ 220–420px` tránh đè phụ đề `MarginV=430`):**
     - Line 1 (Upper-Middle Card): `NEXT IN SPACE LAB (#2) · MARS MICROPHONE`
     - Line 2 (Split UI Pointers): `↙ WATCH LAB #2 BELOW` | `SUBSCRIBE FOR LAB #3 →`
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Kết hợp thị giác với giọng đọc giúp người xem nhận ra ngay trải nghiệm liền mạch không phải tìm kiếm thủ công, đồng thời đảm bảo khung hình cuối sắc nét, giàu thông tin thay vì tối đen.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Xây dựng thói quen *"Bấm xuống link ngay dưới tên kênh `@dufkon` để xem tiếp chuỗi thí nghiệm"*, đưa khán giả vào xem 2–3 tập liên tiếp trong một phiên — bước đệm mạnh nhất để thuật toán xác nhận họ là người hâm mộ thực thụ của kênh và tự động đề xuất nút Subscribe.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Trên giao diện Shorts máy tính hoặc YouTube nhúng, vị trí `Related video` hơi khác trên điện thoại; vì vậy nhãn chữ chỉ nên ghi `NEXT TEST BELOW` / `NEXT IN LAB` kèm icon nhỏ thay vì chỉ quá sát mép màn hình.
   - *Chỉ số kiểm chứng:* **`0` video có khung đen 2s cuối**; lượt click từ nguồn lưu lượng `Shorts` sang video liên kết (`Related video` / `End elements` trong Studio).

#### Chiến thuật 9: Thay thế câu mồi bình luận chung chung bằng "Đặt Cược Vật Dụng Tiếp Theo" (`Participatory Lab Poll`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Với các tập kết thúc chu kỳ (như `B6` cuối Season 1) hoặc trong trường hợp cần kích thích tương tác bình luận chất lượng cao (như `RPCMWpP3OyE` đã làm được với *"Tell us which object we should accelerate next!"*), thay lời mời chung chung bằng lời mời **chọn vật dụng + hành tinh cho thí nghiệm tiếp theo** kết hợp gắn lời kêu gọi đăng ký để xem kết quả.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Episode `B6` (Cuối chu kỳ 12 tập):**
     > "No wind on the Moon means these Apollo tracks stay sharp for millions of years. Pick our next everyday object and planet below—and subscribe so you see your test run next."
   - **Title gợi ý cho chuỗi mùa 2 (`<= 47 chars`):**
     - `Can a Boiling Pot Cook Pasta on Mars?` (`37 chars`)
     - `Would a Flashlight Beam Look Different on Mars?` (`47 chars`)
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Khán giả thấy đề xuất của mình thực sự có cơ hội biến thành một tập thí nghiệm mới có tính toán đàng hoàng, thay vì bị lôi vào tranh cãi vô bổ.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Chuyển đổi vai trò người xem từ "khán giả thụ động" thành **"người đồng thiết kế thí nghiệm Space Lab"**: họ phải đăng ký kênh để không bỏ lỡ lúc vật dụng họ bình chọn được đưa lên thử nghiệm.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Hứa làm theo bình luận mà không bao giờ sản xuất sẽ làm mất uy tín cộng đồng. Chỉ dùng chiến thuật này tối đa `1` lần mỗi `6` tập (ví dụ ở tập `B3` và `B6`) và cam kết thực sự đưa 1–2 ý tưởng tốt nhất vào `CURATED_TOPIC_QUEUE`.
   - *Chỉ số kiểm chứng:* Tỷ lệ bình luận có đề xuất vật dụng/hành tinh cụ thể (`comment/view` vượt mốc `0,017%` lên `>= 0,15%`) và số subscriber tăng thêm ở tập tổng hợp ý tưởng khán giả.

---

### Chặng 4: Chuyển Đổi Ngoài Khung Hình & Kiến Trúc Xem Liên Hoàn (Off-Frame & Binge Architecture)

#### Chiến thuật 10: Chuỗi liên kết `Related video` hai chiều (`A1 → B1 → A2 → ...`) & Checklist hậu Upload
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Vì YouTube Data API v3 chưa hỗ trợ `relatedVideo` (Issue `#590414025`), sửa `scripts/upload_video.py` và `scripts/schedule_batch.py` để mỗi khi upload xong 1 tập `Space Lab`, hệ thống tự động ghi ra tệp checklist/JSON nhắc việc gắn **`Related video`** trong YouTube Studio ngay khi tập đích chuyển trạng thái sẵn sàng (`Public` hoặc `Unlisted` — lưu ý `Related video` cho phép trỏ tới video `Public` hoặc `Unlisted` cùng kênh).
   - Thiết lập cấu trúc chuỗi mắt xích:
     - `A1` (*Moon Hammer & Feather*) → `Related video` trỏ sang `B1` (*Mars Microphone*)
     - `B1` (*Mars Microphone*) → `Related video` trỏ sang `A2` (*Moon Mic & Bell*)
     - `A2` → `B2` → `A3` → `B3` ... và khi `B6` hoàn tất, toàn bộ tập `A1`–`B6` có thể cập nhật `Related video` trỏ về video dài tổng hợp Season 1.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **YouTube Studio `Related video` Target Mapping:**
     - On `spacelab_a1_moon_hammer_feather` → Link to `spacelab_b1_mars_microphone` (`What Did a Microphone Hear on Mars?`)
     - On `spacelab_b1_mars_microphone` → Link to `spacelab_a2_moon_mic_bell` (`Could That Mic Hear a Bell on the Moon?`)
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Người xem vừa thích thú vì cú chạm đồng thời của búa và lông vũ có ngay một nút bấm một chạm dưới `@dufkon` để nghe âm thanh thật trên sao Hỏa, không bị thuật toán đẩy sang kênh giải trí khác.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Tạo hiệu ứng **"xem liên hoàn có hệ thống" (binge-watching)**: khi một người xem 2–3 tập nối tiếp của cùng `Dufkon Space Lab`, thuật toán nhận diện độ gắn kết sâu, tăng mạnh xác suất hiển thị nút Subscribe nổi bật và gợi ý video tiếp theo của Dufkon trên trang chủ của họ.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* (1) Gắn nhầm link sang video `Private` khiến `Related video` không hiển thị. (2) **Độ trễ lấp link (Backfill Latency) ở nhịp `3` tập/tuần:** Khi `A1` lên sóng `Public`, tập `B1` vẫn đang ở trạng thái `Private (Scheduled)` thêm `2–3` ngày nữa nên `A1` sẽ **trống `Related video` trong đợt phân phối feed đầu tiên** — trừ khi tải `B1` ở trạng thái **`Unlisted`** ngay từ đầu (vì YouTube cho phép `Related video` trỏ tới video `Unlisted` cùng kênh, rồi mới chuyển `B1` sang `Public` đúng lịch) hoặc gắn bù ngay khoảnh khắc `B1` phát công khai.
   - *Chỉ số kiểm chứng:* Lưu lượng truy cập từ *Related video* trong YouTube Studio Traffic Source + tỷ lệ **`Returning viewers`** tăng theo từng tuần.

#### Chiến thuật 11: Bình luận ghim (Pinned Comment) chứa câu hỏi nối tập & Link danh sách phát
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Ngay khi mỗi tập `Space Lab` công khai (`Public`), đăng và ghim 1 bình luận tiếng Anh Mỹ chuẩn hóa (có thể sinh sẵn text trong `job.json` → trường `pinned_comment_draft`).
   - Bình luận ghim thực hiện 3 việc: (1) Ghi rõ nguồn NASA để tăng uy tín, (2) Mở lại câu đố dự đoán cho tập tiếp theo, và (3) Gắn link trực tiếp tới Playlist `Dufkon Space Lab` (bù đắp phần nào trong lúc người xem mở mục bình luận).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Pinned Comment cho `A1` (Hammer & Feather):**
     > "Source: NASA Apollo 15 (1971) lunar surface experiment. Did your guess match? Next test in the Lab: What did Perseverance's microphone actually hear on Mars? Subscribe so you never miss a Space Lab test."
   - **Pinned Comment cho `B1` (Mars Microphone):**
     > "Audio source: NASA/JPL-Caltech Perseverance SuperCam microphone. Next up, we're taking that same mic to the Moon—think it could hear a ringing bell there? Drop your prediction before you watch Part 3, and subscribe for the full Space Lab series."
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Những khán giả hay mở phần bình luận để kiểm tra xem video có phải "tin giả AI" hay không sẽ thấy ngay trích dẫn tài liệu NASA Apollo 15 / JPL-Caltech rõ ràng.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Biến ô bình luận thành nơi tổng hợp nguồn kiểm chứng và định vị chuỗi tập, cho người xem thấy rõ họ đang đứng ở tập mấy của một series nghiêm túc đáng theo dõi lâu dài.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Dán link ngoài YouTube trong bình luận ghim có thể kích hoạt bộ lọc spam trên kênh mới; chỉ dẫn nguồn tên sứ mệnh NASA hoặc liên kết nội bộ `youtube.com/playlist?list=...`.
   - *Chỉ số kiểm chứng:* Tỷ lệ người xem nhấn thích bình luận ghim, số bình luận trả lời dự đoán (`A2`), và lượt xem danh sách phát từ nguồn Shorts.

#### Chiến thuật 12: Tái cấu trúc Mô tả video (`Description`) chuẩn Phễu Tìm Kiếm & Chuyển Đổi
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Cập nhật mẫu `description` trong `scripts/generate_job.py` và `scripts/upload_video.py`: thay mô tả chung chung cũ (chỉ `6/68` mô tả hiện tại có chữ `"subscribe"`/`"follow"`) bằng cấu trúc 3 tầng cố định:
     - **Tầng 1 (2 dòng đầu hiển thị trước nút `...more`):** Tóm tắt thí nghiệm + lời hứa chuỗi series + link Playlist `Dufkon Space Lab`.
     - **Tầng 2:** Nguồn dữ liệu NASA chính thức (`Source: ...`) + phân biệt mô phỏng (`Visuals: ...`).
     - **Tầng 3:** Tag chuẩn (`#Shorts #SpaceLab #SpaceFacts #NASA #ScienceExperiments`).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   ```text
   On the Moon, we dropped a steel hammer and a feather at the exact same height. Here is what Apollo 15 actually proved—and why Earth's air changes everything.

   Watch the full Dufkon Space Lab series (new tests every week): [PLAYLIST_URL]
   Subscribe for the next Space Lab experiment: https://www.youtube.com/@dufkon?sub_confirmation=1

   Primary Source: NASA Apollo 15 Hammer-Feather Drop (science.nasa.gov)
   Visual Note: Earth comparison clip is a physics simulation; lunar drop footage is archival NASA footage.

   #Shorts #Space #NASA #Physics #Science #DufkonSpaceLab
   ```
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Giải thích rõ ràng phần nào là tư liệu NASA thật, phần nào là mô phỏng, củng cố tính minh bạch tuyệt đối.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Cung cấp đường dẫn vào toàn bộ series `Dufkon Space Lab` và link đăng ký trực tiếp (`?sub_confirmation=1`) cho nhóm khán giả tìm kiếm từ Google/YouTube Search hoặc xem trên máy tính *(lưu ý kỹ thuật: tham số `?sub_confirmation=1` kích hoạt hộp thoại xác nhận đăng ký trên trình duyệt desktop/web, nhưng thường **không** bật popup đăng ký gốc bên trong ứng dụng Shorts trên điện thoại)*.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Đặt quá nhiều hashtag (`> 15`) vi phạm chính sách spam metadata của YouTube; giữ chặt tối đa `5–6` hashtag đúng chủ đề và đặt `#Shorts` ở đây (không đặt vào `title`).
   - *Chỉ số kiểm chứng:* Tỷ lệ `68/68` mô tả mới có đủ 3 tầng + tăng tỷ lệ truy cập từ `YouTube Search` và `Channel pages`.

#### Chiến thuật 13: Đóng gói lại Trang Kênh `@dufkon` & Playlist Mùa 1 (`Channel Packaging Overhaul`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Dỡ bỏ hoàn toàn phần giới thiệu tiếng Việt mặc định (`"Tìm hiểu thêm về kênh này"`) đang hiển thị cho khán giả Mỹ.
   - Cấu hình đồng bộ trang chủ kênh `@dufkon` trong YouTube Studio:
     - Ảnh bìa (`Banner`) thiết kế tối giản theo tông phòng thí nghiệm vũ trụ tối màu + hình ảnh 8 vật dụng biểu tượng.
     - Phần giới thiệu (`Bio` / `Description`) viết bằng tiếng Anh Mỹ đúng 2 câu ngắn gọn.
     - Đặt Playlist **`Dufkon Space Lab — Season 1: Solar System Prop Tests`** lên hàng đầu tiên của trang chủ kênh, ghim tập `A1` (*Which Hits the Moon First, a Hammer or a Feather?*) làm **Channel Trailer** cho người chưa đăng ký, và đẩy toàn bộ nhóm `fallback-slop` (`12` video) hoặc `ancient_history` (nếu giữ lại dưới dạng lưu trữ theo quyết định của chủ kênh) ra khỏi hàng đầu trang chủ.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Channel Banner Text:**
     > `DUFKON SPACE LAB`  
     > `What would happen on another world?`
   - **Channel Bio (`@dufkon`):**
     > `We take ordinary objects to extraordinary worlds. Make a prediction, watch the NASA evidence, and see what the science says. New Space Lab experiments every week.`
   - **Featured Playlist Title & Description:**
     - *Title:* `Dufkon Space Lab | Everyday Objects on Other Worlds`
     - *Description:* `Hammers, microphones, compasses, and pressure gauges tested across the Moon, Mars, Venus, Titan, and Jupiter—with real NASA proof.`
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Khi một khán giả Mỹ bấm vào `@dufkon` từ feed Shorts, họ không còn thấy dòng chữ tiếng Việt khó hiểu hay một mớ hỗn độn Cleopatra + Hố đen + Bàn làm việc; trong 2 giây đầu họ thấy ngay một kênh khoa học tiếng Anh chuẩn mực, sạch sẽ và nhất quán.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Toàn bộ trang chủ trả lời rành mạch câu hỏi *"Nếu tôi bấm Subscribe hôm nay, tuần sau tôi sẽ nhận được gì?"*: hàng tuần sẽ có các thí nghiệm vật dụng đời thường mới trên các hành tinh mới, sắp xếp thành bộ sưu tập khoa học rõ ràng.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Nếu chưa dọn hoặc chuyển sang chế độ riêng tư/không công khai `12` video `fallback-slop`, khán giả bấm vào tab *Shorts* vẫn nhìn thấy các tiêu đề bị cắt cụt (`#Shor`, `(Metallic`). Cần trình chủ kênh xem xét ẩn (`Unlisted`/`Private`) nhóm `12` `fallback-slop` và các bản sao trùng lặp sau khi xác nhận tác động lên YPP.
   - *Chỉ số kiểm chứng:* Tỷ lệ **`Subscribers gained` từ nguồn `Channel page`** trong YouTube Studio Analytics tăng từ `0` lên ổn định hàng tuần.

---

### Chặng 5: Lộ Trình Kỹ Thuật Thực Thi Trong `d:\Youtube` (`Pipeline & QC Enforcement Roadmap`)

#### Chiến thuật 14: Phá băng nút cổ chai `continuous_producer.py` & Siết chuẩn `qc_gate.py`
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - **`scripts/continuous_producer.py`:**
     - Hỗ trợ chế độ `space_lab_priority` (hoặc truyền `--force-produce 3` cùng lịch `18:00 America/New_York` khi được chủ kênh cho phép xử lý hàng đợi) để sản xuất ngay `A1`, `B1`, `A2` thay vì bị `32` slot cũ (`deficit = -4`) chặn đứng.
     - Khóa `discover_next_topic()` (hiện chỉ rơi về các trụ cột khác khi `preferred_niche == "auto"`; khi chạy `--niche dufkon_space_lab` cần đảm bảo giữ nguyên `dufkon_space_lab` và xử lý trực tiếp nút thắt `deficit <= 0` do `32` slot cũ > `28` slot đệm).
   - **`scripts/qc_gate.py`:**
     - Sửa ngay dòng `235`: `ledger.get("videos", [])` thay cho `ledger.get("records", [])` để bắt dính toàn bộ `yt_remote_*`.
     - Xóa bỏ nhánh bỏ qua kiểm tra trùng sau upload (`line 333` cảnh báo mạnh) và mở rộng `validate_science_and_visual_precision()` quét cả `title` + toàn bộ `scenes[].narration`.
     - Thêm bộ luật **Conversion QC (`+20` điểm bắt buộc cho `dufkon_space_lab`)**: bắt buộc có `story_mode` (`type_a_predict`/`type_b_evidence`), `prop_object`, tiêu đề câu hỏi `<= 65` ký tự không chứa `#Shorts`, **cấm câu kết bình luận chung chung**, và kiểm tra **sự hiện diện ngữ nghĩa của móc nối hành tinh/vật dụng tiếp theo + giá trị đăng ký** (xoay vòng 3–4 biến thể theo vật dụng thay vì khóa cứng một câu 7 từ lặp lại như nhau).
   - **`scripts/generate_job.py`:** Vô hiệu hóa hoàn toàn `build_fallback_job_spec()` trong chế độ `dufkon_space_lab` (thà dừng báo lỗi còn hơn đẻ ra `fallback-slop` thứ 13).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **Rule kiểm duyệt ngữ nghĩa cho `Scene 5` (xoay vòng 3–4 mẫu hợp lệ theo vật dụng, tránh lặp máy móc):**
     - *Prop-Result Variant:* `"Next, we drop a real microphone on Mars—subscribe to hear what thin air does to sound."`
     - *Guess-Challenge Variant:* `"Now let's take that exact microphone to the Moon. Could it hear a bell ring there? Subscribe to test your guess next."`
     - *Survival/Gauge Variant:* `"Next, our probe splashes into Titan's −290°F methane lakes—subscribe to see what survives."`
   - **Pattern bị `qc_gate.py` từ chối (`SCORE < 80`, `BLOCKED`):**
     - *"Tell us what you think below!"* / *"Drop your thoughts in the comments."* / *"Could human technology ever prevent an event like this?"* / *(hoặc lặp nguyên xi cùng một chuỗi 7 từ CTA qua nhiều tập liên tiếp)*.
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Đảm bảo về mặt kỹ thuật rằng **không một tập rác, sai vật lý, trùng đề tài hay cắt cụt tiêu đề nào** có thể lọt ra kênh công khai làm xói mòn chất lượng ngay từ khâu dựng kịch bản.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Tự động hóa kỷ luật *"mọi tập đều là một mắt xích có vật dụng kế thừa và giá trị cho tập sau"*, giúp kênh duy trì chất lượng đồng đều suốt `12`, `24`, `50` tập mà không phụ thuộc cảm hứng nhất thời.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Bộ kiểm duyệt quá chặt có thể khiến Gemini API phải gọi lại `2–3` lần mới qua `qc_gate.py`. Xử lý bằng cách đưa ví dụ mẫu `A1`/`B1` trực tiếp vào system prompt của `generate_job.py`.
   - *Chỉ số kiểm chứng:* `100%` job `dufkon_space_lab` mới có điểm `qc_gate >= 85`, `0` lỗi trùng lặp `yt_remote_*`, `0` video mới rơi vào nhóm `fallback-slop`.

#### Chiến thuật 15: Nâng cấp `fetch_media.py` & `assemble_short.py` thành cỗ máy dựng Bằng Chứng (`Evidence Engine`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - **`scripts/fetch_media.py`:** Thêm `media_type="audio"` cho NASA Images API để lấy tệp âm thanh gốc cho `Type B`; chặn từ khóa người/bàn họp (`interview`, `press`, `conference`, `desk`, `office`, `portrait`); kiểm tra từ khóa bắt buộc theo thiên thể trên Wikimedia/NASA trước khi lưu `media_manifest.json`.
   - **`scripts/assemble_short.py`:**
     - Thêm cờ vẽ nhãn minh bạch (`SIMULATION` / `NASA ARCHIVE`) ở góc trên trái (`drawtext` có nền bán trong suốt).
     - Thêm chế độ `mute_bgm_scenes: [0]` (tắt nhạc nền ở cảnh phát âm thanh NASA thật như `B1`) kèm filter `showwaves` vẽ sóng âm trực quan.
     - Thêm hàm kiểm tra `2` giây cuối chống khung đen (`check_trailing_black_frames()`) và bộ dựng `end_card_overlay` ở `3,5s` cuối đặt trong dải an toàn nửa trên (`y ≈ 220–420px`) hoặc tắt/dịch chuyển phụ đề `MarginV=430` để tránh đè chữ.
     - Tạm khóa `presenter_layout` mặc định về **`fullscreen`** (`100%` bằng chứng vật lý/tư liệu) cho `dufkon_space_lab` thay vì xoay ngẫu nhiên `40/40/20` với avatar AI không khớp khẩu hình.
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - **On-Screen System Overlays rendered by `assemble_short.py`:**
     - Top-Left Proof Tag: `NASA ARCHIVE · APOLLO 15` hoặc `SIMULATION · NASA DATA`
     - Top-Center Prop Tag: `LAB PROP: PRESSURE GAUGE`
     - Upper-Middle Safe End Card (`y ≈ 220–420px`, `last 3.5s` on `A1`): `↙ NEXT: MARS MIC (LAB #2)` | `SUBSCRIBE FOR LAB #3 →`
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Biến mỗi video `30` giây thành một sản phẩm truyền thông khoa học thực thụ: có bằng chứng trực quan, có chú thích nguồn minh bạch, âm thanh sạch và không có khung đen hay người dẫn chương trình lệch miệng gây nghi ngờ.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Khán giả nhận diện ngay phong cách đồ họa phòng thí nghiệm (`LAB PROP`, `NASA ARCHIVE`, đồng hồ đo kép) ngay từ 1 giây đầu khi lướt thấy kênh `Dufkon` trong feed — nền tảng nhận diện thương hiệu cốt lõi để chuyển hóa từ lượt xem sang người đăng ký quay lại thường xuyên.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* Tăng thời gian render FFmpeg mỗi Short thêm `10–20` giây do thêm filter `showwaves` và `drawtext`. Không ảnh hưởng giới hạn cron vì chạy `3` tập/tuần.
   - *Chỉ số kiểm chứng:* Kiểm tra thủ công `2` vòng trước khi lên sóng (`Tắt tiếng` vẫn hiểu đáp án qua nhãn/vạch/sóng âm; `Chỉ nghe` vẫn trôi chảy tự nhiên) + `Stayed to watch %` & `Average % Viewed` trong Studio.

#### Chiến thuật 16: Khép vòng đo lường `Studio CSV → SQLite` (`metric_snapshots` & `Subs / 1.000 EV`)
1. **Cơ chế thực thi (Execution & Pipeline Hook):**
   - Mở rộng `scripts/db.py` + `scripts/analytics_report.py` (tạo subcommand nhập CSV từ YouTube Studio Advanced Mode & Audience Geography) để lấp đầy bảng **`metric_snapshots`** (`0` dòng hiện tại) và cập nhật `channels.mission_version = "2026-12-11.v3"`.
   - Ghi nhận tự động tại 3 mốc: **`24h`** (kiểm tra lỗi hiển thị/kỹ thuật), **`7d`** (so sánh công bằng giữa các tập `Type A` vs. `Type B`), và **`28d`** (đo độ tích lũy subscriber dài hạn và tỷ trọng người xem Mỹ `US EV %`).
   - Áp dụng công thức chọn nội dung duy nhất: **`1.000 × sum(Subscribers gained) / sum(Engaged views)`** theo nhóm (không bao giờ lấy trung bình cộng tỷ lệ từng video vì video `EV` nhỏ sẽ làm méo số liệu).
2. **Mẫu lời thoại / CTA tiếng Anh cho người xem (Sample US-English Viewer-Facing Copy):**
   - *(Chiến thuật này là hạ tầng đo lường nội bộ để kiểm định các mẫu copy ở Chặng 1–4; dưới đây là nhãn chuẩn hóa cho các biến A/B lưu trong `metric_snapshots` để đối chiếu trực tiếp với phản ứng người xem Mỹ):*
     - Variant A (Value-Anchored Open Loop): `"Subscribe for the next Space Lab test."`
     - Variant B (Prop-Carryover Question): `"Subscribe to test your guess next."`
3. **Vì sao đáng xem ngay (Immediate Worth-Watching Proof):**
   - Cho phép đội vận hành phát hiện chính xác **giây thứ mấy khán giả bỏ đi** (`biggest_drop_timestamp_s`) ở các tập thất bại (`< 100` views) để sửa ngay khung hình gây hụt hứng ở tập sau, giúp mỗi tập mới ngày càng đáng xem hơn tập trước.
4. **Giá trị dài hạn khi Subscribe (Ongoing Subscriber Value Delivered):**
   - Giúp `Dufkon` biết chính xác **định dạng nào (`Type A` hay `Type B`), vật dụng nào, và lời hứa tập kế tiếp nào** thực sự khiến khán giả Mỹ `18–49` bấm nút Subscribe, từ đó chỉ nhân bản những chuỗi tập mang lại giá trị dài hạn thực sự cho người đăng ký.
5. **Rủi ro & Chỉ số kiểm chứng (Risk & Measurable Check):**
   - *Rủi ro:* YouTube Studio có thể ẩn số liệu chi tiết theo quốc gia nếu kênh quá nhỏ (privacy threshold `"not shown"`). Khi đó dùng tổng `EV` và `Subscribers gained` cấp video trong `Content/video` để ra quyết định trước, và tổng hợp theo cụm 4–6 video để vượt ngưỡng làm mờ dữ liệu.
   - *Chỉ số kiểm chứng:* Bảng `metric_snapshots` có đủ bản ghi `24h` / `7d` / `28d` cho `100%` tập `Space Lab`; hoàn tất cổng quyết định 7 ngày sau khi đủ `4` cặp `Type A` vs. `Type B` (có kiểm tra độ nhạy loại trừ 1 tập outlier cao nhất).

---

## Phần VI. Bộ Kịch Bản Chuẩn Bị Sẵn & Kế Hoạch Hành Động `30` Ngày (Ready-to-Deploy Assets)

### 6.1 Chuỗi 3 tập mở màn `A1 → B1 → A2` (Sẵn sàng nạp `generate_job.py`)

| Tập | Loại & Vật dụng | Tiêu đề chuẩn (`<= 65 chars`) | Lời thoại chuẩn US-English (`28–30s`, đầy đủ 5 phần) |
|---|---|---|---|
| **`A1`** | `type_a_predict`<br>*Hammer & Feather* | `Which Hits the Moon First, a Hammer or a Feather?` (`49 chars`) | **0–3s:** *"On the Moon, which lands first: this steel hammer, or this feather? Lock your guess."*<br>**3–11s:** *"Drop them on Earth, and air slows the feather down. Apollo 15 ran the exact same test on the Moon."*<br>**11–23s:** *"Watch the dust—same frame. With almost no air in the way, gravity accelerates both objects equally."*<br>**23–30s:** *"Next, we drop a real microphone on Mars—subscribe to hear what thin air does to sound."* |
| **`B1`** | `type_b_evidence`<br>*Microphone* | `What Did a Microphone Hear on Mars?` (`35 chars`) | **0–4s:** *"Listen closely. This is real wind recorded by a microphone on Mars."* *(Tắt BGM, hiện sóng âm)*<br>**4–12s:** *"NASA's Perseverance rover carried two microphones—and this one captured the Martian wind."*<br>**12–23s:** *"Mars has a thin carbon dioxide atmosphere, so sound travels, but high pitches fade out fast."*<br>**23–30s:** *"Now let's take that exact microphone to the Moon. Could it hear a bell ring there? Subscribe to test your guess next."* |
| **`A2`** | `type_a_predict`<br>*Microphone & Bell* | `Could That Mic Hear a Bell on the Moon?` (`39 chars`) | **0–3s:** *"You just heard Mars. Now strike this bell on the Moon—what does our microphone pick up?"*<br>**3–11s:** *"On Earth, air carries every ring to the mic. On the Moon, there's almost zero air between them."*<br>**11–23s:** *"So through open space? Total silence. The mic only detects vibrations if they touch the same solid rock or suit."*<br>**23–30s:** *"Next, our probe splashes into Titan's −290°F methane lakes—subscribe to see what survives."* |

### 6.2 Thứ tự triển khai ưu tiên trong `30` ngày tới

1. **Ngày 1–2 (Phê duyệt & Vá lỗi nền tảng — Không tự ý xóa lịch khi chưa được duyệt):**
   - Trình chủ kênh danh sách **`10`–`12` slot trùng lặp và lệch ngách** trong `32` video chờ phát (`hist_09_local`, `hist_10_local`, `hist_12_local`, `4` slot đụng `yt_remote_*` `19–22/12`, `batch_62` kim tốc độ ánh sáng, và đề xuất chuyển `Private`/`Unlisted` `18` video `hist_*` + `12` video `fallback-slop` cũ) để xin quyết định theo `GEMINI.md` §4.1.
   - Vá 4 điểm code cốt lõi: `qc_gate.py` dòng `235` (`"videos"`), `qc_gate.py` quét narration + cấm comment-bait, `fetch_media.py` lọc B-roll bàn giấy + hỗ trợ NASA audio, và `assemble_short.py` thêm nhãn `SIMULATION`/`NASA ARCHIVE` + sóng âm + kiểm tra `2s` cuối chống khung đen + đặt `end_card_overlay` tránh đè `MarginV=430` + khóa `fullscreen` bằng chứng.
   - Cập nhật `config/channel_policy.json` (`daily_slots` sang khung `06:00 +07:00` ứng với `18:00 America/New_York` cho nhịp thử nghiệm `3` tập/tuần), cùng Banner, Bio tiếng Anh Mỹ và Playlist `Dufkon Space Lab` trên `@dufkon`.
2. **Ngày 3–16 (Phát sóng `6` tập đầu `A1` → `B1` → `A2` → `B2` → `A3` → `B3` ở nhịp `3/tuần`, `18:00 America/New_York`):**
   - Ngay khi mỗi tập lên sóng, gắn **`Related video`** trong YouTube Studio nối chuỗi `A1 → B1 → A2 → ...`, ghim bình luận trích nguồn NASA.
   - Xuất CSV Studio tại mốc `24h` và `7d`, nạp vào `metric_snapshots` trong `data/dufkon.db`.
3. **Ngày 17–30 (Hoàn tất `12` tập `A4`–`B6`, Chạy cổng quyết định `Type A` vs. `Type B` & Đánh giá mở rộng):**
   - Gom đủ `>= 4` cặp `Type A` vs. `Type B` (`>= 7d` tuổi), tính **`1.000 × sum(Subscribers gained) / sum(Engaged views)`**, kiểm tra tỷ trọng `US EV %` trong *Audience → Geography*, và kiểm định độ nhạy loại trừ 1 tập outlier cao nhất mỗi nhóm.
   - Chỉ khi **`>= 3` tập có `Subscribers gained > 0`** và tỷ lệ chuyển đổi đạt chuẩn mục tiêu (`>= 0,7–1,0` sub / `1.000 EV`), mới mở rộng lên `5–7` Shorts/tuần, thử nghiệm tập đối chứng Trái Đất cực hạn (`Mariana pressure gauge`) và xuất bản video tổng hợp dài `4–5` phút đầu tiên làm đích đến cho `Related video`.
