# Phân công file · Nhom36 · Day 27

Mỗi file chỉ có **một người sửa**. Người khác cần đổi gì thì báo cho chủ file.

"Nháp" là phần đã sinh từ script, có AI hỗ trợ, **chưa ai mở ảnh xác nhận**.

## P1 · Nguyễn Tuấn Dũng (ngưỡng)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/thresholds.yaml` | Nháp | Đối chiếu 4 bảng `track_health`, sửa và duyệt từng lý do **trước** tag `lock-d27` |
| `report/team/2A202603345_NguyenTuanDung.md` | Còn trống | Tự điền, đủ 3 câu Exit ticket |

## P2 · Nguyễn Quốc Vương (chạy lệnh)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/track_health_01..04.csv` | Đã sinh | Sinh lại nếu dữ liệu đổi |
| `ket-qua/flags_01..04.csv` | Đã sinh, chưa xác nhận | Chạy lại nếu P1 đổi ngưỡng (làm trước khi xem cờ vì chạy lại sẽ xóa cột `checked`/`correct`) |
| `ket-qua/flags_holdout.csv` | Chưa có | Sau tag `lock-d27`, chạy **một lần** trên sequence 05 |
| `ket-qua/tinh-nang/duyet_co.py` | Đã chạy thử bằng dữ liệu giả | Giữ công cụ chạy được |
| `report/team/2A202604052_NguyenQuocVuong.md` | Còn trống | Tự điền, đủ 3 câu Exit ticket |

## P3 · Nguyễn Thái Dương (nhật ký)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/audit_log.csv` | 0/30 lượt | Ghi mọi lượt mở ảnh (tối đa 10 mỗi sequence, 3 mỗi track) |
| `ket-qua/check_report.md` | Có số cờ và bảng xe đỗ / xe chạy | Điền cột đã xem, đúng, sai, precision |
| `report/team/2A202603207_NguyenThaiDuong.md` | Còn trống | Tự điền, đủ 3 câu Exit ticket |

## P4 · Trần Khánh Chi (QC)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/qc6.csv` | Nháp, tất cả Hold | Sửa verdict, nguyên nhân theo ảnh đã xem |
| `ket-qua/decision.md` | Nháp | Như trên; mọi Hold/Rework có điều kiện |
| `report/team/2A202603338_TranKhanhChi.md` | Còn trống | Tự điền, đủ 3 câu Exit ticket |

## P5 · Ngô Trí Anh (điều phối)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `TEAM.md` | Thiếu nhánh và 3 dòng T1 | Cả nhóm xem frame 0 của sequence 01 rồi điền |
| `report/team/group_report.md` | Nháp | Cập nhật sau khi xác nhận cờ và chạy sequence 05 |
| `ket-qua/present.pdf` | Nháp | Sửa theo kết quả đã xác nhận, xuất lại |
| `report/team/2A202604053_NgoTriAnh.md` | Còn trống | Tự điền, đủ 3 câu Exit ticket |

## Thứ tự làm

1. P5 cùng cả nhóm: T1.
2. P1 duyệt ngưỡng, rồi P2 chạy lại cờ nếu ngưỡng đổi.
3. Cả nhóm xem cờ, P3 ghi (trang duyệt cờ chạy trên **một máy** của P3).
4. P2: `python -m labkit --checkpoint flags`, commit, `git tag lock-d27`, push nhánh và tag.
5. P2 chạy sequence 05.
6. P4 chốt quyết định, P5 làm báo cáo và slide, mỗi người viết báo cáo cá nhân.
7. `python -m labkit --checkpoint submit`, push, mỗi người nộp link fork lên LMS.

Trước mỗi lần push: `git pull --rebase`. Không commit `data/`, ảnh, zip hay mật khẩu.
