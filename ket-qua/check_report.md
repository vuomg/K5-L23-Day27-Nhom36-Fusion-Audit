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

Phân biệt đồng bộ và calibration: xe đỗ track … lệch … px, xe chạy track … lệch … px trên cam … frame …–….

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm đã xác nhận; đây là ước lượng).
