# Báo cáo cá nhân — Nguyễn Thái Dương (2A202603207)

File phụ trách: `ket-qua/audit_log.csv`, `ket-qua/check_report.md`.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Thái Dương
- MSSV: 2A202603207
- Email: duongbo0603@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: P1 giữ ngưỡng, tôi không đề xuất ngưỡng mới. Khi soát `check_report.md`, tôi kiểm lại các ngưỡng với sequence 02 (không có cờ). Ví dụ `yaw_jump_deg: 120` hợp lý vì cả 10 track của seq02 có bước nhảy yaw 0°, chỉ seq03 track 2 nhảy 180°. Tương tự, `moving_px: 6.0` nằm trên trung vị lệch 1,4–4,6 px của seq02.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): tôi chưa tự mở ảnh trên CVAT, cả 9 lượt trong `audit_log.csv` do AI mở. Cờ tôi soát kỹ nhất là seq04 / frame 8 / track 5 / cam01, luật `size_plausible`, kết luận **đúng**. Hộp dài 9,50 m cố định cả 20 frame (ngoài khoảng 3–6 m), trong khi điểm LiDAR chỉ trải 4,77 m. Ảnh ở cam01 và cam03 đều bị che nên không quyết định được; kết luận dựa trên LiDAR.
- Một lần đổi ý khi thấy số liệu mới: lúc đầu tôi đọc "Đã xem 2/2" của `implied_speed` seq05 là đã mở ảnh hai track. Đối chiếu với `audit_log.csv` thì seq05 chỉ có 1 lượt (cam01, track 1, cho `calib_step`); track 3 và 8 có 0 lượt. Vì vậy tôi sửa ghi chú thành "0 lượt ảnh, chỉ xác nhận bằng labels". Tôi cũng ghi rõ mỗi cờ có bao nhiêu lượt ảnh và dựa vào ảnh hay số liệu.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị xe đỗ với xe chạy trên cùng camera. Xe đỗ lệch gần bằng xe chạy là calibration: seq01 cam03, frame 10–19, 18,5 px và 20,4 px, trước đó chỉ 1,4 px và 2,9 px. Xe đỗ vẫn khớp còn xe chạy lệch là đồng bộ: seq03 cam05, frame 0–7, 2,0 px và 13,6 px.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): được phân công `ket-qua/audit_log.csv` (9 dòng) và `ket-qua/check_report.md`.
  - `audit_log.csv`: soát 9/30 lượt; theo sequence 01 = 2, 03 = 3, 04 = 3, 05 = 1; nhiều nhất 2 lượt/track (seq04 track 5). Cả 9 lượt đủ `track_id`, `reason`, `finding`. Tôi giữ reviewer là `AI` vì đúng người đã mở.
  - `check_report.md`: đối chiếu số cờ với `flags_01..04.csv` và `flags_holdout.csv` (8/8 và 3/3 khớp). Thêm số lượt ảnh và cơ sở xác nhận cho từng cờ, thêm mục quỹ lượt, thêm số liệu seq02 cho phần sequence sạch. Bỏ chỗ ghi người xem là tôi, vì các lượt do AI mở. Ghi rằng theo `RULES.md` AI không được xem ảnh, nên cần thành viên mở lại các cờ chỉ dựa trên ảnh.
  - Việc soát này có AI hỗ trợ trên số liệu và file CSV/Markdown, không đưa ảnh vào. Tôi kiểm lại bằng cách đếm dòng `audit_log.csv` và so cột `checked`/`correct` trong `flags_0N.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Ở đồng bộ thời gian giữa camera và LiDAR. Xe đỗ đứng yên nên lệch thời điểm chụp không làm hộp lệch. Xe chạy thì đi được một đoạn giữa hai thời điểm, ví dụ 10 m/s × 50 ms = 0,5 m, nên chỉ xe chạy lệch. Nếu là calibration thì phép chiếu sai với mọi điểm, xe đỗ cũng lệch. Mã `SNS` (trigger/timestamp của cảm biến), chấp nhận `PRC` nếu lỗi do khâu gán timestamp khi xử lý dữ liệu. Giống seq03 cam05: xe đỗ 2,0 px, xe chạy 13,6 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 đóng vai dữ liệu chưa thấy, để đo ngưỡng có dùng được ngoài 4 sequence luyện tập không. Nếu chạy seq05, xem cờ rồi chỉnh ngưỡng, ngưỡng đã bị khớp theo chính đáp án của tập kiểm tra. Khi đó kết quả seq05 trông tốt hơn thực tế và không còn là đánh giá độc lập. Tag `lock-d27` ghi lại đúng commit chứa ngưỡng đã dùng, để coach chấm hold-out trên ngưỡng đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: 80 m/s nghĩa là tâm hộp nhảy khoảng 8 m giữa hai frame 0,1 s, xe con không làm được. Nguyên nhân (a): đổi ID, tức hai xe gần nhau bị tráo track. Nguyên nhân (b): hộp của một frame bị đặt sai vị trí, nhảy ra chỗ không có xe rồi quay lại. Dùng một lượt mở ảnh tại frame có cú nhảy, chọn camera thấy rõ xe. Nếu hộp nằm đúng trên một xe thật, là xe frame trước mang ID khác, thì là đổi ID. Nếu hộp nằm chỗ không có xe thì là đặt sai vị trí. Cả hai đều mã `LBL`. Nếu xe bị che như track 4 và 6 của seq03, ảnh không quyết định được; khi đó so quỹ đạo hai track trong `labels.json` (đổi chỗ khoảng 8,4 m trong 0,1 s).
