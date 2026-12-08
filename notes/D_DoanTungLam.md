# Ghi chú vai D — Doãn Tùng Lâm (2A202603227)

Ca chiều (`class-b`). Gán độc lập lần 2, trong task CVAT riêng trên máy local, không mở task chính hay XML của A/B/C.

## Phạm vi và tệp
- OMS (task 33, 5 ảnh): `wb08`, `wb11`, `wb13`, `wb15`, `wb17` → `qc/independent/oms_r2.xml` (14 box).
- Pose (task 34, 3 ảnh): `wb08`, `wb13`, `wb20` → `qc/independent/pose_r2.xml` (3 skeleton: `wb08` S3 và S5, `wb20` S5).
- Đã xóa khối `<meta>`. `oms_lab check` trên hai tệp: 0 ERROR, 4 REVIEW `R_PENDING` (box trẻ có `can_review` bật).

## Ca khó / chỗ chưa chắc
- `wb13` (tối): chỉ thấy tất trắng và chân hồng trong vải hoa văn xanh cuộn hai bên, cùng hoa văn với ghế trẻ trống ở `wb20`. Gán `child_seat` S3 + `person` `child` S3 (`can_review` bật, `belt=unknown`). Chưa chắc 100% vì ảnh quá tối. Thùng carton bên phải là `item` S5.
- `wb13` pose: không có skeleton, vì không thấy đầu hay thân (thiếu mốc đầu ID 1–5, dưới 6 điểm visible). Không đủ scope; box OMS vẫn giữ.
- `wb08` người lớn S5: cúi đầu, tóc che mặt nên mắt/tai/mũi để `occluded`; hai cổ chân ra ngoài khung nên `outside`. `belt=not_fastened` vì không thấy dây chéo vai–hông.
- `wb15` người lớn S3: bị cắt bởi mép ảnh trái, cúi người; seat S3 theo vị trí hông. `belt=not_fastened`.
- Trẻ trong ghế (`wb08`, `wb13`, `wb15`, `wb17`): `belt=unknown` vì không thấy dây chéo trên người trẻ.
- Gối, hông trong pose để `occluded` (nằm dưới quần áo); sai số có thể vài chục pixel.

## Cách làm (minh bạch nguồn)
- Bản prelabel ban đầu do công cụ AI hỗ trợ dựng từ ảnh, nạp vào CVAT, sau đó tôi rà và chỉnh tay toàn bộ trước khi export.
