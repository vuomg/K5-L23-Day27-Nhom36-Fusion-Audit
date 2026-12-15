# Báo cáo cá nhân — Trần Khánh Chi (2A202603338)

File phụ trách: `TEAM.md`, `PHAN_CONG.md`, `ket-qua/present.pdf`, `report/team/group_report.md`.

## 1. Thông tin thành viên

- Họ tên: Trần Khánh Chi
- MSSV: 2A202603338
- Email: Trankhanhchii20@gmail.com
- Bí danh & vai trò trong nhóm: P5 · Điều phối

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: P1 giữ ngưỡng nên tôi không đề xuất ngưỡng mới. Khi làm slide 1, tôi đối chiếu từng dòng với `thresholds.yaml` và `track_health_0N.csv`. Ví dụ, `moving_speed_ms: 1.0` nằm giữa hai cụm tốc độ: xe đỗ ≤ 0,75 m/s, xe chạy ≥ 6,77 m/s. `size_cv: 0.05` tách được track 3 của seq01 (0,111) khỏi 37/41 track bằng 0. Slide chỉ giữ 6 ngưỡng có lý do lấy từ phân bố.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): tôi chưa tự mở ảnh trên CVAT; cả 9 lượt trong `audit_log.csv` do AI mở. Cờ tôi soát kỹ để đưa lên slide 2 là seq01 / frame 13 / track 3 / cam01, luật `size_drift`, kết luận **đúng**. Chiều dài hộp tăng từ 4,35 m (đến frame 9) lên 5,44 m (từ frame 10), tức khoảng 25 %. Trong lúc đó xe đứng yên và số điểm LiDAR gần như không đổi (352–393), nên đây là lỗi nhãn (LBL), không phải xe thay đổi. Slide 2 cần "một cờ sai", nhưng 8/8 cờ đã xem đều đúng. Tôi ghi thẳng "không có cờ sai" chứ không chọn bừa một cờ để điền cho đủ.
- Một lần đổi ý khi thấy số liệu mới: bản nháp `group_report.md` ghi seq05 "3 cờ, cả 3 được xác nhận" và coi ba cờ như nhau. Đối chiếu với `audit_log.csv` thì seq05 chỉ có 1 lượt ảnh (cam01, frame 14, track 1, cho `calib_step`). Hai cờ `implied_speed` của track 3 và 8 có 0 lượt ảnh, chỉ được xác nhận bằng labels. Tôi sửa mục 3 để ghi rõ cơ sở xác nhận của từng cờ. Tôi cũng bổ sung mục 4 cho khớp `decision.md`: thêm seq02 Hold, seq05 track 3 và 8 vào nhóm LBL, và bỏ một dấu `:` thừa.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị của xe đỗ với xe chạy trên cùng camera, cùng đoạn frame (slide 3). Cả hai cùng lệch là calibration: seq01 cam03, frame 10–19, xe đỗ 18,5 px và xe chạy 20,4 px. Xe đỗ vẫn khớp, chỉ xe chạy lệch là đồng bộ: seq03 cam05, frame 0–7, xe đỗ 2,0 px và xe chạy 13,6 px. Seq05 cam01 (xe đỗ 12,1 px, xe chạy 11,0 px) cũng cho thấy calibration.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): được phân công `TEAM.md`, `PHAN_CONG.md`, `ket-qua/present.pdf`, `report/team/group_report.md`.
  - `ket-qua/present.pdf`: 5 slide (ngưỡng, cờ đúng/sai, calibration hay đồng bộ, sequence 05, quyết định). Tôi đã soát mọi con số trên slide với `thresholds.yaml`, `check_report.md` và `decision.md`, và các số đều khớp.
  - `TEAM.md`: điền thông tin nhóm (Nhom36, K5 · L23, nhánh A), 5 thành viên và bí danh P1–P5, ghi nhận T1 (xe đỗ track 1–6 ở 0,4–0,6 m/s; xe chạy track 7–10 ở 6,8–13,4 m/s).
  - `report/team/group_report.md`: quỹ 9/30 lượt, kết quả seq05, quyết định bàn giao theo đơn vị.
  - `PHAN_CONG.md`: bảng phân công file cho P1–P5 và thứ tự push. Mỗi file chỉ có một người sửa.
  - AI hỗ trợ soát số liệu trên các file CSV/Markdown, không đưa ảnh vào. Tôi kiểm lại bằng cách đếm dòng `audit_log.csv` theo sequence (01 = 2, 03 = 3, 04 = 3, 05 = 1) và so từng con số trên slide với file nguồn.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng nằm ở đồng bộ thời gian giữa camera và LiDAR. Xe đỗ không di chuyển nên lệch thời điểm chụp không làm hộp lệch. Xe chạy thì đi thêm một đoạn trong khoảng lệch đó, nên chỉ hộp của xe chạy bị lệch. Nếu là calibration thì phép chiếu sai với mọi điểm, và xe đỗ cũng phải lệch. Mã nguyên nhân là `SNS` (trigger/timestamp của cảm biến), chấp nhận `PRC` nếu timestamp bị gán sai ở khâu xử lý. Trường hợp này giống seq03 cam05: xe đỗ 2,0 px, xe chạy 13,6 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu hold-out, dùng để đo ngưỡng chọn từ seq01–04 có dùng được trên dữ liệu mới không. Nếu xem kết quả seq05 rồi mới chỉnh ngưỡng, ngưỡng đã khớp theo chính tập kiểm tra. Khi đó kết quả trông tốt hơn thực tế và không còn là đánh giá độc lập. Tag `lock-d27` ghi lại đúng commit chứa ngưỡng đã dùng, để kết quả seq05 (3 cờ) tái lập và chấm được.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: 80 m/s nghĩa là tâm hộp nhảy khoảng 8 m trong 0,1 s, xe con không thể đi nhanh như vậy. Nguyên nhân (a): đổi ID, tức hai xe gần nhau bị tráo track. Nguyên nhân (b): hộp của một frame bị đặt sai vị trí, nhảy ra chỗ khác rồi quay lại. Để phân biệt, dùng một lượt mở ảnh ở frame ngay sau cú nhảy, trên camera thấy rõ xe, rồi bật chiếu cuboid và ID. Nếu hộp nằm đúng trên một xe thật, vốn là xe mang ID khác ở frame trước, thì là đổi ID. Nếu hộp nằm ở chỗ không có xe thì là đặt sai vị trí. Cả hai đều mã `LBL`. Nếu xe bị che thì ảnh không quyết định được. Khi đó so quỹ đạo hai track trong labels, như seq05 track 3 và 8 đổi chỗ ở frame 15 (95 và 91 m/s).
