# Ghi chú vai B — Nguyễn Tiến Thịnh (2A202603354)

## Phạm vi và tệp
- OMS: `wb06`–`wb10` → `parts/before/B_oms.xml`; bản đã chỉnh chuyển sang `parts/after/B_oms.xml`.
- Pose: `wb08`, `wb09`, `wb13`, `wb20` → `parts/before/B_pose.xml`; bản đã chỉnh chuyển sang `parts/after/B_pose.xml`.
- Các XML không giữ khối `<meta>`.

## Lỗi đã sửa
- Đảo nhãn trái/phải theo phía ảnh cho các cặp keypoint `2↔3`, `4↔5`, `6↔7`, …, `16↔17` ở wb08 S3/S5, wb09 S5 và wb20 S5.
- Đánh dấu keypoint ngoài khung bằng `outside`; sau khi đổi cặp, wb08 S5 keypoint 17 và wb09 S5 keypoint 14 nằm ngoài khung.
- Chỉnh box người wb08 S3 ôm phần nhìn thấy.
- Đã xóa skeleton S3 ở wb13 khỏi lượt after theo xác nhận của Coach.
- Đã đổi `belt` của trẻ wb08 S3 từ `not_fastened` sang `unknown` và lưu trên CVAT task OMS #1; giá trị này đã được cập nhật trong `parts/after/B_oms.xml`.

## Ghi chú
- Quy ước trái/phải được xác định theo hình ảnh.
- Trẻ trong ghế trẻ em có `age=child`, `can_review=true`; belt không xác định rõ là `unknown`.
