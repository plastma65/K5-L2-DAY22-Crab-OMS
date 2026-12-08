# Kế hoạch nhóm Crab — Day 22 OMS

Lead: Trần Tuấn Anh. Repo: https://github.com/plastma65/K5-L2-DAY22-Crab-OMS

Ca chiều (`class-b`): mã ảnh `wXX` nghĩa là `d22_wbXX.jpg`. Đọc trước khi gán: [docs/GUIDELINE.md](docs/GUIDELINE.md) và [STUDENT_LAB.md](STUDENT_LAB.md).

**CVAT local**: mỗi người chạy CVAT trên máy mình, tự tạo task chỉ chứa ảnh của mình, export XML phần của mình vào `parts/` rồi push. Lead gộp các phần thành `exports/before/` và `exports/after/`.

## Phân công

| Vai | Thành viên | MSSV | Ảnh và việc | Tệp tự commit + push |
|---|---|---|---|---|
| A — Annotator ảnh trống 1 | Hoàng Mạnh Hùng | 2A202604046 | OMS vẽ mới `wb01`–`wb05`; pose `wb01`, `wb03`, `wb04`, `wb05` | `parts/before/A_oms.xml`, `parts/before/A_pose.xml`, `parts/after/A_*.xml`, `notes/A_HoangManhHung.md`, `report/team/2A202604046_HoangManhHung.md` |
| B — Annotator ảnh trống 2 | Nguyễn Tiến Thịnh | 2A202603354 | OMS vẽ mới `wb06`–`wb10`; pose `wb08`, `wb09`, `wb13`, `wb20` | `parts/before/B_oms.xml`, `parts/before/B_pose.xml`, `parts/after/B_*.xml`, `notes/B_NguyenTienThinh.md`, `report/team/2A202603354_NguyenTienThinh.md` |
| C — Sửa prelabel | Nguyễn Đức Hạnh | 2A202603344 | Sửa box và thuộc tính `wb11`–`wb20` từ `work_noisy.xml` | `parts/before/C_oms.xml`, `parts/after/C_oms.xml`, `notes/C_NguyenDucHanh.md`, `report/team/2A202603344_NguyenDucHanh.md` |
| D — Gán độc lập lần 2 | Doãn Tùng Lâm | 2A202603227 | OMS độc lập `wb08`, `wb11`, `wb13`, `wb15`, `wb17`; pose độc lập `wb08`, `wb13`, `wb20`. **Không mở XML của A/B/C** cho tới khi cả hai bên đã push | `parts/independent/D_oms.xml`, `parts/independent/D_pose.xml`, `notes/D_DoanTungLam.md`, `report/team/2A202603227_DoanTungLam.md` |
| E — Lead / Reviewer | Trần Tuấn Anh | 2A202603230 | Calibration, gộp `parts/` → `exports/`, đối chiếu hai lượt, QC 4, review log, chạy checker, báo cáo nhóm, nộp | `TEAM.md`, `plan.md`, `exports/`, `qc/qc_form.csv`, `qc/review_log.csv`, `qc/pack_manifest.jsonl`, `report/team/group_report.md`, `report/team/2A202603230_TranTuanAnh.md` |

Ghi chú:

- `wb13` và `wb20` có cả hai bước: C sửa box OMS, B gán pose.
- D làm lượt độc lập trên ảnh của B (`wb08`, `wb13`, `wb20`) và của C (`wb11`, `wb13`, `wb15`, `wb17`).
- Mỗi người chịu trách nhiệm giải thích được nhãn của mình khi Coach hỏi.

## Mốc thời gian

| Mốc | Phút | Ai | Việc | Xong khi |
|---|---|---|---|---|
| CP1 | 0–45 | A, B, C, D | Tự tải `class-b-student.zip` (gói ca chiều Coach cấp cho cả lớp), giải nén ngoài repo, không đưa vào repo | Mọi người có 20 ảnh `d22_wb*.jpg` |
| CP1 | 0–45 | Cả nhóm | Calibration 4 ảnh `d22_c01`–`c04`: thống nhất ghế S3/S4/S5, age, belt, ghế trẻ trống | E ghi `notes/calibration.md` |
| CP1 | 0–45 | A, B, C, D | Bật CVAT local, tạo task của mình theo mục "Tạo task CVAT local" | Mở được ảnh, nhãn đúng |
| CP2 | 45–150 | A, B, C, D | Gán phần của mình, Save, export, push vào `parts/before/` (D: `parts/independent/`) | Báo E "đã push" trong nhóm chat |
| CP2 | ~150 | E | Gộp `parts/before/` → `exports/before/oms.xml` (20 ảnh) và `pose.xml` (8 ảnh), chạy checker | `check` chạy được trên `work/before` |
| CP3 | 150–210 | E | Đối chiếu bản D với A/B/C, ghi `qc/review_log.csv`, báo từng người lỗi cần sửa | Mỗi lỗi có người nhận |
| CP3 | 150–210 | A, B, C | Sửa trên CVAT của mình, export, push vào `parts/after/` (giữ nguyên `parts/before/`) | Báo E "đã push after" |
| CP3 | 150–210 | E | Gộp `parts/after/` → `exports/after/`, checker, `compare`, phiếu QC 4, quyết định Release/Hold/Rework | `check` trên after không còn ERROR |
| CP4 | 210–240 | Cả nhóm | Mỗi người push báo cáo cá nhân; E chạy `strip-metadata`, `verify-submission`, tag `day22-submission` | Tag thấy trên GitHub, mọi người nộp URL trên LMS |

## Tạo task CVAT local (A, B, C, D)

Giải nén `class-b-student.zip` **ngoài** repo. Ảnh nằm ở `class-b-student/data/images/`. Giữ nguyên tên JPEG.

| Người | Task | Ảnh | Nhãn (Labels → Raw) | Annotation ban đầu |
|---|---|---|---|---|
| A | `class-b-Crab-A-OMS` | `wb01`–`wb05` | `config/cvat_oms_labels.json` | trống |
| A | `class-b-Crab-A-Pose` | `wb01`, `wb03`, `wb04`, `wb05` | `config/cvat_pose_labels.json` | trống |
| B | `class-b-Crab-B-OMS` | `wb06`–`wb10` | `config/cvat_oms_labels.json` | trống |
| B | `class-b-Crab-B-Pose` | `wb08`, `wb09`, `wb13`, `wb20` | `config/cvat_pose_labels.json` | trống |
| C | `class-b-Crab-C-OMS` | `wb11`–`wb20` | `config/cvat_oms_labels.json` | Actions → Upload annotations → CVAT 1.1 → `class-b-student/data/prelabels/work_noisy.xml` |
| D | `class-b-Crab-D-OMS` | `wb08`, `wb11`, `wb13`, `wb15`, `wb17` | `config/cvat_oms_labels.json` | trống |
| D | `class-b-Crab-D-Pose` | `wb08`, `wb13`, `wb20` | `config/cvat_pose_labels.json` | trống |

Dán nhãn Raw **trước** khi bấm tạo task. Segment size để mặc định (task nhỏ, một job).

Export: **Actions → Export task dataset → CVAT for images 1.1**, tắt **Save images**. Mở ZIP, lấy `annotations.xml`, đổi tên theo cột "Tệp tự commit + push" (ví dụ `parts/before/A_oms.xml`).

## Việc của từng người

### A, B, C (annotator)

1. Gán bằng **Shape**, Save thường xuyên.
2. OMS: box ôm phần nhìn thấy; seat theo chỗ hông đặt (S3 trái ảnh, S4 giữa, S5 phải ảnh, không dùng S1/S2); `child_seat` trống vẫn gán; trẻ thì `age=child` + bật `can_review`; belt chỉ `fastened` khi thấy dây chéo vai–hông, không thấy dây là `not_fastened`, thiếu căn cứ là `unknown`.
3. Pose (A, B): 17 điểm, ID trái/phải **theo ảnh**; điểm ra ngoài khung hoặc không suy được đặt `outside`; thuộc tính `seat` trùng box OMS của người đó. Người có mốc đầu nhưng dưới 6 điểm visible → ghi `UNCERTAIN_SCOPE` vào ghi chú.
4. C: dùng checklist lỗi prelabel E gửi trong nhóm chat, kiểm từng mục trên ảnh, không tin prelabel.
5. Ghi `notes/<Vai>_<Ten>.md`: ảnh đã làm, ca khó, chỗ chưa chắc (tên ảnh + seat), lỗi đã sửa ở lượt after.

### D (gán độc lập)

1. Gán chỉ từ ảnh. Không xem task, XML hay ghi chú của A/B/C trước khi cả hai bên đã push.
2. Export như trên → `parts/independent/D_oms.xml`, `parts/independent/D_pose.xml`.
3. Ghi `notes/D_DoanTungLam.md`.

### E (lead / reviewer)

1. Dẫn calibration, kiểm mọi người dùng đúng gói `class-b`.
2. Gộp `parts/` → `exports/`, chạy chuỗi lệnh tự kiểm trong STUDENT_LAB.
3. Đối chiếu bản D với bản chính trên 5 ảnh OMS và 3 ảnh pose; ghi từng bất đồng vào `qc/review_log.csv`.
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

Xoá khối `<meta>` (chứa tên tài khoản, URL CVAT) khỏi XML của mình trước khi commit, chạy từ gốc repo:

```powershell
python -c "import re,pathlib;[p.write_text(re.sub(r'\s*<meta>.*?</meta>','',p.read_text(encoding='utf-8'),flags=re.S),encoding='utf-8') for p in pathlib.Path('parts').rglob('*.xml')]"
```

Mỗi lần nộp phần việc (ví dụ của A):

```powershell
git pull --rebase origin main
```

```powershell
git add parts/before/A_oms.xml parts/before/A_pose.xml notes/A_HoangManhHung.md
```

```powershell
git diff --cached --name-only
```

```powershell
git commit -m "Day22: A - OMS wb01-wb05, pose wb01 wb03 wb04 wb05 (before)"
```

```powershell
git push origin main
```

Đổi tên tệp và message theo phần của mình. Nếu `push` bị từ chối, chạy lại `git pull --rebase origin main` rồi push lại.

Không commit: ảnh JPEG, file ZIP, `work_noisy.xml`, `data/prelabels/`, `work/`, `reports/`, `.venv/`, `.env`, mật khẩu CVAT. Luôn kiểm `git diff --cached --name-only` trước khi commit.

## Báo cáo cá nhân

Sao chép [mẫu](report/team/MSSV_HoTen.md) sang đúng tên trong bảng phân công, điền đủ 3 mục: phần việc phụ trách, đóng góp và kiểm chéo (một ca mình đã giải quyết), bằng chứng (tên ảnh, seat, mục log). Tên tệp phải trùng MSSV trong `TEAM.md`, tệp không được trống.
