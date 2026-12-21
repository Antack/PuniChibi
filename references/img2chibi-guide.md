# Image-to-Chibi (传图生成Q版) Conversion Guide

Converting an uploaded image into a faithful PuniChibi icon requires balancing **recognizability (还原度)** with **stylistic commitment (风格统一)**. Never trace the original proportions or keep the original lighting — extract the subject's unmistakable visual anchors, then rebuild them in your chosen style (`puni` or `crayon`).

---

## Style-Specific Translation Differences (`puni` vs. `crayon`)

| Element | Style `puni` (默认粗线平涂风) | Style `crayon` (粗颗粒蜡笔涂鸦风) |
|---|---|---|
| **Style Anchor File** | `assets/style-sheet.jpg` (or `assets/style-refs/`) | `assets/style-sheet-crayon.jpg` (or `assets/style-refs-crayon/`) |
| **Proportions & Crop** | ~2-head squishy mochi chibi; tight chest-up crop extending **flush to the bottom edge** | Dainty **~2.5–3 head moe anime chibi** with small gently-tapered face & lush hair; **floating bust-up vignette** with clean white margin on all 4 sides and rough diagonal crayon taper at bottom |
| **Linework** | Very thick, chunky, slightly pixel-bumpy closed `#362B28` dark charcoal-brown marker outlines | Coarse, crumbly, heavily porous dry chalk/crayon charcoal outlines + **partially unoutlined outer hair tips** flicked in raw colored crayon strokes on white |
| **Coloring & Shading** | 100% flat solid matte pastel color blocks, zero texture, minimal flat shadow behind neck | Vivid, high-contrast messy oil-pastel/crayon scribble fills with coarse white paper speckles peeking through dark fills & playful casual overshoot past outlines |
| **Eyes & Nose** | Simple borderless 2-tone flat cel eyes (no dark iris ring/pupil), **NO nose** | Large sparkling jewel-like moe-anime eyes with crisp outer lash wing + 1–2 white dots, **tiny crisp single dot nose (`.`)** |
| **Hair Highlights & Blush** | 2–3 flat unoutlined **cloud-shaped** pastel blobs + 2–3 neat diagonal pink slashes | Raw chunky opaque **white `W`/`M`/`N` zig-zag crayon scribbles** (or broad pastel crayon shadow scribbles on white hair) + 3–4 raw coral-pink crayon slashes / `M` scribbles |
| **Props** | Keep minimal (hands only or tiny accessory) | Great for iconic small props (books, folding fans, tiny weapons, sleep masks, hoodies) |

---

## Step 1: Identity Preservation Checklist

Before writing any prompt, visually inspect the uploaded image and fill out these 7 slots concisely:

1. **Hair Silhouette & Colors**: Base color, gradient/inner streaks/ombre, bangs shape (center split, blunt, wispy, side-swept), side hair/twintails/bun/bob/short crop, ahoge if present.
2. **Signature Headwear & Species Features**: Horns (shape & bands), elf/animal ears, ribbons, hairpins, flowers, crowns, hats, headphones, glasses (frame shape & color).
3. **Eye Color & Vibe**: Primary iris color (including heterochromia if present), dominant mood (sleepy, cheerful, smug, gentle, shy, cool).
4. **Skin Tone & Facial Anchors**: Base skin tone (harmonized into soft porcelain/pastel), notable marks (tiny mole, fang, freckles, bandage — omit nose for `puni`, use tiny minimal dot nose for `crayon`).
5. **Chest-Up Outfit Hooks & Props**: Pick the 2–4 most iconic readable upper-body elements: neckline/collar, bow/necktie/choker, signature brooch/emblem, frills/sleeves/hoodie strings/jacket lapel, dominant color blocks, and (especially for `crayon`) 1 small iconic handheld prop if appropriate. Simplify tiny busy patterns into bold readable motifs.
6. **Pose & Expression**: Honor user's request; otherwise choose a natural chibi hand pose near the face/chest that fits the subject's personality (waving, peace sign, cheek rest, curled paws, holding a small prop, rubbing sleepy eye).
7. **Style Override Statement**: Explicitly instruct the model to discard the source image's art style, realism, background, and lighting, and render strictly in the chosen PuniChibi style (`puni` or `crayon`).

---

## Scenario Playbooks

### A. Anime / Game / VTuber / OC Illustration → PuniChibi
- **Keep**: Exact hair colors (including inner color streaks like light-blue undersides), iconic hair ornaments/emblems (like a specific flower, knot, crown symbol), ear/horn shapes, collar + bow/choker design, and signature props (in `crayon` style, holding a simplified chibi book, fan, or weapon adds huge personality).
- **Simplify**:
  - For **`puni`**: Complex lace → bold chunky white scalloped frills; intricate gold embroidery → crisp flat muted-gold accent trims; metallic armor → smooth matte flat-colored collar/shoulder plates with thick dark-brown outlines; multi-layered anime hair strands → chunky fluffy rounded locks + 2–3 flat cloud-shaped highlight blobs.
  - For **`crayon`**: Complex lace → lively sketchy scalloped crayon frills; dark gothic fabrics/armor → textured charcoal-black crayon hatching with paper grain peeking through + warm gold crayon trim; multi-layered hair → expressive sketchy crayon hair clumps with flying stray strands + white `W`/`M` zig-zag crayon highlights.
- **Crop rule**: Even if the input is a full-body standing illustration (立绘), ALWAYS crop tightly to a **1:1 chest-up bust portrait** (flush to bottom edge for `puni`; floating soft crayon vignette with white margin on all 4 sides for `crayon`).

### B. Real Human Photo / Selfie → PuniChibi
Turning a real person into a cute recognizable 2D chibi avatar requires smart caricature-free anime translation:
- **Hair**: Keep the real hairstyle's silhouette (parting direction, bangs, bob/long waves/ponytail/short hair, hair color/dyed highlights). Add fluffy chunkiness + cloud highlights for `puni`, or sketchy crayon strands + white zig-zag crayon highlights for `crayon`.
- **Glasses & Accessories**: Always keep glasses (drawn with clean thick frames, no lens glare obscuring the chibi eyes!), earrings, hairclips, hats, or headphones — these are huge recognizability anchors for real people.
- **Outfit**: Keep the recognizable top (e.g., cream knit sweater, navy hoodie with drawstrings, plaid shirt collar, denim jacket, lanyard/scarf) simplified into flat color blocks (`puni`) or textured crayon-hatched fills (`crayon`).
- **Expression & Gender Presentation**: Keep warm natural vibes; for male/masculine subjects, keep slightly shorter/neater bangs, slightly thicker eyebrows, optional cute cool/relaxed half-lidded or friendly smile expression, and cute chibi hands (peace sign, thumbs up, wave, holding a book/coffee cup).
- **Never**: Keep photorealistic skin pores, realistic nose/lips, photographic shadows, or real room backgrounds.

### C. Pets / Animals / Mascots → PuniChibi
Ask or infer whether the user wants **Cute Animal Chibi (萌宠Q版)** or **Kemonomimi Gijinka (拟人化兽耳Q版)**:
- **Animal Chibi (default for pet photos)**: Keep the exact fur markings/patches (calico spots, tabby stripes, tuxedo bib, corgi blaze), ear shape, eye color, and collar/bell/bandana.
  - In **`puni`**: Chunky bumpy `#362B28` outlines, flat milky pastel cel coloring, 2–3 diagonal pink slash blushes, flat cloud highlight blobs on head fur, cute chubby front paws raised at chest, pure white background.
  - In **`crayon`**: Soft grainy dry-crayon charcoal outlines, sketchy directional crayon fur shading with paper grain peeking through, white crayon zig-zag highlights on head fur, sketchy pink crayon blush, cute tiny paws/prop in a floating bust vignette on pure white background.
- **Kemonomimi Gijinka**: Translate fur colors into matching hair color + inner streaks, animal ears + tail, cozy outfit matching the pet's collar/vibe, and apply the chosen style's human chibi face rules.

### D. Multi-Expression Sticker Pack (表情包套装 / 角色一致连画)
When the user wants 4 / 6 / 9 consistent stickers of the same character:
1. Lock a **Base Character Anchor** first (generate 1 canonical neutral/happy portrait in the chosen style — `puni` or `crayon` — and verify identity).
2. For each additional expression/pose, feed that **Base Portrait** back as the primary reference (keeping exact hair, outfit, palette, and linework texture) and vary ONLY:
   - Eye shape (happy, sleepy, wink, starry, teary, grumpy)
   - Mouth shape (`o`, `D`, smile, pout, `ω`, tiny fang, dot)
   - Hand pose, optional small prop (especially in `crayon`), and minimal floating emote accents (3 motion ticks `///`, sleepy bubbles `o o o`, tiny heart, sweat drop, sparkle, `!?` — rendered in matching flat-marker style for `puni` or grainy crayon doodle style for `crayon`).
3. Keep every sticker strictly `1:1` on pure `#FFFFFF` white background so they form a cohesive set.
