# Mã bài làm

Đặt mã công cụ hoặc thí nghiệm bonus trong thư mục này nếu nhóm thực hiện. Ghi lệnh chạy, đầu vào và kết quả có thể tái hiện trong báo cáo.

## `merge_parts.py` — gộp XML từ CVAT local

Nhóm dùng CVAT local, mỗi thành viên export phần ảnh của mình vào `parts/<lượt>/<Vai>_oms.xml` và `<Vai>_pose.xml` (xem [plan.md](../plan.md)). Công cụ gộp thành `exports/<lượt>/oms.xml` (20 ảnh) và `pose.xml` (8 ảnh) theo thứ tự manifest, bỏ khối `<meta>`.

Chạy từ gốc repo, đã kích hoạt `.venv` và đã `install-pack`:

```text
python -m src.merge_parts --parts parts/before --manifest work/images.jsonl --out exports/before
python -m src.merge_parts --parts parts/after --manifest work/images.jsonl --out exports/after
```

Dừng (exit 1, không ghi `exports/`) khi: một ảnh có trong hai tệp cùng loại, kích thước ảnh lệch manifest, ảnh không thuộc bộ bài làm của ca, tệp pose có ảnh ngoài 8 ảnh pose, tệp OMS có skeleton hoặc tệp pose có box, tên tệp không kết thúc bằng `_oms.xml`/`_pose.xml`, hoặc thiếu ảnh. `--allow-missing` cho phép gộp thử khi chưa đủ người push (ảnh thiếu ghi rỗng, chỉ cảnh báo).

Test: `python -m pytest tests/test_merge_parts.py` (gộp đúng thứ tự và giữ ảnh rỗng, trùng ảnh giữa hai người, thiếu ảnh, lệch kích thước, ảnh pose sai phạm vi, tên tệp sai).

Giới hạn: công cụ chỉ kiểm cấu trúc và quyền sở hữu ảnh, không kiểm nhãn đúng hay sai so với ảnh. Bản độc lập `parts/independent/` không được gộp, reviewer đối chiếu riêng.
