# 西柚洞察找词与高转化 A+ 文案模块（SEO × 痛点 × 杂志感排版）

> 好 A+ 不是“光好看没词”的海报，也不是“字密得像说明书”的详情页。本模块打通 **西柚洞察 MCP（`xydc-mcp`）数据挖掘 → 痛点翻译 → 分屏短文案 → 亚马逊 A+ Alt-Text SEO 埋词** 全链路。

---

## 一、用西柚洞察（`xydc-mcp`）4 步挖词与挖痛点

在进入 Phase 1 创意策划前，按顺序调用西柚 MCP 工具拿齐数据（严禁凭空臆测欧美买家搜索习惯）：

### Step 1：锁定 3–5 个同款式/同价位头部对标 ASIN
- 调用 `search_products`、`get_category_sales_ranking`、`get_category_new_release_ranking` 或 `get_category_surging_ranking`，筛出核心款型最接近的 3–5 个热销/起量新品 ASIN。

### Step 2：反查核心流量词与卖点属性词
- 调用 `get_multi_asin_keyword_comparison`（或单品 `get_asin_keywords`），提取多款竞品共同吃流量的词，分成 **4 个词包**：
  1. **品类主词**（如 `tankini swimsuits for women` / `high waisted bikini set`）→ 放**首屏主标题**；
  2. **版型/结构卖点词**（如 `tummy control` / `halter neck` / `removable pads` / `built in shorts` / `crisscross back`）→ 放**细节解剖卡与动作演示标注**；
  3. **风格/图案词**（如 `polka dot` / `retro vintage` / `color block` / `ribbed textured`）→ 定**全套视觉世界观与副标题语气**；
  4. **人群/场景长尾词**（如 `cruise outfits` / `modest swimwear` / `resort vacation` / `postpartum`）→ 放**微故事屏与 A+ Alt-Text**。

### Step 3：拓展长尾机会词与旺季节奏
- 调用 `find_related_keywords` / `find_keyword_opportunities` 补齐高转化长尾修饰词；
- 调用 `get_keyword_info` / `get_keyword_aba_trends` / `get_category_seasonality` 确认搜索量优先级，高搜高转化的核心词放视觉 C 位，中长尾词分配给副文和 Alt-Text。

### Step 4：挖类目/竞品真实评论痛点（直接转化为视觉与文案杀手锏）
- 调用 `get_category_review_analysis` 提取高频差评与高频好评关键词：
  - 例：评论频繁吐槽「胸垫容易移位」「浅色湿水发透」「连体裆部偏短」「金属扣晒烫/过敏」→ 直接在 A+ 文案与视觉上正面击穿：
    - `Removable Stay-Put Soft Pads`（配手掀内衬实拍）
    - `Double-Lined Non-See-Through Fabric`（配面料微距/翻折图）
    - `Skin-Safe Faux Pearl Clasp`（配五金特写）
    - 尺码表强制补齐 **`TORSO`（躯干长）** 列 + 真人 S/XL 试穿数据。

---

## 二、海报级 A+ 分屏文案写作公式（极简、有画面感、易扫读）

A+ 是**视觉先行**的页面，欧美买家在手机端每屏停留不足 2 秒，文案必须遵守**“标题有钩子、说明不超 2 行、细节 3–5 词击穿”**：

| 版位 | 字数控制 | 写作结构 | 正例示范（欧美原生杂志感） | 避坑反例 |
| :--- | :--- | :--- | :--- | :--- |
| **首屏 Eyebrow + 主标** | 1–2 词 + 3–5 词 | 情绪/人群斜体引导 + 核心品类大写主词 | *Women* / **HALTER NECK TANKINI SET** | 堆砌长串关键词把首屏塞成 Listing 标题 |
| **首屏副文** | 15–24 词（≤ 2 行） | 视觉风格 + 1 个工艺亮点 + 穿着体感 | *Retro polka dots meet a skin-safe faux pearl clasp and ruched tummy-control fit—coastal charm with effortless comfort.* | 写 5 行小字或机翻中式英语 |
| **模块大标题** | 2–4 词 | 拒绝千篇一律模板词，结合卖点给情绪钩子 | `FIT FOR EVERY CURVE` / `THE DETAILS MATTER` / `SWIM TO STREET` / `CRAFTED TO FLATTER` | 每款永远只有 `DETAIL DISPLAY` / `MANY COLORS` |
| **细节/动作短标** | 2–5 词 | **结构词 + 体感结果** | `Skin-Safe Pearl Clasp` / `Adjustable Side-Tie` / `Built-In Boyshort` / `No-Dig High Waist` | 写满一大段密密麻麻段落 |
| **微故事场景短句** | 8–15 词 | 场景动作 + 绑定的产品卖点 | *From morning dips to sunset dining—style with a sheer sarong for an effortless resort look.* | 干巴巴列举 `Swimming, Pool, Beach, Vacation...` |
| **面料图标短词** | 1–2 词/枚 | 3 枚并列极简属性 | `4-WAY STRETCH` · `QUICK-DRY` · `FULL LINED` | 写一长串句子塞进小圆圈旁 |

---

## 三、亚马逊 A+ 后台 Image Alt-Text（100 字符埋词矩阵）

每张切出的手机端与电脑端 A+ 图片上传亚马逊后台时，都必须填写 **Image Keywords（Alt-Text，上限 100 字符/张）**。这些文字虽不在图面显示，但会被亚马逊搜索、COSMO/Rufus 语义理解及无障碍爬虫读取：

1. **7 屏差异化埋词原则**（不重复堆砌同一词，覆盖完整西柚词池）：
   - **切片 01（首屏）**：核心品类大词 + 领型/款式词 + 品牌/风格词；
   - **切片 02（版型/多色）**：全色系/印花长尾词（如 `navy polka dot`, `brown pink dot`, `pastel striped`）；
   - **切片 03（跨缝/动作）**：核心功能痛点词（如 `tummy control`, `modest coverage`, `high waisted`）；
   - **切片 04（细节/面料）**：工艺材质词（如 `removable padded cups`, `adjustable halter tie`, `quick dry stretch lined`）；
   - **切片 05（搭配/故事）**：穿搭场景与人群词（如 `cruise vacation outfit`, `resort beachwear`, `mom modest swimsuit`）；
   - **切片 06（多场景/包容）**：延伸场景词 + 欧美常见替代叫法（`bathing suits for women`, `2 piece swimsuits`, `pool party`）；
   - **切片 07（尺码表）**：尺码覆盖词（如 `size chart S M L XL plus size tummy control fit guide`）。
2. **写法红线**：用自然短语而非逗号堆砌词堆，严格控制在 **85–98 字符**内，**禁止出现竞品品牌名**。

---

## 四、英文母语拼写自查与亚马逊合规红线

### 1. 服装/泳衣 A+ 高频拼写雷区（终检必查，许多大卖图本身就带错别字！）
- `heels`（脚跟，❌ 严禁错写成 `hills`）
- `Removable Pads`（可拆胸垫，❌ 严禁错写成 `Removal Pad` / `Padds`）
- `Bottom`（泳裤，❌ 严禁错写成 `Bttom`）
- `Flattering`（显瘦修饰，❌ 严禁错写成 `Flattrng`）
- `High Waisted`（高腰，❌ 严禁错写成 `High Wasited`）
- 单位统一：`IN` / `INCH`（美区优先英寸，可按需附 `CM` 换算）。

### 2. 亚马逊 A+ 审核合规禁词（触发直接拒审）
- ❌ 夸大/绝对化：`#1`, `Best-selling`, `Best`, `Top-rated`, `100% Guaranteed`, `Perfect fit for everyone`；
- ❌ 价格/促销/时效：`Free shipping`, `Discount`, `Limited time`, `Cheap`, `On sale`, `Money-back guarantee`；
- ❌ 医疗/夸大功效词：如宣称治疗/防晒 SPF 认证数值（无正规测试报告勿标具体 UPF/SPF 认证声明）；
- ❌ 引导评论或站外联系方式：网址、社媒账号、邮箱、索评话术。
