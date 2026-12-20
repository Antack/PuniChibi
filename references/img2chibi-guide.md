# Image-to-Chibi (传图生成Q版) Conversion Guide

Converting an uploaded image into a faithful PuniChibi icon requires balancing **recognizability (还原度)** with **stylistic commitment (风格统一)**. Never trace the original proportions or keep the original lighting — extract the subject's unmistakable visual anchors, then rebuild them in 2-head chunky-outline flat-cel chibi geometry.

---

## Step 1: Identity Preservation Checklist

Before writing any prompt, visually inspect the uploaded image and fill out these 7 slots concisely:

1. **Hair Silhouette & Colors**: Base color, gradient/inner streaks/ombre, bangs shape (center split, blunt, wispy, side-swept), side hair/twintails/bun/bob/short crop, ahoge if present.
2. **Signature Headwear & Species Features**: Horns (shape & bands), elf/animal ears, ribbons, hairpins, flowers, crowns, hats, headphones, glasses (frame shape & color).
3. **Eye Color & Vibe**: Primary iris color (split into darker top + brighter bottom for PuniChibi's 2-tone eye), dominant mood (sleepy, cheerful, smug, gentle, shy, cool).
4. **Skin Tone & Facial Anchors**: Base skin tone (harmonized into soft matte pastel), notable marks (tiny mole, fang, freckles, bandage — omit nose!).
5. **Chest-Up Outfit Hooks**: Pick the 2–4 most iconic readable upper-body elements: neckline/collar, bow/necktie/choker, signature brooch/emblem, frills/sleeves/hoodie strings/jacket lapel, dominant color blocks. Simplify tiny busy patterns into bold readable motifs.
6. **Pose & Expression**: Honor user's request; otherwise choose a natural chibi hand pose near the face/chest that fits the subject's personality (waving, peace sign, cheek rest, curled paws, holding a small prop).
7. **Style Override Statement**: Explicitly instruct the model to discard the source image's art style, realism, background, and lighting, and render strictly in PuniChibi style.

---

## Scenario Playbooks

### A. Anime / Game / VTuber / OC Illustration → PuniChibi
- **Keep**: Exact hair colors (including inner color streaks like light-blue undersides), iconic hair ornaments/emblems (like a specific flower, knot, crown symbol), ear/horn shapes, collar + bow/choker design.
- **Simplify**: Complex lace → bold chunky white scalloped frills; intricate gold embroidery → crisp flat muted-gold accent trims; metallic armor → smooth matte flat-colored collar/shoulder plates with thick dark-brown outlines; multi-layered anime hair strands → chunky fluffy rounded locks + 2–3 flat cloud-shaped highlight blobs.
- **Crop rule**: Even if the input is a full-body standing illustration (立绘), ALWAYS crop tightly to a **1:1 chest-up bust portrait** so the head and hands stay large and expressive.

### B. Real Human Photo / Selfie → PuniChibi
Turning a real person into a cute recognizable 2D PuniChibi avatar requires smart caricature-free anime translation:
- **Hair**: Keep the real hairstyle's silhouette (parting direction, bangs, bob/long waves/ponytail/short hair, hair color/dyed highlights) and add PuniChibi's fluffy chunkiness + 2–3 flat pastel cloud highlights.
- **Glasses & Accessories**: Always keep glasses (drawn with clean thick dark-brown or soft-tinted frames, no lens glare obscuring the chibi eyes!), earrings, hairclips, hats, or headphones — these are huge recognizability anchors for real people.
- **Outfit**: Keep the recognizable top (e.g., cream knit sweater, navy hoodie with drawstrings, plaid shirt collar, denim jacket, lanyard/scarf) simplified into clean flat color blocks.
- **Expression & Gender Presentation**: Keep warm natural vibes; for male/masculine subjects, keep slightly shorter/neater bangs, slightly thicker eyebrows, optional cute cool/relaxed half-lidded or friendly smile expression, and cute chibi hands (peace sign, thumbs up, wave, coffee cup) while preserving the squishy 2-head PuniChibi charm.
- **Never**: Keep photorealistic skin pores, realistic nose/lips, photographic shadows, or real room backgrounds.

### C. Pets / Animals / Mascots → PuniChibi
Ask or infer whether the user wants **Cute Animal Chibi (萌宠Q版)** or **Kemonomimi Gijinka (拟人化兽耳Q版)**:
- **Animal Chibi (default for pet photos)**: Keep the exact fur markings/patches (calico spots, tabby stripes, tuxedo bib, corgi blaze), ear shape, eye color, and collar/bell/bandana. Render with the exact same chunky bumpy `#362B28` outlines, flat milky pastel cel coloring, 2–3 diagonal pink slash blushes on fluffy cheeks, tiny `ω` cat/dog muzzle (keep nose as a tiny flat pastel triangle/dot ONLY for animals if essential for species recognition), flat cloud highlight blobs on head fur, cute chubby front paws raised at chest, pure white background.
- **Kemonomimi Gijinka**: Translate fur colors into matching hair color + inner streaks, animal ears + tail, cozy outfit matching the pet's collar/vibe, and full PuniChibi human face rules (no nose).

### D. Multi-Expression Sticker Pack (表情包套装 / 角色一致连画)
When the user wants 4 / 6 / 9 consistent stickers of the same character:
1. Lock a **Base Character Anchor** first (generate 1 canonical neutral/happy PuniChibi portrait and verify identity).
2. For each additional expression/pose, feed that **Base PuniChibi Portrait** back as the primary reference (keeping exact hair, outfit, palette, and linework thickness) and vary ONLY:
   - Eye shape (happy, sleepy, wink, starry, teary, grumpy)
   - Mouth shape (`o`, `D`, smile, pout, `ω`, tiny fang)
   - Hand pose & minimal flat floating emote accents (3 motion ticks, tiny heart, sweat drop, sparkle, `zZz`, `!?` — all drawn in matching flat pastel + thick dark-brown outline).
3. Keep every sticker strictly `1:1` on pure `#FFFFFF` white background so they form a cohesive set.
