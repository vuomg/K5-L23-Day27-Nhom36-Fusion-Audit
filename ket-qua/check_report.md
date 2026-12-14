# Bảng đúng/sai của bộ kiểm tra · Day 27

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | | | | | |
| moving_only | 03 | 1 | | | | | |
| size_plausible | 04 | 1 | | | | | |
| size_drift | 01 | 1 | | | | | |
| implied_speed | 03 | 2 | | | | | |
| no_support | 04 | 1 | | | | | |
| yaw_flip | 03 | 1 | | | | | do luật size_drift sinh ra |

Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó: seq02 không có cờ nào với ngưỡng đề xuất; chưa chỉnh ngưỡng, nhóm cần xem lại có quá lỏng không.

Phân biệt đồng bộ và calibration (trung vị px, từ script, chưa xác nhận bằng ảnh):

| Sequence · camera | Frame | Xe đỗ | Xe chạy | Nhận định |
| --- | --- | ---: | ---: | --- |
| 01 · cam03 | 0–7 | 1,4 | 2,9 | khớp |
| 01 · cam03 | 10–19 | 18,5 | 20,4 | cả hai lệch như nhau: calibration |
| 03 · cam05 | 0–7 | 2,0 | 13,6 | chỉ xe chạy lệch: đồng bộ |
| 03 · cam05 | 10–19 | 2,1 | 5,0 | khoảng cách giảm, dưới ngưỡng 6 px |

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm đã xác nhận; đây là ước lượng).
