# Google Flow 分体素材提示词与原生分层实战手册

> 核心心法：**用 Flow 攒「能跨款反复用的通用资产」+ 补「单款独有的差异化卖点动作」**。不要把背景、模特、贴纸糊成一张不可编辑的 AI 成品图；所有创意主题完全开放，不受固定元素限制。

---

## 一、Flow 提示词 5 条铁律（决定素材能不能进 PS 长期复利）

1. **空景必须锁死“无人 + 明确留白”**：写清 `strictly no people, no humans, no text` 及留白方位（`generous clean negative space on the right/left third`），才能无缝安放真人模特与杂志排版。
2. **标准光位方便真人合成**：统一采用 3 套常用光位——左上暖阳（`warm sunlight from upper-left`）、右上暖阳（`upper-right`）、柔和散射无强影（`soft diffused shadowless daylight`），入库时写进文件名 `SunUL / SunUR / Soft`。
3. **为 Flow 原生点击分层/抠图而生**：独立贴纸、道具、装帧物件必须**一图一物**，写死 `isolated on seamless uniform neutral off-white background, entire object completely inside frame with generous breathing margin, uncropped edges`，生成后直接在 Flow 点击进入原生抠图/分层界面导出透明 PNG，边缘远胜本地小模型。
4. **内建胶片触感，拒绝数码塑料皮**：实景与人像稳定叠加 `shot on 35mm Kodak Portra 400 film, subtle organic film grain, soft sunlit highlights, authentic natural skin texture`。
5. **全身/道具绝对不裁切**：务必声明 `full body head to toe with top and bottom margin` 或 `complete uncropped object`，防止破框排版时头顶、鞋脚或帽檐缺角。

---

## 二、6 大类可复用提示词公式（自由替换 `[创意变量]`）

### 1. 纯空景高氛围背景（`BG` — 跨款永久复用）
**公式**：
`Empty [极具辨识度的建筑/自然/度假场景与粗糙材质], [时间与明确光线方向], generous clean negative space on the [left/right/top] for editorial typography and foreground subject placement, strictly no people, no humans, no swimwear, no text, shot on 35mm Kodak Portra 400 film, subtle organic film grain, luxury editorial photography, [16:9 或 4:3]`

**创意延展思路示例**（不限主题，按款自由发散）：
- 暗调热带庄园木百叶与棕榈斜影（右暗留白给白/金标题）
- 阳光阿马尔菲手绘蓝黄釉面瓷砖露台与柠檬树影
- 棕榈泉复古粉白条纹泳池伞与玻璃砖折射墙面
- 粗糙石灰岩礁石与黄金时刻柔和浅蓝海面
- 日落加州公路复古珊瑚红皮卡车斗与木质冲浪板空景

### 2. 画布底纸、水波光斑与物理遮罩（`TEX` / `MSK` — 跨款永久复用）
**公式（底纸/墙面/水波）**：
`Flat top-down architectural photograph of [暖米手抄棉纸 / 浅粉雀斑美术纸 / 阳光泳池水波焦散反光 / 浅米亚麻布纹 / 灰泥墙棕榈斜影], ultra-subtle organic tactile surface grain, soft even lighting, refined editorial background texture, no objects, no people, no text, high resolution, [4:3 或 16:9]`

**公式（独立撕纸/装订/遮罩层，供 Flow 原生分层）**：
`Isolated [厚棉手撕纸边条 / 3D 金属活页螺旋装订环 / 半透明彩色手撕和纸美纹胶带条] laid flat on a high-contrast solid background for clean layer extraction, crisp physical edge fibers and realistic subtle studio lighting, no text, [21:9 或 16:9]`

### 3. 一图一物独立道具与创意贴纸（`PROP` — 跨款永久复用）
**公式**：
`Single isolated [任意贴合本款世界观的真实物理道具或创意贴纸，如复古酒店黄铜钥匙牌 / 3D 银色回形针 / 立体粉色图钉 / 法式柠檬网兜 / 复古玳瑁墨镜 / 真实扶桑花压花 / 手绘陶瓷扇贝 / 胶片相机 / 冰镇椰子饮品], flat-lay straight top-down studio shot, complete uncropped object centered with wide empty margin, isolated on seamless solid neutral off-white background for effortless cutout layering, soft natural diffused daylight, minimal natural contact shadow, crisp authentic material texture, real commercial still life photography, no hand, no text, 1:1`

> 原则：**绝不限制道具品类**，但坚持**一次只生 1 个单品**，用 Flow 原生抠图导出透明 PNG 存入 `03_PROP_独立道具与创意贴纸_PNG/`，后期像乐高积木一样随心组合。

### 4. 创意 UI 与尺码表视觉底材（`UI` — 跨款永久复用）
**公式（俯拍波光泳池/海面表头）**：
`Top-down aerial drone photograph looking straight down at [清透松石绿度假泳池波光 / 渐层浅海浪花泡沫], clean rhythmic water caustic ripples spanning full width with subtle focal interest near center-right, crisp sunlit aquatic reflections, 35mm film grain, no hard pool walls, no text, 21:9`

### 5. 差异化动作与卖点交互演示（`POSE` / `DEMO` — 挂载精修商品参考图）
**强制忠实度锁死后缀**（每次必须附加在提示词末尾）：
`Keep the exact garment design, silhouette, print/pattern scale, color tones, hardware clasps/beads/trims, and strap construction 100% faithful to the reference product without inventing or altering any garment details.`

**6 类防雷同动作指令骨架**：
- **手部交互演示卖点（`DEMO`）**：`Close-up candid lifestyle shot of model wearing the exact reference garment, naturally using her fingers to [gently lift the skirt hem revealing the built-in briefs / pull and adjust the side-tie bow / stretch the ruched waist slightly / reveal the removable inner bra pad], warm sunlit natural skin, shallow depth of field, 4:3`
- **多身材闺蜜故事（`POSE`）**：`Candid 35mm editorial beach photograph of three joyful women of diverse body types (petite, mid-size curvy, and plus-size) laughing together in complementary colorways of the exact reference garment beside [vintage pickup truck / poolside cabanas / coastal stone steps], authentic smiles, 16:9`
- **Swim-to-Street 转场（`POSE`）**：`Full-body candid walking shot of model wearing the exact reference swimsuit paired with [sheer cream linen sarong / open white oversized beach shirt / light-wash relaxed denim], walking barefoot down sunlit coastal steps, head-to-toe uncropped with margin, 3:4`
- **出水动态抓拍（`POSE`）**：`Dynamic sunlit poolside candid shot of model emerging from turquoise water with sparkling droplets on skin, laughing naturally with hair swept back, proving secure fit and quick-dry comfort, 35mm film grain, 4:3`
- **露背/系带雕塑感回眸（`POSE`）**：`Over-the-shoulder three-quarter back view portrait highlighting the exact halter bow / crisscross straps / open back fit against sunlit coastal scenery, 3:4`
- **强道具首屏互动（`POSE`）**：`Editorial full-body shot interacting naturally with [striped beach parasol / vintage surfboard / red-and-white striped picnic towel & watermelon / woven basket], dynamic asymmetric pose leaving clear negative space for typography, 3:4`

### 6. 高触感面料物理肌理横幅（`MAC` — 挂载实拍 3D/微距图）
**公式**：
`Ultra-macro editorial still-life photograph of the exact reference garment fabric draped in soft diagonal sculptural waves filling the entire frame, raking golden side sunlight revealing fine knit rib weave, crisp print/metallic shimmer texture, and matte-soft stretch quality, optionally with a few crystal-clear water droplets beading on the surface, no people, no hands, no logos, tactile luxury textile photography, 21:9`

---

## 三、Flow 实操路由与原生分层工作流

1. **工具选择**：优先使用已配置的 `gflow` CLI 或 `egolite` 浏览器操作 `https://flow.google.com/`（当内置浏览器因认证页安全策略拦截参考图上传时，切勿硬闯，直接走 `egolite` / `gflow`）。
2. **并行提速**：规划好单款 `pose_ledger.csv` 缺口后，一次性连续提交全部空景、道具、动作与微距任务（或开启 Flow 智能体模式并行出图），统一筛选下载 2K 高清原图。
3. **原生分层导出**：凡需去背做破框主体、独立贴纸或道具平铺的成图，在 Flow 中**直接点击图片 → 进入抠图/分层界面 → 导出干净透明 PNG**，立即通过 `scripts/archive_asset.py add` 标准化命名入库。
