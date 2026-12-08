import json
from pathlib import Path

from oms_lab.xmlio import parse_cvat_images
from src.merge_parts import main

POSE_IDS = (1, 3, 4, 5, 8, 9, 13, 20)


def name(i: int) -> str:
    return f"d22_wb{i:02}.jpg"


def write_manifest(path: Path) -> None:
    rows = [{"file_name": "d22_c01.jpg", "split": "calibration", "width": 960, "height": 640}]
    rows += [
        {"file_name": name(i), "split": "work", "width": 960, "height": 640, "pose_required": i in POSE_IDS}
        for i in range(1, 21)
    ]
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")


def box(seat: str = "S3") -> str:
    return (
        '<box label="person" occluded="0" xtl="10" ytl="10" xbr="200" ybr="300">'
        f'<attribute name="seat">{seat}</attribute><attribute name="age">adult</attribute>'
        '<attribute name="belt">unknown</attribute><attribute name="can_review">false</attribute></box>'
    )


def skeleton(seat: str = "S3") -> str:
    points = "".join(
        f'<points label="{k}" outside="0" occluded="0" points="{50 + k},{60 + k}"/>' for k in range(1, 18)
    )
    return f'<skeleton label="person">{points}<attribute name="seat">{seat}</attribute></skeleton>'


def write_xml(path: Path, images: dict[int, str], size: str = 'width="960" height="640"') -> None:
    body = "".join(f'<image id="{k}" name="{name(i)}" {size}>{inner}</image>' for k, (i, inner) in enumerate(images.items()))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f'<?xml version="1.0" encoding="utf-8"?><annotations><version>1.1</version>'
        f"<meta><task><owner><username>someone</username></owner></task></meta>{body}</annotations>",
        encoding="utf-8",
    )


def full_parts(parts: Path) -> None:
    write_xml(parts / "A_oms.xml", {i: box() for i in range(1, 6)})
    write_xml(parts / "B_oms.xml", {i: (box() if i != 7 else "") for i in range(6, 11)})
    write_xml(parts / "C_oms.xml", {i: box("S5") for i in range(11, 21)})
    write_xml(parts / "A_pose.xml", {i: skeleton() for i in (1, 3, 4, 5)})
    write_xml(parts / "B_pose.xml", {i: skeleton() for i in (8, 9, 13, 20)})


def run(tmp_path: Path, *extra: str) -> int:
    manifest = tmp_path / "images.jsonl"
    write_manifest(manifest)
    return main(["--parts", str(tmp_path / "parts"), "--manifest", str(manifest), "--out", str(tmp_path / "out"), *extra])


def test_merge_writes_20_oms_and_8_pose_in_manifest_order(tmp_path):
    full_parts(tmp_path / "parts")
    assert run(tmp_path) == 0
    oms = parse_cvat_images(tmp_path / "out/oms.xml", reject_metadata=True)
    pose = parse_cvat_images(tmp_path / "out/pose.xml", reject_metadata=True)
    assert [img["name"] for img in oms["images"]] == [name(i) for i in range(1, 21)]
    assert [img["name"] for img in pose["images"]] == [name(i) for i in POSE_IDS]
    assert sum(len(img["boxes"]) for img in oms["images"]) == 19  # wb07 rỗng vẫn giữ ảnh
    assert oms["images"][10]["boxes"][0]["attributes"]["seat"] == "S5"
    assert all(len(img["poses"]) == 1 and len(img["poses"][0]["points"]) == 17 for img in pose["images"])
    assert pose["images"][0]["poses"][0]["attributes"]["seat"] == "S3"


def test_same_image_from_two_members_is_rejected(tmp_path):
    full_parts(tmp_path / "parts")
    write_xml(tmp_path / "parts/D_oms.xml", {8: box()})
    assert run(tmp_path) == 1
    assert not (tmp_path / "out/oms.xml").exists()


def test_missing_image_fails_unless_allowed(tmp_path):
    full_parts(tmp_path / "parts")
    (tmp_path / "parts/C_oms.xml").unlink()
    assert run(tmp_path) == 1
    assert run(tmp_path, "--allow-missing") == 0
    oms = parse_cvat_images(tmp_path / "out/oms.xml")
    assert len(oms["images"]) == 20


def test_size_mismatch_and_wrong_pose_image_are_rejected(tmp_path):
    full_parts(tmp_path / "parts")
    write_xml(tmp_path / "parts/A_oms.xml", {i: box() for i in range(1, 6)}, size='width="480" height="320"')
    assert run(tmp_path) == 1
    full_parts(tmp_path / "parts")
    write_xml(tmp_path / "parts/B_pose.xml", {i: skeleton() for i in (2, 8, 9, 13, 20)})
    assert run(tmp_path) == 1


def test_file_name_must_say_oms_or_pose(tmp_path):
    full_parts(tmp_path / "parts")
    write_xml(tmp_path / "parts/annotations.xml", {1: box()})
    assert run(tmp_path) == 1
