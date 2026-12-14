# Quyết định bàn giao · Day 27

BẢN NHÁP từ số liệu script (AI hỗ trợ), chưa mở ảnh lượt nào. Nhóm xác nhận rồi sửa quyết định.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03 từ frame 8 | Hold | Frame 10–19: xe đỗ 18,5 px, xe chạy 20,4 px (trước frame 8: 1,4 và 2,9); cờ calib_step 1,10 độ | SNS. Xác nhận ảnh xe đỗ; hiệu chỉnh rồi đo lại dưới 0,5 độ |
| 01 | track 3, frame 10–19 | Hold | size_drift 25 % | Nghi LBL. Xem ảnh, giữ kích thước không đổi suốt track |
| 02 | cả 3 camera | Hold | 0 cờ; trung vị xe đỗ/chạy 1,6–3,1 px | Mở ít nhất 1 lượt mỗi camera trước khi Release |
| 03 | cam05, frame 0–9 | Hold | Frame 0–7: xe đỗ 2,0 px, xe chạy 13,6 px; cờ moving_only 9,7 px | Đồng bộ, SNS hoặc PRC. Kiểm timestamp và xác nhận ảnh xe chạy |
| 03 | track 2, frame 6–9 | Hold | yaw_flip, bước nhảy 180 độ | Nghi LBL. Xem hướng box |
| 03 | track 4 và 6, frame 11–12 | Hold | implied_speed 84 m/s, cả hai cùng frame | Nghi LBL (đổi ID). Xem ảnh hai track |
| 04 | track 5, frame 0–19 | Hold | dài 9,50 m, ngoài khoảng 3–6 m | Nghi LBL. Xem ảnh xem có phải xe con |
| 04 | track 90, frame 4–11 | Hold | dưới 10 điểm LiDAR trong box | Nghi box ma, LBL hoặc MDL. Xem ảnh |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
