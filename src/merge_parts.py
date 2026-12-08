"""Gộp XML của từng thành viên (CVAT local) thành exports/<lượt>/oms.xml và pose.xml.

Mỗi thành viên export CVAT for images 1.1 từ task của mình rồi đặt vào parts/<lượt>/
với tên <Vai>_oms.xml hoặc <Vai>_pose.xml. Script:

- chỉ nhận ảnh bài làm có trong manifest (split=work), lấy width/height từ manifest;
- báo lỗi khi một ảnh nằm trong hai tệp cùng loại (hai người cùng làm một ảnh);
- báo lỗi khi kích thước ảnh trong XML lệch manifest, khi tệp OMS có skeleton
  hoặc tệp pose có box, khi tệp pose chứa ảnh không có pose_required=true;
- báo thiếu ảnh: OMS phải đủ 20 ảnh, pose đúng các ảnh pose_required;
- ghi oms.xml và pose.xml theo thứ tự manifest, không có khối <meta>.

Chạy từ gốc repo (đã kích hoạt .venv):

    python -m src.merge_parts --parts parts/before --manifest work/images.jsonl --out exports/before

Thêm --allow-missing để gộp thử khi chưa đủ người push (ảnh thiếu ghi rỗng, chỉ cảnh báo).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from oms_lab.xmlio import parse_cvat_images, write_images_xml

KINDS = ("oms", "pose")


def load_work_manifest(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("split") == "work":
                rows.append(row)
    if not rows:
        raise ValueError(f"{path}: không có ảnh split=work, đã chạy install-pack chưa?")
    return rows


def kind_of(path: Path) -> str:
    stem = path.stem.lower()
    for kind in KINDS:
        if stem.endswith("_" + kind):
            return kind
    raise ValueError(f"{path.name}: tên tệp phải kết thúc bằng _oms.xml hoặc _pose.xml")


def merge(parts_dir: Path, manifest_rows: list[dict], *, allow_missing: bool = False) -> dict:
    """Trả về {"oms": [...], "pose": [...], "errors": [...], "warnings": [...], "owners": {...}}."""
    by_name = {row["file_name"]: row for row in manifest_rows}
    pose_names = {row["file_name"] for row in manifest_rows if row.get("pose_required") is True}
    errors: list[str] = []
    warnings: list[str] = []
    collected: dict[str, dict[str, dict]] = {kind: {} for kind in KINDS}
    owners: dict[str, dict[str, str]] = {kind: {} for kind in KINDS}

    xmls = sorted(parts_dir.glob("*.xml"))
    if not xmls:
        raise FileNotFoundError(f"không có XML trong {parts_dir}")

    for xml in xmls:
        try:
            kind = kind_of(xml)
            payload = parse_cvat_images(xml)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        for warn in payload["warnings"]:
            errors.append(f"{xml.name}: {warn}")
        for image in payload["images"]:
            name = image["name"]
            row = by_name.get(name)
            if row is None:
                errors.append(f"{xml.name}: {name} không phải ảnh bài làm của ca (kiểm tên ảnh, đúng gói class-b chưa)")
                continue
            if (image["width"], image["height"]) != (int(row["width"]), int(row["height"])):
                errors.append(
                    f"{xml.name}: {name} kích thước {image['width']}x{image['height']} "
                    f"lệch manifest {row['width']}x{row['height']}, tạo lại task bằng JPEG gốc"
                )
            if kind == "pose" and name not in pose_names:
                errors.append(f"{xml.name}: {name} không thuộc 8 ảnh pose")
                continue
            if kind == "oms" and image["poses"]:
                errors.append(f"{xml.name}: {name} có skeleton trong tệp OMS")
            if kind == "pose" and image["boxes"]:
                errors.append(f"{xml.name}: {name} có box trong tệp pose")
            previous = owners[kind].get(name)
            if previous is not None:
                errors.append(f"{name}: có trong cả {previous} và {xml.name} ({kind}), mỗi ảnh chỉ một người làm")
                continue
            owners[kind][name] = xml.name
            collected[kind][name] = {
                "name": name,
                "width": int(row["width"]),
                "height": int(row["height"]),
                "boxes": image["boxes"] if kind == "oms" else [],
                "poses": image["poses"] if kind == "pose" else [],
            }

    expected = {
        "oms": [row["file_name"] for row in manifest_rows],
        "pose": [row["file_name"] for row in manifest_rows if row["file_name"] in pose_names],
    }
    merged: dict[str, list[dict]] = {}
    for kind in KINDS:
        missing = [name for name in expected[kind] if name not in collected[kind]]
        if missing:
            message = f"{kind}: thiếu {len(missing)} ảnh: {', '.join(missing)}"
            (warnings if allow_missing else errors).append(message)
        merged[kind] = [
            collected[kind].get(name)
            or {"name": name, "width": int(by_name[name]["width"]), "height": int(by_name[name]["height"]),
                "boxes": [], "poses": []}
            for name in expected[kind]
        ]
    return {"oms": merged["oms"], "pose": merged["pose"], "errors": errors, "warnings": warnings, "owners": owners}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Gộp parts/<lượt>/*.xml thành exports/<lượt>/oms.xml và pose.xml")
    parser.add_argument("--parts", required=True, help="thư mục chứa <Vai>_oms.xml, <Vai>_pose.xml")
    parser.add_argument("--manifest", default="work/images.jsonl")
    parser.add_argument("--out", required=True, help="thư mục ghi oms.xml và pose.xml, ví dụ exports/before")
    parser.add_argument("--allow-missing", action="store_true", help="vẫn ghi khi thiếu ảnh (gộp thử)")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    try:
        result = merge(Path(args.parts), load_work_manifest(Path(args.manifest)), allow_missing=args.allow_missing)
    except (FileNotFoundError, ValueError) as exc:
        print(f"lỗi: {exc}", file=sys.stderr)
        return 2

    for kind in KINDS:
        per_file: dict[str, int] = {}
        for owner in result["owners"][kind].values():
            per_file[owner] = per_file.get(owner, 0) + 1
        boxes = sum(len(img["boxes"]) for img in result["oms"]) if kind == "oms" else None
        skeletons = sum(len(img["poses"]) for img in result["pose"]) if kind == "pose" else None
        count = boxes if kind == "oms" else skeletons
        unit = "box" if kind == "oms" else "skeleton"
        print(f"{kind}: {len(result[kind])} ảnh, {count} {unit}; nguồn {per_file}")
    for warn in result["warnings"]:
        print(f"CẢNH BÁO: {warn}")
    if result["errors"]:
        for err in result["errors"]:
            print(f"LỖI: {err}", file=sys.stderr)
        print("không ghi exports, sửa lỗi rồi chạy lại", file=sys.stderr)
        return 1

    out = Path(args.out)
    write_images_xml(result["oms"], out / "oms.xml")
    write_images_xml(result["pose"], out / "pose.xml")
    print(f"đã ghi {out / 'oms.xml'} và {out / 'pose.xml'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
