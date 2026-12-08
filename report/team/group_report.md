# Báo cáo nhóm Day 22 OMS — Nhóm Crab

## Seat map và bộ dữ liệu

- Lớp L2, **ca chiều (`class-b`)**, gói `class-b-student.zip`: 20 ảnh bài làm `d22_wb01.jpg`–`d22_wb20.jpg` (960×640). Cài bằng `install-pack`, SHA-256 khớp; `qc/pack_manifest.jsonl` giữ nguyên.
- Nguồn ảnh: SVIRO RGB Renault Zoe, ảnh render tổng hợp, giấy phép **CC BY-NC-SA 4.0** ([data/licenses/SVIRO.md](../../data/licenses/SVIRO.md)). JPEG, ZIP và `work_noisy.xml` không đưa lên fork public.
- Seat map `zoe_rear_v1` ([config/seat_maps/zoe_rear.json](../../config/seat_maps/zoe_rear.json)): camera nhìn băng sau. S1, S2 `not_present`; S3 trái ảnh, S4 giữa, S5 phải ảnh đều `observable`. Seat theo chỗ hông đặt lên bệ ghế. Bộ ảnh của ca không có người ngồi giữa, bản cuối chỉ dùng S3 và S5.
- Phạm vi: OMS trên 20 ảnh (10 ảnh vẽ mới `wb01`–`wb10`, 10 ảnh sửa prelabel `wb11`–`wb20`); pose 17 điểm trên 8 ảnh `wb01`, `wb03`, `wb04`, `wb05`, `wb08`, `wb09`, `wb13`, `wb20`; gán độc lập lần 2: OMS `wb08`, `wb11`, `wb13`, `wb15`, `wb17` và pose `wb08`, `wb13`, `wb20`.
- Quy trình CVAT local: mỗi thành viên tạo task chỉ chứa ảnh của mình, export CVAT for images 1.1 vào `parts/before/` rồi `parts/after/`; bản độc lập ở `qc/independent/`. Reviewer gộp bằng [src/merge_parts.py](../../src/merge_parts.py) thành `exports/before/` và `exports/after/` (OMS 20 ảnh, pose 8 ảnh, không `<meta>`).

## Before/after và ca khó

| | Ảnh | Box | Skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|
| Prelabel `work_noisy.xml` | 10 | 19 | 0 | 3 | 1 |
| Before | 20 | 39 | 9 | 2 | 7 |
| After | 20 | 40 | 8 | 0 | 8 |

(Số skeleton after là sau khi bỏ skeleton `wb13`, xem dưới.)

**Lỗi prelabel đã sửa (C):** `wb11` person seat S1 (`E_SEAT_LAYOUT`) → S3; `wb12` S3 và `wb19` S5 thiếu `belt` (`E_SCHEMA`); `wb14` box person nhân đôi cùng S3 (`R_DUP_SEAT`) → xoá; ba đồ vật bị gán `person` kèm `belt=fastened` → `item` (thùng carton `wb12` S5, ba lô `wb16` S3 và `wb19` S3).

**Đối chiếu lượt độc lập (D) với bản chính** — chi tiết từng dòng trong [qc/review_log.csv](../../qc/review_log.csv):

| Ca | Before | Reviewer xử lý | After |
|---|---|---|---|
| `wb13` S3 | Bản chính không có person; D gán person child S3 | Xem ảnh (tăng sáng): thấy chân em bé trong ghế trẻ quay lưng | C thêm person child S3, `can_review=true`; IoU với D 0.98 |
| Pose `wb08` S3/S5, `wb09` S5, `wb20` S5 | B đánh ID trái/phải theo người: lệch D trung vị 59–92 px; đổi cặp 2↔3…16↔17 còn 5–9 px | Guideline: ID chẵn = phải ảnh | B đổi nhãn cặp; không còn điểm lệch D quá 20 px |
| Pose `wb08` S5 điểm 16, `wb09` S5 điểm 15 | `E_POSE_GEOM`: tọa độ y > 640 | Ra ngoài khung thì `outside` | 0 `E_POSE_GEOM` |
| `wb08` person S3 | IoU với D 0.76 (cạnh ngắn 185 px cần ≥ 0.85) | Box chưa ôm phần nhìn thấy | IoU 1.00 |
| Belt trẻ `wb08`, `wb15`, `wb17` | `not_fastened` (bản chính) / `unknown` (D) | Quy ước nhóm: trẻ trên ghế trẻ không thấy dây chéo vai–hông → `unknown` | Khớp D |
| occluded `wb11` S3/S5, `wb15` S3, `wb17` child_seat S3 | bật / tắt | Chỉ bật khi có vật che; bị mép ảnh cắt không tính | Khớp D |

Sau lượt after, trên 5 ảnh OMS độc lập: 14/14 box ghép được, IoU ≥ 0.96, label/seat/age/belt khớp 100%; còn chênh cờ `occluded` ở `wb13` (ghi `ignored` kèm lý do trong review log vì `occluded` không thuộc thuộc tính chấm).

**Pose chưa đủ scope:**

- `wb13` S3 (em bé): chỉ thấy chân, không có mốc đầu ID 1–5 nên ngoài scope pose theo guideline; D cùng kết luận. Skeleton before của B đặt mũi ở vùng chân nên đã bỏ ở after; box OMS giữ.
- `wb01` S3: ảnh rất tối, đầu chỉ thấy lờ mờ và dưới 6 điểm visible → `UNCERTAIN_SCOPE`; A quyết định không vẽ skeleton, giữ box OMS.
- `wb03` S3: đúng 6 điểm visible (mũi, tai, 2 vai, 2 khuỷu), sát ngưỡng scope; giữ skeleton.

**Ghi chú nguồn:** lượt độc lập của D dùng công cụ AI dựng nhãn ban đầu rồi rà và chỉnh tay toàn bộ (ghi trong `notes/D_DoanTungLam.md`). Vì vậy mức đồng thuận giữa hai lượt không hoàn toàn là giữa hai người gán độc lập; mọi bất đồng đều được reviewer xem lại trên ảnh.

## QC và quyết định bàn giao

- Phiếu QC 4: [qc/qc_form.csv](../../qc/qc_form.csv) — 8/8 `yes` kèm bằng chứng.
- Review log: [qc/review_log.csv](../../qc/review_log.csv) — mỗi lỗi checker và bất đồng hai lượt một dòng, trạng thái `fixed` / `confirmed` / `ignored` / `open` kèm lý do.
- 8 mục `R_PENDING` còn lại là box trẻ trên ghế trẻ đã bật `can_review` theo guideline; reviewer xác nhận tuổi trên ảnh.

**Quyết định đề xuất: Release.**

Căn cứ theo thứ tự của rubric:

1. Rework: không còn trẻ bị bỏ sót hoặc gán thành người lớn sau review (`wb13` đã thêm; 8 box trẻ đều trên ghế trẻ); không có kiểu lỗi lặp ≥ 3 đơn vị còn mở.
2. Hold: checker after 0 ERROR; trên 5 ảnh độc lập, thuộc tính label/seat/age/belt khớp 100%, box IoU ≥ 0.96.
3. Release: bản OMS cuối qua schema; phiếu QC và review log đủ bằng chứng.

Giới hạn: tỷ lệ lỗi box thật do Coach tính theo gold của ca; nhóm chỉ đo được đồng thuận trên 5 ảnh có lượt độc lập. Belt không có gold đã duyệt, nên bằng chứng belt nằm ở phiếu QC mục 5.

## Phân công và lệnh chạy lại

Phân công và MSSV: [TEAM.md](../../TEAM.md), kế hoạch: [plan.md](../../plan.md). Ghi chú từng vai trong `notes/`, báo cáo cá nhân trong `report/team/`.

Chạy từ gốc repo, đã kích hoạt `.venv`:

```text
python -m oms_lab install-pack --pack "<thư mục giải nén class-b-student>"
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml

python -m src.merge_parts --parts parts/before --manifest work/images.jsonl --out exports/before
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml

python -m src.merge_parts --parts parts/after --manifest work/images.jsonl --out exports/after
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

python -m oms_lab strip-metadata
python -m oms_lab verify-submission
python -m pytest -q
```

Bonus: [src/merge_parts.py](../../src/merge_parts.py) gộp XML của từng thành viên khi dùng CVAT local, dừng khi trùng ảnh, thiếu ảnh, lệch kích thước, ảnh pose sai phạm vi; test trong `tests/test_merge_parts.py`, mô tả ở [src/README.md](../../src/README.md).
