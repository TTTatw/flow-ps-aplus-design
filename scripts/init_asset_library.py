#!/usr/bin/env python3
"""
Flow + Photoshop 亚马逊高级 A+ 长期资产库初始化脚本
用法示例:
  py init_asset_library.py --root "D:/A+_Asset_Library"
  py init_asset_library.py --root "D:/A+_Asset_Library" --sku "27SS_ZFSW0776"
  py init_asset_library.py --root "D:/A+_Asset_Library" --dry-run
"""

import argparse
import csv
import os
from pathlib import Path

REUSABLE_DIRS = [
    "00_通用长期资产_Reusable/01_BG_空景背景",
    "00_通用长期资产_Reusable/02_TEX_纸底肌理与遮罩",
    "00_通用长期资产_Reusable/03_PROP_独立道具与创意贴纸_PNG",
    "00_通用长期资产_Reusable/04_UI_边框图标与创意底图",
    "00_通用长期资产_Reusable/05_Fonts_PS已验证字体",
]

SKU_SUBDIRS = [
    "01_SRC_精修与细节源图",
    "02_POSE_Flow补充差异化动作",
    "03_CUT_Flow原生分层抠图",
    "04_MAC_面料与卖点演示",
    "05_LAYOUT_画布分层与清单",
    "06_DELIVERY_PSD与切片交付",
]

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

POSE_LEDGER_HEADERS = [
    "slot_id",
    "module_range",
    "role",
    "source_file",
    "colorway",
    "pose_angle",
    "selling_point",
    "source_type",
    "sha256_short",
    "notes",
]

LIBRARY_README = """# 亚马逊高级 A+ 长期视觉资产库（Flow + PS）

## 目录结构
- `00_通用长期资产_Reusable/` — 跨款、跨季永久复用的通用资产（**不限制风格与创意主题，按需新建任意主题子目录**）
  - `01_BG_空景背景/` — 无人空景氛围底图（注意在文件名标明留白方向与光位）
  - `02_TEX_纸底肌理与遮罩/` — 颗粒纸底、灰泥投影、水波光斑、手撕纸/卷边/折痕遮罩、漏光胶片层
  - `03_PROP_独立道具与创意贴纸_PNG/` — 一图一物的透明底真实感道具与创意贴纸（优先由 Flow 原生点击分层/抠图导出）
  - `04_UI_边框图标与创意底图/` — 胶片齿孔框、螺旋手账环、美纹胶带、锯齿布样蒙版、俯拍泳池尺码底、极简线性图标
  - `05_Fonts_PS已验证字体/` — 已安装进 Photoshop 2019 `Required/Fonts` 并验证 PostScript 名称的静态字体
- `01_款式专属资产_BySKU/<SEASON_SKU>/` — 按季节与款号独立沉淀的差异化动作、原生抠图分层、卖点微距与最终 PSD/切片
- `asset_registry.csv` — 资产总台账（用于按风格/光位检索复用、防止多款撞图与重复生图）

## 标准 6 段式命名规则
`[类别码]_[风格或款号]_[主体描述]_[构图留白或动作]_[光位与画幅]_[版本].[ext]`

- 类别码：`BG`（空景背景）、`TEX`（底纸肌理）、`MSK`（遮罩撕纸）、`PROP`（独立道具/创意贴纸）、`UI`（边框/图标/创意表底）、`POSE`（款式差异化动作）、`DEMO`（卖点手部/交互演示）、`CUT`（Flow 原生分层透明主体）、`MAC`（面料微距横幅）
- 留白位：`ClearL` / `ClearR` / `ClearC` / `ClearT` / `Full`
- 光位：`SunUL` / `SunUR` / `SunL` / `SunR` / `SunBack` / `Soft`
- 示例：`BG_AmalfiTile_LemonTerrace_ClearL_SunUR_16x9_2K_v01.jpg`
"""


def init_library(root: Path, sku: str | None, dry_run: bool) -> None:
    planned_dirs = [root / d for d in REUSABLE_DIRS]
    planned_dirs.append(root / "01_款式专属资产_BySKU")

    if sku:
        sku_root = root / "01_款式专属资产_BySKU" / sku
        for sub in SKU_SUBDIRS:
            planned_dirs.append(sku_root / sub)

    for d in planned_dirs:
        if dry_run:
            print(f"[DRY-RUN] mkdir: {d}")
        else:
            d.mkdir(parents=True, exist_ok=True)
            print(f"[OK] dir: {d}")

    reg_path = root / "asset_registry.csv"
    if not reg_path.exists():
        if dry_run:
            print(f"[DRY-RUN] create registry: {reg_path}")
        else:
            with reg_path.open("w", newline="", encoding="utf-8-sig") as f:
                csv.writer(f).writerow(REGISTRY_HEADERS)
            print(f"[OK] created registry: {reg_path}")
    else:
        print(f"[SKIP] registry already exists: {reg_path}")

    readme_path = root / "README.md"
    if not readme_path.exists():
        if dry_run:
            print(f"[DRY-RUN] create README: {readme_path}")
        else:
            readme_path.write_text(LIBRARY_README, encoding="utf-8")
            print(f"[OK] created README: {readme_path}")

    if sku:
        ledger_path = root / "01_款式专属资产_BySKU" / sku / "pose_ledger.csv"
        if not ledger_path.exists():
            if dry_run:
                print(f"[DRY-RUN] create pose ledger: {ledger_path}")
            else:
                with ledger_path.open("w", newline="", encoding="utf-8-sig") as f:
                    csv.writer(f).writerow(POSE_LEDGER_HEADERS)
                print(f"[OK] created pose ledger: {ledger_path}")
        else:
            print(f"[SKIP] pose ledger already exists: {ledger_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="初始化 Flow+PS A+ 长期资产库与 SKU 工作目录")
    parser.add_argument("--root", required=True, help="资产库根目录路径，如 D:/A+_Asset_Library")
    parser.add_argument("--sku", default=None, help="可选：同时初始化指定款号目录，如 27SS_ZFSW0776")
    parser.add_argument("--dry-run", action="store_true", help="仅预览将创建的目录与文件，不实际写入")
    args = parser.parse_args()
    init_library(Path(args.root), args.sku, args.dry_run)


if __name__ == "__main__":
    main()
