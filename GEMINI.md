# Quy Tắc Vận Hành & Chiến Lược Tăng Trưởng Kênh YouTube Shorts (`Dufkon`)

## 1. Phạm Vi & Khóa Kênh Tuyệt Đối
- Dự án này chỉ phục vụ kênh **Dufkon** (`UCVEH1Fr34ceSw4FY27i656A` / `dufkonltd@gmail.com`) theo [channel_policy.json](file:///d:/Youtube/config/channel_policy.json).
- Không dùng ComfyUI (đã loại bỏ hoàn toàn); pipeline sử dụng **Gemini API + NASA/Wikimedia/Stock + Edge-TTS + FFmpeg**.

## 1.1. Duy Trì Trạng Thái Đăng Nhập Tài Khoản (YouTube, Google Flow, Gemini)
- Các tài khoản phục vụ dự án (**YouTube / YouTube Studio, Google Flow, Gemini / Google AI Studio**, v.v. của kênh `dufkonltd@gmail.com`) **phải luôn ở trạng thái đăng nhập thành công** (cả OAuth token `secrets/token.json`, API key `.env`, và phiên trình duyệt khi cần thao tác web) để đội ngũ AI agent toàn quyền truy cập và vận hành ổn định.
- Khi phát hiện hết hạn phiên hoặc yêu cầu đăng nhập/xác minh lại:
  - Nếu là bước xác minh thông thường/làm mới OAuth token có thể tự xử lý theo luồng hợp lệ, hãy tự thực hiện và tiếp tục đến khi đăng nhập thành công.
  - Nếu hệ thống yêu cầu **xác minh thông báo về Gmail / thiết bị của người dùng** (2FA / Google Prompt), hãy báo ngay cho người dùng để xác nhận trên máy, sau đó tiếp tục hoàn tất đăng nhập và công việc.

## 2. Mục Tiêu Tối Thượng & Định Vị Series (`Dufkon Space Lab`)
- **Mục tiêu kinh doanh:** Tối đa hóa **Số người đăng ký ròng (Net Subscribers) mỗi 28 ngày** từ **thị trường Mỹ** (nhóm 18–49 tuổi thích câu đố khoa học; Anh và Canada là thị trường đối chứng).
- **Chỉ số chọn nội dung:** **`1.000 × Tổng Subscribers gained / Tổng Engaged Views (EV)`** tính gộp theo nhóm (kèm tổng subscribers mới tuyệt đối và số tập có `gained > 0`). **Nguyên tắc sống còn:** *Không tăng tần suất đăng vượt mức hiện tại khi chưa chứng minh được nhiều tập cùng mang về người đăng ký.*
- **Lời hứa cốt lõi (`Dufkon Space Lab`):** Đưa các vật dụng quen thuộc (`hammer`, `feather`, `microphone`, `thermometer`, `pressure gauge`, `compass`, `flashlight`, `probe`) ra môi trường ngoài Trái Đất (dùng Trái Đất làm cảnh đối chứng) để người xem **đoán kết quả → xem bằng chứng → hiểu cơ chế khoa học** trong **25–35 giây**:
  - **Type A (*Predict the result*):** `0–3s` đặt hai khả năng cụ thể gắn với vật dụng và chừa một nhịp cho khán giả đoán → chiếu hình/điểm chạm chứng minh trước khi giải thích → móc sang một tập Space Lab kế tiếp cụ thể.
  - **Type B (*Show the evidence*):** `0–4s` mở bằng âm thanh, sóng âm, ảnh hoặc phép đo thật từ tàu/thiết bị → nêu tên thiết bị & cơ chế vật lý → mang chính thiết bị đó sang thế giới kế tiếp.
- **Đóng gói trang kênh (`@dufkon`):** Banner *"What would happen on another world?"*, Bio *"We take ordinary objects to extraordinary worlds. Make a prediction, watch the test, and see what the science says."*, playlist nổi bật `Dufkon Space Lab` trên trang chủ và nối tập qua `Related video`.

## 3. Sáu Chốt Chặn Chất Lượng Bắt Buộc Trước Khi Xuất Bản
1. **Chống trùng 2 cấp:** Kiểm tra toàn bộ `PUBLIC_LIVE`, `SCHEDULED_ON_YOUTUBE` ([PRODUCTION_LEDGER.json](file:///d:/Youtube/PRODUCTION_LEDGER.json)), `jobs/*/job.json` và `data/dufkon.db` theo **cụm ý nghĩa** (`vật thể + điều kiện/hiện tượng + đáp án`), không chỉ khớp chuỗi ký tự. Trước khi gọi lại `videos.insert` sau lỗi mạng, phải đối chiếu video đã tồn tại trên kênh với mã bản dựng duy nhất.
2. **Tiêu đề trọn câu, không cắt chuỗi:** Viết 1 câu hỏi tiếng Anh tự nhiên, trọn ý **≤ 65 ký tự** (giới hạn cứng `70` ký tự trọn vẹn). **Cấm** cắt chuỗi giữa từ (`[:70]`), **cấm** để ngoặc mở dở hoặc hashtag cụt (`#Shor`), và **không** đặt `#Shorts` trong `title` (`#Shorts` chỉ nằm trong `description`).
3. **Kiểm chứng khoa học trước khi viết thoại:** Khóa nguồn NASA/peer-reviewed và giả định biên trước khi viết lời dẫn (mưa trên Titan là `liquid methane and ethane`, tuyệt đối không gọi là `gasoline`; vật có khối lượng chuyển động tương đối tính phải ghi rõ `< 100% c` khớp giữa tiêu đề và toán học; phân biệt rõ âm thanh truyền qua chân không Mặt Trăng vs. rung qua vật rắn; từ trường vỏ cục bộ vs. từ trường toàn cầu trên Mặt Trăng; cùng vận tốc rời đất khi so sánh cú nhảy).
4. **Dựng hình theo bằng chứng & Bản địa hóa Mỹ:** Viết thoại trực tiếp bằng tiếng Anh tự nhiên của người Mỹ (đọc thành tiếng trôi chảy; đặt đơn vị quen thuộc như `psi`, `mph`, `°F`, `lbs` cạnh đơn vị SI khi đủ chỗ). Hình ảnh phải trực tiếp chứng minh lời giải (đồng hồ đo kép, mặt cắt, vạch đóng băng điểm chạm); **cấm** chèn B-roll người ngồi bàn giấy/văn phòng/studio vô nghĩa trong lúc giải thích vật lý. Tắt/hạ BGM khi phát âm thanh tư liệu thật; giữ phụ đề tránh vùng nút phải và phần tiêu đề dưới cùng.
   - Khóa `presenter_layout` mặc định về **`fullscreen`** (ưu tiên bằng chứng vật lý/NASA thay cho avatar AI lệch khẩu hình) và **vô hiệu hóa hoàn toàn `fallback-slop` (`build_fallback_job_spec`)** trong chế độ `dufkon_space_lab`.
   - **Chuẩn khung hình & Safe Zone YouTube Shorts bắt buộc:** Mọi video xuất ra phải đạt chính xác tỷ lệ **`9:16` (dạng dọc)**, độ phân giải **`1080 x 1920` pixel (Full HD)**, `SAR=1:1`, `DAR=9:16`. Media không phải `9:16` (`16:9`, `1:1`, `4:3`, ...) phải dùng nền mờ `1080x1920` kết hợp đặt toàn bộ khung hình gốc trong Safe Box (`900x1080` tại `y=220..1300`) — tuyệt đối không crop cắt ngang làm mất nội dung; phụ đề `.ass` phải đặt trong vùng an toàn (`MarginL=60`, `MarginR=165`, `MarginV=500`) để không bị nút tương tác và tiêu đề YouTube Shorts che khuất.
   - Ngừng sản xuất mới nhánh `ancient_history_mythology` trên `@dufkon` để tránh loãng tệp khán giả Mỹ yêu khoa học.
5. **Minh bạch mô phỏng vs. tư liệu & Bản quyền:** Gắn nhãn `"Simulation"` trên cảnh AI/CGI dễ nhầm với thí nghiệm thật; bật `containsSyntheticMedia` chính xác. Kiểm tra credit từng tệp NASA để loại trừ nội dung bên thứ ba và ghi đủ nguồn/giấy phép trong `media_manifest.json`.
6. **Lời mời đăng ký gắn tập cụ thể:** Chỉ hứa hẹn/móc sang tập tiếp theo cụ thể ở câu kết khi tập đó đã được lên lịch hoặc sẵn sàng gắn `Related video`.
   - **Cấm** kết thúc bằng câu hỏi bình luận chung chung (*"Tell us what you think below"*); luôn dùng CTA gắn vật dụng/kết quả tập kế tiếp và xoay vòng biến thể để tránh lặp máy móc.

## 4. Lệnh Kích Hoạt Khi Người Dùng Online: `"bắt đầu triển khai"` (Chế Độ Chuyển Tiếp Mềm — Phương Án B)
Mỗi khi người dùng mở máy tính và nhắn **`"bắt đầu triển khai"`** trong workspace `d:\Youtube`, agent kích hoạt skill `dufkon-space-lab` (khi cần biên tập/kiểm định/phân tích) và thực hiện tuần tự:

1. **Đồng bộ Cloud & Local (Giữ nguyên hàng đợi đã hẹn giờ trên kênh):**
   - Chạy `git pull --rebase origin main` (nếu đã cấu hình remote), kiểm tra GitHub Actions (`gh run list --limit 3`) và Windows Scheduled Task `DufkonShortsContinuousProducer`.
   - Chạy `python scripts/schedule_batch.py --sync-only` để đồng bộ [PRODUCTION_LEDGER.json](file:///d:/Youtube/PRODUCTION_LEDGER.json) và [PRODUCTION_SCHEDULE.md](file:///d:/Youtube/PRODUCTION_SCHEDULE.md). **Không tự ý xóa hay gỡ lịch các video đã lên lịch sẵn trên YouTube trừ khi người dùng yêu cầu trực tiếp**; để hàng đợi cũ phát tự nhiên trong khi toàn bộ sản xuất mới chuyển 100% sang `dufkon_space_lab`.
2. **Sản xuất mới 100% theo chuẩn `Dufkon Space Lab`:**
   - Chạy `python scripts/continuous_producer.py --niche dufkon_space_lab --target-buffer-days 14 --batch-limit 3` (ưu tiên lần lượt 12 tập `A1`–`B6`, xen kẽ Type A & Type B, qua đủ 6 chốt chặn mục 3 và `qc_gate.py >= 80`).
3. **Lưu & Đồng bộ trạng thái:**
   - Commit và push (`jobs/*/job.json`, `jobs/*/upload_receipt.json`, `PRODUCTION_LEDGER.json`, `PRODUCTION_SCHEDULE.md`, `producer_daemon.log`) lên repo private `QuanNguyenS403/dufkon-shorts-automation`.
4. **Báo cáo ngắn gọn cho người dùng:**
   - Số video `PUBLIC_LIVE`, số video `SCHEDULED_ON_YOUTUBE` (số ngày dự trữ & mốc phát xa nhất), tiến độ các tập `Dufkon Space Lab` + chỉ số `Subscribers gained` / `Subs trên 1.000 EV` từ Studio (nếu có), và trạng thái Cloud + Windows Task.
