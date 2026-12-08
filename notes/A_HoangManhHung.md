# Ghi chú A — Hoàng Mạnh Hùng (2A202604046)

## Ảnh đã làm (before)

- OMS: d22_wb01–d22_wb05 → `parts/before/A_oms.xml` (8 box)
- Pose: d22_wb01, d22_wb03, d22_wb04, d22_wb05 → `parts/before/A_pose.xml` (4 skeleton; wb01 không vẽ)
- Checker trên phần A: 0 ERROR, 2 REVIEW (`R_PENDING` can_review ở wb04, wb05 — trẻ em, đúng chủ đích)

## Ca khó

| Ảnh | Seat | Vấn đề | Quyết định |
|---|---|---|---|
| wb01 | S3 | UNCERTAIN_SCOPE: ảnh tối, chỉ chắc 2 vai + 1 cổ tay visible (<6) | Không vẽ skeleton, giữ box OMS |
| wb01 | S3 | Hông sát vùng mơ hồ quanh x=336, không thấy rõ bệ ghế | Chọn S3 |
| wb02 | S5 | Hông x≈670, sát vùng mơ hồ (≤662) | Chọn S5 |
| wb02, wb03 | S5 / S3, S5 | Không thấy dây chéo ngực–hông | belt=not_fastened |
| wb03 | S3 | Người trái (mũ, yếm) nhỏ nhưng không ngồi ghế trẻ em | age=adult; không bật occluded (tay người phải chỉ chạm nhẹ chân) |
| wb03 | S3 | Skeleton người trái đúng 6 visible (mũi, tai phải, 2 vai, 2 khuỷu), mắt bị bóng mũ | Mắt = occluded; đủ scope sát ngưỡng |
| wb05 | S3 | Ghế sơ sinh (child_seat) có em bé, tâm bệ sát x≈336; vùng hồng phía sau là lưng ghế xe, không phải ghế trẻ em | 1 child_seat S3 (dây an toàn S3 ngay bên trái ghế) |
| wb05 | S3 | Em bé: tay cầm ghế sơ sinh che ngực và mặt | belt=unknown, box occluded, điểm đầu occluded |

## Chưa chắc chắn

- Bốn ảnh gốc rất tối; đã tăng sáng hiển thị trên trình duyệt để gán, một số điểm visible có thể lệch quá ±5 px.

## Lỗi đã sửa ở lượt after

| Ảnh | Seat | Lỗi (từ review_log) | Đã sửa |
|---|---|---|---|
| wb04 | S3 | Belt của trẻ: không thấy dây chéo vai–hông, theo quy ước nhóm phải là `unknown` (before để `not_fastened`) — review của E | Đổi `belt=unknown` trên CVAT task OMS, export lại `parts/after/A_oms.xml`; pose không đổi. Checker after: 0 ERROR, 2 REVIEW (`R_PENDING` can_review wb04, wb05) |
