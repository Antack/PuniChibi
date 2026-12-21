---
name: puni-chibi
description: >-
  Generate cohesive 2D anime chibi avatars, stickers, and icons in two official
  PuniChibi aesthetics: (1) default `puni` (软萌粗线条平涂Q版 — chunky bumpy
  dark-brown marker outlines, flat milky pastel cel-coloring, cloud-blob hair
  highlights, no nose), and (2) `crayon` (蜡笔手绘涂鸦Q版 — grainy dry wax-crayon /
  oil-pastel sketchy outlines, diagonal crayon hatching with paper tooth, white
  zig-zag W/M hair highlights, sparkling chibi eyes with tiny dot nose, floating
  bust vignette). Supports both text-to-chibi (文字生图) and image-to-chibi
  (传图转Q版 — turning anime OCs, game characters, VTubers, real-person photos,
  or pets into chibi icons), adapting seamlessly across Nano Banana / Gemini
  Image, GPT Image, Dreamina/即梦, Midjourney/Niji, Flux, SDXL, Illustrious, and
  NovelAI. Use this skill whenever the user asks for PuniChibi, Crayon Chibi,
  软萌平涂Q版, 蜡笔涂鸦Q版/油画棒Q版, Q版头像/萌图/二次元Q版/贴纸/表情包, or wants to
  turn an uploaded portrait/character/photo into a cute chibi icon.
---

# PuniChibi — 双风格软萌 Q 版生图 Skill

PuniChibi captures two distinct, cohesive Japanese doujin / VTuber chibi avatar aesthetics on clean pure white (`#FFFFFF`) backgrounds, both supporting **Text-to-Chibi (文字生图)** and **Image-to-Chibi (传图生成Q版)** across **any image generation backend** (Nano Banana / Gemini, GPT Image, Dreamina/即梦, Midjourney/Niji, Flux, SDXL/Illustrious/NovelAI).

---

## Available Styles (`puni` vs. `crayon`)

**Style Selection Rule**:
- If the user explicitly names a style (e.g. `puni` / 平涂风 / 粗线条贴纸风, OR `crayon` / 蜡笔风 / 蜡笔涂鸦风 / 油画棒风), use that style immediately.
- If the user invokes `/puni-chibi` **without specifying which style they want**, briefly ask them to pick between **`puni`（软萌粗线条平涂风）** and **`crayon`（粗颗粒蜡笔涂鸦风）** before generating (unless they clearly asked for "default" or only one style applies).
- Tip: Users can also invoke the dedicated **`/puni-chibi-crayon`** skill (`skills/puni-chibi-crayon/SKILL.md`) to jump straight into pure `crayon` mode with zero confirmation and zero cross-style context.

| Style ID | Slash Shortcut | Display Name | Visual Signature | Style Anchor Sheet | Style Bible |
|---|---|---|---|---|---|
| **`puni`** | `/puni-chibi puni` | **软萌粗线条平涂风** (Chunky Flat-Cel Chibi) | Very thick, bumpy dark charcoal-brown (`#362B28`) marker outlines, 100% flat matte milky-pastel cel fills, unoutlined **cloud-blob** hair highlights, borderless 2-tone eyes, **no nose**, bust extending **flush to the bottom edge** | [`assets/style-sheet.jpg`](assets/style-sheet.jpg) (`assets/style-refs/`) | [`references/style-bible.md`](references/style-bible.md) |
| **`crayon`** | `/puni-chibi-crayon` or `/puni-chibi crayon` | **粗颗粒蜡笔涂鸦风** (Rough Dry-Crayon / Chalk Moe-Chibi) | Coarse, crumbly, heavily porous dry chalk/crayon black outlines + **unoutlined raw colored crayon hair tips**, vivid high-contrast messy oil-pastel scribble fills with coarse white paper speckles & casual edge overshoot, bold opaque **white `W`/`M` zig-zag** scribbles, dainty **~2.5–3 head moe anime chibi** face (slightly tilted) with sparkling jewel eyes + **tiny dot nose (`.`)**, floating bust vignette on pure white | [`assets/style-sheet-crayon.jpg`](assets/style-sheet-crayon.jpg) (`assets/style-refs-crayon/`) | [`references/crayon-style-bible.md`](references/crayon-style-bible.md) |

---

## Core Style DNA (Do Not Drift)

### Style 1: `puni` (Default · 软萌粗线条平涂风)

Every `puni` prompt or image must preserve these **7 visual invariants**:

1. **Chunky Textured Outlines**: Very thick, bold, slightly aliased / pixel-edged / bumpy rough-marker outer contour lines in **warm dark charcoal-brown (`#362B28`)** (not pure `#000000` black, never thin smooth anti-aliased vector lines). Inner detail lines (bangs, folds, fingers) are slightly thinner in the same dark charcoal-brown; minor patterns (stripes, seams) use soft muted tinted lines.
2. **Square Bust-Up Flush-Bottom Composition**: `1:1` square ratio, chest-up centered portrait tightly filling **85%–92%** of the frame; the lower torso and flowing hair extend **all the way flush to the bottom edge** (no floating white margin underneath the bust), on a **solid pure white (`#FFFFFF`) background** with zero scenery or gradients.
3. **Squishy "Puni" Proportions**: Super-deformed ~2-head chibi with a large wide mochi-like head, plump rounded cheeks (no sharp chin), tiny neck, narrow shoulders, and cute stubby rounded hands posed near the cheek, chin, or chest (waving, peace sign, cheek rest, curled paws).
4. **Minimalist Chibi Face**:
   - Large rounded oval eyes with a thick dark upper eyelash bar and a tiny thin double-eyelid tick above each eye.
   - Simple **borderless two-tone flat cel iris** (vertical oval split cleanly into a darker upper half and brighter lower half, with **no dark iris outline ring and no separate dark center pupil circle**) and **at most one small round white dot catchlight** (or zero catchlights for sleepy/drowsy eyes). Never complex multi-layered jewel eyes.
   - **No nose** (completely omitted).
   - Small cute mouth outlined in **warm muted rosy-brown** (not black), filled with soft coral-pink when open.
   - **2–3 neat parallel diagonal pink slash strokes (`//` or `///`)** directly on flat ivory skin beneath each eye (strictly no soft airbrushed pink cheek glow underneath).
5. **Cloud-Blob Hair Highlights**: Voluminous fluffy chunky hair locks with **2–3 flat, unoutlined, cloud-like / paw-like rounded pastel highlight blobs** placed on the upper crown/bangs in a lighter milky tint of the hair color.
6. **Pure Flat Matte Cel-Coloring**: Crisp solid flat color fills (平涂色块) in a **soft milky pastel / low-to-medium saturation palette** with creamy ivory-peach skin (`#FFF3EB`). Only minimal flat shadow blocks behind the neck/back hair layer—**no soft airbrush shading, no 3D lighting, no glossy/specular shine, no rim light, no painterly texture**.
7. **Sticker-Ready Simplicity**: Keep intricate outfits simplified into iconic readable shapes (bows, collars, emblems, frills, ear/horn silhouettes) so every detail stays chunky and legible at avatar size.

### Style 2: `crayon` (粗颗粒蜡笔涂鸦风 — Completely Independent Style)

> **Strict Style Isolation**: `crayon` is a completely separate art style from `puni`. Never reuse `puni`'s 2-head squishy mochi proportions, stubby hands, flat pastel fills, or sealed outlines in `crayon` prompts.

Every `crayon` prompt or image must preserve these **7 visual invariants**:

1. **Coarse Crumbly Dry Chalk / Wax-Crayon Brush**: Thick, uneven, heavily porous/stippled dry charcoal-black (`#1E1B1A`, or very dark espresso-brown `#3A2216` for warm orange/red palettes) rough chalk/crayon outlines with loose overlapping sketch strokes — AND **partially unoutlined outer hair tips & lower edges** flicked freely in raw colored crayon strokes directly on white. Never thin delicate colored-pencil lines, fine ink, or smooth digital vector lines.
2. **Floating Bust-Up Vignette**: `1:1` square ratio on a **pure solid white (`#FFFFFF`) background**, centered bust-up portrait filling **82%–90%** of the frame with clean white breathing margin on **all four sides** — the lower torso and flowing hair end organically in **rough diagonal crayon scribble strokes** (no clean straight bottom edge).
3. **Dainty ~2.5–3 Head Moe-Chibi Proportions**: Lively, dainty **~2.5–3 head moe anime chibi** bust-up (NOT squat 2-head mochi) with a small delicate gently-tapered anime face (often with a cute slight head tilt), lush voluminous windswept sketchy hair framing the face, slim neck, narrow shoulders, and cute dainty small hands holding props or gesturing.
4. **Sparkling Moe-Anime Eyes + Tiny Dot Nose**:
   - Large, vivid, jewel-like moe-anime eyes with thick rough dry-crayon upper lashes (crisp slight outer wing), thin sketchy double-eyelid line, vibrant multi-tone crayon-colored iris (rich dark upper half, subtle center pupil, bright luminous lower glow) and **1–2 crisp white dot highlights**.
   - **Tiny single dot nose (`.`)** right at the center of the face.
   - Expressive dark-crayon outlined mouth (tiny quiet dot, cute smile, open `D` laugh with optional fang, or sleepy `o`).
   - **3–4 quick raw coral-pink crayon blush strokes** (`////` angled slashes or `M`/`W` zig-zag scribble) directly on clean ivory skin (no airbrushed glow).
5. **Bold Opaque White Zig-Zag Scribble Highlights**: Raw, chunky, opaque **white chalk/crayon zig-zag (`W`/`M`/`N`) scribbles and rough diagonal slashes** scribbled freely on top of bangs, crown, curls, and inner ear fluff (on white/very pale hair, use broad pastel lavender/beige/grey diagonal crayon shadow scribbles instead).
6. **Vivid Messy Oil-Pastel / Crayon Scribble Coloring**: High-contrast, saturated, punchy anime colors scribbled quickly with a **coarse dry chalk/oil-pastel brush** — visible chunky strokes, **coarse white paper speckles** clearly peeking through dark fills (black dresses, ribbons, weapons, dark hair), and playful casual color overshoot & tiny white slivers along outlines. Strictly no neat stay-inside-the-lines colored-pencil shading, no smooth airbrushing, no 3D gloss.
7. **Playful Props & Doodle Accents**: Fits expressive handheld props (books, folding fans, tiny battle axes, sleep masks, hoodies) and optional tiny matching crayon doodle marks (`///` pink motion ticks, `o o o` sleepy bubbles) on a clean pure white background.

> For deep visual rules, pose/expression vocabulary, and edge cases, read [`references/style-bible.md`](references/style-bible.md) (`puni`) or [`references/crayon-style-bible.md`](references/crayon-style-bible.md) (`crayon`).

---

## Workflow Decision: Mode A vs. Mode B

### Mode A: Text-to-Chibi (文字生图)

1. **Select style (`puni` or `crayon`)** and extract/infer character specs from the user's request:
   - **Subject**: hair color & style (waves, twintails, messy buns, braids, bob, ahoge), eye color (including heterochromia), ears/horns/animal traits if any.
   - **Expression, Pose & Prop**: e.g., sleepy half-lidded eyes + curled paws / rubbing sleepy eye; cheerful wave + motion ticks; gentle smile + cheek rest / holding a book; playful wink/V-sign + tiny fang; holding a folding fan or tiny weapon (great for `crayon`).
   - **Outfit & Accessories**: chest-up readable costume (collar, bow/tie, frills, sleeve cuffs, hairpin/crown/flower/sleep mask/glasses).
2. **Compose the prompt** using the chosen style's Master Formula below (or target model's adapter in [`references/model-adapters.md`](references/model-adapters.md)).
3. **Execute or deliver** via the Universal Generation Routing section below.

### Mode B: Image-to-Chibi (传图生成Q版)

When the user supplies one or more reference images (anime art, OC sheet, game screenshot, VTuber model, selfie/photo, or pet):

1. **Inspect the input image carefully** and build an **Identity Preservation Checklist** before prompting (see [`references/img2chibi-guide.md`](references/img2chibi-guide.md) for style-specific translation rules, real photos, pets, and sticker packs):
   - **Hair**: exact color(s), inner highlights/streaks, bangs shape, side locks, length/curls, ahoge, braids/twintails.
   - **Headgear & Species Traits**: horns, animal/elf ears, hairpins, ribbons, crowns, hats, glasses.
   - **Eyes**: iris color(s), distinctive eye shape/vibe (sleepy, bright, sharp, gentle).
   - **Upper-Body Outfit & Props**: neckline, collar, bow/tie/choker, signature emblem/brooch, sleeves/frills, main color blocking, plus optional small prop (especially in `crayon`).
   - **Pose & Expression**: honor user's requested pose/expression; if unspecified, pick one matching the character's personality from the image.
2. **Translate, don't trace**: Explicitly instruct the model to **redraw** the subject from scratch in the chosen style (`puni` or `crayon`)—never keep realistic skin texture, photorealistic proportions, smooth thin anime linework, or the original background.
3. **Attach style anchors when supported**: For multimodal generators (Nano Banana / Gemini, GPT Image, Dreamina), pass:
   - The **user's input image** labeled clearly as **CHARACTER REFERENCE (identity, colors, outfit, accessories ONLY — ignore its art style and background)**.
   - The chosen style's anchor sheet — `assets/style-sheet.jpg` for `puni` OR `assets/style-sheet-crayon.jpg` for `crayon` (or 1–2 individual files from `assets/style-refs/` or `assets/style-refs-crayon/`) — labeled clearly as **ART STYLE REFERENCE (copy ONLY the drawing style, linework texture, proportions, coloring, hair highlights, blushes, and pure white background — do NOT copy the reference characters)**.

> Separating the roles of "Character Reference" and "Style Reference" explicitly prevents style-bleeding (accidentally mixing hair/horns from the style reference onto the user's character).

---

## Master Prompt Formulas (Universal / Nano Banana Default)

### Formula A — Style `puni` (Default)

```text
A 1:1 square chest-up chibi anime avatar portrait on a solid pure white (#FFFFFF) background, drawn in a cute Japanese sticker illustration style with very thick, chunky, slightly bumpy and aliased/pixel-edged hand-drawn dark charcoal-brown (#362B28) outer contour lines (like a bold rough felt-tip marker) and slightly thinner matching dark-brown inner lines. Super-deformed 2-head squishy chibi proportions with plump rounded mochi cheeks, tiny neck, narrow shoulders, and cute stubby rounded hands.

Subject: [character description — hair color, hairstyle, fluffy wavy locks, ahoge, ears/horns/accessories, headwear].
Face & Expression: Large rounded chibi eyes with thick dark upper eyelashes, a tiny thin double-eyelid crease line above each eye, simple borderless two-tone flat cel-shaded [EYE COLOR] vertical-oval irises (darker top half, brighter lower half; no dark iris outline ring and no dark center pupil dot) with [a single crisp round white dot highlight / no highlights for a sleepy look], NO nose, a small cute [EXPRESSION MOUTH] outlined in warm muted rosy-brown, and [two/three] neat short diagonal salmon-pink blush slash strokes directly on clean flat skin (no soft airbrushed pink cheek glow).
Hair Highlight: Two or three flat, unoutlined, cloud-like rounded pastel highlight blobs in [LIGHTER TINT] sitting on the upper crown and bangs.
Pose & Outfit: [HAND POSE near chin/chest/cheek], wearing [SIMPLIFIED UPPER-BODY OUTFIT with clear collar/bow/frills/emblem].

Coloring & Finish: Pure flat matte cel coloring (flat solid color blocks) in a soft milky pastel palette with creamy porcelain skin. Minimal flat shadow behind the neck/back hair only; strictly no airbrushing, no soft gradients, no 3D rendering, no glossy lighting, no smooth thin vector lines, no background scenery or patterns. Tight centered bust-up framing filling ~90% of the square canvas, with the chest and lower hair extending flush to the very bottom border (no floating gap below the bust).
```

### Formula B — Style `crayon` (粗颗粒蜡笔涂鸦风)

```text
A 1:1 square chest-up moe anime chibi doodle portrait on a pure solid white (#FFFFFF) background, drawn exclusively with a coarse, crumbly, heavily porous digital dry chalk / oil-pastel crayon brush in a lively, spontaneous Japanese hand-scribbled crayon style.

Brush & Linework: Thick, uneven, heavily grainy and stippled dry charcoal-black (#1E1B1A) crayon sketch outlines with jagged crumbly edges and energetic overlapping double-strokes. Many outer hair tips, wild stray curls, and the bottom edge of the torso are left UNOUTLINED as raw flicked colored crayon strokes directly against the white background. Strictly NEVER thin neat colored-pencil lines, never fine graphite sketching, never clean smooth anime ink.
Proportions & Framing: Dainty, lively ~2.5-to-3-head moe anime chibi bust-up with a small delicate gently-tapered anime face (cute slight head tilt), lush voluminous windswept sketchy hair framing the face, slim neck, narrow shoulders, and cute dainty small hands. Floating centered bust-up vignette filling ~85% of the square canvas with open pure white margin on all four sides — the lower torso and flowing hair fade out organically in rough diagonal crayon scribble strokes.
Subject: [character description — vivid hair color, lush messy hairstyle, ahoge, ears/horns/accessories, headwear].
Face & Expression: Large, vivid, sparkling moe-anime eyes with thick rough dry-crayon upper lashes (crisp outer wing), thin sketchy double-eyelid line, jewel-like multi-tone crayon-colored [EYE COLOR] irises (rich dark upper half, subtle center pupil, bright luminous lower glow) and 1–2 crisp white dot catchlights; a tiny crisp single dot nose (.) at center; expressive dark-crayon outlined [EXPRESSION MOUTH]; and 3–4 quick raw coral-pink crayon blush strokes (angled slashes //// or zig-zag M-scribble) directly on clean light ivory skin.
Hair Highlights: Raw, bold, chunky opaque white chalk/crayon zig-zag (W/M/N) scribbles and rough diagonal white slashes scribbled spontaneously on top of the bangs, crown, and curls (or broad pastel lavender/beige/grey diagonal crayon shadow scribbles on white/very pale hair).
Pose, Prop & Outfit: [HAND POSE / SMALL HANDHELD PROP], wearing [UPPER-BODY OUTFIT with clear collar/bow/frills/emblem].

Coloring & Finish: High-contrast, vivid, punchy colors scribbled freely with a coarse dry oil-pastel / chalk brush — visible chunky directional scribble strokes, coarse white paper speckles clearly showing through dark fills (black clothes/ribbons/accessories) and stroke edges, and playful casual color overshoot & tiny white slivers along outlines. Strictly NO neat stay-inside-the-lines colored-pencil shading, NO smooth airbrushing, NO soft digital gradients, NO 3D glossy lighting, NO uniform flat cel fill.
```

For **Mode B (Image-to-Chibi)** in either style, prepend:
```text
Transform the character from the provided character reference image into a 1:1 square chest-up [PuniChibi / Crayon Chibi] anime portrait. Strictly preserve the character's identity—[EXPLICIT IDENTITY CHECKLIST: hair color/style, eye color, headwear/ears/glasses, outfit collar/emblem/colors, signature prop]—while completely redrawing them in the exact art style below (do not keep the original art style, proportions, lighting, or background).
```

> Need prompts tuned for **Dreamina/即梦 (中文)**, **Midjourney/Niji**, **SDXL/Illustrious/NovelAI**, **Flux**, or **GPT Image**? Read [`references/model-adapters.md`](references/model-adapters.md).

---

## Universal Generation Backend Routing

Check what generation capability is available in your current environment and pick the best path in this order:

1. **Native Agent Image Tool / Subagent (Preferred when available)**:
   - E.g. `image-generator` (Nano Banana), built-in `generate_image`, or an active MCP image server.
   - Pass the composed Master Prompt (1:1 aspect ratio) for the chosen style (`puni` or `crayon`).
   - For maximum style fidelity in Nano Banana / Gemini, include `assets/style-sheet.jpg` (`puni`) or 1–2 full-resolution individual refs from `assets/style-refs-crayon/` / `assets/style-sheet-crayon.jpg` (`crayon`, full-res individual refs preserve the coarsest dry-crayon brush tooth!) as the **style reference** and, in Mode B, the user's uploaded image as the **character reference** with explicit role labels.
2. **Installed Image-Gen CLI / Skill**:
   - E.g. `dreamina-canvas-cli` (use the matching Chinese/bilingual Dreamina adapter in `references/model-adapters.md`).
3. **Bundled Universal CLI Script (`scripts/generate.py`)**:
   - Zero third-party Python dependencies (pure stdlib). Supports `--style puni` (default) and `--style crayon` across both **Nano Banana / Gemini API** (`GEMINI_API_KEY`) and **OpenAI-compatible Image API** (`OPENAI_API_KEY`), for both text-to-chibi and image-to-chibi, automatically attaching the matching bundled style anchor sheet (`assets/style-sheet.jpg` or `assets/style-sheet-crayon.jpg`).
   - Also supports `--dry-run` / `prompt` subcommand to compile model-specific prompts for any backend without calling an API.
   - Run `python3 scripts/generate.py --help` before invoking.
4. **Prompt-Only Delivery (Universal Fallback or When Requested)**:
   - If no image-gen tool or API key is available—or the user specifically asked for prompts—output ready-to-paste prompts formatted for their requested style and model (defaulting to **Nano Banana / Universal English** + **即梦/通用中文**, plus Midjourney/Niji or SDXL tags if requested).

---

## Quality Verification Checklist (After Generating)

When you generate an image (via tool or script), inspect the result and verify against the chosen style's checks. If any major drift occurs, do **one targeted correction pass**:

### For `puni` (Default)
- [ ] **Outline check**: Thick, chunky, dark charcoal-brown, slightly bumpy/pixel-textured marker lines?
- [ ] **Coloring check**: 100% flat matte cel-coloring (no glossy 3D shading, no airbrush gradients)?
- [ ] **Face check**: No nose? Simple borderless 2-tone flat iris? Neat diagonal pink slash blush (`//` or `///`)?
- [ ] **Hair highlight check**: Flat unoutlined cloud/bubble-shaped highlight blobs on top hair?
- [ ] **Framing & BG check**: Centered 1:1 chest-up crop extending flush to the bottom edge on pure `#FFFFFF` white?

### For `crayon`
- [ ] **Brush & Linework check**: Coarse, crumbly, heavily porous dry chalk/crayon black outlines + **unoutlined raw colored crayon strokes** at outer hair tips and bottom edges (NOT fine colored pencil, NOT sealed uniform outlines)?
- [ ] **Coloring check**: Vivid, punchy, loosely scribbled oil-pastel/crayon strokes with coarse white paper speckles peeking through dark fills and casual overshoot past outlines (NOT neat stay-inside-the-lines colored pencil, NOT flat solid fill)?
- [ ] **Proportions & Face check**: Dainty ~2.5–3 head moe-chibi face (NOT squat 2-head mochi), sparkling jewel-like moe eyes with crisp white dots, tiny single dot nose (`.`), and quick raw coral-pink crayon blush?
- [ ] **Hair highlight check**: Bold chunky opaque white crayon zig-zag (`W`/`M`/`N`) scribbles drawn freely over the hair (or broad pastel crayon shadow scribbles on white hair)?
- [ ] **Framing & BG check**: Floating 1:1 bust-up vignette with open white margin on all four sides and rough diagonal crayon taper at the bottom on pure `#FFFFFF` white?

### For Both Styles (Mode B — Image-to-Chibi)
- [ ] **Identity check**: Are hair color, hairstyle, headwear/ears/glasses, eye color, signature outfit details, and props faithfully preserved without bleeding traits from style reference images?

---

## Bundled Resources

- [`assets/style-sheet.jpg`](assets/style-sheet.jpg) — Combined 2×2 style anchor sheet for **`puni`** (default).
- [`assets/style-refs/`](assets/style-refs/) — 4 individual canonical **`puni`** references (`ref-01-sleepy-maid.jpg` through `ref-04-winking-princess.jpg`).
- [`assets/style-sheet-crayon.jpg`](assets/style-sheet-crayon.jpg) — Combined 2×2 style anchor sheet for **`crayon`** (mirroring the same 4 characters in crayon style).
- [`assets/style-refs-crayon/`](assets/style-refs-crayon/) — 8 individual canonical **`crayon`** references (`ref-01-daisy-book.jpg` through `ref-08-blue-fan.jpg`).
- [`references/style-bible.md`](references/style-bible.md) — Visual specification for **`puni`**.
- [`references/crayon-style-bible.md`](references/crayon-style-bible.md) — Visual specification for **`crayon`**.
- [`references/model-adapters.md`](references/model-adapters.md) — Prompt templates & parameter tuning for Nano Banana / Gemini, GPT Image, Dreamina/即梦, Midjourney/Niji, Flux, and SDXL/Illustrious/NovelAI (both `puni` and `crayon`).
- [`references/img2chibi-guide.md`](references/img2chibi-guide.md) — Conversion guides for anime OCs, real human photos, pets/mascots, and consistent multi-expression sticker packs (both styles).
- [`scripts/generate.py`](scripts/generate.py) — Zero-dependency universal CLI for multi-style prompt compilation and direct generation via Gemini (Nano Banana) & OpenAI-compatible APIs.
