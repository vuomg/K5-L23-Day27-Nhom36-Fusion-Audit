# Báo cáo cá nhân — Nguyễn Quốc Vương (2A202604052)

File phụ trách: `ket-qua/track_health_01.csv`, `ket-qua/track_health_02.csv`, `ket-qua/track_health_03.csv`, `ket-qua/track_health_04.csv`, `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/tinh-nang/duyet_co.py`.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quốc Vương
- MSSV: 2A202604052
- Email: vug10032004@gmail.com
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: bản đề xuất trong `thresholds.yaml` do AI soạn khi tôi điều phối chạy script; ví dụ `moving_speed_ms: 1.0` vì xe đỗ 0–0,75 m/s, xe chạy 6,77–13,36 m/s.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): tôi chưa tự xem; các lượt trong `audit_log.csv` do AI mở (ví dụ seq01 / frame 17 / track 5 / cam03, `calib_step` đúng vì hộp xe đỗ cùng lệch trái).
- Một lần đổi ý khi thấy số liệu mới: thấy cam05 của seq03 bị lệch, lúc đầu tôi nghĩ do calibration; khi tách ra thấy xe đỗ lệch 2,0 px còn xe chạy 13,6 px (frame 0–7), tôi chuyển sang kết luận lỗi đồng bộ.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị của xe đỗ với xe chạy trên cùng camera. Xe đỗ cũng lệch như xe chạy là calibration (seq01 cam03, frame 10–19: 18,5 và 20,4 px); chỉ xe chạy lệch là đồng bộ (seq03 cam05, frame 0–7: 2,0 và 13,6 px).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): được phân công `ket-qua/track_health_01.csv`, `ket-qua/track_health_02.csv`, `ket-qua/track_health_03.csv`, `ket-qua/track_health_04.csv`, `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/tinh-nang/duyet_co.py`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng ở đồng bộ thời gian giữa camera và LiDAR, không phải calibration. Xe đỗ không đổi vị trí nên lệch thời gian không ảnh hưởng, còn xe chạy đã đi thêm một đoạn giữa hai thời điểm ghi; calibration sai thì xe đỗ cũng lệch. Mã `SNS` (chấp nhận cả `PRC`). Điều kiện mở lại: kiểm timestamp rồi đo lại trên xe chạy.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu giữ riêng để thử xem ngưỡng có dùng được trên dữ liệu chưa thấy hay không. Nếu xem kết quả rồi mới chỉnh ngưỡng thì ngưỡng đã được khớp theo chính tập kiểm tra, và precision không còn là đánh giá độc lập. Tag `lock-d27` ghi lại bộ ngưỡng đã dùng để người khác đối chiếu.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân: (a) hai track bị đổi ID cho nhau; (b) cuboid của một frame bị đặt sai vị trí. Mở một lượt ảnh tại frame có cú nhảy, chọn camera không bị che: nếu hộp nằm trên một xe thật, là xe mà frame trước mang ID khác, thì đổi ID; nếu hộp nằm lệch khỏi mọi xe thì sai vị trí. Nếu xe bị che, ảnh không quyết định được và phải đối chiếu quỹ đạo trong `labels.json` (như track 4 và 6 của seq03).
