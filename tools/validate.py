#!/usr/bin/env python3
"""Validate the Omnitrix pet repository (store index, pack, zip, checksum and docs assets).

Standard library only. Run from anywhere:

    python3 tools/validate.py

Exit code 0 when everything passes, 1 when any check fails.
"""
from __future__ import annotations

import hashlib
import json
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PET_DIR = ROOT / "pets" / "omnitrix"
PACK_DIR = PET_DIR / "pack"
DIST_ZIP = ROOT / "dist" / "omnitrix.zip"
CHECKSUM_FILE = ROOT / "dist" / "omnitrix.zip.sha256"

EXPECTED_ALIENS = {
    "toHeatblast": "Heatblast",
    "toWildmutt": "Wildmutt",
    "toDiamondhead": "Diamondhead",
    "toXlr8": "XLR8",
    "toGreymatter": "Grey Matter",
    "toFourarms": "Four Arms",
    "toStinkfly": "Stinkfly",
    "toRipjaws": "Ripjaws",
    "toUpgrade": "Upgrade",
    "toGhostfreak": "Ghostfreak",
}
ALIEN_SLUGS = [
    "heatblast", "wildmutt", "diamondhead", "xlr8", "greymatter",
    "fourarms", "stinkfly", "ripjaws", "upgrade", "ghostfreak",
]
EXPECTED_ANIMATIONS = 36
EXPECTED_FRAMES = 185
REQUIRED_STATES = [
    "idle", "thinking", "working", "juggling", "sweeping",
    "notification", "attention", "error", "sleeping", "waking",
]
REQUIRED_REACTIONS = ["tapLeft", "tapRight", "tickle", "annoyed", "drag"]
DOC_ASSETS = [
    "banner.png", "demo.gif", "aliens-grid.png", "social-preview.png", "index.html",
] + [f"aliens/{slug}.png" for slug in ALIEN_SLUGS]

errors: list[str] = []
warnings: list[str] = []


def check(cond: bool, message: str) -> bool:
    if not cond:
        errors.append(message)
    return cond


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def png_info(data: bytes, label: str) -> tuple[int, int] | None:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{label}: not a PNG file")
        return None
    if data[12:16] != b"IHDR":
        errors.append(f"{label}: PNG missing IHDR chunk")
        return None
    w, h = struct.unpack(">II", data[16:24])
    check(w > 0 and h > 0, f"{label}: invalid PNG dimensions {w}x{h}")
    return w, h


def check_png_file(path: Path, label: str) -> tuple[int, int] | None:
    if not path.is_file():
        errors.append(f"{label}: missing file {path.relative_to(ROOT)}")
        return None
    return png_info(path.read_bytes(), label)


def validate_store_and_index() -> tuple[dict, dict]:
    # --- store.json ---
    store_path = PET_DIR / "store.json"
    store: dict = {}
    if check(store_path.is_file(), "pets/omnitrix/store.json: missing"):
        try:
            store = json.loads(store_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"store.json: invalid JSON: {exc}")
    if store:
        for key in ["id", "name", "version", "description", "authors", "license"]:
            check(bool(store.get(key)), f"store.json: missing field '{key}'")
        check(store.get("id") == "omnitrix", "store.json: id must be 'omnitrix'")
        check(len(str(store.get("description", ""))) <= 300, "store.json: description longer than 300 chars")
        check(store.get("authors") and isinstance(store["authors"], list), "store.json: authors must be a non-empty list")

    # --- index.json ---
    index: dict = {}
    index_path = ROOT / "index.json"
    if check(index_path.is_file(), "index.json: missing"):
        try:
            index = json.loads(index_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"index.json: invalid JSON: {exc}")
    if index:
        check(index.get("format") == "antigem-pet-index", "index.json: wrong format")
        check(index.get("format_version") == 1, "index.json: wrong format_version")
        pets = index.get("pets") or []
        check(len(pets) == 1, f"index.json: expected 1 pet, found {len(pets)}")
        if pets:
            entry = pets[0]
            check(entry.get("id") == store.get("id"), "index.json: pet id differs from store.json")
            check(entry.get("name") == store.get("name"), "index.json: name differs from store.json")
            check(entry.get("version") == store.get("version"), "index.json: version differs from store.json")
            check(entry.get("license") == store.get("license"), "index.json: license differs from store.json")
            check(entry.get("zip") == "dist/omnitrix.zip", "index.json: zip must be dist/omnitrix.zip")
            check(entry.get("preview") == "pets/omnitrix/preview.png", "index.json: unexpected preview path")
            check(bool(entry.get("sha256")), "index.json: missing sha256")
            check(bool(entry.get("preview_sha256")), "index.json: missing preview_sha256")
            check(entry.get("pixel_art") is False, "index.json: pixel_art must be false")
            check(entry.get("animations") == EXPECTED_ANIMATIONS, "index.json: wrong animation count")
            check(entry.get("frames") == EXPECTED_FRAMES, "index.json: wrong frame count")
            check(entry.get("size") == DIST_ZIP.stat().st_size if DIST_ZIP.is_file() else False,
                  "index.json: size does not match dist/omnitrix.zip")

    # --- preview ---
    preview_path = PET_DIR / "preview.png"
    dims = check_png_file(preview_path, "preview.png")
    if dims:
        check(dims == (256, 256), f"preview.png: expected 256x256, got {dims[0]}x{dims[1]}")
    if preview_path.is_file() and index.get("pets"):
        entry = index["pets"][0]
        check(sha256_file(preview_path) == entry.get("preview_sha256"),
              "index.json: preview_sha256 does not match pets/omnitrix/preview.png")
        check(entry.get("preview_commit") is None or len(str(entry.get("preview_commit"))) == 40,
              "index.json: preview_commit must be a full 40-char commit or omitted")
        check(entry.get("commit") is None or len(str(entry.get("commit"))) == 40,
              "index.json: commit must be a full 40-char commit or omitted")

    # --- checksum file + zip hash ---
    if check(DIST_ZIP.is_file(), "dist/omnitrix.zip: missing"):
        zip_sha = sha256_file(DIST_ZIP)
        if index.get("pets"):
            check(zip_sha == index["pets"][0].get("sha256"),
                  "dist/omnitrix.zip: SHA-256 does not match index.json")
        if check(CHECKSUM_FILE.is_file(), "dist/omnitrix.zip.sha256: missing"):
            lines = [ln.strip() for ln in CHECKSUM_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
            check(len(lines) == 1, "dist/omnitrix.zip.sha256: expected exactly one line")
            if lines:
                parts = lines[0].split()
                check(len(parts) >= 2 and parts[0] == zip_sha and parts[1].lstrip("*") == "omnitrix.zip",
                      "dist/omnitrix.zip.sha256: checksum or filename mismatch")
    return store, index


def validate_pack(pack: dict, label: str, png_lookup) -> None:
    """Validate a pack.json. png_lookup(name) returns (bytes|None, label)."""
    check(isinstance(pack, dict), f"{label}: pack.json must be an object")
    if not isinstance(pack, dict):
        return
    check(pack.get("schema") == 1, f"{label}: schema must be 1")
    check(pack.get("id") == "omnitrix", f"{label}: id must be 'omnitrix'")
    check(pack.get("pixelArt") is False, f"{label}: pixelArt must be false")
    canvas = pack.get("canvas") or {}
    check(canvas.get("w") == 200 and canvas.get("h") == 200, f"{label}: canvas must be 200x200")
    check(isinstance(pack.get("animations"), dict), f"{label}: animations must be an object")
    anims = pack.get("animations") or {}
    check(len(anims) == EXPECTED_ANIMATIONS,
          f"{label}: expected {EXPECTED_ANIMATIONS} animations, found {len(anims)}")
    total_frames = 0
    used_sheets: set[str] = set()
    for name, anim in anims.items():
        if not isinstance(anim, dict):
            errors.append(f"{label}: animation '{name}' must be an object")
            continue
        sheet = anim.get("sheet")
        check(isinstance(sheet, str) and sheet.endswith(".png"), f"{label}: animation '{name}' has no PNG sheet")
        if not isinstance(sheet, str):
            continue
        used_sheets.add(sheet)
        data, sheet_label = png_lookup(sheet)
        if data is None:
            errors.append(f"{label}: animation '{name}' references missing sheet {sheet}")
            continue
        info = png_info(data, sheet_label)
        fw, fh = anim.get("frameW"), anim.get("frameH")
        cols = anim.get("cols")
        anim_frames = anim.get("frames") or []
        check(isinstance(fw, int) and fw > 0 and isinstance(fh, int) and fh > 0,
              f"{label}: animation '{name}' has invalid frameW/frameH")
        check(isinstance(cols, int) and cols > 0, f"{label}: animation '{name}' has invalid cols")
        check(bool(anim_frames), f"{label}: animation '{name}' has no frames")
        total_frames += len(anim_frames)
        if info and isinstance(fw, int) and isinstance(fh, int) and isinstance(cols, int):
            rows = max(1, len(anim_frames) // cols + (1 if len(anim_frames) % cols else 0))
            # frame indices may repeat; compute the max referenced index to know the required rows
            max_idx = max((int(f.get("i", 0)) for f in anim_frames if isinstance(f, dict)), default=0)
            needed_rows = max_idx // cols + 1
            check(info[0] == fw * cols, f"{label}: sheet {sheet} width {info[0]} != {fw * cols}")
            check(info[1] >= fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} too small for {needed_rows} rows of {fh}px")
            check(info[1] == fh * rows or info[1] == fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} does not match its grid")
            del rows
        for idx, frame in enumerate(anim_frames):
            if not isinstance(frame, dict):
                errors.append(f"{label}: animation '{name}' frame {idx} must be an object")
                continue
            i = frame.get("i")
            ms = frame.get("ms")
            check(isinstance(i, int) and i >= 0, f"{label}: animation '{name}' frame {idx} bad index")
            check(isinstance(ms, int) and 0 < ms <= 5000, f"{label}: animation '{name}' frame {idx} bad duration")
            if isinstance(i, int) and isinstance(cols, int) and isinstance(info, tuple) and fh:
                check(i < cols * (info[1] // fh), f"{label}: animation '{name}' frame {idx} index out of sheet")

    check(total_frames == EXPECTED_FRAMES,
          f"{label}: expected {EXPECTED_FRAMES} frames, found {total_frames}")

    # states / reactions / alien transformations
    states = pack.get("states") or {}
    for state in REQUIRED_STATES:
        check(state in states, f"{label}: missing state '{state}'")
        for anim_name in states.get(state) or []:
            check(anim_name in anims, f"{label}: state '{state}' references missing animation '{anim_name}'")
    reactions = pack.get("reactions") or {}
    for r in REQUIRED_REACTIONS:
        check(r in reactions, f"{label}: missing reaction '{r}'")
    for r in ["tapLeft", "tapRight", "tickle"]:
        picks = reactions.get(r) or []
        check(set(picks) == set(EXPECTED_ALIENS), f"{label}: reaction '{r}' must list all 10 alien transformations")
    for anim_name, alien in EXPECTED_ALIENS.items():
        check(anim_name in anims, f"{label}: missing transformation animation '{anim_name}' ({alien})")
        check((anims.get(anim_name) or {}).get("loop") is False,
              f"{label}: '{anim_name}' should be a one-shot animation")
    check("special" in anims, f"{label}: missing 'special' montage animation")
    antigem = pack.get("antigem") or {}
    special = antigem.get("special") or {}
    check(special.get("anim") == "special", f"{label}: antigem.special.anim must be 'special'")
    events = antigem.get("events") or {}
    for anim_name in EXPECTED_ALIENS:
        evs = events.get(anim_name) or []
        check(bool(evs), f"{label}: missing event bubble for '{anim_name}'")
    check(bool(events.get("special")), f"{label}: missing event for 'special'")

    # sheets on disk vs sheet files referenced
    return used_sheets


def validate_zip_and_pack() -> None:
    pack_path = PACK_DIR / "pack.json"
    if not check(pack_path.is_file(), "pets/omnitrix/pack/pack.json: missing"):
        return
    try:
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"pack.json: invalid JSON: {exc}")
        return

    disk_files = {p.name for p in PACK_DIR.iterdir() if p.is_file()}
    check("pack.json" in disk_files, "pack directory: pack.json missing")

    def disk_lookup(name: str):
        p = PACK_DIR / name
        if not p.is_file():
            return None, f"pets/omnitrix/pack/{name}"
        return p.read_bytes(), f"pets/omnitrix/pack/{name}"

    used = validate_pack(pack, "pack.json", disk_lookup)
    if isinstance(used, set):
        missing_sheets = sorted(s for s in used if s not in disk_files)
        if missing_sheets:
            errors.append(f"pack directory: missing sheets {missing_sheets}")
        extra_files = sorted(disk_files - used - {"pack.json"})
        if extra_files:
            warnings.append(f"pack directory: unused files {extra_files}")

    # --- zip ---
    if not DIST_ZIP.is_file():
        return
    try:
        with zipfile.ZipFile(DIST_ZIP) as zf:
            bad = zf.testzip()
            check(bad is None, f"dist/omnitrix.zip: corrupt entry {bad}")
            names = zf.namelist()
            check(len(names) == len(set(names)), "dist/omnitrix.zip: duplicate entries")
            for name in names:
                check(not name.startswith("/") and ".." not in Path(name).parts and "\\" not in name,
                      f"dist/omnitrix.zip: unsafe path {name}")
            check("pack.json" in names, "dist/omnitrix.zip: pack.json missing")
            check(set(names) == disk_files, "dist/omnitrix.zip: entries differ from pets/omnitrix/pack files")
            if "pack.json" in names:
                zip_pack_bytes = zf.read("pack.json")
                check(zip_pack_bytes == pack_path.read_bytes(),
                      "dist/omnitrix.zip: pack.json differs from pets/omnitrix/pack/pack.json")
                try:
                    zip_pack = json.loads(zip_pack_bytes.decode("utf-8"))

                    def zip_lookup(name: str):
                        if name not in names:
                            return None, f"dist/omnitrix.zip!{name}"
                        return zf.read(name), f"dist/omnitrix.zip!{name}"

                    validate_pack(zip_pack, "dist/omnitrix.zip", zip_lookup)
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"dist/omnitrix.zip: invalid pack.json: {exc}")
    except zipfile.BadZipFile as exc:
        errors.append(f"dist/omnitrix.zip: not a valid zip file: {exc}")


def validate_docs() -> None:
    for rel in ["README.md", "NOTICE.md", "LICENSE-CODE", "CHANGELOG.md"]:
        p = ROOT / rel
        check(p.is_file() and p.stat().st_size > 100, f"{rel}: missing or empty")
    docs = ROOT / "docs"
    for rel in DOC_ASSETS:
        p = docs / rel
        if not check(p.is_file() and p.stat().st_size > 0, f"docs/{rel}: missing or empty"):
            continue
        if rel.endswith(".png"):
            png_info(p.read_bytes(), f"docs/{rel}")
    social = docs / "social-preview.png"
    if social.is_file():
        check(social.stat().st_size < 1_000_000, "docs/social-preview.png: must be under 1 MB for GitHub")
    demo = docs / "demo.gif"
    if demo.is_file():
        data = demo.read_bytes()
        check(data[:6] in (b"GIF87a", b"GIF89a"), "docs/demo.gif: not a GIF file")
        check(len(data) < 10_000_000, "docs/demo.gif: larger than 10 MB (README will not render it)")
    html = docs / "index.html"
    if html.is_file():
        text = html.read_text(encoding="utf-8")
        for needle in ["demo.gif", "aliens/heatblast.png", "https://github.com/RDNRDEV/omnitrix-pet"]:
            check(needle in text, f"docs/index.html: expected to reference {needle}")
        check("</html>" in text.lower(), "docs/index.html: missing closing </html>")
    check(not (ROOT / "LICENSE").exists(),
          "LICENSE: use LICENSE-CODE only (do not put a repo-wide MIT LICENSE over fan artwork)")


def main() -> int:
    validate_store_and_index()
    validate_zip_and_pack()
    validate_docs()

    print("Omnitrix pet repository validation")
    print("----------------------------------")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print("OK: store index, 36 animations / 185 frames, zip contents, checksum and docs assets are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
