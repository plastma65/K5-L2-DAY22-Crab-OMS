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
| `d22_wb12.jpg` | 1 person S3 + 1 item S5 | Xoá 2 box person trùng vị trí |
| `d22_wb13.jpg` | child_seat S3 + item S5 | Prelabel giữ nguyên, không có lỗi |
| `d22_wb14.jpg` | 1 person S3 | Xoá 2 box person trùng (prelabel có 3 box cùng S3) |
| `d22_wb15.jpg` | person S3 (adult) + person S5 (child) + child_seat S5 | Xoá 2 box person trùng; bật `can_review` cho box trẻ |
| `d22_wb16.jpg` | person S3 (fastened) + child_seat S5 | Xoá box `item` trùng bbox với person S3 |
| `d22_wb17.jpg` | person S3 (child) + child_seat S3 + child_seat S5 | Bật `can_review` cho box trẻ |
| `d22_wb18.jpg` | person S3 (child) + child_seat S3 + child_seat S5 | Bật `can_review` cho box trẻ |
| `d22_wb19.jpg` | person S5 + item S3 | Xoá 1 box person trùng; xoá box `item` trùng bbox với person S3 |
| `d22_wb20.jpg` | person S5 (child) + child_seat S3 + child_seat S5 | Bật `can_review` cho box trẻ |

## Lỗi prelabel đã sửa

| Ảnh | Lỗi prelabel | Cách sửa |
|---|---|---|
| `d22_wb11.jpg` | person `seat=S1` (không tồn tại trên camera này) | Xoá box, vẽ lại S3 |
| `d22_wb12.jpg` | 2 person S3 trùng bbox; 1 person S5 bị gán thêm `item` cùng bbox | Xoá box thừa, giữ đúng nhãn |
| `d22_wb14.jpg` | 3 person S3 gần trùng nhau | Xoá 2 box thừa |
| `d22_wb15.jpg` | 2 person S3 trùng; 2 person S5 trùng | Xoá box thừa |
| `d22_wb16.jpg` | person S3 có thêm `item` cùng bbox | Xoá box `item` trùng |
| `d22_wb19.jpg` | 2 person S5 trùng; person S3 có thêm `item` cùng bbox | Xoá box thừa |

## Ca khó / chỗ chưa chắc

- `d22_wb13.jpg`: prelabel để `item` ở S5 nhưng không có person nào ở S5. Không tự thêm box
  khi ảnh không cho thấy rõ người — cần người review kiểm lại.
- `d22_wb15.jpg`, `d22_wb17.jpg`, `d22_wb20.jpg`: box `child_seat` và box `person` trẻ nằm
  gần nhau; hai box cùng seat là bình thường theo guideline nhưng cần review xác nhận
  đúng người trẻ ngồi ghế nào.
- `d22_wb17.jpg`, `d22_wb18.jpg`, `d22_wb20.jpg`: đánh dấu `age=child` dựa trên kích thước
  và ngai trẻ thấy trong ảnh, không đo tuổi bằng pixel — đã bật `can_review` để reviewer
  xác nhận.

## Lỗi đã sửa ở lượt after

(chưa có — lượt after làm sau khi reviewer đối chiếu bản độc lập của vai D)

## Tự kiểm

```text
python -m oms_lab normalize --input parts/before/C_oms.xml --manifest work/images.jsonl --out work/c_before
python -m oms_lab check --input work/c_before --out reports/c_before --config config/lab.yaml
```

Kết quả: `{"n_images": 10, "n_boxes": 23, "n_poses": 0, "n_error": 0, "n_review": 4}`
4 REVIEW đều là `R_PENDING` ("can_review is set") ở `d22_wb15`, `d22_wb17`, `d22_wb18`,
`d22_wb20` — đúng trạng thái chờ reviewer xác nhận tuổi.
