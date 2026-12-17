#!/usr/bin/env python3
"""
Flow + Photoshop A+ 资产标准化命名、留存归档、去重校验与检索工具
支持子命令:
  add          — 标准化命名并归档资产，自动提取分辨率/透明通道/哈希并写入 asset_registry.csv
  search       — 按类别、氛围标签、光位、画幅或排除已用 SKU 检索历史可复用资产
  mark-used    — 标记某通用资产已被指定 SKU 使用（防同店撞图）
  check-ledger — 校验某 SKU 的 pose_ledger.csv 是否存在素材重复使用或动作重复
"""

import argparse
import csv
import datetime
import hashlib
import re
import shutil
import sys
from pathlib import Path
from PIL import Image

REUSABLE_CAT_MAP = {
    "BG": "00_通用长期资产_Reusable/01_BG_空景背景",
    "TEX": "00_通用长期资产_Reusable/02_TEX_纸底肌理与遮罩",
    "MSK": "00_通用长期资产_Reusable/02_TEX_纸底肌理与遮罩",
    "PROP": "00_通用长期资产_Reusable/03_PROP_独立道具与创意贴纸_PNG",
    "UI": "00_通用长期资产_Reusable/04_UI_边框图标与创意底图",
}

SKU_CAT_MAP = {
    "SRC": "01_SRC_精修与细节源图",
    "POSE": "02_POSE_Flow补充差异化动作",
    "CUT": "03_CUT_Flow原生分层抠图",
    "DEMO": "04_MAC_面料与卖点演示",
    "MAC": "04_MAC_面料与卖点演示",
}

REGISTRY_HEADERS = [
    "asset_id",
    "file_name",
    "rel_path",
    "category",
    "scope",
    "theme_or_sku",
    "vibe_tags",
    "color_palette",
    "light_dir",
    "aspect_ratio",
    "width",
    "height",
    "transparent_ready",
    "source_tool",
    "used_in_skus",
    "sha256_short",
    "notes",
    "created_at",
]


def sanitize_token(token: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9\-]+", "", token.strip())
    return cleaned or "Item"


def file_sha256_short(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def inspect_image(path: Path) -> tuple[int, int, str]:
    with Image.open(path) as im:
        w, h = im.size
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        return w, h, ("Y" if has_alpha else "N")


def load_registry(reg_path: Path) -> list[dict]:
    if not reg_path.exists():
        return []
    with reg_path.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save_registry(reg_path: Path, rows: list[dict]) -> None:
    with reg_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=REGISTRY_HEADERS)
        writer.writeheader()
        writer.writerows(rows)


def cmd_add(args: argparse.Namespace) -> None:
    root = Path(args.root)
    src = Path(args.src)
    if not src.exists():
        sys.exit(f"[ERROR] 源文件不存在: {src}")

    reg_path = root / "asset_registry.csv"
    if not reg_path.exists():
        sys.exit(f"[ERROR] 未找到资产台账，请先运行 init_asset_library.py: {reg_path}")

    cat = args.category.upper()
    if cat in REUSABLE_CAT_MAP:
        scope = "reusable"
        target_dir = root / REUSABLE_CAT_MAP[cat]
        if args.subdir:
            target_dir = target_dir / args.subdir
        theme_or_sku = sanitize_token(args.theme)
    elif cat in SKU_CAT_MAP:
        if not args.sku:
            sys.exit(f"[ERROR] 类别 {cat} 属于款式专属资产，必须提供 --sku")
        scope = "sku"
        target_dir = root / "01_款式专属资产_BySKU" / args.sku / SKU_CAT_MAP[cat]
        theme_or_sku = sanitize_token(args.sku)
    else:
        sys.exit(f"[ERROR] 不支持的类别码: {cat} (可选: BG/TEX/MSK/PROP/UI/SRC/POSE/CUT/DEMO/MAC)")

    sha = file_sha256_short(src)
    rows = load_registry(reg_path)
    for r in rows:
        if r.get("sha256_short") == sha and not args.allow_duplicate:
            sys.exit(f"[DUPLICATE] 相同内容文件已入库: {r['file_name']} ({r['rel_path']})，如需强制入库请加 --allow-duplicate")

    w, h, trans = inspect_image(src)
    ext = src.suffix.lower() or ".png"

    # Build clean 6-segment name: CAT_ThemeOrSKU_Desc_Layout_Light_Ratio_Ver.ext
    parts = [
        cat,
        theme_or_sku,
        sanitize_token(args.desc),
        sanitize_token(args.layout),
        sanitize_token(args.light),
        sanitize_token(args.ratio),
    ]
    base_prefix = "_".join(parts)
    target_dir.mkdir(parents=True, exist_ok=True)

    ver = 1
    while True:
        fname = f"{base_prefix}_v{ver:02d}{ext}"
        dest = target_dir / fname
        if not dest.exists():
            break
        ver += 1

    if args.move:
        shutil.move(str(src), str(dest))
    else:
        shutil.copy2(str(src), str(dest))

    rel_path = dest.relative_to(root).as_posix()
    asset_id = f"{cat}-{len(rows) + 1:04d}"
    used = args.sku if args.sku else ""
    new_row = {
        "asset_id": asset_id,
        "file_name": fname,
        "rel_path": rel_path,
        "category": cat,
        "scope": scope,
        "theme_or_sku": theme_or_sku,
        "vibe_tags": args.vibe,
        "color_palette": args.colors,
        "light_dir": args.light,
        "aspect_ratio": args.ratio,
        "width": str(w),
        "height": str(h),
        "transparent_ready": trans,
        "source_tool": args.source,
        "used_in_skus": used,
        "sha256_short": sha,
        "notes": args.notes,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    rows.append(new_row)
    save_registry(reg_path, rows)
    print(f"[ARCHIVED] {asset_id} -> {dest} ({w}x{h}, alpha={trans})")


def cmd_search(args: argparse.Namespace) -> None:
    root = Path(args.root)
    rows = load_registry(root / "asset_registry.csv")
    hits = []
    for r in rows:
        if args.category and r["category"].upper() != args.category.upper():
            continue
        if args.scope and r["scope"] != args.scope:
            continue
        if args.light and args.light.lower() not in r["light_dir"].lower():
            continue
        if args.ratio and args.ratio.lower() not in r["aspect_ratio"].lower():
            continue
        if args.vibe:
            hay = f"{r['vibe_tags']} {r['theme_or_sku']} {r['file_name']} {r['notes']}".lower()
            if args.vibe.lower() not in hay:
                continue
        if args.exclude_sku:
            used_set = {s.strip() for s in r["used_in_skus"].split("|") if s.strip()}
            if args.exclude_sku in used_set:
                continue
        hits.append(r)

    if not hits:
        print("未检索到匹配的已沉淀资产（可按需用 Flow 新建并入库）。")
        return
    print(f"匹配到 {len(hits)} 条已沉淀资产：")
    for r in hits:
        print(
            f"- [{r['asset_id']}] {r['file_name']} | {r['width']}x{r['height']} | alpha={r['transparent_ready']} "
            f"| light={r['light_dir']} | vibe={r['vibe_tags']} | used={r['used_in_skus'] or '未使用'} | {r['rel_path']}"
        )


def cmd_mark_used(args: argparse.Namespace) -> None:
    root = Path(args.root)
    reg_path = root / "asset_registry.csv"
    rows = load_registry(reg_path)
    found = False
    for r in rows:
        if r["asset_id"] == args.asset_id or r["file_name"] == args.asset_id:
            used_list = [s.strip() for s in r["used_in_skus"].split("|") if s.strip()]
            if args.sku not in used_list:
                used_list.append(args.sku)
                r["used_in_skus"] = "|".join(used_list)
            found = True
            print(f"[UPDATED] {r['asset_id']} ({r['file_name']}) used_in_skus -> {r['used_in_skus']}")
            break
    if not found:
        sys.exit(f"[ERROR] 未找到资产: {args.asset_id}")
    save_registry(reg_path, rows)


def cmd_check_ledger(args: argparse.Namespace) -> None:
    ledger = Path(args.root) / "01_款式专属资产_BySKU" / args.sku / "pose_ledger.csv"
    if not ledger.exists():
        sys.exit(f"[ERROR] 未找到款号台账: {ledger}")
    with ledger.open("r", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print(f"[WARN] 台账为空: {ledger}")
        return

    seen_files = {}
    seen_hashes = {}
    seen_poses = {}
    errors = []
    for r in rows:
        sf = r.get("source_file", "").strip().lower()
        sh = r.get("sha256_short", "").strip().lower()
        pk = f"{r.get('colorway','').strip().lower()}::{r.get('pose_angle','').strip().lower()}"
        slot = r.get("slot_id", "?")
        if sf:
            if sf in seen_files:
                errors.append(f"重复源图文件: {sf} 同时出现在 {seen_files[sf]} 与 {slot}")
            seen_files[sf] = slot
        if sh:
            if sh in seen_hashes:
                errors.append(f"重复图片内容(SHA): {sh} 同时出现在 {seen_hashes[sh]} 与 {slot}")
            seen_hashes[sh] = slot
        if r.get("pose_angle", "").strip():
            if pk in seen_poses:
                errors.append(f"同色重复动作姿态: {pk} 同时出现在 {seen_poses[pk]} 与 {slot}")
            seen_poses[pk] = slot

    if errors:
        print(f"[FAIL] 检测到 {len(errors)} 处素材/动作重复风险：")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print(f"[PASS] {args.sku} 共 {len(rows)} 个版位通过去重检验：零源图复用、零同色动作重复。")


def main() -> None:
    parser = argparse.ArgumentParser(description="Flow+PS A+ 资产标准化归档与去重检索")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="标准化命名并入库资产")
    p_add.add_argument("--root", required=True)
    p_add.add_argument("--src", required=True, help="源图片路径")
    p_add.add_argument("--category", required=True, help="BG/TEX/MSK/PROP/UI/SRC/POSE/CUT/DEMO/MAC")
    p_add.add_argument("--theme", default="General", help="通用资产风格主题(英文/拼音), 如 RetroVilla / CoastalPop")
    p_add.add_argument("--sku", default=None, help="款式编号(款号专属资产必填), 如 27SS_ZFSW0776")
    p_add.add_argument("--subdir", default=None, help="可选：通用资产下自定义主题子目录名(完全开放不受限)")
    p_add.add_argument("--desc", required=True, help="主体简述(英文), 如 AmalfiLemonTile / StrawHat")
    p_add.add_argument("--layout", default="Full", help="构图留白或动作, 如 ClearL / ClearR / TopDown / WalkSteps")
    p_add.add_argument("--light", default="Soft", help="光位, 如 SunUL / SunUR / SunBack / Soft")
    p_add.add_argument("--ratio", default="4x3", help="画幅, 如 16x9 / 21x9 / 4x3 / 3x4 / 1x1")
    p_add.add_argument("--vibe", default="", help="自由氛围关键词，逗号分隔")
    p_add.add_argument("--colors", default="", help="主色十六进制或色系描述")
    p_add.add_argument("--source", default="GoogleFlow", help="来源工具, 如 GoogleFlow / FlowNativeLayer / StudioShoot")
    p_add.add_argument("--notes", default="", help="备注或提示词摘要")
    p_add.add_argument("--move", action="store_true", help="移动而非复制源文件")
    p_add.add_argument("--allow-duplicate", action="store_true")
    p_add.set_defaults(func=cmd_add)

    p_search = sub.add_parser("search", help="检索资产库")
    p_search.add_argument("--root", required=True)
    p_search.add_argument("--category", default=None)
    p_search.add_argument("--scope", default=None, choices=["reusable", "sku"])
    p_search.add_argument("--vibe", default=None)
    p_search.add_argument("--light", default=None)
    p_search.add_argument("--ratio", default=None)
    p_search.add_argument("--exclude-sku", default=None)
    p_search.set_defaults(func=cmd_search)

    p_mark = sub.add_parser("mark-used", help="登记通用资产已被某 SKU 使用")
    p_mark.add_argument("--root", required=True)
    p_mark.add_argument("--asset-id", required=True, help="asset_id 或 file_name")
    p_mark.add_argument("--sku", required=True)
    p_mark.set_defaults(func=cmd_mark_used)

    p_chk = sub.add_parser("check-ledger", help="校验 SKU 动作与素材零重复")
    p_chk.add_argument("--root", required=True)
    p_chk.add_argument("--sku", required=True)
    p_chk.set_defaults(func=cmd_check_ledger)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
