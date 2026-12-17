# flow-ps-aplus-design

面向 **Antigravity / AI Agent** 的亚马逊高级连图 A+（真连图 Premium A+）全链路创作与资产沉淀 Skill。

打通 **西柚洞察（`xydc-mcp`）找词与文案 → 开放式非模板化创意策划 → Google Flow 分体生图与原生点击分层抠图 → 长期可复用素材库初始化/命名/留存/去重 → Adobe Photoshop CC 2019+ 自动化分层装配与双端切片**。

## 核心特性
- **西柚找词与合规文案模块**：基于 `xydc-mcp` 反查竞品词与评论痛点，生成海报级分屏短文案 + 7 屏差异化后台 Image Alt-Text（`< 100` 字符/张）+ 欧美母语拼写与亚马逊禁词自查。
- **创意、尺度与贴纸完全不设限**：沉淀自 14 套亚马逊美区高审美真连图实采分析，打破“搭配+细节+场景”与单屏小框惯性，自由组合双屏合并巨幅双人首屏、满出血引线特写、跨双屏巨型单人脊柱与 6 大高转化卖点剧本。
- **导演级 6 维去 AI 感 Flow 提示词 + 原生分层优先**：内置选角适配、离镜抓拍微表情、肢体重心受力、前中后三层景深、硬光斑驳树影与真实皮肤毛孔/水光质感规范，彻底杜绝磨皮假笑偷懒版生图；优先点击 Flow 原生分层/抠图导出。
- **长期复利资产库脚本**：一键初始化目录树与 `asset_registry.csv` / `pose_ledger.csv`，自动 6 段式命名、SHA-256 防重、跨款检索与同店防撞图标记。
- **Photoshop CC 2019+ 自动化引擎**：解决 `Required/Fonts` 字体识别坑与 `Plc ` DPI 缩放错位坑，生成全可编辑文字图层 `.psd`，自动检测切分线压字告警并导出单张 `< 2 MB` 的手机端（`1200×900`）与电脑端（`2928×1200`）高清切片。

## 目录结构

```text
flow-ps-aplus-design/
├── SKILL.md                                     # Skill 主入口 SOP（Phase 0 ~ Phase 5）
├── references/
│   ├── copywriting-xiyou-seo-guide.md           # 西柚找词、痛点转化、分屏文案与 Alt-Text 指南
│   ├── creative-visual-toolbox.md               # 开放式创意视觉、颗粒感与 6 大卖点剧本工具箱
│   ├── flow-prompt-playbook.md                  # Google Flow 6 大类分体提示词与原生分层手册
│   └── ps2019-automation-guide.md               # PS CC 2019 COM/JSX 防踩坑与颗粒感参数指南
└── scripts/
    ├── init_asset_library.py                    # 一键初始化通用长期资产库与款号目录
    ├── archive_asset.py                         # 标准化命名入库、检索、已用标记与去重校验
    ├── assemble_ps_seamless.jsx                 # 通用 Photoshop CC 2019+ 连图分层装配与切片脚本
    └── run_ps_assembly.ps1                      # PowerShell 一键调度 Photoshop 装配入口
```

## 安装使用

将本仓库克隆到你的工作区 `.agents/skills/` 或全局 `~/.agents/skills/` 目录即可自动生效：

```bash
git clone https://github.com/TTTatw/flow-ps-aplus-design.git .agents/skills/flow-ps-aplus-design
```

### 常用脚本速查

```powershell
# 1. 初始化长期资产库及新款式目录
py ".agents/skills/flow-ps-aplus-design/scripts/init_asset_library.py" --root "D:/A+_Asset_Library" --sku "27SS_SKU001"

# 2. 入库通用/款式资产（自动 6 段式命名 + 写台账 + SHA-256 防重）
py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" add `
  --root "D:/A+_Asset_Library" --src "path/to/asset.png" `
  --category PROP --theme Scrapbook --subdir Stationery `
  --desc SilverBinderRing --layout TopDown --light Soft --ratio 1x1 `
  --vibe "scrapbook,metallic,editorial" --source FlowNativeLayer

# 3. 检索可复用资产（自动排除当前款已用）
py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" search --root "D:/A+_Asset_Library" --scope reusable

# 4. 校验单款动作与源图零重复
py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" check-ledger --root "D:/A+_Asset_Library" --sku "27SS_SKU001"

# 5. 调用本地 Photoshop CC 2019+ 装配 PSD 并切分亚马逊上传图
powershell -ExecutionPolicy Bypass -File ".agents/skills/flow-ps-aplus-design/scripts/run_ps_assembly.ps1" -ManifestPath "path/to/manifest.json"
```
