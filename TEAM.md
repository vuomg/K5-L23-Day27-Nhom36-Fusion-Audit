# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): Nhom36
- Lớp / Level: K5 · L23
- Nhánh thực hiện: A / B / C
- Repo nhóm: `K5-L23-Day27-Nhom36-Fusion-Audit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên              | MSSV        | Email                     | Bí danh | Vai trò                                                                                     |
| --: | --------------------- | ----------- | ------------------------- | -------- | -------------------------------------------------------------------------------------------- |
|   1 | Ngô Trí Anh         | 2A202604053 | ngotrianh196@gmail.com    | P1       | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố)            |
|   2 | Nguyễn Quốc Vương | 2A202604052 | vug10032004@gmail.com     | P2       | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp)                    |
|   3 | Nguyễn Thái Dương | 2A202603207 | duongbo0603@gmail.com     | P3       | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối nếu nhóm 4) |
|   4 | Nguyễn Tuấn Dũng   | 2A202603345 | dungn201100@gmail.com     | P4       | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số)                          |
|   5 | Trần Khánh Chi      | 2A202603338 | Trankhanhchii20@gmail.com | P5       | Điều phối`(giữ giờ, 5 slide)`                                                         |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 1–6 (0,4–0,6 m/s, từ labels.json)
- Xe chạy track: 7–10 (6,8–13,4 m/s, từ labels.json)
- Nhân chứng đang bất đồng (nếu có): frame 0, ảnh do AI xem: cuboid khớp ảnh ở các xe nhìn thấy trên cam01, cam03, cam05

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
