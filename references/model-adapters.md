# Model & Tool Adapters

Use this reference to translate any PuniChibi character spec into the optimal prompt and invocation format for the user's chosen model or tool.

---

## 1. Nano Banana / Gemini Image (`gemini-2.5-flash-image`, `gemini-3-pro-image-preview`, Antigravity `image-generator`)

Nano Banana excels at following concrete visual prose AND combining explicit multi-image references (character ref + style ref).

### Best Practices
- **Aspect ratio**: Always request `1:1` square.
- **Style Anchor Strategy**:
  - **Text-to-Chibi**: Pass `assets/style-sheet.jpg` (or 1–2 single icons from `assets/style-refs/`) as the **style reference**, and explicitly tell the model: *"Match the EXACT art style, chunky bumpy dark-brown outlines, flat cel-coloring, cloud-shaped hair highlights, slash blushes, and pure white background of the style reference sheet, but generate a completely NEW character described below (do not copy any character traits from the style sheet)."*
  - **Image-to-Chibi**: Pass **two clearly labeled image roles**:
    1. User's uploaded image → `CHARACTER REFERENCE` (preserve identity, hair, eye color, accessories, outfit).
    2. `assets/style-sheet.jpg` → `STYLE REFERENCE` (copy ONLY linework thickness/texture, chibi proportions, flat coloring, cloud highlights, white background).
  - **Prompt-only (no style image attached)**: Use the full Master Prompt Formula from `SKILL.md` with extra emphasis on *"thick, chunky, slightly bumpy pixelated felt-tip marker dark charcoal-brown (#362B28) outer contours"* and *"flat unoutlined cloud-shaped pastel highlight blobs on the upper hair"*.

### Nano Banana Template (Text-to-Chibi)
```text
Generate a 1:1 square bust-up anime chibi avatar portrait on a solid pure white (#FFFFFF) background in the exact PuniChibi sticker art style [matching the style reference sheet — copy ONLY the drawing style, NOT the characters].

Art Style Rules:
- Very thick, chunky, slightly bumpy/textured hand-drawn dark charcoal-brown (#362B28) outer contour lines (like a slightly pixelated rough felt-tip marker); slightly thinner dark-brown inner detail lines; soft tinted micro-lines for cloth stripes/emblems.
- Super-deformed 2-head squishy chibi proportions: oversized round head, plump mochi cheeks, tiny neck, narrow shoulders, chubby rounded chibi hands.
- Pure flat matte cel coloring (flat solid color blocks) in a soft milky pastel palette with creamy porcelain skin. Only minimal flat shadow behind the neck/back hair — strictly NO airbrushing, NO soft gradients, NO 3D shading, NO glossy lighting.
- Large rounded chibi eyes with thick dark upper lash bar, tiny thin double-eyelid tick above each eye, simple borderless 2-tone flat cel vertical-oval irises (darker top, lighter bottom; no dark iris outline ring or center pupil dot), [1 crisp round white dot highlight / no highlight], NO nose, small rosy-brown outlined mouth, and 2-3 neat diagonal salmon-pink slash blush marks directly on flat skin (no soft airbrushed cheek glow).
- Flat, unoutlined, cloud-shaped pastel highlight blobs (2-3 clustered rounded puffs) on the upper bangs/crown of the hair.
- Centered tight bust-up crop filling ~90% of the square canvas, with torso and lower hair extending flush to the very bottom border (no floating margin below bust), pure white background with zero scenery.

Character:
- Hair: [color, length, curls/twintails/bob, ahoge, inner streaks]
- Headwear / Traits: [ears, horns, hairpin, ribbon, crown, glasses]
- Eyes & Expression: [eye color, mood, mouth shape]
- Hand Pose: [waving / V-sign / cheek rest / curled paws at chest]
- Outfit (chest-up): [collar, bow/tie, frills, brooch/emblem, sleeves, palette]
```

---

## 2. GPT Image (`gpt-image-1` / ChatGPT / OpenAI Images API)

GPT Image follows structured checklists very accurately and tends to add subtle warm soft gradients unless explicitly told to stay strictly flat cel-shaded.

### Key Tuning Tips
- Add an explicit `STRICT CONSTRAINTS` block banning gradients, glossy highlights, thin vector ink, and noses.
- For **Image-to-Chibi** via OpenAI `/v1/images/edits`, attach the user's character image (and optionally `assets/style-sheet.jpg`), clearly stating which image is the character to redraw and which is the style reference.
- Specify `size="1024x1024"`, `background="opaque"` (pure white `#FFFFFF`) — or `background="transparent"` if the user explicitly asks for a transparent-BG sticker PNG!

### GPT Image Template
```text
Create a 1:1 square chest-up 2D chibi anime icon on a pure solid white (#FFFFFF) background.

STYLE SPECIFICATION (PuniChibi):
- Linework: Very thick, chunky, slightly jagged/pixel-textured hand-drawn dark espresso-brown (#362B28) outer outlines (felt-tip marker feel), slightly thinner inner lines. Never thin clean vector lines.
- Proportions: 2-head super-deformed squishy chibi, big plump round cheeks, tiny neck and shoulders, cute chubby rounded hands.
- Coloring: Strictly flat 2D matte cel-coloring (solid flat color fills, milky pastel palette, creamy ivory-peach skin). Minimal flat shadow only behind the neck/hair. Zero gradients, zero airbrushing, zero 3D lighting.
- Face: Oversized rounded chibi eyes with thick dark upper lash bar, tiny crease line above eye, flat two-tone [EYE COLOR] iris (darker upper half, lighter lower half), [single small round white catchlight / no catchlight], completely NO nose, tiny rosy-brown outlined [MOUTH], and 3 short diagonal pink blush slash marks under each eye.
- Hair highlights: 2-3 flat unoutlined cloud-shaped/bubble-shaped light pastel blobs on the top hair.

CHARACTER DETAILS:
[Describe hair, headwear/traits, expression, hand pose, and simplified chest-up outfit.]

COMPOSITION: Tight centered bust-up framing filling ~90% of the 1:1 frame, bottom cropped cleanly at chest, pure solid white background, no text, no watermark.
```

---

## 3. Dreamina / 即梦 / Seedream / Kolors (中文生图模型)

Chinese-native models (即梦 Seedream, 可灵/可图 Kolors, 豆包) respond crisply to well-structured Chinese aesthetic descriptions paired with concrete visual cues.

### 中文通用 / 即梦 Prompt 模板（文生Q版）
```text
纯白背景（#FFFFFF），1:1正方形Q版二次元胸像头像，日式软萌贴纸/同人平涂Q版风格。
线条与质感：极粗、厚重、边缘带有轻微锯齿颗粒与手绘马克笔质感的深暖棕黑色（#362B28）外轮廓粗描边，内部细节使用稍细的同色粗线条；完全平涂色块，柔和低饱和奶油马卡龙粉彩色调，哑光纸感；仅在颈部和后发内侧有极简平涂暗面，严禁厚涂、严禁空气刷软渐变、严禁3D光影和油腻高光。
头身与构图：超Q弹2头身大头软萌比例，圆润饱满的麻薯脸颊，极细小脖子和窄肩，小巧肉嘟嘟的圆润小手靠近脸颊/胸前；画面居中饱满，人物占画布约90%，底部自然裁切至胸口。
五官与高光：大而圆润的Q版豆豆眼/杏仁眼，粗重深色上眼线，眼皮上方有一小笔极细双眼皮线；眼睛采用极简上下两段平涂色块（上深下浅的[瞳色]），[左上角一颗圆润小白点高光 / 无高光呆萌眼神]；完全省略鼻子；小巧的暖豆沙红描边[嘴巴表情]；双颊眼睛下方各有2~3道干净利落的斜向粉红短斜线腮红（//）。头发蓬松卷曲、发束粗大圆润，头顶与刘海上方点缀2~3块无描边、扁平的云朵/泡泡状浅色平涂高光色块。
角色设定：[发色与发型、呆毛、头饰/兽耳/龙角/眼镜]、[表情与手部动作，如招手/比耶/托腮/双爪握拳放胸前]、[简化后的胸像服装：领口/蝴蝶结/荷叶边/徽章/配色]。
不要复杂背景，不要渐变，不要薄细线稿，不要写实五官，不要文字水印。
```

### 中文图生Q版模板（传图转Q版 — 即梦 / 豆包 / 通用图生图）
```text
请将参考图中的人物完整重绘为1:1正方形纯白背景的日式软萌粗线条平涂Q版胸像头像（PuniChibi风格）。
角色特征严格保留：[逐项列出：发色与挑染、发型/刘海/呆毛、瞳色、头饰/兽耳/角/眼镜、服装领口/蝴蝶结/花纹与主配色]。
画风彻底转换：不要保留原图的写实/薄涂画风和背景，改为超萌2头身圆润麻薯脸Q版比例；外轮廓使用极粗、略带轻微手绘像素锯齿感的深暖棕黑色（#362B28）马克笔粗描边；纯平涂奶油柔和粉彩色块，无渐变、无3D光影、无高光反光；大圆眼上下两段平涂瞳色、无鼻子、豆沙色小嘴、眼下三道斜线粉红腮红、头顶2~3块扁平无描边云朵状浅色头发高光；动作改为[招手/托腮/比耶/双手握拳放胸前]；纯白背景，居中饱满构图占画面约90%。
```

> If `dreamina-canvas-cli` is installed in the environment, read its skill instructions before calling it, upload `assets/style-sheet.jpg` (and user's image for Mode B) as multimodal references, and pass the Chinese template above with `1:1` aspect ratio.

---

## 4. Midjourney / Niji (`--niji 6` / `--niji 7` / `v6.1`)

Midjourney prefers concise, high-signal visual phrases without verbose negative prose, plus parameters (`--niji 6 --ar 1:1 --no ...`).

### Midjourney / Niji Prompt Template
```text
cute 2D chibi anime bust-up icon portrait of [CHARACTER: hair, ears/horns, headwear, outfit, hand pose, expression], super-deformed squishy 2-head mochi proportions, very thick chunky slightly jagged hand-drawn dark brown marker outer outline, flat matte cel coloring, soft milky pastel palette, flat unoutlined cloud-shaped hair highlight blobs on bangs, simple two-tone flat [EYE COLOR] chibi eyes, no nose, three diagonal pink slash blush marks on cheeks, centered tight square composition cropped at chest, pure solid white background, Japanese doujin sticker illustration --niji 6 --ar 1:1 --stylize 120 --no realistic, 3d, gradient shading, thin lineart, nose, glossy, complex background, text
```

### Using Style & Character References in Midjourney
- **Style lock**: Upload `assets/style-sheet.jpg` and pass `--sref <URL> --sw 250` (adjust `--sw` between `150–400`).
- **Image-to-Chibi**: Upload the user's character image and pass `--cref <CHARACTER_URL> --cw 80` (or `--oref` in v7) alongside `--sref <STYLE_SHEET_URL>`.

---

## 5. Flux / SDXL / Illustrious / Pony / NovelAI (Tag-Based Models)

Diffusion checkpoints trained on Danbooru tags respond best to crisp weighted tags + a thorough negative prompt.

### Positive Prompt Template (SDXL / Illustrious / NovelAI)
```text
chibi, 1girl, solo, upper body, bust up, portrait, simple background, white background,
(thick outline:1.35), (bold dark brown lineart:1.25), slightly rough marker outline, sticker style, flat color, flat cel shading, matte finish, pastel color palette,
2-head chibi, round mochi cheeks, no nose, simple two-tone [EYE COLOR] eyes, thick upper eyelashes, [white dot eye highlight / half-closed eyes], blush stickers, diagonal blush lines,
fluffy wavy [HAIR COLOR] hair, cloud-shaped hair highlights, flat hair highlights,
[CHARACTER TAGS: hairstyle, ahoge, headwear, animal ears / horns, expression, hand pose, outfit collar/bow/frills],
centered composition, cropped torso, icon, avatar, clean white background
```

*(For NovelAI v3/v4, convert `(tag:1.3)` weights to `{tag}` / `{{tag}}` curly-brace emphasis.)*

### Negative Prompt (SDXL / Illustrious / NovelAI)
```text
realistic, photorealistic, 3d, cgi, semi-realistic, painterly, watercolor, airbrush, soft shading, gradient shading, glossy, shiny, specular highlight, rim lighting, chromatic aberration, bloom,
thin lineart, clean vector lineart, lineless, sketch, monochrome, greyscale,
nose, realistic lips, detailed eyes, sparkling multi-layered eyes, slender fingers, adult proportions, full body, distant view,
detailed background, patterned background, gradient background, shadows on background, text, signature, watermark, border, frame
```
