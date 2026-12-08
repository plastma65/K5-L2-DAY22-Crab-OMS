# Báo cáo cá nhân Day 22 OMS

**Họ tên:** Nguyễn Đức Hạnh · **MSSV:** 2A202603344 · **Vai:** C — Sửa prelabel

## Phần việc phụ trách

Sửa prelabel OMS trên 10 ảnh `d22_wb11.jpg`–`d22_wb20.jpg` của ca chiều (`class-b`),
trong task CVAT `class-b-Crab-C-OMS` (id 67, job #58). Không gán pose — vai C không được giao pose.

Đã làm:
- Dựng task CVAT local riêng cho 10 ảnh của mình: upload JPEG gốc từ gói `class-b-student`,
  gắn label set `config/cvat_oms_labels.json` (`person` / `child_seat` / `item` với thuộc tính
  `seat`, `age`, `belt`, `can_review`), import prelabel `data/prelabels/work_noisy.xml` (CVAT 1.1).
- Lượt **before**: sửa từng box theo ảnh và `docs/GUIDELINE.md`, không tin prelabel — xoá 10 box
  prelabel sai hoặc trùng vị trí, vẽ lại box đúng ghế, bật `can_review` trên 4 box trẻ.
  Kết quả: 23 box, 0 lỗi ERROR.
- Lượt **after**: sửa theo lời reviewer, đối chiếu với bản độc lập của Lâm ở
  `qc/independent/oms_r2.xml`. Thêm 1 `person` trẻ ở `wb13`, đổi `belt` của mọi box trẻ sang
  `unknown`, tắt toàn bộ cờ `occluded` theo quy ước mới, và kiểm lại 2 box `child_seat` ở `wb20`.
  Kết quả: 24 box, 0 lỗi ERROR.
- Export cấp task (CVAT for images 1.1, tắt Save images), bỏ khối `<meta>`, ghi
  `parts/before/C_oms.xml` và `parts/after/C_oms.xml`.
- Ghi `notes/C_NguyenDucHanh.md` (ảnh đã làm, ca khó, lỗi prelabel đã sửa, lỗi đã sửa ở lượt after).

## Đóng góp và kiểm chéo

**Đóng góp chính:** làm trọn phần OMS của 10 ảnh `wb11`–`wb20` — 24 box sau lượt after,
không có skeleton. Các lỗi đã sửa gồm: lỗi seat layout (`S1` không tồn tại trên camera Zoe
hàng sau), box trùng vị trí, 3 đồ vật bị gán nhầm thành `person` (`age=adult`, `belt=fastened`)
ở `wb12` S5 (thùng carton), `wb16` S3 và `wb19` S3 (ba lô), cùng 4 cờ `can_review` còn thiếu
trên box trẻ. Ba đồ vật đã được đổi đúng thành `item`; person S3 ở `wb12` được bổ sung
`belt=not_fastened`, person S5 ở `wb19` được bổ sung `belt=not_fastened`.

**Kiểm chéo:** đối chiếu lại từng ảnh với `docs/GUIDELINE.md` (seat theo chỗ hông đặt,
`belt=fastened` chỉ khi thấy dây chéo vai–hông, `child_seat` trống vẫn phải gán,
`age=child` phải bật `can_review`). Đã kiểm cả trường hợp `child_seat` trùng vị trí `person`
trẻ ở `wb17`, `wb18`, `wb20` — theo guideline hai box cùng seat là bình thường nên giữ cả hai,
không xoá box nào.

**Một ca mình đã giải quyết:** `d22_wb19.jpg` — prelabel gán nhầm ba lô S3 thành
`person` (`age=adult`, `belt=fastened`), còn person S5 thiếu belt. Đã đổi ba lô thành
`item` S3 và điền `belt=not_fastened` cho person S5. Nhãn cuối là person S5 + item S3;
thuộc tính belt chỉ áp dụng cho person, không áp dụng cho item.

**Một ca lượt after đã giải quyết:** `d22_wb20.jpg` — hai box `child_seat` có tọa độ trùng
nguyên với box ở ảnh khác (S3 giống hệt `wb18`, S5 giống hệt `wb16`/`wb17`), tức là toạ độ
chép từ prelabel. Đã kiểm lại trực tiếp trên ảnh: cả hai box đều ôm đúng ghế trong wb20 nên
giữ nguyên, không chỉnh — và ghi rõ kết luận này vào `notes/C_NguyenDucHanh.md` để reviewer
đối chiếu.

## Bằng chứng

| Mục | Bằng chứng |
|---|---|
| Tệp nộp lượt before | `parts/before/C_oms.xml` (10 ảnh, 23 box, 0 skeleton, không có `<meta>`) |
| Tệp nộp lượt after | `parts/after/C_oms.xml` (10 ảnh, 24 box, 0 skeleton, không có `<meta>`) |
| Ghi chú làm việc | `notes/C_NguyenDucHanh.md` (có bảng "Lỗi đã sửa ở lượt after") |
| Task CVAT | `class-b-Crab-C-OMS` (task id 67), job #58, 10 ảnh `d22_wb11`–`d22_wb20` |
| Lỗi prelabel đã sửa | `wb11` (S1), `wb12`, `wb14`, `wb15`, `wb16`, `wb19` — xem bảng trong `notes/C_NguyenDucHanh.md` |
| Lỗi đã sửa ở lượt after | `wb13` (thêm trẻ S3), `wb15`/`wb17`/`wb18`/`wb20` (belt → `unknown`), `wb11`/`wb15`/`wb17` (tắt `occluded`) |
| Box trẻ đã bật cờ review | `wb13` (S3), `wb15` (S5), `wb17` (S3), `wb18` (S3), `wb20` (S5) — `age=child`, `belt=unknown`, `can_review=true` |
| Tự kiểm lượt before | `python -m oms_lab check --input work/c_before --out reports/c_before --config config/lab.yaml` → `{"n_images": 10, "n_boxes": 23, "n_poses": 0, "n_error": 0, "n_review": 4}` |
| Tự kiểm lượt after | `python -m oms_lab check --input work/c_after --out reports/c_after --config config/lab.yaml` → `{"n_images": 10, "n_boxes": 24, "n_poses": 0, "n_error": 0, "n_review": 5}` |
| 5 REVIEW còn lại | `R_PENDING` ("can_review is set") ở `wb13`, `wb15`, `wb17`, `wb18`, `wb20` — chờ reviewer xác nhận tuổi |
| Đối chiếu độc lập | `qc/independent/oms_r2.xml` (bản của vai D) — dùng để xác định ca `wb13` và đối chiếu box `child_seat` |
| Lệnh chạy lại | `python -m src.export_cvat_parts --task-id 67 --out parts/after/C_oms.xml` |
