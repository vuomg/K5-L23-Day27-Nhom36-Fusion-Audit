# Báo cáo cá nhân — Nguyễn Quốc Vương (2A202604052)

File phụ trách: `ket-qua/track_health_01.csv`, `ket-qua/track_health_02.csv`, `ket-qua/track_health_03.csv`, `ket-qua/track_health_04.csv`, `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/tinh-nang/duyet_co.py`.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quốc Vương
- MSSV: 2A202604052
- Email: vug10032004@gmail.com
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: bản đề xuất trong `thresholds.yaml` do AI soạn khi tôi điều phối chạy script; ví dụ `moving_speed_ms: 1.0` vì xe đỗ 0–0,75 m/s, xe chạy 6,77–13,36 m/s.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): tôi chưa tự xem; các lượt trong `audit_log.csv` do AI mở (ví dụ seq01 / frame 17 / track 5 / cam03, `calib_step` đúng vì hộp xe đỗ cùng lệch trái).
- Một lần đổi ý khi thấy số liệu mới: ...
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: ...

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): được phân công `ket-qua/track_health_01.csv`, `ket-qua/track_health_02.csv`, `ket-qua/track_health_03.csv`, `ket-qua/track_health_04.csv`, `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/tinh-nang/duyet_co.py`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: ...
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: ...
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: ...
