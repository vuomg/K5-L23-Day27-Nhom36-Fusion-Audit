# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Nhom36
- Nhánh thực hiện: A / B / C
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `9 / 30` lượt (người xem: AI) (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Chạy một lần với ngưỡng đã khóa: 3 cờ, cả 3 được xác nhận.

- cam01 từ frame 12: lệch calibration (0,75 độ), Rework SNS.
- Track 3 và 8 đổi ID ở frame 15, Rework LBL.
- cam03, cam05: không có cờ, chưa Release vì chưa mở ảnh.

## 4. Quyết định bàn giao và điều kiện

Ảnh do AI mở, nhóm cần soát lại (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- Sequence 01, cam03 từ frame 8: Rework (SNS), lệch calibration (khoảng 19–21 px).
- Sequence 03, cam05 frame 0–9: Rework (SNS), lệch đồng bộ (xe chạy 13,6 px, xe đỗ 2,0 px).
- Lỗi nhãn, Rework (LBL): seq01 track 3; seq03 track 2, 4, 6; seq04 track 5 và 90.
- Sequence 02: không có cờ; chưa Release vì chưa mở ảnh.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
