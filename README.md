# PuniChibi

> 双风格软萌 Q 版二次元生图 Agent Skill —— 内置 **`puni`（软萌粗线条平涂风）** 与 **`crayon`（粗颗粒蜡笔涂鸦萌系风）** 两套完全隔离的画风体系，提供 `/puni-chibi` 与 `/puni-chibi-crayon` 双斜杠入口，支持**文字生图（Text-to-Chibi）**与**传图生成 Q 版（Image-to-Chibi）**，适配 Nano Banana / Gemini、GPT Image、即梦（Dreamina）、Midjourney / Niji、Flux、SDXL / NovelAI 等主流生图模型与工具。

---

## 成果展示

以下样图均由本 Skill 通过 **Nano Banana** 实测生成：

### 风格一：`puni`（软萌粗线条平涂风）

| 风格锚点生成（困倦猫耳眼镜少年） | 纯文字提示词生成（元气招手薄荷兔耳少女） |
| :---: | :---: |
| <img src="assets/examples/demo-styleref-catboy.jpg" width="360" alt="困倦猫耳眼镜少年 PuniChibi 样图" /> | <img src="assets/examples/demo-promptonly-bunny.jpg" width="360" alt="元气招手薄荷兔耳少女 PuniChibi 样图" /> |
| 粗棕黑描边 · 云朵高光 · 平涂猫耳少年 | 零参考图纯提示词 · 贴底构图 · 软萌招手 |

### 风格二：`crayon`（粗颗粒蜡笔涂鸦萌系风）

| 风格锚点生成（抱书红发小狐狸魔女） | 纯文字提示词生成（元气招手碧发祭典少女） |
| :---: | :---: |
| <img src="assets/examples/demo-crayon-styleref-foxwitch.jpg" width="360" alt="抱书红发小狐狸魔女 Crayon 样图" /> | <img src="assets/examples/demo-crayon-promptonly-festival.jpg" width="360" alt="元气招手碧发祭典少女 Crayon 样图" /> |
| 粗颗粒干粉笔线稿 · 白色锯齿高光 · 悬浮抱书构图 | 零参考图纯提示词 · 高饱和蜡笔涂鸦 · 灵动招手 |

### 双风格官方锚点对照

| `puni` 风格锚点（2×2 · 粗线平涂） | `crayon` 风格锚点（2×2 · 粗颗粒蜡笔涂鸦） |
| :---: | :---: |
| <img src="assets/style-sheet.jpg" width="360" alt="puni 风格锚点拼图" /> | <img src="assets/style-sheet-crayon.jpg" width="360" alt="crayon 风格锚点拼图" /> |
| [`assets/style-sheet.jpg`](assets/style-sheet.jpg) · 4 张参考原图 | [`assets/style-sheet-crayon.jpg`](assets/style-sheet-crayon.jpg) · 8 张参考原图 |

---

## 双风格核心视觉规范对比

两套风格在视觉规范、提示词模板与参考锚点上**完全隔离、互不混杂**：

| 维度 | `puni`（软萌粗线条平涂风） | `crayon`（粗颗粒蜡笔涂鸦萌系风） |
| :--- | :--- | :--- |
| **斜杠入口** | `/puni-chibi puni`（或在 `/puni-chibi` 引导中选择） | `/puni-chibi-crayon`（零串味直达）或 `/puni-chibi crayon` |
| **笔触与线稿** | 极粗、略带像素锯齿与马克笔手绘感的暖棕黑（`#362B28`）封闭外轮廓 | 粗颗粒多孔干粉笔 / 油画棒炭黑手绘线稿（`#1E1B1A`），外圈发梢与底部保留**无黑边纯色蜡笔飞白笔触** |
| **上色方式** | 纯平涂奶油马卡龙粉彩色块，哑光无纹理，仅颈后极简平涂暗面 | 高饱和、高对比度随性蜡笔涂鸦铺色，深色块透出大片粗糙白纸颗粒，边缘带俏皮自然溢边 |
| **头发高光** | 头顶 2~3 块无描边、扁平的**云朵 / 泡泡状**浅色平涂高光块 | 粗犷醒目的**不透明白色 `W`/`M`/`N` 锯齿**或斜线蜡笔涂鸦高光（白发用淡紫/浅米/浅灰蜡笔阴影） |
| **五官与比例** | ~2 头身麻薯脸；极简两段平涂眼；**完全省略鼻子**；2~3 道整齐斜线腮红 | ~2.5–3 头身精致微歪小脸 + 大发量萌系比例；闪亮宝石感大眼（1~2 颗白点高光）；**极小点状鼻（`.`）**；珊瑚粉蜡笔斜线/`M` 形腮红 |
| **构图与道具** | 1:1 纯白背景，人物占 85%–92%，胸部与发梢**紧贴底边裁切** | 1:1 纯白背景，四周留白的**悬浮自然收尾胸像**（底部粗斜蜡笔渐隐），适合搭配书本、折扇、小战斧等道具 |
| **视觉圣经** | [`references/style-bible.md`](references/style-bible.md) | [`references/crayon-style-bible.md`](references/crayon-style-bible.md) |

---

## 核心能力

### 1. 双风格 × 双入口 × 双模式
- **双斜杠快捷入口**：
  - **`/puni-chibi`**：双风格主入口 —— 后跟 `puni` / `crayon` 直接生成；未指定风格时会主动引导二选一。
  - **`/puni-chibi-crayon`**：`crayon` 粗颗粒蜡笔涂鸦风独立直达入口 —— 无需二次确认，且上下文完全不含 `puni` 规范，彻底杜绝风格串味。
- **Mode A · 文字生图（Text-to-Chibi）**：一句话描述角色（发色、发型、兽耳/饰品、表情、动作/手持道具、服装），自动补全对应风格的完整规范并生成或输出提示词。
- **Mode B · 传图生成 Q 版（Image-to-Chibi）**：上传动漫立绘、OC 设定图、游戏截图、VTuber 形象、真人自拍或宠物照片，先提取「身份特征保留清单」，再彻底重绘为指定风格，并支持同一角色的**多表情包套装**或**同角色双风格对比**。

### 2. 通用生图模型与工具支持
- **自动工具路由**：在 Agent 环境中自动调用可用生图能力（如 Antigravity `image-generator` / Nano Banana、MCP 生图服务、`dreamina-canvas-cli`）或内置 API 脚本；无生图工具时自动输出可直接粘贴的多平台优化提示词。
- **内置多模型适配器**（详见 [`references/model-adapters.md`](references/model-adapters.md)，两套风格均已独立适配）：
  - **Nano Banana / Gemini Native Image**（`gemini-2.5-flash-image`、`gemini-3-pro-image-preview`）
  - **GPT Image**（`gpt-image-1` / ChatGPT / OpenAI 兼容接口）
  - **Dreamina / 即梦 / Seedream / 豆包 / Kolors**（中文专属模板）
  - **Midjourney / Niji**（`--niji 6 --ar 1:1 --sref --cref`）
  - **Flux / SDXL / Illustrious / Pony / NovelAI**（权重标签 + 负向提示词）

---

## 目录结构

```text
PuniChibi/
├── SKILL.md                          # 主 Skill 入口（`/puni-chibi`：双风格选择与路由）
├── skills/
│   └── puni-chibi-crayon/
│       └── SKILL.md                  # 蜡笔涂鸦风直达 Skill（`/puni-chibi-crayon`：零串味独立入口）
├── README.md                         # 项目介绍与使用文档
├── assets/
│   ├── examples/                     # 双风格 Nano Banana 实测成果展示图
│   ├── style-sheet.jpg               # `puni` 风格 2×2 参考锚点
│   ├── style-refs/                   # `puni` 风格 4 张原尺寸单图参考素材
│   ├── style-sheet-crayon.jpg        # `crayon` 风格 2×2 参考锚点
│   └── style-refs-crayon/            # `crayon` 风格 8 张原尺寸单图参考素材
├── references/
│   ├── style-bible.md                # `puni` 风格视觉圣经
│   ├── crayon-style-bible.md         # `crayon` 蜡笔涂鸦风视觉圣经
│   ├── model-adapters.md             # 各主流生图模型双风格提示词模板与参数指南
│   └── img2chibi-guide.md            # 传图转 Q 版指南（含双风格差异、真人/宠物/表情包套装）
└── scripts/
    └── generate.py                   # 零依赖 Python CLI（双风格多模型提示词编译 + Gemini/OpenAI 直连生图）
```

---

## 安装与使用

### 作为 Agent Skill 安装

遵循标准 **Agent Skills** 规范，适用于 Claude Code、Cursor、Antigravity、Cherry Studio、Codex 等工具：

```bash
# 方式 1：使用 skills CLI 安装（推荐，自动发现全部 Skill）
npx skills add Antack/PuniChibi

# 方式 2：克隆并软链接两个斜杠入口到本地 skills 目录
git clone https://github.com/Antack/PuniChibi.git
ln -s "$(pwd)/PuniChibi" ~/.agents/skills/puni-chibi
ln -s "$(pwd)/PuniChibi/skills/puni-chibi-crayon" ~/.agents/skills/puni-chibi-crayon
```

> 安装或软链完成后，新开一个对话窗口敲 `/puni` 即可看到 `/puni-chibi` 与 `/puni-chibi-crayon` 两个斜杠选项。

#### 对话调用示例
- `/puni-chibi puni 画一个白发蓝眼、比耶 wink 的小狐狸少女 Q 版头像`
- `/puni-chibi-crayon 画一个橘发抱书的小雏菊少女 Q 版头像`
- `/puni-chibi-crayon 把这张角色立绘 / 自拍转成粗颗粒蜡笔涂鸦风 Q 版头像，手里拿一杯热可可`
- `/puni-chibi 把这个角色分别用 puni 和 crayon 两种风格各画一张对比`
- `给我一套同一个 OC 的表情包提示词（困倦、招手、托腮、比耶），适配即梦和 Nano Banana`

---

### 使用内置 CLI（`scripts/generate.py`）

脚本仅使用 Python 3 标准库（无需 `pip install`），通过 `--style puni`（默认）或 `--style crayon` 切换风格：

#### 常用参数速查

| 参数 | 说明 | 可选值 / 默认值 |
| :--- | :--- | :--- |
| `--style` | 切换画风（自动切换模板与默认参考锚点） | `puni`（默认）、`crayon` |
| `--subject` | 角色外观描述或传图身份保留清单 | 必填 |
| `--eye-color` | 瞳色（如 `amber gold`、`emerald mint`） | 默认 `matching` |
| `--expression` | 内置表情与手势预设 | `sleepy` / `wave` / `smile`（默认） / `wink` / `shy` / `calm` |
| `--outfit` | 胸像服装描述 | 可选 |
| `--pose` | 自定义动作覆盖预设 | 可选 |
| `--prop` | 手持小道具（如书本、折扇、茶杯，尤其适合 `crayon`） | 可选 |
| `--target` | `prompt` 子命令的目标模型 | `nanobanana` / `gpt` / `dreamina` / `midjourney` / `sdxl` / `all` |
| `--input` | `generate` 子命令的输入参考图（开启图生 Q 版） | 可选 |
| `--style-ref` / `--no-style-ref` | 自定义参考锚点图 / 关闭参考图（纯文字生图） | 默认自动挂载对应风格的 2×2 锚点图 |

#### 1. 编译各模型提示词（无需 API Key）

```bash
# 默认 puni 风格
python3 scripts/generate.py prompt \
  --subject "silver-haired catgirl with fluffy black cat ears, red bell choker, cozy cream cardigan" \
  --eye-color "mint green" \
  --expression wink \
  --target all

# crayon 粗颗粒蜡笔涂鸦风（支持 --prop 指定手持小道具）
python3 scripts/generate.py prompt \
  --style crayon \
  --subject "orange-haired girl with a daisy ribbon hairclip" \
  --eye-color "warm amber" \
  --expression calm \
  --outfit "cream ruffled blouse with black ribbon" \
  --prop "a brown leather-bound book with a daisy emblem" \
  --target all
```

#### 2. 直连 Nano Banana（Gemini Image API）生图

```bash
export GEMINI_API_KEY="your-api-key"

# crayon 风格文字生图（默认自动挂载 assets/style-sheet-crayon.jpg）
python3 scripts/generate.py generate \
  --style crayon \
  --subject "a crimson-haired fox witch girl wearing a tiny crooked black witch hat" \
  --eye-color "golden amber" \
  --expression calm \
  --prop "a dark spellbook with a golden star emblem" \
  -o foxwitch_crayon.png

# 如希望保留最粗粝的干粉笔笔刷颗粒，推荐手动挂载单张原尺寸参考图：
python3 scripts/generate.py generate \
  --style crayon \
  --style-ref assets/style-refs-crayon/ref-02-waving-maid.jpg \
  --subject "cobalt-blue haired star catgirl with heterochromia" \
  --expression wink \
  -o starcat_crayon.png

# 传图转 Q 版（Image-to-Chibi，支持 puni / crayon 任选）
python3 scripts/generate.py generate \
  --style crayon \
  --input ./my_character.jpg \
  --subject "keep exact crimson hair with twin buns, golden eyes, black-and-gold collar" \
  --expression smile \
  -o my_character_crayon.png

# 仅预览编译结果与挂载锚点（不发起网络请求）
python3 scripts/generate.py generate --style crayon --subject "sleepy red panda boy" --expression sleepy --dry-run
```

#### 3. 直连 OpenAI 兼容接口（`gpt-image-1`）

```bash
export OPENAI_API_KEY="your-api-key"

python3 scripts/generate.py generate \
  --style crayon \
  --backend openai \
  --subject "peach-haired baker girl wearing a tiny chef beret" \
  --eye-color "warm brown" \
  --expression smile \
  --prop "a tiny warm croissant" \
  -o baker_crayon.png
```
