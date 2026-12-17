# Google Flow 分体素材提示词与原生分层实战手册

> 核心心法：**用 Flow 攒「能跨款反复用的通用资产」+ 补「单款独有的差异化卖点动作」**。不要把背景、模特、贴纸糊成一张不可编辑的 AI 成品图；所有创意主题完全开放，不受固定元素限制。

---

## 一、导演级「6 维去 AI 感（Anti-AI）」人物与外景提示词法则（严禁偷懒！）

> **核心禁令**：严禁写出 `a woman wearing the reference swimsuit on a beach, smiling, warm sunlight, 35mm film` 这种**偷懒版泛泛提示词**！只要省掉人物选角、微表情、重心动作、三层景深与光质细节，AI 必然输出“磨皮假笑塑料网红 + 假平光蓝海”。

生成**任何含模特或生活场景的 Flow 提示词**，必须逐项写透以下 **6 个电影导演级维度**：

| 维度 | 必须刻画的具体内容 | 反偷懒关键英文词库（按需组合） |
| :--- | :--- | :--- |
| **1. 产品适配选角（Casting）** | 按单款 DNA 定制具体骨相、年龄感、肤色、发质与真实身材（绝不用通用 `a female model`）：复古波点配微雀斑+慵懒湿发低丸子头；收腹大码配真实丰腴沙漏/自然微肉感体态；运动冲浪配紧致肩背线条与阳光小麦肌 | `sun-kissed Mediterranean woman in her late 20s`, `light sun freckles across nose and shoulders`, `effortlessly messy damp low bun with loose flyaway strands`, `authentic athletic-curvy / fuller realistic build`, `natural unretouched body contours` |
| **2. 抓拍微表情与视线（Micro-Expression & Gaze）** | **严禁死盯镜头对称假笑**！写出眼神落点 + 真实瞬间反应：迎强光微眯眼抬手挡光、刚拨开风吹碎发嘴角自然微张、视线落在镜头外；双人同框时**彼此侧头对视大笑，不齐刷刷盯镜头** | `squinting slightly against bright afternoon sun`, `genuine unposed half-smile gazing off-camera`, `lips slightly parted in relaxed candid moment`, `two friends sharing an authentic mid-laugh looking at each other rather than staring at the lens` |
| **3. 肢体重心与受力交互（Weight & Action）** | 打破僵直木偶站姿：明确重心落在哪条腿、手部正在接触什么真实材质/道具、身体扭转角度与动态趋势 | `weight shifted onto front leg mid-stride`, `one hand shielding eyes while the other casually holds a rumpled linen wrap`, `leaning one elbow against sun-warmed rough limestone`, `caught mid-turn over the shoulder` |
| **4. 前/中/后三层物理景深（3-Layer Depth）** | 拒绝空洞 `on a beach`：明确**前景遮挡虚化 + 中景材质互动面 + 远景环境层次** | `softly out-of-focus palm frond framing the foreground corner`, `weathered saltwater-darkened coastal rocks / rumpled red-and-white striped cotton towel in midground`, `gently overexposed sunlit Mediterranean stone terrace and sparkling sea in background` |
| **5. 硬光斑驳影 + 真实皮肤物理纹理（Light & Real Skin）** | 杀掉 AI 塑料蜡像感的核心武器：**明确硬光入射角 + 斑驳树影/百叶影落在锁骨/腰侧/墙面 + 真实毛孔、海水/防晒油微湿高光、逆光发丝** | `raking 30-degree late-afternoon sunlight from upper-left`, `crisp dappled palm-leaf shadows falling diagonally across collarbone and wall`, `visible natural skin pores`, `glistening saltwater sheen on shoulders`, `backlit golden rim light on stray hairs` |
| **6. 真实胶片光学 + 强制去 AI 负面锁（Optics & Anti-AI Lock）** | 写实相机焦段、非居中杂志构图、水花/衣角轻微动态虚化，并在句尾附加防磨皮塑料感约束 | `shot on Contax G2 / Leica M6 35mm Kodak Portra 400, 50mm f/2 lens, candid editorial off-center framing, subtle organic film grain, no airbrushed skin, no plastic sheen, no catalog posed stare, no HDR over-sharpening` |

### 偷懒版 vs 导演级实拍版一眼对照
- ❌ **偷懒版（禁止）**：`A woman wearing the reference swimsuit walking by a resort pool, smiling, warm sunlight, 35mm film.`
- ✅ **导演级示范**：`Candid editorial fashion photograph of a sun-kissed Mediterranean woman in her late 20s with light sun freckles across her nose and shoulders, effortlessly messy damp low bun with loose strands catching golden backlight, natural athletic-curvy build, wearing the exact reference swimsuit. Captured mid-turn walking along a weathered sunlit limestone pool terrace, weight shifted onto her front foot, one hand casually shielding her eyes from strong late-afternoon sun while the other holds a slightly rumpled sheer linen wrap, squinting slightly with a genuine unposed half-smile gazing off-camera to the left. Foreground corner softly framed by out-of-focus palm frond, crisp dappled palm shadows falling diagonally across her collarbone and the warm stone wall behind her, glistening saltwater sheen and authentic visible skin pores on shoulders. Shot on 35mm Kodak Portra 400 with a 50mm f/2 lens, natural sunlight contrast, subtle organic film grain, no airbrushed skin, no plastic sheen, no posed catalog stare, no HDR over-sharpening.`

---

## 二、Flow 资产长期复利 5 条铁律（决定素材能不能进 PS 长期复利）

1. **空景必须锁死“无人 + 明确留白”**：写清 `strictly no people, no humans, no text` 及留白方位（`generous clean negative space on the right/left third`），才能无缝安放真人模特与杂志排版。
2. **标准光位方便真人合成**：统一采用 3 套常用光位——左上暖阳（`warm sunlight from upper-left`）、右上暖阳（`upper-right`）、柔和散射无强影（`soft diffused shadowless daylight`），入库时写进文件名 `SunUL / SunUR / Soft`。
3. **为 Flow 原生点击分层/抠图而生**：独立贴纸、道具、装帧物件必须**一图一物**，写死 `isolated on seamless uniform neutral off-white background, entire object completely inside frame with generous breathing margin, uncropped edges`，生成后直接在 Flow 点击进入原生抠图/分层界面导出透明 PNG，边缘远胜本地小模型。
4. **内建胶片触感，拒绝数码塑料皮**：实景与人像稳定叠加 `shot on 35mm Kodak Portra 400 film, subtle organic film grain, soft sunlit highlights, authentic natural skin texture`。
5. **全身/道具绝对不裁切**：务必声明 `full body head to toe with top and bottom margin` 或 `complete uncropped object`，防止破框排版时头顶、鞋脚或帽檐缺角。

---

## 三、6 大类可复用提示词公式（自由替换 `[创意变量]`）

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

### 5. 差异化动作、双人互动与卖点交互演示（`POSE` / `DEMO` — 挂载精修商品参考图）
> 生成以下任何一类时，**必须先套用第一节的「6 维去 AI 感法则」**（写全选角、微表情/视线、重心受力、前中后景、斑驳光影与真实皮肤质感），再拼入下方动作骨架与强制忠实度锁死后缀。

**强制忠实度 + 去 AI 感锁死后缀**（每次必须附加在提示词末尾）：
`Keep the exact garment design, silhouette, print/pattern scale, color tones, hardware clasps/beads/trims, and strap construction 100% faithful to the reference product without inventing or altering any garment details. Visible natural skin texture, subtle organic 35mm film grain, no airbrushed skin, no plastic sheen, no stock-photo posed stare, no HDR over-sharpening.`

**7 类防雷同高表现力动作指令骨架**：
- **双人正背/双色巨幅同框（`POSE` · 适配 M1+M2 巨幅首屏）**：`Full-body high-fashion editorial campaign photograph of two distinct sun-kissed women (one athletic-slim with slicked-back wet hair facing three-quarters front with weight on her hip, the other warm-toned curvy with messy windswept waves turned three-quarters back looking over her shoulder) wearing complementary colorways of the exact reference swimsuit on a sunlit Mediterranean stone terrace overlooking deep cobalt sea, sharing an unposed relaxed moment without stiff catalog staring, crisp afternoon sunlight from upper-left casting diagonal architectural shadows, generous open sky at top for masthead typography, full head-to-toe uncropped with margin, 3:4 or 4:5`
- **手部交互演示卖点（`DEMO`）**：`Close-up candid lifestyle photograph with authentic sun-kissed skin pores and slight saltwater sheen, model wearing the exact reference garment outdoors by a sunlit stone pool, naturally using her fingers to [gently lift the skirt hem revealing the built-in briefs / pull and adjust the side-tie bow / pinch-stretch the ruched waist / reveal the removable inner bra pad], dappled leaf shadows across waist and arm, shallow depth of field 50mm f/2, 4:3`
- **多身材闺蜜真实互动（`POSE`）**：`Candid 35mm editorial beach photograph of two to three joyful women of genuinely diverse body types (petite athletic, natural mid-size curvy, and confident plus-size with authentic unretouched body contours) caught mid-laugh looking at each other rather than staring at the camera beside [weathered coral pickup truck / poolside cabanas / coastal limestone steps], wearing complementary colorways of the exact reference garment, dappled golden-hour sunlight, tousled windblown hair, 16:9`
- **Swim-to-Street 转场（`POSE`）**：`Full-body candid walking editorial shot of a lightly freckled Mediterranean model wearing the exact reference swimsuit effortlessly layered with [sheer rumpled cream linen sarong / unbuttoned crisp white cotton shirt / relaxed light-wash denim], captured mid-stride descending weathered sunlit stone resort steps overlooking the sea, one hand brushing windblown hair back while gazing off-camera with a relaxed half-smile, head-to-toe uncropped with margin, 3:4`
- **出水动态抓拍（`POSE`）**：`Dynamic candid sunlit poolside shot of model emerging from sparkling turquoise water with glistening water droplets and wet strands of hair slicked across shoulders, squinting slightly against bright overhead sun with a spontaneous natural laugh, slight motion softness in water splashes proving secure stay-put fit, 4:3`
- **露背/系带雕塑感回眸（`POSE`）**：`Over-the-shoulder three-quarter back view editorial portrait against weathered sun-warmed stone wall with crisp dappled palm shadows across bare back and shoulders, natural skin sheen and subtle freckles, chin resting softly toward shoulder gazing away from camera, highlighting exact halter bow / crisscross straps, 3:4`
- **强道具生活情绪大片（`POSE`）**：`Editorial full-body candid shot naturally interacting with [striped vintage parasol / weathered wooden surfboard / rumpled red-and-white striped picnic towel with sliced watermelon / French lemon mesh tote], asymmetric relaxed posture with one knee bent and genuine off-camera gaze, leaving clear negative space for editorial typography, 3:4`

### 6. 高触感面料物理肌理横幅（`MAC` — 挂载实拍 3D/微距图）
**公式**：
`Ultra-macro editorial still-life photograph of the exact reference garment fabric draped in soft diagonal sculptural waves filling the entire frame, raking golden side sunlight revealing fine knit rib weave, crisp print/metallic shimmer texture, and matte-soft stretch quality, optionally with a few crystal-clear water droplets beading on the surface, no people, no hands, no logos, tactile luxury textile photography, 21:9`

---

## 四、Flow 实操路由与原生分层工作流

1. **工具选择**：优先使用已配置的 `gflow` CLI 或 `egolite` 浏览器操作 `https://flow.google.com/`（当内置浏览器因认证页安全策略拦截参考图上传时，切勿硬闯，直接走 `egolite` / `gflow`）。
2. **并行提速**：规划好单款 `pose_ledger.csv` 缺口后，一次性连续提交全部空景、道具、动作与微距任务（或开启 Flow 智能体模式并行出图），统一筛选下载 2K 高清原图。
3. **原生分层导出**：凡需去背做破框主体、独立贴纸或道具平铺的成图，在 Flow 中**直接点击图片 → 进入抠图/分层界面 → 导出干净透明 PNG**，立即通过 `scripts/archive_asset.py add` 标准化命名入库。
