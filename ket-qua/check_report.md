# Bảng đúng/sai của bộ kiểm tra · Day 27

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | người xem: AI |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | người xem: AI |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | người xem: AI |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | người xem: AI |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | người xem: AI |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | người xem: AI |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 | người xem: AI; dựa trên labels, ảnh không phân biệt |

### Sequence 05 (hold-out, chạy một lần với ngưỡng tại tag `lock-d27`)

| Luật | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| calib_step | 1 | 1 | 1 | 0 | 1/1 | cam01 frame 12–19, 0,75 độ; người xem: AI |
| implied_speed | 2 | 2 | 2 | 0 | 2/2 | track 3 và 8 đổi chỗ ở frame 15; dựa trên labels |

Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó: seq02 không có cờ nào với ngưỡng đề xuất; chưa chỉnh ngưỡng, nhóm cần xem lại có quá lỏng không.

Phân biệt đồng bộ và calibration (trung vị px, từ script, chưa xác nhận bằng ảnh):

| Sequence · camera | Frame | Xe đỗ | Xe chạy | Nhận định |
| --- | --- | ---: | ---: | --- |
| 01 · cam03 | 0–7 | 1,4 | 2,9 | khớp |
| 01 · cam03 | 10–19 | 18,5 | 20,4 | cả hai lệch như nhau: calibration |
| 03 · cam05 | 0–7 | 2,0 | 13,6 | chỉ xe chạy lệch: đồng bộ |
| 03 · cam05 | 10–19 | 2,1 | 5,0 | khoảng cách giảm, dưới ngưỡng 6 px |

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm đã xác nhận; đây là ước lượng).

## Kiểm chéo bằng số liệu (labels.json + LiDAR, không mở ảnh)

Các lượt mở ảnh ghi người xem là **AI** trong `audit_log.csv` (8 lượt). Ảnh không quyết định được ở `yaw_flip`, `implied_speed`, `size_plausible`; ba loại này dựa trên số liệu (track 5: điểm LiDAR trải 4,77 m, hộp 9,50 m). Người trong nhóm nên xem lại.

| Cờ | Số liệu | Gợi ý |
| --- | --- | --- |
| seq01 track 3, `size_drift` | dài 4,35 m đến frame 9, thành 5,44 m từ frame 10; vị trí đứng yên, số điểm LiDAR không đổi nhiều (352–393) | nhãn đổi kích thước (LBL) |
| seq03 track 2, `yaw_flip` | xe đỗ, yaw -180° thành 0° ở frame 6–9 rồi trở lại; vị trí và số điểm giữ nguyên | nhãn lật hướng (LBL) |
| seq03 track 4 và 6, `implied_speed` | frame 12 hai track đổi chỗ cho nhau (x khoảng 23,0 và 31,5) | đổi ID (LBL) |
| seq04 track 5, `size_plausible` | dài 9,50 m cố định cả 20 frame | kích thước sai (LBL), nên xem ảnh để loại trừ xe dài |
| seq04 track 90, `no_support` | 0 điểm LiDAR ở các frame 4, 8, 11; chỉ tồn tại frame 4–11 | box ma (LBL/MDL) |
