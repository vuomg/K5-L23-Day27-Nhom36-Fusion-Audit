# Phân công file · Nhom36 · Day 27

Mỗi file chỉ có **một người sửa**. Người khác cần đổi gì thì báo cho chủ file.

T1–T5 đã có kết quả; ảnh xác nhận cờ do **AI** mở. Phần còn trống là 5 báo cáo cá nhân.

## P1 · Ngô Trí Anh (Trưởng guideline)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/thresholds.yaml` | Đã khóa tại tag `lock-d27` | Đọc để giải thích được từng lý do. **Không sửa** vì sequence 05 đã chạy |
| `report/team/2A202604053_NgoTriAnh.md` | **Còn trống** | Tự điền đóng góp và đủ 3 câu Exit ticket |

## P2 · Nguyễn Quốc Vương (Người chạy lệnh)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/track_health_01..04.csv` | Xong | Không cần làm thêm |
| `ket-qua/flags_01..04.csv` | Xong, người xem là AI | Soát lại cột `checked`/`correct`. **Không chạy lại** bộ kiểm tra |
| `ket-qua/flags_holdout.csv` | Xong, đã chạy một lần | **Không chạy lại** |
| `ket-qua/tinh-nang/duyet_co.py` | Xong | Không cần làm thêm |
| `report/team/2A202604052_NguyenQuocVuong.md` | **Còn trống** | Tự điền đóng góp và đủ 3 câu Exit ticket |

## P3 · Nguyễn Thái Dương (Trưởng nhật ký)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/audit_log.csv` | 9/30 lượt, người xem là AI | Soát lại; lượt mới của người trong nhóm ghi thêm dòng |
| `ket-qua/check_report.md` | Đã điền, gồm sequence 05 | Soát lại số liệu và ghi chú |
| `report/team/2A202603207_NguyenThaiDuong.md` | **Còn trống** | Tự điền đóng góp và đủ 3 câu Exit ticket |

## P4 · Nguyễn Tuấn Dũng (Trưởng QC)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `ket-qua/qc6.csv` | Đã điền 15 dòng | Soát lại verdict; camera chưa mở ảnh vẫn Hold |
| `ket-qua/decision.md` | Đã điền | Soát lại quyết định và điều kiện |
| `report/team/2A202603345_NguyenTuanDung.md` | **Còn trống** | Tự điền đóng góp và đủ 3 câu Exit ticket |

## P5 · Trần Khánh Chi (Điều phối)

| File | Hiện trạng | Việc cần làm |
| --- | --- | --- |
| `TEAM.md` | Còn thiếu nhánh A/B/C | Chọn nhánh, soát nhận xét T1 |
| `ket-qua/present.pdf` | Bản nháp đủ 5 slide | Soát lại, sửa rồi xuất lại |
| `report/team/group_report.md` | Đã điền kết quả | Chọn nhánh, soát lại |
| `report/team/2A202603338_TranKhanhChi.md` | **Còn trống** | Tự điền đóng góp và đủ 3 câu Exit ticket |

## Thứ tự làm

1. P2 push nhánh và tag từ máy đang giữ repo: `git push origin HEAD` rồi `git push origin lock-d27`.
2. Bốn người còn lại nhận lời mời, rồi clone: `git clone https://github.com/vuomg/K5-L23-Day27-Nhom36-Fusion-Audit.git`
3. Mỗi người soát file của mình, điền báo cáo cá nhân, commit, `git pull --rebase`, `git push`.
4. P5 kiểm lần cuối: `python -m labkit --checkpoint submit`.
5. Mỗi người tự nộp link fork trên LMS.

Không commit `data/`, ảnh, zip hay mật khẩu. Không dời tag `lock-d27`, không sửa ngưỡng.
