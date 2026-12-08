# Báo cáo cá nhân Day 22 OMS — Trần Tuấn Anh (2A202603230)

## Phần việc phụ trách

Vai **E — trưởng nhóm và reviewer** nhóm Crab (ca chiều `class-b`, 20 ảnh `d22_wb01`–`d22_wb20`).

- Điều phối: điền `TEAM.md` (MSSV cả nhóm), viết `plan.md` phân công vai A–D, ảnh và tệp mỗi người tự commit; chuyển quy trình sang CVAT local (mỗi người một task, export vào `parts/`).
- Chuẩn bị: cài gói `class-b` (`install-pack`), chạy checker trên prelabel `work_noisy.xml` (3 ERROR, 1 REVIEW) và gửi C checklist lỗi prelabel.
- Công cụ: viết `src/merge_parts.py` gộp XML của từng thành viên thành `exports/before` và `exports/after` (OMS 20 ảnh, pose 8 ảnh, không `<meta>`), kèm `tests/test_merge_parts.py`.
- Review và QC: đối chiếu lượt độc lập của D với bản chính trên 5 ảnh OMS và 3 ảnh pose, lập `qc/review_log.csv`, `qc/qc_form.csv`, viết `report/team/group_report.md`, đề xuất quyết định bàn giao, chạy `strip-metadata`, `verify-submission` và gắn tag nộp bài.

## Đóng góp và kiểm chéo

- Kiểm chéo phần của cả bốn thành viên trước khi gộp: tên ảnh, kích thước theo manifest, khối `<meta>` (phát hiện XML before của B còn tài khoản và email CVAT, đã xoá).
- Đối chiếu D với bản chính bằng IoU, thuộc tính và khoảng cách điểm pose; mở ảnh kiểm các ca bất đồng và ghi từng ca vào review log với trạng thái và lý do.
- Giữ bằng chứng before/after: khi B ghi bản sửa đè lên `parts/before/`, yêu cầu chuyển sang `parts/after/` và trả `parts/before/` về commit gốc; `exports/before` gộp từ bản gốc trước đó.
- Chốt quy ước nhóm sau review: belt `unknown` cho trẻ trên ghế trẻ không thấy dây chéo vai–hông; `occluded` chỉ khi có vật che; pose ID chẵn ở phải ảnh.

**Ca đã giải quyết — pose đảo trái/phải (B, `wb08` S3/S5, `wb09` S5, `wb20` S5):** bản before lệch D trung vị 59–92 px. Thử đổi cặp ID 2↔3, …, 16↔17 thì còn 5–9 px, cho thấy B đặt đúng vị trí nhưng đánh ID theo trái/phải của người trong ảnh thay vì theo ảnh (vai 6 ở x=576, vai 7 ở x=726 trên `wb08` S5). B đổi nhãn cặp; after không còn điểm nào lệch D quá 20 px.

**Ca đã giải quyết — `wb13` S3:** bản chính không có person, D gán trẻ S3, còn B vẽ skeleton S3. Xem ảnh tăng sáng thấy chân em bé trong ghế trẻ quay lưng, không thấy đầu. Kết luận: C thêm box person child S3 (`can_review=true`) để tránh lỗi bỏ sót trẻ; B bỏ skeleton vì không có mốc đầu ID 1–5 nên ngoài scope pose.

## Bằng chứng

- Kết quả checker: prelabel 3 ERROR / 1 REVIEW; before 2 ERROR (`E_POSE_GEOM` `wb08`, `wb09`) / 7 REVIEW; after 0 ERROR / 8 REVIEW (`R_PENDING` box trẻ). `verify-submission`: format và schema OK.
- Review log: `qc/review_log.csv` các dòng `wb08`, `wb09`, `wb20` (pose đảo trái/phải), `wb13` (thiếu trẻ, skeleton ngoài scope), `wb12`, `wb16`, `wb19` (đồ vật bị gán thành person).
- Phiếu QC: `qc/qc_form.csv` 8 mục.
- Báo cáo nhóm: `report/team/group_report.md` mục "Before/after và ca khó" và "QC và quyết định bàn giao".
- Công cụ: `src/merge_parts.py`, `tests/test_merge_parts.py`, `src/README.md`.
- Commit của tôi trên `main`: `TEAM.md`, `plan.md`, `qc/pack_manifest.jsonl`, `src/`, `exports/`, `qc/`, báo cáo nhóm.

Dùng Claude (AI) để hỗ trợ viết công cụ gộp, đọc kết quả checker và soạn nháp tài liệu QC; các kết luận trên ảnh do tôi kiểm lại.
