# PuniChibi — 软萌粗线条平涂 Q 版生图 Skill

一个用于生成 **PuniChibi（软萌粗线条平涂 Q 版）** 二次元头像、贴纸与表情包的通用 Agent Skill。

从参考样图中提炼出高度统一的视觉基因，支持 **文字生图（Text-to-Chibi）** 与 **传图转 Q 版（Image-to-Chibi）**，并面向 **Nano Banana / Gemini Image、GPT Image、即梦（Dreamina）、Midjourney / Niji、Flux、SDXL / Illustrious / NovelAI** 等主流模型与工具提供开箱即用的适配。

---

## 风格参考与实测效果

### 原始风格锚点（Style Sheet）

![PuniChibi Style Sheet](assets/style-sheet.jpg)

### Nano Banana 实测生成效果

| 风格锚点模式（`assets/style-sheet.jpg` + 文本） | 纯文字提示词模式（零参考图） |
| :---: | :---: |
| ![Catboy Demo](assets/examples/demo-styleref-catboy.jpg) | ![Bunny Girl Demo](assets/examples/demo-promptonly-bunny.jpg) |
| *困倦猫耳眼镜少年（带风格锚点图）* | *元气招手薄荷兔耳少女（纯文字提示词）* |

---

## 核心视觉基因（7 大风格特征）

1. **粗厚手绘颗粒描边**：极粗、略带像素锯齿与马克笔手绘感的深暖棕黑色（`#362B28`）外轮廓，内部结构线稍细，衣物小条纹/花纹使用低饱和彩色细线。
2. **1:1 居中贴底胸像**：纯白背景（`#FFFFFF`），人物饱满占据画布 85%–92%，胸部与下摆发丝自然贴底裁切，头像/贴纸即拿即用。
3. **Q 弹 2 头身麻薯比例**：圆润饱满脸颊、极小脖颈与窄肩、肉嘟嘟圆润小手靠近脸颊或胸前。
4. **极简软萌五官**：粗上眼线 + 极细双眼皮短线、上下两段平涂瞳色、**完全省略鼻子**、豆沙色小嘴、眼下 2~3 道干脆利落的斜线粉红腮红（`//`）。
5. **标志性云朵头发高光**：头顶与刘海上方点缀 2~3 块无描边、扁平的云朵/泡泡状浅色平涂高光块。
6. **纯平涂奶油粉彩色调**：低至中饱和柔和马卡龙色调、奶油瓷白肤色，仅保留颈后/后发极简平涂暗面，严禁 3D 光影、油腻反光与空气刷软渐变。
7. **贴纸级特征提炼**：在传图转 Q 版时保留发色、挑染、呆毛、兽耳/龙角/眼镜、领口/蝴蝶结/徽章等高辨识度特征，同时将繁复细节简化为粗线条清晰块面。

---

## 支持能力

### 1. 双模式生图
- **Mode A · 文字生图（Text-to-Chibi）**：一句话描述角色（发色、发型、兽耳/饰品、表情、动作、服装），自动补全 PuniChibi 完整提示词并生成或输出。
- **Mode B · 传图生成 Q 版（Image-to-Chibi）**：上传动漫立绘、OC 设定图、游戏截图、VTuber 形象、真人自拍或宠物照片，先提取「身份特征保留清单」，再彻底重绘为统一 PuniChibi 画风（同时支持角色一致的**多表情包套装**）。

### 2. 通用生图模型与工具支持
- **自动工具路由**：在 Agent 环境中自动优先调用可用生图能力（如 Antigravity `image-generator` / Nano Banana、MCP 生图工具、`dreamina-canvas-cli`），或通过内置零依赖脚本直接调用 API；无生图工具时自动输出可直接复制的各平台优化提示词。
- **内置多模型适配器**（见 [`references/model-adapters.md`](references/model-adapters.md)）：
  - **Nano Banana / Gemini Native Image**（`gemini-2.5-flash-image`、`gemini-3-pro-image-preview`）
  - **GPT Image**（`gpt-image-1` / ChatGPT / OpenAI 兼容接口）
  - **Dreamina / 即梦 / Seedream / 豆包 / Kolors**（中文专属模板）
  - **Midjourney / Niji**（`--niji 6 --ar 1:1 --sref --cref`）
  - **Flux / SDXL / Illustrious / Pony / NovelAI**（权重标签 + 负向提示词）

---

## 项目结构

```text
PuniChibi/
├── SKILL.md                          # Agent Skill 主入口（核心风格规范 + 双模式工作流 + 路由）
├── README.md                         # 项目说明文档
├── assets/
│   ├── style-sheet.jpg               # 4 合 1 风格参考锚点图（推荐多模态生图时直接附带）
│   ├── style-refs/                   # 4 张原始单图风格参考（统一 JPG 格式）
│   └── examples/                     # Nano Banana 实测样例
├── references/
│   ├── style-bible.md                # 完整视觉圣经（线稿层级、表情动作库、防漂移规则）
│   ├── model-adapters.md             # 各主流生图模型提示词模板与参数指南
│   └── img2chibi-guide.md            # 传图转 Q 版指南（动漫角色 / 真人照片 / 宠物 / 表情包套装）
└── scripts/
    └── generate.py                   # 零依赖 Python CLI（多模型提示词编译 + Gemini/OpenAI 直连生图）
```

---

## 安装方式

本仓库遵循标准 **Agent Skills** 规范，可直接安装到支持 Skills 的 AI Agent 工具中（Claude Code、Cursor、Antigravity、Cherry Studio、Codex 等）：

```bash
# 方式 1：使用 skills CLI 安装（推荐）
npx skills add Antack/PuniChibi

# 方式 2：克隆并软链接到你的本地 skills 目录
git clone https://github.com/Antack/PuniChibi.git
ln -s "$(pwd)/PuniChibi" ~/.agents/skills/puni-chibi
```

安装后直接用自然语言触发即可，例如：
- 「用 PuniChibi 风格帮我画一个白发蓝眼、比耶 wink 的小狐狸少女 Q 版头像」
- 「把这张角色立绘 / 自拍转成 PuniChibi 粗线条平涂 Q 版头像」
- 「给我一套同一个 OC 的 PuniChibi 表情包提示词（困倦、招手、托腮、比耶），适配即梦和 Nano Banana」

---

## 命令行工具（`scripts/generate.py`）

内置纯标准库 Python 3 脚本（无需 `pip install`），支持编译多平台提示词或直接调 API 生图：

### 1. 编译各模型提示词（无需 API Key）
```bash
# 输出所有平台适配器提示词（Nano Banana / GPT / 即梦 / Midjourney / SDXL）
python3 scripts/generate.py prompt \
  --subject "silver-haired catgirl with fluffy black cat ears, red bell choker, cozy cream cardigan" \
  --eye-color "mint green" \
  --expression wink \
  --target all
```

### 2. 直连 Nano Banana（Gemini Image API）生图
```bash
export GEMINI_API_KEY="your-api-key"

# 文字生图（默认自动挂载 assets/style-sheet.jpg 风格锚点）
python3 scripts/generate.py generate \
  --subject "a lavender-haired bunny girl with a tiny pearl ribbon and white ruffled blouse" \
  --eye-color "soft purple" \
  --expression wave \
  -o bunny_chibi.png

# 传图转 Q 版（Image-to-Chibi）
python3 scripts/generate.py generate \
  --input ./my_character.jpg \
  --subject "keep exact crimson hair with twin buns, golden eyes, black-and-gold collar" \
  --expression smile \
  -o my_character_chibi.png

# 纯预览（不发起网络请求）
python3 scripts/generate.py generate --subject "sleepy red panda boy" --expression sleepy --dry-run
```

### 3. 直连 OpenAI 兼容接口（`gpt-image-1`）
```bash
export OPENAI_API_KEY="your-api-key"

python3 scripts/generate.py generate \
  --backend openai \
  --subject "peach-haired baker girl wearing a tiny chef beret" \
  --eye-color "warm brown" \
  --expression smile \
  -o baker_chibi.png
```
