# Photoshop CC 2019+ 自动化连图装配与防踩坑技术指南

> PS CC 2019 启动快、内存轻、COM + JSX 极稳，完全满足「Flow 出图/分层 + PS 精修排版切片」工作流，无需为做 A+ 专门升级版本。只需严格遵守以下经过实盘踩坑验证的技术规范。

---

## 一、画布与亚马逊上传硬指标

| 端 | 比例 | 推荐翻倍高清单屏 | 7 模块整长图画布 | 亚马逊单张体积上限 |
| :--- | :---: | :---: | :---: | :---: |
| **手机端（先做）** | `4:3` | `1200 × 900 px` | `1200 × 6300 px` | `< 2 MB`（推荐 400–900 KB） |
| **电脑端（后扩）** | `1464:600` | `2928 × 1200 px` | `2928 × 8400 px` | `< 2 MB`（推荐 900–1600 KB） |

- 色彩空间：`sRGB` 8-bit RGB，分辨率 `72 PPI`。
- `scripts/assemble_ps_seamless.jsx` 已内置体积守护：默认以 JPEG Quality `11` 保存切片，若单张超过 `1.95 MB` 自动阶梯降为 `10 → 9 → 8`，保证 100% 满足亚马逊后台上传要求。

---

## 二、Photoshop CC 2019 四大高频技术坑与解法

### 坑 1：单用户字体目录不识别
- **现象**：Windows 10/11 右键“安装字体”默认写入 `%LOCALAPPDATA%\Microsoft\Windows\Fonts`，PS CC 2019 **不会扫描该目录**，脚本指定字体会静默回退成默认宋体/Myriad。
- **解法**：下载**静态 TTF/OTF**（不要用可变字体 Variable Font），复制到 `D:\Program Files\Adobe\Adobe Photoshop CC 2019\Required\Fonts`（或右键“为所有用户安装”），并**重启 Photoshop**。
- **验证真实 PostScript 字体名**（运行 1 秒 COM 查询确认，脚本中必须填 PostScript 名而非显示名）：
  ```powershell
  $ps = New-Object -ComObject Photoshop.Application
  $ps.Fonts | Where-Object { $_.Name -match "Montserrat|Playfair|Cormorant|Arial|Times" } | Select-Object Name, PostScriptName
  ```

### 坑 2：`Plc ` 置入智能对象发生 DPI 异常缩放
- **现象**：Node `sharp` / `@napi-rs/canvas` 导出的 PNG 在 PS 中通过 `executeAction(charIDToTypeID("Plc "))` 置入时，受默认 DPI 元数据影响会被异常放大或缩小 2–3 倍。
- **解法**：`scripts/assemble_ps_seamless.jsx` 的 `placeSmartExact` 已永久内置强制校正——置入后读取 `lyr.bounds` 算出真实宽高，与 manifest 的 `(w, h)` 误差 `> 0.5 px` 时，显式执行：
  `lyr.resize((item.w / curW) * 100.0, (item.h / curH) * 100.0, AnchorPosition.TOPLEFT)`
  随后再按 `bounds` 左上角执行 `lyr.translate(item.x - b2[0], item.y - b2[1])`，像素误差为 `0`。

### 坑 3：图形效果与可编辑文字必须分工
- **图形与装饰层**：多边形手剪折线纸片白边、50 向平滑描边、倾斜胶片齿孔框、柔和投影、波浪/手撕纸蒙版、斜切分屏、颗粒底纸，用 `@napi-rs/canvas` + `sharp`（Windows 本机若已安装 Codex runtime 可通过 `$env:NODE_PATH` 复用）输出为裁净透明边界的独立 PNG + `manifest.json`。
- **文字层**：所有标题、副标、卖点正文、尺码数字必须在 `manifest.json` 中写为 `kind: "text"`，交由 Photoshop 创建**原生可编辑文字图层**，绝不把文字栅格化死在 PNG 里。

### 坑 4：切分线误压文字与图标
- 手机端切分线在 `y = 900, 1800, 2700, 3600, 4500, 5400`；电脑端切分线在 `y = 1200, 2400, 3600, 4800, 6000, 7200`。
- 任何文本图层与功能图标视觉边界距离切分线必须 **≥ 40 px**。`assemble_ps_seamless.jsx` 会在装配结束时自动校验每个文本图层的真实 `bounds` 并返回 `DONE_WITH_SEAM_WARNINGS`，一旦出现告警必须微调坐标重跑。

---

## 三、高级「颗粒感与触感」4 层实操配方（PS 2019 通用）

拒绝整图粗暴叠一层脏噪点，按以下 4 层分开控质：
1. **底纸微砂颗粒层**：暖米底色（如 `#F6F2E8`）上新建 `50% 灰` 智能对象 → `滤镜 -> 杂色 -> 添加杂色`（`2.5%–4%`，高斯分布，勾选单色）→ 混合模式 `柔光`，不透明度 `12%–22%`（或直接铺入资产库 `TEX` 纸底图）。
2. **实拍胶片柔焦微粒**：照片智能对象 → `Camera Raw 滤镜 -> 效果 -> 颗粒`（数量 `12–20`、大小 `20–30`、粗糙度 `45–55`），曲线左下角黑点微提 `3%–5%` 去除死黑数码感。
3. **面料本体物理肌理**：直接把实拍 3D 细节图或 Flow `MAC` 斜光织纹横幅放大铺作中继模块背景，真实织物起伏自带顶级触感。
4. **多边形手剪白边（ZAFUL 复古手账感）**：对 Flow 原生抠出的透明主体，背后新建白色图层，用**折线多边形（非平滑圆滑贴边）**外扩 `10–18 px` 形成手剪杂志纸片感；轻奢杂志风则不加白边，改用柔光大羽化投影自然融入底图。

---

## 四、Manifest JSON 与一键装配命令

```powershell
powershell -ExecutionPolicy Bypass `
  -File ".agents/skills/flow-ps-aplus-design/scripts/run_ps_assembly.ps1" `
  -ManifestPath "D:/A+_Asset_Library/01_款式专属资产_BySKU/27SS_ZFSW0776/05_LAYOUT_画布分层与清单/mobile_manifest.json"
```

关键字段速查：
- `W`, `H`, `sliceH`, `sliceCount`, `baseColor`, `outDir`, `psdName`, `previewName`, `slicePrefix`, `maxSliceBytes`, `seamSafePx`
- `layers[]`（按底到顶绘制顺序）：
  - 图片层：`{ kind: "image", group, name, file, x, y, w, h, blend?, opacity?, rot? }`
  - 文字层：`{ kind: "text", group, name, text, x, y, size, font, color, align?, tracking?, rot?, opacity? }`
