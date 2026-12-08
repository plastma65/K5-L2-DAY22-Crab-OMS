# Báo cáo cá nhân Day 22 OMS

## Phần việc phụ trách

Vai D — gán độc lập lần 2, ca chiều (`class-b`). Gán OMS độc lập cho `wb08`, `wb11`, `wb13`, `wb15`, `wb17` và pose độc lập cho `wb08`, `wb13`, `wb20`, trong task CVAT riêng, không mở bản của A/B/C. Sản phẩm: `qc/independent/oms_r2.xml` (14 box), `qc/independent/pose_r2.xml` (3 skeleton 17 điểm), `notes/D_DoanTungLam.md`.

## Đóng góp và kiểm chéo

- Dựng prelabel ban đầu bằng công cụ AI hỗ trợ, nạp vào CVAT, rồi tự rà và chỉnh tay các box, điểm khớp và thuộc tính (seat, age, belt, can_review) theo `docs/GUIDELINE.md` trước khi export.
- Tự chạy `oms_lab normalize` và `check` trên hai XML: 0 ERROR, 4 REVIEW do trẻ đã bật `can_review`.
- Một ca đã giải quyết: `wb13` (ảnh rất tối). Ban đầu coi là chân người lớn nằm; sau khi tăng tương phản thấy tất, chân nhỏ nằm trong vải hoa văn trùng hoa văn ghế trẻ ở `wb20`, nên chuyển thành `child_seat` S3 + `person` `child` S3 với `can_review` bật. Ảnh này không vẽ skeleton vì không thấy mốc đầu (không đủ scope).
- Việc đối chiếu bản này với bản A/B/C do reviewer E thực hiện; bất đồng (nếu có) sẽ ghi trong `qc/review_log.csv`.

## Bằng chứng

- Ảnh: `d22_wb08`, `wb11`, `wb13`, `wb15`, `wb17` (OMS); `wb08`, `wb13`, `wb20` (pose).
- Tệp: `qc/independent/oms_r2.xml`, `qc/independent/pose_r2.xml`, `notes/D_DoanTungLam.md`.
- Ca khó: `wb13` (ghế trẻ trong bóng tối, không skeleton), `wb08` người lớn S5 (cúi đầu, mắt tai occluded, cổ chân outside).
