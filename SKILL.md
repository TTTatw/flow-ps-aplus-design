---
name: flow-ps-aplus-design
description: >-
  End-to-end creative workflow for designing and producing high-aesthetic,
  seamless linked Amazon Premium A+ Content (真连图 A+) using Xiyou Insight MCP
  (keyword & review pain-point research + poster copywriting + Alt-Text SEO),
  Google Flow (generation + native click-to-layer cutout), reusable visual asset
  library management (initialization, standardized naming, persistence,
  deduplication), and local Adobe Photoshop CC 2019+ automated layered PSD
  assembly & slicing. Use whenever the user asks to research keywords/copy,
  design, plan, generate Flow assets for, archive reusable A+ materials for, or
  assemble/slice Amazon Mobile (4:3) and Desktop (1464:600) seamless A+ Content
  for apparel, swimwear, or lifestyle products.
---

# Flow + Photoshop 亚马逊高级连图 A+ 创作全流程 Skill

本 Skill 是一套**不绑定单一固定模板**的通用高级 A+ 创作、资产沉淀与自动化出图工作流。核心原则只有四条：
1. **氛围与卖点驱动，创意不受限**：底图、贴纸、装帧、边框、字体、颗粒感与卖点剧本均从**单款产品基因**出发自由构思，绝不机械照搬固定套路。
2. **分体合成 + Flow 原生分层优先**：优先采用「**纯空景氛围背景 + 真人精修主体/道具独立分层**」的组合，而非整张 AI 成图；抠图/分层优先点击 Google Flow 原生分层界面导出，本地模型仅作离线兜底。
3. **素材与动作零重复**：通过款号动作台账强制校验，同一张源图或同色重复动作严禁二次复用。
4. **长期资产复利留存**：通用空景、肌理底纸、一图一物贴纸道具与创意底图按 6 段式命名归档入库并登记台账，越做越快、越攒越高级。

---

## Phase 0：环境核验与资产库初始化

执行任何新款式 A+ 任务前，先完成基础初始化与盘点：

1. **初始化长期资产库与款号目录**（幂等安全，可先 `--dry-run`）：
   ```powershell
   py ".agents/skills/flow-ps-aplus-design/scripts/init_asset_library.py" --root "<资产库根目录>" --sku "<季节_款号>"
   ```
   将自动创建 `00_通用长期资产_Reusable/`、`01_款式专属资产_BySKU/<SKU>/`、`asset_registry.csv` 与款号专属 `pose_ledger.csv`。
2. **先查库再生产（复用已有通用资产并防撞图）**：
   ```powershell
   py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" search --root "<资产库根目录>" --scope reusable --exclude-sku "<当前SKU>"
   ```
3. **盘点源素材并执行禁用红线**：
   - 严禁使用未精修原片（如 `原图/` 目录），仅采纳精修模特图、3D/工艺细节图与本次新生产的高清素材。
   - 核对本地工具状态：`gflow` CLI / `egolite` 浏览器（内置浏览器在 `flow.google.com` 无法上传参考图时自动切换）、本地 Photoshop CC 2019+ COM 接口与已安装字体（详见 [ps2019-automation-guide.md](./references/ps2019-automation-guide.md)）。

---

## Phase 1：西柚找词文案策划与非模板化创意发散

> 西柚找词、评论痛点转化、分屏短文案与 Alt-Text SEO 详见 [copywriting-xiyou-seo-guide.md](./references/copywriting-xiyou-seo-guide.md)；创意视觉工具箱与非固定卖点蓝图见 [creative-visual-toolbox.md](./references/creative-visual-toolbox.md)。

1. **西柚找词、痛点挖掘与文案定稿**：
   - 调用西柚洞察 MCP（`xydc-mcp`）：`search_products` / `get_category_new_release_ranking` 找同款对标 ASIN → `get_multi_asin_keyword_comparison` & `find_related_keywords` 提取核心主词、版型结构词、风格词与场景长尾词 → `get_category_review_analysis` 提取类目高频痛点（如胸垫移位、湿水发透、连体偏短等）。
   - 同步输出**全套分屏海报短文案**（主标 3–5 词、副文 ≤ 2 行、细节短标 2–5 词、零机翻/零拼写错/零亚马逊违禁词）以及 **7 屏差异化 A+ 后台 Image Alt-Text 埋词清单（每张 < 100 字符）**；核对真实尺码表（连体款务必补齐 `Torso` 躯干长）。
2. **拒绝固定模板与单屏小框惯性，按单款基因构思「世界观 + 大尺度版式」**：
   - **贴纸、边框与底图完全不设限**：不要把装饰局限在“草帽+贝壳+黑胶片框”。围绕单款印花、色系与人群，自由发明高审美的物理材质世界观（如活页铁环手账 + 金属回形针 + 手撕美纹胶带 + 立体图钉；泳池水波反光水底 + `+` 号穿搭公式；阿马尔菲瓷砖；整幅斜光织纹面料带 + 锯齿剪刀布样；极简白底不对称大拱门等）。
   - **敢破模块尺度**：连图是一整张画布，不必每屏死守 600px/900px 塞小卡片！按款式气场大胆采用 **`M1+M2` 双屏合并巨幅首屏（单人或双人正背/双色同框）、左 60% 满出血超大特写 + 发光引线解剖、`M4+M5` 跨双屏中轴巨型单人脊柱、零废话宽银幕电影三联、底屏大模特 + 5 格体感刻度条**，并与手账/质感手法自由混搭。
3. **升级卖点表达（突破“静态 4 格细节 + 5 格小场景”）**：
   - 从以下 6 类高转化卖点手法中按款式卖点按需组合：
     1. **连拍动作帧演示**（手撩裙摆露内衬、手指拉动侧系带/滑扣、坐姿防卷边）；
     2. **大片直标解剖**（手绘细弯箭头/路径弧字/悬浮微圆标直指结构卖点）；
     3. **整幅可触摸面料质感带**（斜向日光织纹横幅、水珠滚落、锯齿剪布色卡、闪丝超微距）；
     4. **多身材真实包容度剧照**（不同身形闺蜜度假实景 / 真人 S & XL 试穿参照卡）；
     5. **2–3 幕卖点绑定微故事**（每幕场景直指 1 个核心卖点，如出水不移位、外搭披纱 Swim-to-Street）；
     6. **沉浸式尺码决策收尾**（泳池俯拍切片表头、身高×体重推荐矩阵、纯黑服装剪影量体图）。
4. **建立并校验「动作与素材去重台账」**：
   - 将全套 5–7 屏规划的每一张图写入 `<SKU>/pose_ledger.csv`，明确哪些由现有精修图承担、哪些必须用 Flow 补拍差异化动作（正面/背面/动态行走/坐姿/手部微距/双人或多人故事），并运行去重检查：
     ```powershell
     py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" check-ledger --root "<资产库根目录>" --sku "<季节_款号>"
     ```

---

## Phase 2：Google Flow 分体素材生产与原生分层抠图

> 各类素材的提示词公式、光位/留白规范与忠实度锁死后缀见 [flow-prompt-playbook.md](./references/flow-prompt-playbook.md)。

1. **高效调度**：
   - 通过 `gflow` CLI 或 `egolite` 打开 Google Flow 项目，**连续异步批量提交或开启智能体模式**，切勿生完一张死等结果再交下一张。
2. **分体素材生产原则**：
   - **纯空景背景（`BG`）**：写死 `no people, no text`、指定留白区（`ClearL`/`ClearR`/`ClearT`）与标准光位（`SunUL`/`SunUR`/`Soft`），确保可跨款永久复用且与真人模特打光方向一致。
   - **独立道具与创意贴纸（`PROP`）**：**一图一物**（不要 6 样东西混在一张里），写死纯净低干扰浅底与完整不裁切边缘，便于后期如积木般自由组合。
   - **差异化动作/双人互动/卖点演示（`POSE`/`DEMO`/`MAC`）**：上传精修商品图作参考，**严禁偷懒版泛泛提示词**！每条含模特的提示词必须写透 **导演级 6 维去 AI 感要素**（①产品适配具体选角 Casting ②抓拍微表情与离镜视线/双人对视大笑 ③不对称肢体重心与受力交互 ④前/中/后三层物理景深 ⑤明确入射角硬光、斑驳树影与真实皮肤毛孔/晒斑/水光高光 ⑥35mm 胶片焦段 + `no airbrushed skin, no plastic sheen, no posed catalog stare`），并附带版型/印花/五金 100% 忠实度约束。
3. **Flow 原生点击分层/抠图优先**：
   - 需要提取干净透明主体、饰品、贴纸或分层元素时，**优先直接在 Flow 中点击图片进入原生抠图/分层界面导出透明分层**，保住发丝、透明纱巾与细腻边缘。
   - 仅当离线或极简纯色底图时，才允许使用本地模型/算法兜底；绝不拿本地小模型硬抠复杂实景边缘。

---

## Phase 3：资产标准化命名与留存归档

每次生成或抠出可用素材后，立即入库留存（形成跨款复利资产）：

1. **使用 `archive_asset.py add` 按 6 段式标准入库**：
   - 命名结构：`[类别码]_[风格或款号]_[主体简述]_[留白或动作]_[光位]_[画幅]_v[版本].[ext]`
   - 通用资产示例（`BG` / `TEX` / `MSK` / `PROP` / `UI`，支持 `--subdir` 自由新建任意创意主题目录）：
     ```powershell
     py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" add `
       --root "<资产库根目录>" --src "<源文件路径>" `
       --category PROP --theme Scrapbook --subdir Stationery_手账文具 `
       --desc SilverBinderRing --layout TopDown --light Soft --ratio 1x1 `
       --vibe "scrapbook,editorial,metallic,tactile" --source FlowNativeLayer
     ```
   - 款式专属资产示例（`SRC` / `POSE` / `CUT` / `DEMO` / `MAC`，必须传 `--sku`）：
     ```powershell
     py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" add `
       --root "<资产库根目录>" --src "<源文件路径>" `
       --category DEMO --sku "<季节_款号>" `
       --desc NavyDotHandTieSide --layout CloseAction --light SunUL --ratio 4x3 `
       --vibe "selling-point,action,film-grain" --source GoogleFlow
     ```
2. **复用历史通用资产后登记使用记录（防同店多款撞图）**：
   ```powershell
   py ".agents/skills/flow-ps-aplus-design/scripts/archive_asset.py" mark-used `
     --root "<资产库根目录>" --asset-id "<BG-0001或文件名>" --sku "<季节_款号>"
   ```

---

## Phase 4：手机端优先 → 电脑端扩展与 PS 2019 自动化装配

> 完整技术细节、颗粒感 PS 配方与字体避坑见 [ps2019-automation-guide.md](./references/ps2019-automation-guide.md)。

1. **制作顺序与双倍高清规范**：
   - **先做手机端**：单屏 `1200 × 900`（4:3 翻倍高清），7 模块连图整画布 `1200 × 6300`；锁定核心叙事、视觉高潮与字体层级。
   - **再扩电脑端**：单屏 `2928 × 1200`（1464:600 翻倍高清），7 模块连图整画布 `2928 × 8400`；利用宽屏增加更多动作景别、道具互动、面料纹理与左右呼应，**绝不简单横向拉伸手机端**。
2. **图形层与文字层分离**：
   - 复杂视觉层（多边形手剪白边 / 平滑贴纸边 / 软阴影 / 手撕纸蒙版 / 斜切分屏 / 胶片齿孔框 / 颗粒纸底）通过 `@napi-rs/canvas` + `sharp` 渲染为独立透明 PNG 并生成 `manifest.json`。
   - **所有文案必须写成 `kind: "text"` 条目，交由 Photoshop 创建原生可编辑文本图层**，确保美工在 `.psd` 里可直接改字。
3. **切分线安全红线**：
   - 仅允许连续背景、撕纸/波浪/铁环过渡、或完整跨缝人物/拱门穿过切分线（手机端每 `900px`、电脑端每 `1200px`）。
   - **标题、卖点正文、图标、表头与关键局部框**必须距离切分线保持 **≥ 40 px** 安全距离（装配脚本会自动扫描并输出 `SEAM_WARNINGS`）。
4. **一键调用 Photoshop CC 2019 装配并导出切片**：
   ```powershell
   powershell -ExecutionPolicy Bypass -File ".agents/skills/flow-ps-aplus-design/scripts/run_ps_assembly.ps1" -ManifestPath "<manifest.json路径>"
   ```
   脚本自动完成：防 `Plc ` DPI 缩放错位校正 → 按图层组构建可编辑 `.psd` → 导出全长预览图 → 自动切分 N 张亚马逊上传切片，并在单张超过 `1.95 MB` 时自动阶梯降质确保稳定 `< 2 MB`。

---

## Phase 5：强制实图目视终检闭环（未过检禁止交付）

脚本返回 `DONE_OK` 不等于成品合格！必须逐张打开实际导出的切片 `.jpg` 做视觉终检，全部打勾才可交付：

- [ ] **切分线安全**：无任何字母、图标、圆点、表头被切分线拦腰截断，无半截肢体尴尬悬空；
- [ ] **零重复校验**：全套无同一张照片重复出场、无同色重复动作（`check-ledger` 通过）；
- [ ] **抠图、颗粒质感与去 AI 感**：主体发丝/边缘干净无脏边白晕；背景纸底与照片颗粒感自然；**模特表情松弛有呼吸感、皮肤与光影真实无磨皮塑料蜡像感或僵硬 AI 假笑**；
- [ ] **文案与合规**：无文字压脸、无道具挡字、无拼写雷区（`heels`/`Removable Pads`/`Bottom`/`Flattering`）、无亚马逊违禁夸大词，并已交付 7 屏后台 Alt-Text（< 100 字符/张）；圆标数字与表头居中对齐；
- [ ] **规格达标**：手机端精确 `1200×900`、电脑端精确 `2928×1200`，每张切片体积 **< 2 MB**；
- [ ] **资产已留存**：本次新产出的通用空景/肌理/贴纸道具均已按规范写入资产库与 `asset_registry.csv`。
