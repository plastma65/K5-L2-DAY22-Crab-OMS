# Báo cáo cá nhân Day 22 OMS

**Họ tên:** Nguyễn Đức Hạnh · **MSSV:** 2A202603344 · **Vai:** C — Sửa prelabel

## Phần việc phụ trách

Sửa prelabel OMS trên 10 ảnh `d22_wb11.jpg`–`d22_wb20.jpg` của ca chiều (`class-b`),
trong task CVAT `class-b-Crab-C-OMS` (job #58). Không gán pose (vai C không được giao pose).

Đã làm:
- Dựng task CVAT local riêng cho 10 ảnh của mình: upload JPEG gốc từ gói `class-b-student`,
  gắn label set `config/cvat_oms_labels.json` (`person` / `child_seat` / `item` với thuộc tính
  `seat`, `age`, `belt`, `can_review`), import prelabel `data/prelabels/work_noisy.xml` (CVAT 1.1).
- Sửa từng box theo ảnh và `docs/GUIDELINE.md`, không tin prelabel: xoá 10 box prelabel sai
  hoặc trùng vị trí, vẽ lại box đúng ghế, đặt `belt` theo bằng chứng thấy dây,
  đánh dấu `age=child` cho các ca trẻ và bật `can_review=true` trên 4 box đó.
- Export cấp task (CVAT for images 1.1, tắt Save images), bỏ khối `<meta>`, ghi
  `parts/before/C_oms.xml`.
- Ghi `notes/C_NguyenDucHanh.md` (ảnh đã làm, ca khó, lỗi prelabel đã sửa).

## Đóng góp và kiểm chéo

**Đóng góp chính:** làm trọn phần OMS của 10 ảnh `wb11`–`wb20` — 23 box sau khi sửa,
không có skeleton. Sửa được toàn bộ lỗi prelabel có trong phần của mình: 1 lỗi seat layout
(`S1` không tồn tại trên camera Zoe hàng sau), 5 lỗi box trùng vị trí (bao gồm 3 ca person bị
gán thêm nhãn `item` với bbox y hệt nhau), và 4 cờ `can_review` còn thiếu trên box trẻ.

**Kiểm chéo:** đối chiếu lại từng ảnh với `docs/GUIDELINE.md` (seat theo chỗ hông đặt,
`belt=fastened` chỉ khi thấy dây chéo vai–hông, `child_seat` trống vẫn phải gán,
`age=child` phải bật `can_review`). Đã kiểm cả trường hợp `child_seat` trùng vị trí `person`
trẻ ở `wb17`, `wb18`, `wb20` — theo guideline hai box cùng seat là bình thường nên giữ cả hai,
không xoá box nào.

**Một ca mình đã giải quyết:** `d22_wb19.jpg` — prelabel có 2 box `person` S5 trùng nhau và
một box `item` có bbox y hệt box `person` S3. Đã xoá box `person` thừa và box `item` trùng,
chỉ giữ lại 1 person S5 và 1 item S3 đúng nhãn, `belt=not_fastened` vì không thấy dây.

## Bằng chứng

| Mục | Bằng chứng |
|---|---|
| Tệp nộp phần mình | `parts/before/C_oms.xml` (10 ảnh, 23 box, 0 skeleton, không có `<meta>`) |
| Ghi chú làm việc | `notes/C_NguyenDucHanh.md` |
| Task CVAT | `class-b-Crab-C-OMS` (task id 67), job #58, 10 ảnh `d22_wb11`–`d22_wb20` |
| Lỗi prelabel đã sửa | `wb11` (S1), `wb12`, `wb14`, `wb15`, `wb16`, `wb19` — xem bảng trong `notes/C_NguyenDucHanh.md` |
| Box trẻ đã bật cờ review | `wb15` (S5), `wb17` (S3), `wb18` (S3), `wb20` (S5) — `age=child`, `can_review=true` |
| Tự kiểm | `python -m oms_lab check --input work/c_before --out reports/c_before --config config/lab.yaml` → `{"n_images": 10, "n_boxes": 23, "n_poses": 0, "n_error": 0, "n_review": 4}` |
| 4 REVIEW còn lại | `R_PENDING` ("can_review is set") ở `wb15`, `wb17`, `wb18`, `wb20` — chờ reviewer xác nhận tuổi |
| Lệnh chạy lại | `python -m src.export_cvat_parts --task-id 67 --out parts/before/C_oms.xml` |
