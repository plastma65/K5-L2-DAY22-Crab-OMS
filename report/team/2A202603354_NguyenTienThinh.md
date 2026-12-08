# Báo cáo cá nhân Day 22 OMS

## Phần việc phụ trách

Vai B — gán OMS cho `wb06`–`wb10` và pose cho `wb08`, `wb09`, `wb13`, `wb20`. Bản trước được lưu ở `parts/before/B_oms.xml` và `parts/before/B_pose.xml`; bản chỉnh sửa được chuyển sang `parts/after/`.

## Đóng góp và kiểm chéo

- Sửa quy ước trái/phải của keypoint theo phía ảnh cho các cặp 2↔3, 4↔5, 6↔7, …, 16↔17 ở các pose wb08, wb09 và wb20.
- Cập nhật các keypoint ngoài khung thành `outside`; chỉnh box người wb08 S3 theo phần nhìn thấy.
- Giữ skeleton wb13 S3 để chờ quyết định cuối của Coach.
- Đổi belt wb08 S3 thành `unknown` và lưu trên CVAT task OMS #1 theo quy ước nhóm; giá trị này đã được cập nhật vào `parts/after/B_oms.xml`.

## Bằng chứng

- Tệp: `parts/before/B_oms.xml`, `parts/before/B_pose.xml`, `parts/after/B_oms.xml`, `parts/after/B_pose.xml`, `notes/B_NguyenTienThinh.md`.
- Ảnh liên quan: `wb08`, `wb09`, `wb13`, `wb20`; các pose đổi cặp keypoint gồm wb08 S3/S5, wb09 S5 và wb20 S5.
