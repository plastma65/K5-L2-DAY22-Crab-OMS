# Ghi chú làm việc — Nguyễn Đức Hạnh (vai C)

MSSV: 2A202603344 · tài khoản GitHub: `duchanhdev` · CVAT: `duchanhdev`

## Phạm vi

Sửa prelabel OMS trên 10 ảnh `d22_wb11.jpg`–`d22_wb20.jpg` của ca chiều (`class-b`).
Không gán pose (vai C không được giao pose). Task CVAT: `class-b-Crab-C-OMS` (id 67), job #58.

## Cách làm

1. Giải nén `class-b-student.zip` ra ngoài repo (`C:\Hanh\Lab\class-b-student`), chạy
   `python -m oms_lab install-pack --pack "..\class-b-student"`.
2. Dựng task CVAT bằng `python -m src.setup_cvat_task_c`: upload 10 ảnh JPEG gốc
   (`client_files[i]`), gắn label set `config/cvat_oms_labels.json`, import prelabel
   `data/prelabels/work_noisy.xml` (CVAT 1.1).
3. Sửa từng box theo ảnh và `docs/GUIDELINE.md` — không tin prelabel.
4. Export: `python -m src.export_cvat_parts --task-id 67 --out parts/before/C_oms.xml`
   (Actions → Export task dataset → CVAT for images 1.1, tắt Save images), xoá `<meta>`.

## Ảnh đã làm

| Ảnh | Nội dung | Ghi chú |
|---|---|---|
| `d22_wb11.jpg` | 2 person: S3 (adult), S5 (adult) | Xoá box prelabel `seat=S1` — camera không thấy S1 |
| `d22_wb12.jpg` | person S3 + item S5 | Prelabel gán thùng carton S5 thành person (adult, fastened) → đổi thành item S5; person S3 thiếu belt → điền `belt=not_fastened` |
| `d22_wb13.jpg` | child_seat S3 + **person S3 (child)** + item S5 | Lượt after: thêm person trẻ S3 theo review |
| `d22_wb14.jpg` | 1 person S3 | Xoá 2 box person trùng (prelabel có 3 box cùng S3) |
| `d22_wb15.jpg` | person S3 (adult) + person S5 (child) + child_seat S5 | Xoá 2 box person trùng; bật `can_review` cho box trẻ |
| `d22_wb16.jpg` | item S3 + child_seat S5 (trống) | Prelabel gán ba lô S3 thành person (adult, fastened) → đổi thành item S3 |
| `d22_wb17.jpg` | person S3 (child) + child_seat S3 + child_seat S5 | Bật `can_review` cho box trẻ |
| `d22_wb18.jpg` | person S3 (child) + child_seat S3 + child_seat S5 | Bật `can_review` cho box trẻ |
| `d22_wb19.jpg` | person S5 + item S3 | Prelabel gán ba lô S3 thành person (adult, fastened) → đổi thành item S3; person S5 thiếu belt → điền `belt=not_fastened` |
| `d22_wb20.jpg` | person S5 (child) + child_seat S3 + child_seat S5 | Bật `can_review` cho box trẻ |

## Lỗi prelabel đã sửa

| Ảnh | Lỗi prelabel | Cách sửa |
|---|---|---|
| `d22_wb11.jpg` | person `seat=S1` (không tồn tại trên camera này) | Xoá box, vẽ lại S3 |
| `d22_wb12.jpg` | Thùng carton S5 bị gán thành person (`age=adult`, `belt=fastened`); person S3 thiếu belt | Đổi đồ vật thành `item` S5; điền `belt=not_fastened` cho person S3 |
| `d22_wb14.jpg` | 3 person S3 gần trùng nhau | Xoá 2 box thừa |
| `d22_wb15.jpg` | 2 person S3 trùng; 2 person S5 trùng | Xoá box thừa |
| `d22_wb16.jpg` | Ba lô S3 bị gán thành person (`age=adult`, `belt=fastened`) | Đổi đồ vật thành `item` S3; giữ `child_seat` S5 (trống) |
| `d22_wb19.jpg` | Ba lô S3 bị gán thành person (`age=adult`, `belt=fastened`); person S5 thiếu belt | Đổi đồ vật thành `item` S3; điền `belt=not_fastened` cho person S5 |

## Ca khó / chỗ chưa chắc

- `d22_wb13.jpg`: lượt after thêm `person` trẻ ở S3 theo đối chiếu với bản độc lập của Lâm.
  Box trẻ nằm trong vùng ghế trẻ, `belt=unknown` (không thấy dây chéo vai–hông trên người trẻ),
  `can_review=true` để reviewer xác nhận. Vẫn ghi lại đây là ca cần người review kiểm lại.
- `d22_wb15.jpg`, `d22_wb17.jpg`, `d22_wb20.jpg`: box `child_seat` và box `person` trẻ nằm
  gần nhau; hai box cùng seat là bình thường theo guideline nhưng cần review xác nhận
  đúng người trẻ ngồi ghế nào.
- `d22_wb17.jpg`, `d22_wb18.jpg`, `d22_wb20.jpg`: đánh dấu `age=child` dựa trên kích thước
  và ngai trẻ thấy trong ảnh, không đo tuổi bằng pixel — đã bật `can_review` để reviewer
  xác nhận.
- `d22_wb20.jpg`: hai box `child_seat` có tọa độ giống hệt box ở ảnh khác (S3 giống `wb18`,
  S5 giống `wb16`/`wb17`) nên đã kiểm lại trực tiếp trên ảnh — cả hai đều ôm đúng ghế trong
  wb20 nên giữ nguyên, không chỉnh.

## Lỗi đã sửa ở lượt after

Lượt after làm theo lời reviewer (đối chiếu bản độc lập của vai D ở `qc/independent/oms_r2.xml`).

| Ảnh | Lỗi reviewer nêu | Cách sửa |
|---|---|---|
| `d22_wb13.jpg` | Lâm thấy một trẻ trong ghế S3 mà bản của tôi không có | Thêm `person` S3, `age=child`, `belt=unknown`, `can_review=true`, bbox `(166.10, 381.70, 338.50, 606.70)`. Đây là ca có thể khiến cả bài bị Rework nên đã làm cẩn thận nhất |
| `d22_wb15.jpg` | Belt của trẻ ở S5 để `not_fastened`, phải theo quy ước mới | Đổi `belt` S5 (child) → `unknown` |
| `d22_wb15.jpg` | Kiểm lại `occluded` ở S3 theo quy ước (người bị cắt ở mép ảnh không tính là occluded) | Tắt `occluded` (box S3 chạm mép trái, ybr=639) |
| `d22_wb17.jpg` | Belt của trẻ ở S3 → `unknown` | Đổi `belt` S3 (child) → `unknown` |
| `d22_wb17.jpg` | Kiểm lại `occluded` ở child_seat S3 | Tắt `occluded` (ghế chạm mép trái, ybr=639) |
| `d22_wb18.jpg` | Kiểm belt của trẻ (cùng quy ước) | Đổi `belt` S3 (child) → `unknown` |
| `d22_wb20.jpg` | Kiểm belt của trẻ (cùng quy ước) | Đổi `belt` S5 (child) → `unknown` |
| `d22_wb20.jpg` | Hai box `child_seat` còn tọa độ chép từ ảnh khác trong prelabel | Đã kiểm lại từng box trên ảnh: `child_seat S3` `(69.00, 329.00, 387.00, 639.00)` và `child_seat S5` `(551.00, 210.00, 824.00, 633.00)` đều ôm đúng ghế trong wb20 nên giữ nguyên |
| `d22_wb11.jpg` | Kiểm lại `occluded` ở S3 và S5 | Tắt `occluded` cho cả hai (cả hai box chạm mép ảnh) |

Quy ước chung đã áp dụng cho toàn bộ 10 ảnh:

- Trẻ ngồi ghế trẻ mà không thấy dây chéo vai–hông → `belt=unknown` (không để `not_fastened`).
  Đã áp dụng cho cả 5 box trẻ: `wb13` S3, `wb15` S5, `wb17` S3, `wb18` S3, `wb20` S5.
- `occluded` chỉ bật khi có vật che người hoặc ghế; người bị cắt ở mép ảnh không tính là
  `occluded`. Sau khi sửa, **không còn box nào bật `occluded`** trong 10 ảnh của tôi.
- Mọi box `age=child` đều có `can_review=true`.

## Tự kiểm

```text
python -m oms_lab normalize --input parts/before/C_oms.xml --manifest work/images.jsonl --out work/c_before
python -m oms_lab check --input work/c_before --out reports/c_before --config config/lab.yaml
```

Kết quả lượt before: `{"n_images": 10, "n_boxes": 23, "n_poses": 0, "n_error": 0, "n_review": 4}`
4 REVIEW đều là `R_PENDING` ("can_review is set") ở `d22_wb15`, `d22_wb17`, `d22_wb18`,
`d22_wb20` — đúng trạng thái chờ reviewer xác nhận tuổi.

```text
python -m oms_lab normalize --input parts/after/C_oms.xml --manifest work/images.jsonl --out work/c_after
python -m oms_lab check --input work/c_after --out reports/c_after --config config/lab.yaml
```

Kết quả lượt after: `{"n_images": 10, "n_boxes": 24, "n_poses": 0, "n_error": 0, "n_review": 5}`
5 REVIEW đều là `R_PENDING` ở `d22_wb13`, `d22_wb15`, `d22_wb17`, `d22_wb18`, `d22_wb20` — đều là
cờ `can_review` trên box trẻ, không có lỗi cấu trúc nào.

## So sánh lượt before / after

| | Trước | Sau |
|---|---|---|
| Số box | 23 | 24 |
| Lỗi ERROR | 0 | 0 |
| REVIEW | 4 | 5 |
| Box trẻ có `belt=unknown` | 0/4 | 5/5 |
| Box bật `occluded` | 12 | 0 |
| Box `child_seat` | 8 | 8 |

Khác biệt chính: thêm 1 `person` trẻ ở `wb13` (S3), đổi `belt` của mọi box trẻ sang `unknown`,
và tắt toàn bộ cờ `occluded` theo quy ước mới.
