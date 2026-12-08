# Kế hoạch nhóm Crab — Day 22 OMS

Lead: Trần Tuấn Anh. Repo: https://github.com/plastma65/K5-L2-DAY22-Crab-OMS

Mã ảnh `wXX` nghĩa là `d22_waXX.jpg` (ca sáng) hoặc `d22_wbXX.jpg` (ca chiều). Đọc trước khi gán: [docs/GUIDELINE.md](docs/GUIDELINE.md) và [STUDENT_LAB.md](STUDENT_LAB.md).

## Phân công

| Vai | Thành viên | MSSV | Ảnh và việc | Tệp tự commit + push |
|---|---|---|---|---|
| A — Annotator ảnh trống 1 | Hoàng Mạnh Hùng | 2A202604046 | OMS vẽ mới `w01`–`w05`; pose `w01`, `w03`, `w04`, `w05` | `notes/A_HoangManhHung.md`, `report/team/2A202604046_HoangManhHung.md` |
| B — Annotator ảnh trống 2 | Nguyễn Tiến Thịnh | 2A202603354 | OMS vẽ mới `w06`–`w10`; pose `w08`, `w09`, `w13`, `w20` | `notes/B_NguyenTienThinh.md`, `report/team/2A202603354_NguyenTienThinh.md` |
| C — Sửa prelabel | Nguyễn Đức Hạnh | 2A202603344 | Sửa box và thuộc tính trong `work_noisy.xml` cho `w11`–`w20` (đã nạp sẵn trong task OMS) | `notes/C_NguyenDucHanh.md`, `report/team/2A202603344_NguyenDucHanh.md` |
| D — Gán độc lập lần 2 | Doãn Tùng Lâm | 2A202603227 | OMS độc lập `w08`, `w11`, `w13`, `w15`, `w17`; pose độc lập `w08`, `w13`, `w20`, trong task riêng, **không mở XML của A/B/C** | `qc/independent/oms_r2.xml`, `qc/independent/pose_r2.xml`, `notes/D_DoanTungLam.md`, `report/team/2A202603227_DoanTungLam.md` |
| E — Lead / Reviewer | Trần Tuấn Anh | 2A202603230 | Tạo task CVAT, calibration, export before/after, đối chiếu hai lượt, QC 4, review log, chạy checker, báo cáo nhóm, nộp | `TEAM.md`, `plan.md`, `exports/`, `qc/qc_form.csv`, `qc/review_log.csv`, `qc/pack_manifest.jsonl`, `report/team/group_report.md`, `report/team/2A202603230_TranTuanAnh.md` |

Ghi chú:

- D làm lượt độc lập trên ảnh của B (`w08`, `w13`, `w20`) và của C (`w11`, `w13`, `w15`, `w17`), nên D chỉ mở XML của người khác sau khi cả hai bên đã export.
- `w13` và `w20` có cả hai bước: C sửa box OMS, B gán pose.
- Mỗi người chịu trách nhiệm giải thích được nhãn của mình khi Coach hỏi.

## Mốc thời gian

| Mốc | Phút | Ai | Việc | Xong khi |
|---|---|---|---|---|
| CP1 | 0–45 | E | Cài gói ca, chạy checker trên prelabel, tạo task `…-Crab-OMS` (20 ảnh, segment 5), `…-Crab-Pose` (8 ảnh, segment 4) và task riêng cho D | Task có đủ job, prelabel hiện ở `w11` |
| CP1 | 0–45 | Cả nhóm | Calibration 4 ảnh `d22_c01`–`c04`: thống nhất ghế S3/S4/S5, age, belt, ghế trẻ trống | E ghi kết quả vào `notes/calibration.md` |
| CP2 | 45–150 | A, B, C, D | Gán song song phần của mình trong CVAT, bấm **Save** | Báo E trong nhóm chat "xong job" |
| CP2 | ~150 | E | Export cấp task lần đầu → `exports/before/oms.xml`, `exports/before/pose.xml` | `check` chạy được trên `work/before` |
| CP3 | 150–210 | E (+ người gán sửa) | Đối chiếu bản D với A/B/C, ghi bất đồng vào `review_log.csv`, người gán sửa lỗi trong CVAT, E export → `exports/after/` | `check` trên `after` không còn ERROR |
| CP3 | 150–210 | E | Phiếu QC 4 (8 câu), `compare` before/after, quyết định Release/Hold/Rework | Hai CSV có bằng chứng |
| CP4 | 210–240 | Cả nhóm | Mỗi người push báo cáo cá nhân; E chạy `strip-metadata`, `verify-submission`, tag `day22-submission` | Tag thấy trên GitHub, mọi người nộp URL trên LMS |

## Việc của từng người

### A, B, C (annotator)

1. Mở job được giao trên trang **Jobs** của CVAT, gán bằng **Shape**.
2. OMS: box ôm phần nhìn thấy; seat theo chỗ hông đặt (S3 trái ảnh, S4 giữa, S5 phải ảnh, không dùng S1/S2); `child_seat` trống vẫn gán; trẻ thì `age=child` + bật `can_review`; belt chỉ `fastened` khi thấy dây chéo vai–hông.
3. Pose (A, B): 17 điểm, ID trái/phải **theo ảnh**; điểm ra ngoài khung hoặc không suy được đặt `outside`; thuộc tính `seat` trùng box OMS của người đó. Người dưới 6 điểm visible nhưng có mốc đầu → ghi `UNCERTAIN_SCOPE` vào ghi chú.
4. Ghi `notes/<Vai>_<Ten>.md`: ảnh đã làm, ca khó, chỗ chưa chắc (tên ảnh + seat).
5. Khi E báo lỗi trong review, sửa trên CVAT, Save, báo lại E.

### D (gán độc lập)

1. Gán trong task riêng E tạo, chỉ từ ảnh. Không xem task chính, không xem XML của người khác.
2. Export **CVAT for images 1.1**, tắt Save images, lấy `annotations.xml` đổi tên thành `qc/independent/oms_r2.xml` và `qc/independent/pose_r2.xml`.
3. Xoá khối `<meta>` trước khi commit (chạy từ gốc repo, đã kích hoạt `.venv`):

   ```powershell
   python -c "import re,pathlib;[p.write_text(re.sub(r'\s*<meta>.*?</meta>','',p.read_text(encoding='utf-8'),flags=re.S),encoding='utf-8') for p in pathlib.Path('qc/independent').glob('*.xml')]"
   ```

4. Ghi `notes/D_DoanTungLam.md`.

### E (lead / reviewer)

1. Tạo task, giao job, thử quyền sửa và export.
2. Export before/after cấp task, chạy chuỗi lệnh tự kiểm trong STUDENT_LAB.
3. Đối chiếu bản D với bản chính trên 5 ảnh OMS và 3 ảnh pose; ghi từng bất đồng vào `qc/review_log.csv` (image, issue, status, reason, reviewer).
4. Điền `qc/qc_form.csv`, `report/team/group_report.md` (4 mục), xử lý mọi `R_CHILD_REVIEW_FLAG`.
5. `strip-metadata`, `verify-submission`, tag và nộp.

## Quy tắc Git cho mọi thành viên

Mỗi người **tự commit và push phần của mình ngay khi xong task**, bằng tài khoản GitHub của mình (đã là collaborator). Chỉ stage tệp trong cột "Tệp tự commit + push" của mình.

Lần đầu:

```powershell
git clone https://github.com/plastma65/K5-L2-DAY22-Crab-OMS.git
```

```powershell
cd K5-L2-DAY22-Crab-OMS
```

```powershell
git config user.name "TEN_GITHUB_CUA_BAN"
```

```powershell
git config user.email "ID+TEN@users.noreply.github.com"
```

Mỗi lần nộp phần việc:

```powershell
git pull --rebase origin main
```

```powershell
git add notes/A_HoangManhHung.md report/team/2A202604046_HoangManhHung.md
```

```powershell
git diff --cached --name-only
```

```powershell
git commit -m "Day22: A - OMS w01-w05, pose w01 w03 w04 w05"
```

```powershell
git push origin main
```

(Đổi tên tệp và message theo phần của mình.) Nếu `push` bị từ chối, chạy lại `git pull --rebase origin main` rồi push lại.

Không commit: ảnh JPEG của gói lớp, file ZIP, `data/prelabels/`, `work/`, `reports/`, `.venv/`, `.env`, thông tin đăng nhập CVAT. `.gitignore` đã chặn phần lớn, vẫn kiểm `git diff --cached --name-only` trước khi commit.

## Báo cáo cá nhân

Sao chép [mẫu](report/team/MSSV_HoTen.md) sang đúng tên trong bảng phân công, điền đủ 3 mục: phần việc phụ trách, đóng góp và kiểm chéo (một ca mình đã giải quyết), bằng chứng (tên ảnh, seat, mục log). Tên tệp phải trùng MSSV trong `TEAM.md`, tệp không được trống.
