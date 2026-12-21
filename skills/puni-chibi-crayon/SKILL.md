---
name: puni-chibi-crayon
description: >-
  Direct shortcut for the Rough Dry-Crayon / Oil-Pastel Moe-Chibi (`crayon` ·
  粗颗粒蜡笔涂鸦萌系Q版) art style: coarse crumbly porous charcoal-black dry chalk /
  oil-pastel crayon outlines, partially unoutlined raw colored outer hair tips,
  vivid high-contrast messy scribbled coloring with coarse white paper speckles
  and casual edge overshoot, bold opaque white W/M/N zig-zag hair highlights,
  dainty ~2.5-to-3-head moe anime chibi face with sparkling jewel eyes and tiny
  dot nose, and a floating bust-up vignette on pure white (#FFFFFF). Supports
  both text-to-chibi (文字生图) and image-to-chibi (传图转Q版) across Nano Banana /
  Gemini, GPT Image, Dreamina/即梦, Midjourney/Niji, Flux, and SDXL/NovelAI.
  Use directly via `/puni-chibi-crayon` whenever you want the crayon doodle
  chibi style immediately without style selection prompts.
---

# Crayon Chibi — 粗颗粒蜡笔涂鸦萌系 Q 版（直达入口）

This skill is the **dedicated, completely isolated shortcut** for the **`crayon`（粗颗粒蜡笔涂鸦萌系风）** aesthetic — generating expressive 1:1 moe anime chibi bust-up doodles on pure solid white (`#FFFFFF`) backgrounds in both **Text-to-Chibi (文字生图)** and **Image-to-Chibi (传图转Q版)** modes.

---

## Core Style DNA (Do Not Drift)

Every generated prompt or image must preserve these **7 visual invariants**:

1. **Coarse Crumbly Dry Chalk / Wax-Crayon Brush**: Thick, uneven, heavily porous/stippled dry charcoal-black (`#1E1B1A`, or deep dark espresso-brown `#3A2216` for warm orange/red palettes) rough chalk/crayon outlines with loose overlapping sketch strokes — AND **partially unoutlined outer hair tips & lower edges** flicked freely in raw colored crayon strokes directly on white. Strictly never thin delicate colored-pencil lines, fine graphite ink, or smooth digital vector lines.
2. **Floating Bust-Up Vignette**: `1:1` square ratio on a **pure solid white (`#FFFFFF`) background**, centered bust-up portrait filling **82%–90%** of the frame with open pure white margin on **all four sides** — the lower torso and flowing hair taper off organically in **rough diagonal crayon scribble strokes** (no hard straight bottom edge).
3. **Dainty ~2.5–3 Head Moe-Chibi Proportions**: Lively, dainty **~2.5–3 head moe anime chibi** bust-up with a small delicate gently-tapered anime face (often with a cute slight head tilt), lush voluminous windswept sketchy hair framing the face, slim neck, narrow shoulders, and cute dainty small hands that naturally hold iconic small props (books, folding fans, tiny weapons, sleep masks, hoodies) or gesture.
4. **Sparkling Moe-Anime Eyes + Tiny Dot Nose**:
   - Large, vivid, jewel-like moe-anime eyes with thick rough dry-crayon upper lashes (crisp slight outer wing), thin sketchy double-eyelid line, vibrant multi-tone crayon-colored iris (rich dark upper half, subtle center pupil, bright luminous lower glow) and **1–2 crisp white dot catchlights**.
   - **Tiny crisp single dot nose (`.`)** right at the center of the face.
   - Expressive dark-crayon outlined mouth (tiny quiet dot, cute cat smile, cheerful open `D` laugh with optional tiny fang, or sleepy `o`).
   - **3–4 quick raw coral-pink crayon blush strokes** (`////` angled slashes or `M`/`W` zig-zag scribble) directly on clean light ivory skin (no soft airbrushed cheek glow).
5. **Bold Opaque White Zig-Zag Scribble Highlights**: Raw, chunky, opaque **white chalk/crayon zig-zag (`W`/`M`/`N`) scribbles and rough diagonal slashes** scribbled freely on top of bangs, crown, curls, and inner ear fluff (on white/very pale hair, use broad pastel lavender/beige/grey diagonal crayon shadow scribbles instead).
6. **Vivid Messy Oil-Pastel / Crayon Scribble Coloring**: High-contrast, saturated, punchy anime colors scribbled freely with a **coarse dry chalk/oil-pastel brush** — visible chunky directional strokes, **coarse white paper speckles** clearly peeking through dark fills (black dresses, ribbons, weapons, dark hair), and playful casual color overshoot & tiny white slivers along outlines. Strictly no neat stay-inside-the-lines colored-pencil shading, no smooth airbrushing, no 3D gloss.
7. **Playful Props & Doodle Accents**: Fits expressive handheld props and optional tiny matching crayon doodle marks (`///` pink motion ticks, `o o o` sleepy bubbles) while keeping the rest of the white background clean.

---

## Workflow: Mode A (文字生图) vs. Mode B (传图转Q版)

### Mode A: Text-to-Chibi
1. Extract or infer character specs: vivid hair color & lush messy hairstyle (waves, twintails, messy buns, braids, big curved ahoge), eye color (or heterochromia), ears/horns/headwear, expression, hand pose/small prop, and high-contrast chest-up outfit.
2. Compose the prompt with the Master Formula below (or target model adapter in [`../../references/model-adapters.md`](../../references/model-adapters.md) Part II).
3. Generate via the best available backend (see Backend Routing below).

### Mode B: Image-to-Chibi
1. Inspect the uploaded reference image and extract an **Identity Preservation Checklist**: exact hair colors/streaks, bangs & silhouette, ears/horns/headwear/glasses, eye color(s), signature upper-body outfit elements, and optional handheld prop.
2. Explicitly instruct the model to **completely redraw** the character from scratch in this rough dry-crayon moe-chibi style (discarding the source image's art style, smooth rendering, lighting, and background).
3. Pass two clearly labeled image roles to multimodal generators:
   - User's uploaded image → `CHARACTER REFERENCE` (identity, colors, outfit, props ONLY).
   - 1–2 full-resolution individual files from [`../../assets/style-refs-crayon/`](../../assets/style-refs-crayon/) (preferred for maximum coarse chalk-crayon brush tooth) or [`../../assets/style-sheet-crayon.jpg`](../../assets/style-sheet-crayon.jpg) → `STYLE REFERENCE` (brush texture, line roughness, unoutlined hair tips, messy scribbled coloring, zig-zag highlights, moe-chibi proportions ONLY — do NOT copy the reference characters).

---

## Master Prompt Formula (Nano Banana / Universal English)

```text
A 1:1 square chest-up moe anime chibi doodle portrait on a pure solid white (#FFFFFF) background, drawn exclusively with a coarse, crumbly, heavily porous digital dry chalk / oil-pastel crayon brush in a lively, spontaneous Japanese hand-scribbled crayon style.

Brush & Linework: Thick, uneven, heavily grainy and stippled dry charcoal-black (#1E1B1A) crayon sketch outlines with jagged crumbly edges and energetic overlapping double-strokes. Many outer hair tips, wild stray curls, and the bottom edge of the torso are left UNOUTLINED as raw flicked colored crayon strokes directly against the white background. Strictly NEVER thin neat colored-pencil lines, never fine graphite sketching, never clean smooth anime ink.
Proportions & Framing: Dainty, lively ~2.5-to-3-head moe anime chibi bust-up with a small delicate gently-tapered anime face (cute slight head tilt), lush voluminous windswept sketchy hair framing the face, slim neck, narrow shoulders, and cute dainty small hands. Floating centered bust-up vignette filling ~85% of the square canvas with open pure white margin on all four sides — the lower torso and flowing hair fade out organically in rough diagonal crayon scribble strokes.
Subject: [character description — vivid hair color, lush messy hairstyle, ahoge, ears/horns/accessories, headwear].
Face & Expression: Large, vivid, sparkling moe-anime eyes with thick rough dry-crayon upper lashes (crisp outer wing), thin sketchy double-eyelid line, jewel-like multi-tone crayon-colored [EYE COLOR] irises (rich dark upper half, subtle center pupil, bright luminous lower glow) and 1–2 crisp white dot catchlights; a tiny crisp single dot nose (.) at center; expressive dark-crayon outlined [EXPRESSION MOUTH]; and 3–4 quick raw coral-pink crayon blush strokes (angled slashes //// or zig-zag M-scribble) directly on clean light ivory skin.
Hair Highlights: Raw, bold, chunky opaque white chalk/crayon zig-zag (W/M/N) scribbles and rough diagonal white slashes scribbled spontaneously on top of the bangs, crown, and curls (or broad pastel lavender/beige/grey diagonal crayon shadow scribbles on white/very pale hair).
Pose, Prop & Outfit: [HAND POSE / SMALL HANDHELD PROP], wearing [UPPER-BODY OUTFIT with clear collar/bow/frills/emblem].

Coloring & Finish: High-contrast, vivid, punchy colors scribbled freely with a coarse dry oil-pastel / chalk brush — visible chunky directional scribble strokes, coarse white paper speckles clearly showing through dark fills (black clothes/ribbons/accessories) and stroke edges, plus playful casual color overshoot & tiny white slivers along outlines. Strictly NO neat stay-inside-the-lines colored-pencil shading, NO smooth airbrushing, NO soft digital gradients, NO 3D glossy lighting, NO uniform flat fill.
```

For **Mode B (Image-to-Chibi)**, prepend:
```text
Transform the character from the provided CHARACTER REFERENCE image into a 1:1 square chest-up rough dry-crayon moe anime chibi doodle portrait. Strictly preserve the character's identity—[EXPLICIT IDENTITY CHECKLIST: hair color/style, eye color, headwear/ears/glasses, outfit collar/emblem/colors, signature prop]—while completely redrawing them in the exact coarse crayon brush art style below (discard the original art style, smooth rendering, lighting, and background).
```

---

## Backend Routing & Bundled Resources

1. **Native Agent Image Tool / Subagent (Preferred)**: Call `image-generator` / `generate_image` / MCP image server at `1:1`. Attach 1–2 full-res files from `../../assets/style-refs-crayon/` (or `../../assets/style-sheet-crayon.jpg`) as `STYLE REFERENCE`.
2. **Bundled CLI**: Run `python3 ../../scripts/generate.py prompt --style crayon ...` or `python3 ../../scripts/generate.py generate --style crayon ...`.
3. **Prompt-Only Delivery**: If no image backend is available or prompts were requested, output Nano Banana English + 即梦中文 templates (and Midjourney/SDXL if requested) from [`../../references/model-adapters.md`](../../references/model-adapters.md) Part II.

### Full Reference Files (in parent repo)
- [`../../references/crayon-style-bible.md`](../../references/crayon-style-bible.md) — Complete visual specification & expression catalog.
- [`../../references/model-adapters.md`](../../references/model-adapters.md) — Part II templates for Nano Banana, GPT Image, Dreamina/即梦, Midjourney/Niji, and Flux/SDXL/NovelAI.
- [`../../references/img2chibi-guide.md`](../../references/img2chibi-guide.md) — Image-to-Chibi playbooks (anime OCs, real photos, pets, sticker packs).
- [`../../assets/style-sheet-crayon.jpg`](../../assets/style-sheet-crayon.jpg) & [`../../assets/style-refs-crayon/`](../../assets/style-refs-crayon/) — 2×2 style anchor sheet & 8 full-res canonical references.
