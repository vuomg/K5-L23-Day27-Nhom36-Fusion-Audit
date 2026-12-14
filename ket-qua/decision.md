# Quyết định bàn giao · Day 27

BẢN NHÁP từ số liệu script (AI hỗ trợ), ảnh do AI mở (8 lượt, xem `audit_log.csv`). Người trong nhóm cần soát lại.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03 từ frame 8 | Rework | Frame 10–19: xe đỗ 18,5 px, xe chạy 20,4 px (trước frame 8: 1,4 và 2,9); cờ calib_step 1,10 độ | SNS. Hiệu chỉnh rồi đo lại dưới 0,5 độ |
| 01 | track 3, frame 10–19 | Rework | size_drift 25 % | LBL. Giữ kích thước không đổi suốt track |
| 02 | cả 3 camera | Hold | 0 cờ; trung vị xe đỗ/chạy 1,6–3,1 px | Mở ít nhất 1 lượt mỗi camera trước khi Release |
| 03 | cam05, frame 0–9 | Rework | Frame 0–7: xe đỗ 2,0 px, xe chạy 13,6 px; cờ moving_only 9,7 px | Đồng bộ, SNS hoặc PRC. Kiểm timestamp, đo lại xe chạy |
| 03 | track 2, frame 6–9 | Rework | yaw_flip, bước nhảy 180 độ | LBL. Sửa yaw frame 6–9 |
| 03 | track 4 và 6, frame 11–12 | Rework | implied_speed 84 m/s, cả hai cùng frame | LBL. Đổi lại ID từ frame 12 |
| 04 | track 5, frame 0–19 | Rework | dài 9,50 m, ngoài khoảng 3–6 m | LBL. Sửa chiều dài theo điểm LiDAR (trải 4,77 m) |
| 04 | track 90, frame 4–11 | Rework | dưới 10 điểm LiDAR trong box | LBL hoặc MDL. Xóa track 90 |
| 05 | cam01 từ frame 12 | Rework | calib_step 0,75 độ; frame 7–19 xe đỗ 12,1 px, xe chạy 11,0 px (frame 0–6: 1,9 và 1,7) | SNS. Hiệu chỉnh rồi đo lại dưới 0,5 độ |
| 05 | track 3 và 8, frame 14–15 | Rework | implied_speed 95 và 91 m/s; hai track đổi chỗ | LBL. Đổi lại ID từ frame 15 |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
