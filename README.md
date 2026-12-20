# PuniChibi

> 软萌粗线条平涂 Q 版二次元生图 Agent Skill —— 支持**文字生图（Text-to-Chibi）**与**传图生成 Q 版（Image-to-Chibi）**，适配 Nano Banana / Gemini、GPT Image、即梦（Dreamina）、Midjourney / Niji、Flux、SDXL / NovelAI 等主流生图模型与工具。

---

## 成果展示

以下样图均由本 Skill 通过 **Nano Banana** 实测生成：

| 风格锚点生成（困倦猫耳眼镜少年） | 纯文字提示词生成（元气招手薄荷兔耳少女） |
| :---: | :---: |
| <img src="assets/examples/demo-styleref-catboy.jpg" width="360" alt="困倦猫耳眼镜少年 PuniChibi 样图" /> | <img src="assets/examples/demo-promptonly-bunny.jpg" width="360" alt="元气招手薄荷兔耳少女 PuniChibi 样图" /> |
| 粗棕黑描边 · 云朵高光 · 平涂猫耳少年 | 零参考图纯提示词 · 贴纸构图 · 软萌招手 |

---

## 项目简介

**PuniChibi** 是一个面向 AI Agent 与通用生图工作流的风格 Skill，将日式同人 / VTuber 软萌贴纸 Q 版画风系统化提炼为可复用的视觉规范、多模型提示词适配器与零依赖命令行工具。

### 7 大核心视觉特征

1. **粗厚手绘颗粒描边**：极粗、略带像素锯齿与马克笔手绘感的深暖棕黑色（`#362B28`）外轮廓，内部结构线稍细，衣物小纹样采用低饱和彩色细线。
2. **1:1 居中贴底胸像**：纯白背景（`#FFFFFF`），人物饱满占据画布 85%–92%，胸部与发梢自然贴底裁切，头像、贴纸与表情包即拿即用。
3. **Q 弹 2 头身麻薯比例**：圆润饱满脸颊、极小脖颈与窄肩、肉嘟嘟圆润小手靠近脸颊或胸前。
4. **极简软萌五官**：粗上眼线 + 极细双眼皮短线、上下两段平涂瞳色、**完全省略鼻子**、豆沙色小嘴、眼下 2~3 道干净利落的斜向粉红短斜线腮红（`//`）。
5. **标志性云朵头发高光**：头顶与刘海上方点缀 2~3 块无描边、扁平的云朵/泡泡状浅色平涂高光块。
6. **纯平涂奶油粉彩色调**：低至中饱和柔和马卡龙色调、奶油瓷白肤色，仅保留颈后与后发内侧极简平涂暗面，严禁 3D 光影、油腻反光与空气刷软渐变。
7. **贴纸级特征提炼**：传图转 Q 版时保留发色、挑染、呆毛、兽耳/龙角/眼镜、领口/蝴蝶结/徽章等高辨识度元素，并将繁复细节简化为粗线条清晰块面。

---

## 核心能力

### 1. 双模式生图
- **Mode A · 文字生图（Text-to-Chibi）**：一句话描述角色（发色、发型、兽耳/饰品、表情、动作、服装），自动补全完整 PuniChibi 风格描述并生成或输出提示词。
- **Mode B · 传图生成 Q 版（Image-to-Chibi）**：上传动漫立绘、OC 设定图、游戏截图、VTuber 形象、真人自拍或宠物照片，先提取「身份特征保留清单」，再彻底重绘为统一 PuniChibi 画风，并支持同一角色的**多表情包套装**。

### 2. 通用生图模型与工具支持
- **自动工具路由**：在 Agent 环境中自动调用可用生图能力（如 Antigravity `image-generator` / Nano Banana、MCP 生图服务、`dreamina-canvas-cli`）或内置 API 脚本；无生图工具时自动输出可直接粘贴的多平台优化提示词。
- **内置多模型适配器**（详见 [`references/model-adapters.md`](references/model-adapters.md)）：
  - **Nano Banana / Gemini Native Image**（`gemini-2.5-flash-image`、`gemini-3-pro-image-preview`）
  - **GPT Image**（`gpt-image-1` / ChatGPT / OpenAI 兼容接口）
  - **Dreamina / 即梦 / Seedream / 豆包 / Kolors**（中文专属模板）
  - **Midjourney / Niji**（`--niji 6 --ar 1:1 --sref --cref`）
  - **Flux / SDXL / Illustrious / Pony / NovelAI**（权重标签 + 负向提示词）

---

## 目录结构

```text
PuniChibi/
├── SKILL.md                          # Agent Skill 主入口（核心风格规范 + 双模式工作流 + 后端路由）
├── README.md                         # 项目介绍与使用文档
├── assets/
│   ├── examples/                     # 实测生成成果展示图
│   ├── style-sheet.jpg               # 内部风格参考锚点（供多模态模型可选挂载）
│   └── style-refs/                   # 内部单图风格参考素材
├── references/
│   ├── style-bible.md                # 完整视觉圣经（线稿层级、表情动作库、防漂移规则）
│   ├── model-adapters.md             # 各主流生图模型提示词模板与参数指南
│   └── img2chibi-guide.md            # 传图转 Q 版指南（动漫角色 / 真人照片 / 宠物 / 表情包套装）
└── scripts/
    └── generate.py                   # 零依赖 Python CLI（多模型提示词编译 + Gemini/OpenAI 直连生图）
```

---

## 安装与使用

### 作为 Agent Skill 安装

遵循标准 **Agent Skills** 规范，适用于 Claude Code、Cursor、Antigravity、Cherry Studio、Codex 等工具：

```bash
# 方式 1：使用 skills CLI 安装（推荐）
npx skills add Antack/PuniChibi

# 方式 2：克隆并软链接到本地 skills 目录
git clone https://github.com/Antack/PuniChibi.git
ln -s "$(pwd)/PuniChibi" ~/.agents/skills/puni-chibi
```

安装后直接用自然语言调用即可，例如：
- 「用 PuniChibi 风格帮我画一个白发蓝眼、比耶 wink 的小狐狸少女 Q 版头像」
- 「把这张角色立绘 / 自拍转成 PuniChibi 粗线条平涂 Q 版头像」
- 「给我一套同一个 OC 的 PuniChibi 表情包提示词（困倦、招手、托腮、比耶），适配即梦和 Nano Banana」

---

### 使用内置 CLI（`scripts/generate.py`）

脚本仅使用 Python 3 标准库（无需 `pip install`），支持编译多模型提示词或直连 API 生图：

#### 1. 编译各模型提示词（无需 API Key）

```bash
python3 scripts/generate.py prompt \
  --subject "silver-haired catgirl with fluffy black cat ears, red bell choker, cozy cream cardigan" \
  --eye-color "mint green" \
  --expression wink \
  --target all
```

#### 2. 直连 Nano Banana（Gemini Image API）生图

```bash
export GEMINI_API_KEY="your-api-key"

# 文字生图（默认自动挂载内部风格锚点）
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

# 仅预览编译结果（不发起网络请求）
python3 scripts/generate.py generate --subject "sleepy red panda boy" --expression sleepy --dry-run
```

#### 3. 直连 OpenAI 兼容接口（`gpt-image-1`）

```bash
export OPENAI_API_KEY="your-api-key"

python3 scripts/generate.py generate \
  --backend openai \
  --subject "peach-haired baker girl wearing a tiny chef beret" \
  --eye-color "warm brown" \
  --expression smile \
  -o baker_chibi.png
```
