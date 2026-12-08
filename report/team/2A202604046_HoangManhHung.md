# Báo cáo cá nhân Day 22 OMS — Hoàng Mạnh Hùng (2A202604046)

## Phần việc phụ trách

Vai A — annotator ảnh trống, ca chiều `class-b`:

- OMS vẽ mới `d22_wb01`–`d22_wb05` (8 box: 6 `person`, 2 `child_seat`) trên task CVAT local `class-b-Crab-A-OMS`.
- Pose 17 điểm trên `d22_wb01`, `d22_wb03`, `d22_wb04`, `d22_wb05` (4 skeleton) trên task `class-b-Crab-A-Pose`.
- Tệp nộp: `parts/before/A_oms.xml`, `parts/before/A_pose.xml`, `parts/after/A_oms.xml`, `parts/after/A_pose.xml`, ghi chú `notes/A_HoangManhHung.md`.

## Đóng góp và kiểm chéo

- Gán và tự rà 8 câu QC 4 trên phần của mình trước khi push: không có S1/S2, trẻ em đều bật `can_review`, seat của skeleton trùng seat box OMS, box chỉ ôm phần nhìn thấy.
- Ghi các ca biên vào ghi chú: seat sát vùng mơ hồ (wb01 S3 quanh x=336, wb02 S5 x≈670), người nhỏ không ngồi ghế trẻ em ở wb03 giữ `adult`, em bé bị tay cầm ghế sơ sinh che ở wb05 (`belt=unknown`, `occluded`).
- Ca đã giải quyết — **wb01 UNCERTAIN_SCOPE**: ảnh rất tối, người ở S3 chỉ chắc chắn 2 vai và 1 cổ tay visible (dưới ngưỡng 6/17). Theo guideline, không vẽ skeleton nhưng giữ box OMS và ghi `UNCERTAIN_SCOPE`.
- Ca đã giải quyết — **wb05 ghế hồng**: vùng màu hồng phía sau ghế sơ sinh là lưng ghế xe, không phải ghế trẻ em thứ hai, nên chỉ có một `child_seat` S3.
- Sửa theo review của E (lượt after): **wb04 S3**, trẻ trên ghế trẻ em không thấy dây chéo vai–hông → đổi `belt` từ `not_fastened` sang `unknown` theo quy ước nhóm.

## Bằng chứng

- `parts/before/A_oms.xml` vs `parts/after/A_oms.xml`: khác đúng một dòng — `d22_wb04.jpg`, `person` S3, `belt` `not_fastened` → `unknown`. `A_pose.xml` before/after giống nhau.
- Checker (`python -m oms_lab normalize` + `check --config config/lab.yaml`) trên phần A, cả before và after: 0 ERROR, 2 REVIEW `R_PENDING` (can_review của trẻ ở wb04 S3, wb05 S3 — đúng chủ đích).
- Ghi chú chi tiết từng ca: `notes/A_HoangManhHung.md`.
