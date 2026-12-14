# Bảng đúng/sai của bộ kiểm tra · Day 27

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03 frame 8–19; 1 lượt ảnh (frame 17, track 5), người xem: AI |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 frame 0–9; 1 lượt ảnh (frame 4, track 10), người xem: AI |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | track 5; 2 lượt ảnh (cam01, cam03) đều bị che, xác nhận bằng LiDAR: điểm trải 4,77 m trong hộp 9,50 m |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | track 3 frame 10–19; 1 lượt ảnh (frame 13, cam01), người xem: AI |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | track 4 và 6 frame 11–12; 1 lượt ảnh chung (frame 11, cam05) bị che, xác nhận bằng labels: hai track đổi chỗ khoảng 8,4 m trong 0,1 s |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | track 90 frame 4–11; 1 lượt ảnh (frame 4, cam01), người xem: AI |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 | sinh từ luật `size_drift` theo `yaw_jump_deg`; track 2 frame 6–9; 1 lượt ảnh (frame 7, cam01) không phân biệt đầu/đuôi, xác nhận bằng labels (yaw đổi 180°) |

Tổng sequence 01–04: 8 cờ, 8 đã xem, 8 đúng, precision 8/8.

### Sequence 05 (hold-out, chạy một lần với ngưỡng tại tag `lock-d27`)

| Luật | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| calib_step | 1 | 1 | 1 | 0 | 1/1 | cam01 frame 12–19, 0,75 độ; 1 lượt ảnh (frame 14, track 1), người xem: AI |
| implied_speed | 2 | 2 | 2 | 0 | 2/2 | track 3 và 8 đổi chỗ ở frame 15 (95 và 91 m/s); 0 lượt ảnh, chỉ xác nhận bằng labels |

### Quỹ lượt mở ảnh (`audit_log.csv`)

- Đã dùng 9/30 lượt. Theo sequence: 01 = 2, 03 = 3, 04 = 3, 05 = 1 (giới hạn 10/sequence).
- Track dùng nhiều nhất: seq04 track 5 = 2 lượt (cam01, cam03), giới hạn 3/track.
- Mọi lượt có đủ `track_id`, `reason`, `finding`. Lượt của seq03 track 4 dùng chung cho cờ track 6 (cùng frame, cùng camera), nên track 6 không có dòng riêng.
- Người xem: cả 9 lượt do **AI** mở; chưa có lượt nào do thành viên tự mở trên CVAT. `RULES.md` chỉ cho AI làm việc trên số liệu, không đưa ảnh vào, nên các nhận định chỉ dựa trên ảnh (calib_step seq01 và seq05, size_drift, moving_only, no_support) cần một thành viên mở lại trên CVAT. Mở lại cùng frame và track thì ghi thêm dòng với reviewer `P1`…`P5`.

### Sequence sạch và ngưỡng

Sequence 02 không có cờ nào với ngưỡng đã khóa. Số liệu trong `track_health_02.csv`, so với từng ngưỡng:

- Tốc độ: xe đỗ (track 1–6) 0,41–0,57 m/s, xe chạy (track 7–10) 8,64–13,06 m/s, đều xa `moving_speed_ms: 1.0`.
- Kích thước và hướng: `size_cv` = 0 và bước nhảy yaw = 0° ở cả 10 track, xa `size_cv: 0.05` và `yaw_jump_deg: 120`.
- Lệch chiếu: trung vị 1,4–4,6 px mỗi track, dưới `moving_px: 6.0`; trung vị xe đỗ/chạy theo camera 1,6–3,1 px.

Ngưỡng không bắt nhầm cờ nào trên seq02, nên không cần nới. Không có track nào sát ngưỡng, nên số liệu không cho thấy ngưỡng quá lỏng. Nhóm không chỉnh ngưỡng vì seq02; sau tag `lock-d27` cũng không được chỉnh. Muốn chắc seq02 sạch thì cần mở ít nhất 1 lượt mỗi camera, như điều kiện Hold trong `decision.md`.

### Phân biệt đồng bộ và calibration (trung vị px, từ script)

| Sequence · camera | Frame | Xe đỗ | Xe chạy | Nhận định |
| --- | --- | ---: | ---: | --- |
| 01 · cam03 | 0–7 | 1,4 | 2,9 | khớp |
| 01 · cam03 | 10–19 | 18,5 | 20,4 | cả hai lệch như nhau: calibration |
| 03 · cam05 | 0–7 | 2,0 | 13,6 | chỉ xe chạy lệch: đồng bộ |
| 03 · cam05 | 10–19 | 2,1 | 5,0 | khoảng cách giảm, dưới ngưỡng 6 px |

Lượt ảnh khớp với số liệu: seq01 frame 17 cam03 thấy hộp xe đỗ cùng lệch trái (calibration); seq03 frame 4 cam05 thấy chỉ xe chạy track 10 lệch (đồng bộ).

Nhánh C: không áp dụng, nhóm làm nhánh A.

## Kiểm chéo bằng số liệu (labels.json + LiDAR, không mở ảnh)

Ảnh không quyết định được ở `yaw_flip`, `implied_speed`, `size_plausible`, nên ba cờ này được xác nhận bằng số liệu dưới đây.

| Cờ | Số liệu | Gợi ý |
| --- | --- | --- |
| seq01 track 3, `size_drift` | dài 4,35 m đến frame 9, thành 5,44 m từ frame 10; vị trí đứng yên, số điểm LiDAR không đổi nhiều (352–393) | nhãn đổi kích thước (LBL) |
| seq03 track 2, `yaw_flip` | xe đỗ, yaw -180° thành 0° ở frame 6–9 rồi trở lại; vị trí và số điểm giữ nguyên | nhãn lật hướng (LBL) |
| seq03 track 4 và 6, `implied_speed` | frame 12 hai track đổi chỗ cho nhau (x khoảng 23,0 và 31,5) | đổi ID (LBL) |
| seq04 track 5, `size_plausible` | dài 9,50 m cố định cả 20 frame; điểm LiDAR chỉ trải 4,77 m | kích thước sai (LBL); ảnh bị che nên chưa loại trừ được xe dài bằng ảnh |
| seq04 track 90, `no_support` | 0 điểm LiDAR ở các frame 4, 8, 11; chỉ tồn tại frame 4–11 | box ma (LBL/MDL) |
