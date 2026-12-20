---
name: puni-chibi
description: >-
  Generate cohesive "PuniChibi" (软萌粗线条平涂Q版) 2D anime chibi avatars, stickers,
  and icons with chunky bumpy dark-brown marker outlines, flat milky pastel
  cel-coloring, cloud-blob hair highlights, and pure white backgrounds. Supports
  both text-to-chibi (文字生图) and image-to-chibi (传图转Q版 — turning anime OCs,
  game characters, VTubers, real-person photos, or pets into PuniChibi), and
  adapts seamlessly across Nano Banana / Gemini Image, GPT Image, Dreamina/即梦,
  Midjourney/Niji, Flux, SDXL, Illustrious, and NovelAI. Use this skill whenever
  the user asks for PuniChibi style, Q版头像/萌图/二次元Q版/贴纸/表情包, wants to
  turn an uploaded portrait/character/photo into a cute chibi icon, or asks for
  prompts or image generation in this chunky-outline flat-cel chibi aesthetic.
---

# PuniChibi — 软萌粗线条Q版生图 Skill

PuniChibi captures a distinct Japanese doujin / VTuber sticker-icon aesthetic: squishy 2-head chibi bust-up portraits with **chunky, slightly textured bumpy dark-brown marker outlines**, **flat milky pastel cel-coloring**, **unoutlined cloud-shaped hair highlight blobs**, **minimalist two-tone chibi eyes**, **diagonal slash cheek blushes**, and a **clean pure white background**.

This skill works across **any image generation backend** (Nano Banana / Gemini, GPT Image, Dreamina/即梦, Midjourney/Niji, Flux, SDXL/Illustrious/NovelAI) and supports two core workflows:
- **Mode A — Text-to-Chibi (文字生图)**: Design a PuniChibi portrait directly from a text description.
- **Mode B — Image-to-Chibi (传图生成Q版)**: Analyze an uploaded character illustration, anime screenshot, real-person photo, or pet photo and faithfully convert it into PuniChibi while preserving identity.

---

## Core Style DNA (Do Not Drift)

Every generated prompt or image must preserve these **7 visual invariants**—they are what make the output unmistakably PuniChibi rather than generic glossy anime chibi:

1. **Chunky Textured Outlines**: Very thick, bold, slightly aliased / pixel-edged / bumpy rough-marker outer contour lines in **warm dark charcoal-brown (`#362B28`)** (not pure `#000000` black, never thin smooth anti-aliased vector lines). Inner detail lines (bangs, folds, fingers) are slightly thinner in the same dark charcoal-brown; minor patterns (stripes, seams) use soft muted tinted lines.
2. **Square Bust-Up Composition**: `1:1` square ratio, chest-up / bust-up centered portrait tightly filling **85%–92%** of the frame; the lower torso and flowing hair extend **all the way flush to the bottom edge** (no floating white margin underneath the bust), on a **solid pure white (`#FFFFFF`) background** with zero scenery or gradients.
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

> For deep visual rules, pose/expression vocabulary, and edge cases, read [`references/style-bible.md`](references/style-bible.md).

---

## Workflow Decision: Mode A vs. Mode B

### Mode A: Text-to-Chibi (文字生图)

1. **Extract or infer character specs** from the user's request (fill unspecified details harmoniously without overcomplicating):
   - **Subject**: hair color & style (waves, twintails, bob, ahoge), eye color, ears/horns/animal traits if any.
   - **Expression & Pose**: e.g., sleepy half-lidded eyes + curled paws at chest; cheerful wink + V-sign + tiny fang; warm smile + cheek resting on hand; energetic open smile + waving hand with 3 tiny motion lines.
   - **Outfit & Accessories**: chest-up readable costume (collar, bow/tie, frills, sleeve cuffs, hairpin/crown/flower/glasses).
   - **Palette**: 1 dominant hue + 1–2 complementary pastel/dark accents.
2. **Compose the PuniChibi prompt** using the Master Formula below (or the target model's adapter in [`references/model-adapters.md`](references/model-adapters.md)).
3. **Execute or deliver** via the Universal Generation Routing section below.

### Mode B: Image-to-Chibi (传图生成Q版)

When the user supplies one or more reference images (anime art, OC sheet, game screenshot, VTuber model, selfie/photo, or pet):

1. **Inspect the input image carefully** and build an **Identity Preservation Checklist** before prompting (see [`references/img2chibi-guide.md`](references/img2chibi-guide.md) for real photos, pets, and sticker packs):
   - **Hair**: exact color(s), inner highlights/streaks, bangs shape, side locks, length/curls, ahoge, braids/twintails.
   - **Headgear & Species Traits**: horns, animal/elf ears, hairpins, ribbons, crowns, hats, glasses.
   - **Eyes**: iris color, distinctive eye shape/vibe (sleepy, bright, sharp, gentle).
   - **Upper-Body Outfit**: neckline, collar, bow/tie/choker, signature emblem/brooch, sleeves/frills, main color blocking.
   - **Pose & Expression**: honor user's requested pose/expression; if unspecified, pick a pose matching the character's personality from the image.
2. **Translate, don't trace**: Explicitly instruct the model to **redraw** the subject from scratch in PuniChibi 2-head flat-cel chunky-outline proportions—never keep realistic skin texture, photorealistic proportions, thin anime linework, or the original background.
3. **Attach style anchors when supported**: For multimodal generators (Nano Banana / Gemini, GPT Image, Dreamina), pass:
   - The **user's input image** labeled clearly as **CHARACTER REFERENCE (identity, colors, outfit, accessories ONLY — ignore its art style and background)**.
   - Optionally `assets/style-sheet.jpg` (or 1–2 files from `assets/style-refs/`) labeled clearly as **ART STYLE REFERENCE (copy ONLY the chunky textured dark-brown outlines, 2-head chibi proportions, cloud hair highlights, flat pastel cel coloring, slash blushes, and pure white background — do NOT copy the reference characters)**.

> Separating the roles of "Character Reference" and "Style Reference" explicitly prevents style-bleeding (accidentally mixing hair/horns from the style reference onto the user's character).

---

## Master Prompt Formula (Universal / Nano Banana Default)

Use natural, concrete English prose for modern multimodal models (Nano Banana / Gemini, GPT Image, Flux, Midjourney). Replace bracketed slots with specific details:

```text
A 1:1 square chest-up chibi anime avatar portrait on a solid pure white (#FFFFFF) background, drawn in a cute Japanese sticker illustration style with very thick, chunky, slightly bumpy and aliased/pixel-edged hand-drawn dark charcoal-brown (#362B28) outer contour lines (like a bold rough felt-tip marker) and slightly thinner matching dark-brown inner lines. Super-deformed 2-head squishy chibi proportions with plump rounded mochi cheeks, tiny neck, narrow shoulders, and cute stubby rounded hands.

Subject: [character description — hair color, hairstyle, fluffy wavy locks, ahoge, ears/horns/accessories, headwear].
Face & Expression: Large rounded chibi eyes with thick dark upper eyelashes, a tiny thin double-eyelid crease line above each eye, simple borderless two-tone flat cel-shaded [EYE COLOR] vertical-oval irises (darker top half, brighter lower half; no dark iris outline ring and no dark center pupil dot) with [a single crisp round white dot highlight / no highlights for a sleepy look], NO nose, a small cute [EXPRESSION MOUTH] outlined in warm muted rosy-brown, and [two/three] neat short diagonal salmon-pink blush slash strokes directly on clean flat skin (no soft airbrushed pink cheek glow).
Hair Highlight: Two or three flat, unoutlined, cloud-like rounded pastel highlight blobs in [LIGHTER TINT] sitting on the upper crown and bangs.
Pose & Outfit: [HAND POSE near chin/chest/cheek], wearing [SIMPLIFIED UPPER-BODY OUTFIT with clear collar/bow/frills/emblem].

Coloring & Finish: Pure flat matte cel coloring (flat solid color blocks) in a soft milky pastel palette with creamy porcelain skin. Minimal flat shadow behind the neck/back hair only; strictly no airbrushing, no soft gradients, no 3D rendering, no glossy lighting, no smooth thin vector lines, no background scenery or patterns. Tight centered bust-up framing filling ~90% of the square canvas, with the chest and lower hair extending flush to the very bottom border (no floating gap below the bust).
```

For **Mode B (Image-to-Chibi)**, prepend:
```text
Transform the character from the provided character reference image into a 1:1 square chest-up PuniChibi anime sticker portrait. Strictly preserve the character's identity—[EXPLICIT IDENTITY CHECKLIST: hair color/style, eye color, headwear/ears/glasses, outfit collar/emblem/colors]—while completely redrawing them in the exact art style below (do not keep the original art style, proportions, lighting, or background).
```

> Need prompts tuned for **Dreamina/即梦 (中文)**, **Midjourney/Niji**, **SDXL/Illustrious/NovelAI**, **Flux**, or **GPT Image**? Read [`references/model-adapters.md`](references/model-adapters.md).

---

## Universal Generation Backend Routing

Check what generation capability is available in your current environment and pick the best path in this order:

1. **Native Agent Image Tool / Subagent (Preferred when available)**:
   - E.g. `image-generator` (Nano Banana), built-in `generate_image`, or an active MCP image server.
   - Pass the composed Master Prompt (1:1 aspect ratio).
   - For maximum style fidelity in Nano Banana / Gemini, include `assets/style-sheet.jpg` (or selected images in `assets/style-refs/`) as the **style reference** and, in Mode B, the user's uploaded image as the **character reference** with explicit role labels.
2. **Installed Image-Gen CLI / Skill**:
   - E.g. `dreamina-canvas-cli` (use the Chinese/bilingual Dreamina adapter in `references/model-adapters.md`).
3. **Bundled Universal CLI Script (`scripts/generate.py`)**:
   - Zero third-party Python dependencies (pure stdlib). Supports **Nano Banana / Gemini API** (`GEMINI_API_KEY`) and **OpenAI-compatible Image API** (`OPENAI_API_KEY`) for both text-to-chibi and image-to-chibi, and can automatically attach `assets/style-sheet.jpg` via `--style-ref`.
   - Also supports `--dry-run` / `prompt` subcommand to compile model-specific prompts for any backend without calling an API.
   - Run `python3 scripts/generate.py --help` before invoking.
4. **Prompt-Only Delivery (Universal Fallback or When Requested)**:
   - If no image-gen tool or API key is available—or the user specifically asked for prompts—output ready-to-paste prompts formatted for their requested model (defaulting to **Nano Banana / Universal English** + **即梦/通用中文**, plus Midjourney/Niji or SDXL tags if requested).

---

## Quality Verification Checklist (After Generating)

When you generate an image (via tool or script), inspect the result and verify against these checks. If any major drift occurs, do **one targeted correction pass**:

- [ ] **Outline check**: Are the outer lines thick, chunky, dark charcoal-brown, and slightly bumpy/textured (not thin smooth digital vector lines)?
- [ ] **Coloring check**: Is it flat matte cel-coloring (no glossy 3D shading, no soft airbrush gradients)?
- [ ] **Face check**: No nose? Simple 2-tone flat iris? Diagonal pink slash blush (`//` or `///`)?
- [ ] **Hair highlight check**: Flat unoutlined cloud/bubble-shaped highlight blobs present on top hair?
- [ ] **Framing & BG check**: Centered 1:1 chest-up crop on a clean solid pure white background?
- [ ] **Identity check (Mode B)**: Are hair color, hairstyle, headwear/ears/glasses, eye color, and signature outfit details faithfully preserved without bleeding traits from style reference images?

---

## Bundled Resources

- [`assets/style-sheet.jpg`](assets/style-sheet.jpg) — Combined 2×2 style anchor sheet of all 4 canonical PuniChibi references (ideal single-image style ref).
- [`assets/style-refs/`](assets/style-refs/) — Individual canonical reference icons (`ref-01-sleepy-maid.jpg`, `ref-02-waving-dragon.jpg`, `ref-03-daisy-smile.jpg`, `ref-04-winking-princess.jpg`).
- [`references/style-bible.md`](references/style-bible.md) — Complete aesthetic specification, hex palette guide, expression/hand pose catalog, and anti-drift rules.
- [`references/model-adapters.md`](references/model-adapters.md) — Prompt templates & parameter tuning for Nano Banana / Gemini, GPT Image, Dreamina/即梦, Midjourney/Niji, Flux, and SDXL/Illustrious/NovelAI.
- [`references/img2chibi-guide.md`](references/img2chibi-guide.md) — Conversion guides for anime OCs, real human photos, pets/mascots, and consistent multi-expression sticker packs.
- [`scripts/generate.py`](scripts/generate.py) — Zero-dependency universal CLI for prompt compilation and direct generation via Gemini (Nano Banana) & OpenAI-compatible APIs.
