#!/usr/bin/env python3
"""
PuniChibi Universal Prompt Builder & Image Generation CLI

Zero external dependencies (Python 3.9+ stdlib only).
Supports two built-in chibi styles:
  - `puni`   (default) - 软萌粗线条平涂Q版 (chunky bumpy dark-brown marker outlines, flat cel, cloud highlights)
  - `crayon`           - 蜡笔手绘涂鸦Q版 (dry wax-crayon / oil-pastel sketchy outlines, diagonal hatching, zig-zag highlights)

Subcommands:
  1. `prompt`   - Compile model-optimized prompts for Nano Banana / Gemini,
                  GPT Image, Dreamina (即梦), Midjourney/Niji, Flux, and SDXL/NovelAI.
  2. `generate` - Generate chibi images directly via:
                  - Nano Banana / Gemini Native Image API (GEMINI_API_KEY)
                  - OpenAI-compatible Images API (OPENAI_API_KEY)
                  Supports both Text-to-Chibi and Image-to-Chibi (--input),
                  with automatic bundled style anchor sheet (--style-ref).
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent

STYLE_CONFIGS: dict[str, dict[str, Any]] = {
    "puni": {
        "name_en": "PuniChibi",
        "name_zh": "PuniChibi 软萌粗线条平涂风",
        "style_sheet": SKILL_ROOT / "assets" / "style-sheet.jpg",
        "style_ref_role": (
            "[STYLE REFERENCE SHEET — copy ONLY the art style, chunky bumpy dark-brown marker outlines, "
            "2-head squishy proportions, flat pastel cel coloring, cloud hair highlights, slash blush, "
            "and flush-bottom pure white background. Do NOT copy the characters.]"
        ),
    },
    "crayon": {
        "name_en": "Rough Dry-Crayon Moe-Chibi",
        "name_zh": "Crayon 粗颗粒蜡笔涂鸦风",
        "style_sheet": SKILL_ROOT / "assets" / "style-sheet-crayon.jpg",
        "style_ref_role": (
            "[STYLE REFERENCE SHEET — copy ONLY the exact coarse, crumbly, heavily porous dry chalk / oil-pastel crayon brush style: "
            "thick uneven grainy charcoal-black crayon outlines with unoutlined raw colored crayon outer hair tips, "
            "vivid high-contrast messy scribbled oil-pastel fills with coarse white paper speckles peeking through dark areas and playful color overshoot, "
            "bold opaque white zig-zag W/M/N hair scribbles, dainty 2.5-to-3-head moe anime chibi proportions with sparkling jewel eyes and tiny dot nose, "
            "and floating bust-up vignette on pure white background. Do NOT copy any characters, hair, horns, or outfits; strictly do NOT draw thin colored-pencil lines or neat stay-inside-the-lines shading.]"
        ),
    },
}

EXPRESSION_PRESETS_PUNI: dict[str, dict[str, str]] = {
    "sleepy": {
        "eyes_en": "sleepy half-lidded eyes with thick straight horizontal upper eyelashes and no white eye catchlight",
        "mouth_en": "tiny round 'o' mouth filled with soft pastel pink",
        "pose_en": "both cute stubby rounded hands curled into little paws raised in front of chest",
        "desc_zh": "困倦呆萌半眯眼（粗平上眼线、无高光）、小巧圆圆的粉色o型嘴、双爪握拳软萌地举在胸前",
    },
    "wave": {
        "eyes_en": "bright cheerful open rounded eyes with a single crisp round white dot catchlight in the upper-left",
        "mouth_en": "happy wide open 'D' smile filled with soft coral-pink",
        "pose_en": "one cute chubby open hand waving cheerfully beside the cheek with three tiny flat pastel radial motion ticks next to the hand",
        "desc_zh": "元气大圆眼（左上角一颗干净小白点高光）、开心张开的粉色D型笑容、肉嘟嘟小手在脸旁招手并带三道极简浅色动态短线",
    },
    "smile": {
        "eyes_en": "warm gentle curved eyes with a single crisp round white dot catchlight",
        "mouth_en": "small gentle upturned smile drawn in warm muted rosy-brown",
        "pose_en": "right hand softly cupping and resting beneath the cheek",
        "desc_zh": "温柔弯弯大眼（一颗圆润小白点高光）、豆沙红小巧微笑、一只小手轻柔托腮",
    },
    "wink": {
        "eyes_en": "playful wink — one eye bright open with a crisp round white dot catchlight and the other eye closed in a neat '<' wink",
        "mouth_en": "cheerful open smile filled with soft pink and a tiny cute white fang at the corner",
        "pose_en": "right hand making a cute chubby V peace sign near the chin",
        "desc_zh": "俏皮wink（一只大眼带小白点高光、另一只眼弯成<闭眼）、开心张嘴笑带一颗可爱小虎牙、肉嘟嘟小手在脸旁比耶",
    },
    "shy": {
        "eyes_en": "slightly upturned shy rounded eyes with a single crisp round white dot catchlight and slightly tilted gentle brows",
        "mouth_en": "tiny cute wavy 'w' mouth in warm muted rosy-brown",
        "pose_en": "both little hands tucked shyly near the chin with cuffs partially covering fingers",
        "desc_zh": "害羞微扬圆眼（一颗小白点高光）、豆沙色小小波浪嘴、双手害羞地拢在胸口/下巴旁",
    },
    "calm": {
        "eyes_en": "calm gentle soft eyes with a single crisp round white dot catchlight",
        "mouth_en": "tiny quiet dot-like soft smile in warm muted rosy-brown",
        "pose_en": "both little hands gently folded in front of the chest",
        "desc_zh": "安静温柔圆眼（一颗小白点高光）、小小安静微笑、双手轻放在胸前",
    },
}

EXPRESSION_PRESETS_CRAYON: dict[str, dict[str, str]] = {
    "sleepy": {
        "eyes_en": "drowsy half-lidded eyes with heavy straight charcoal-crayon upper lashes (one eye gently rubbed shut, the other half-open with soft pastel sheen)",
        "mouth_en": "small round sleepy 'o' mouth outlined in dark crayon",
        "pose_en": "one sleeve-covered little fist sleepily rubbing an eye, with three tiny hand-drawn crayon sleepy bubbles (o o o) floating nearby",
        "desc_zh": "困倦揉眼（一只眼揉闭、另一只半眯带粗直蜡笔上眼线）、小小圆圆的困倦o嘴、大袖口小手揉着眼睛并点缀三颗手绘蜡笔困倦小泡泡",
    },
    "wave": {
        "eyes_en": "wide bright sparkling anime-chibi eyes with grainy crayon upper lashes, subtle dark center pupil, and 1-2 crisp white highlight dots",
        "mouth_en": "cheerful wide open 'D' laugh outlined in dark crayon and filled with warm coral-pink",
        "pose_en": "one open little hand waving cheerfully beside the cheek with three quick sketchy pink crayon motion ticks (///) next to the hand",
        "desc_zh": "元气亮晶晶大眼（干蜡笔微翘睫毛与1~2颗清晰小白点高光）、开心张开的珊瑚粉D型大笑、小手在脸旁元气招手并带三道手绘粉红蜡笔动态短线",
    },
    "smile": {
        "eyes_en": "gentle luminous anime-chibi eyes with soft crayon lashes, subtle pupil, and crisp white dot catchlights",
        "mouth_en": "small cute upturned cat-like smile drawn in dark charcoal crayon",
        "pose_en": "one small hand gently touching a lock of hair or resting softly near the collar",
        "desc_zh": "温柔通透大眼（干蜡笔睫毛与小白点高光）、小巧可爱的炭黑蜡笔猫系微笑、一只小手轻扶发丝或轻放胸口",
    },
    "wink": {
        "eyes_en": "playful sparkling anime-chibi eyes (or lively wink) with vivid crayon-colored irises and crisp white highlight dots",
        "mouth_en": "energetic happy open 'D' smile with a cute tiny white fang at the corner, filled with warm pink",
        "pose_en": "one hand making a playful V peace sign near the cheek",
        "desc_zh": "俏皮灵动亮眼（小白点高光）、开心张嘴笑带一颗可爱小虎牙、小手在脸颊旁俏皮比耶",
    },
    "shy": {
        "eyes_en": "soft dreamy slightly upturned anime-chibi eyes with delicate crayon lashes and crisp white catchlights",
        "mouth_en": "tiny quiet dot or subtle shy curve in dark crayon",
        "pose_en": "one little hand shyly fidgeting with hair or collar near the chest",
        "desc_zh": "温柔害羞微扬大眼（清晰小白点高光）、极小巧安静的害羞嘴型、小手轻捏发丝或衣领",
    },
    "calm": {
        "eyes_en": "calm warm expressive anime-chibi eyes with textured crayon upper lashes, glowing lower iris gradient, and crisp white dot catchlights",
        "mouth_en": "tiny quiet minimal dot mouth in dark crayon",
        "pose_en": "both small hands neatly hugging a cute prop close to the chest",
        "desc_zh": "安静温柔大眼（干蜡笔微翘睫毛、下缘通透高光与小白点）、安静小巧的点状嘴、双手轻抱着心爱小道具贴在胸前",
    },
}


def _get_preset(style: str, expression: str) -> dict[str, str]:
    table = EXPRESSION_PRESETS_CRAYON if style == "crayon" else EXPRESSION_PRESETS_PUNI
    return table.get(expression, table["smile"])


def build_nanobanana_prompt(
    subject: str,
    eye_color: str = "matching",
    hair_highlight: str | None = None,
    expression: str = "smile",
    pose: str | None = None,
    outfit: str | None = None,
    prop: str | None = None,
    mode: str = "txt2chibi",
    use_style_ref: bool = False,
    style: str = "puni",
) -> str:
    preset = _get_preset(style, expression)
    eye_detail = preset["eyes_en"]
    mouth_detail = preset["mouth_en"]
    pose_detail = pose or preset["pose_en"]
    outfit_line = f" Wearing {outfit}." if outfit else ""
    prop_line = f" Handheld prop: {prop}." if prop else ""

    if style == "crayon":
        hl_text = (
            hair_highlight
            or "raw, bold, chunky opaque white chalk/crayon zig-zag (W/M/N) scribbles and rough diagonal white slashes scribbled spontaneously on top of the bangs, crown, and curls (or broad pastel lavender/beige/grey diagonal crayon shadow scribbles on white/very pale hair)"
        )
        eye_phrase = (
            f"vivid jewel-like multi-tone crayon-colored {eye_color} vertical-oval irises (rich dark upper half, subtle darker center pupil dot, bright luminous lower glow)"
            if eye_color and eye_color != "matching"
            else "vivid jewel-like multi-tone crayon-colored vertical-oval irises matching the character's eye color (rich dark upper half, subtle darker center pupil dot, bright luminous lower glow)"
        )

        lines: list[str] = []
        if mode == "img2chibi":
            lines.append(
                "Transform the subject from the CHARACTER REFERENCE image into a 1:1 square chest-up moe anime chibi doodle portrait on a pure solid white (#FFFFFF) background, drawn exclusively with a coarse, crumbly, heavily porous digital dry chalk / oil-pastel crayon brush. "
                "Strictly preserve the character's recognizable identity (exact hair colors/streaks, hairstyle, bangs, ears/horns/glasses/headwear, eye color, iconic upper-body outfit elements, and props), "
                "while completely redrawing them from scratch in the raw dry-crayon doodle art style below — discard the source image's original art style, smooth digital rendering, realistic proportions, lighting, and background."
            )
        else:
            lines.append(
                "Generate a 1:1 square chest-up moe anime chibi doodle portrait on a pure solid white (#FFFFFF) background, drawn exclusively with a coarse, crumbly, heavily porous digital dry chalk / oil-pastel crayon brush in a lively, spontaneous Japanese hand-scribbled crayon style."
            )

        if use_style_ref:
            lines.append(
                "Style Reference Rule: Match ONLY the exact coarse crumbly dry-chalk / oil-pastel brush texture, stroke roughness, unoutlined raw colored outer hair tips, vivid messy scribbled coloring with white paper speckles, bold white zig-zag W/M hair scribbles, dainty 2.5-to-3-head moe anime chibi proportions, and floating bust-up vignette of the STYLE REFERENCE sheet. Do NOT copy any character, hair, horns, or outfit from the style reference sheet, and strictly do NOT thin the lines into neat colored pencil."
            )

        lines.extend(
            [
                "",
                "Art Style Specification (Rough Dry-Crayon Moe-Chibi):",
                "- Brush & Linework: Thick, uneven, heavily grainy and stippled dry charcoal-black (#1E1B1A, or deep dark brown for warm orange/red palettes) chalk/crayon outlines with jagged crumbly edges and energetic overlapping double-strokes. Leave many outer hair tips, wild flying curls, and the bottom edge of the torso UNOUTLINED as raw flicked colored crayon strokes directly on white. Strictly NEVER thin delicate colored-pencil lines, never fine graphite sketching, never clean smooth anime ink.",
                "- Proportions & Framing: Dainty, lively ~2.5-to-3-head moe anime chibi bust-up with a small delicate gently-tapered anime face (cute slight head tilt), lush voluminous windswept sketchy hair framing the face, slim neck, narrow shoulders, and cute dainty small hands. Floating centered bust-up vignette filling ~85% of the 1:1 square canvas with open pure white margin on ALL FOUR sides — the lower torso and flowing hair taper off organically in rough diagonal crayon scribble strokes.",
                f"- Face & Expression: {eye_detail}, thin sketchy double-eyelid line, {eye_phrase}; a tiny crisp single dot nose (.) at center; {mouth_detail}; and 3 to 4 quick raw coral-pink crayon blush strokes (angled slashes //// or zig-zag M-scribble) directly on clean light ivory skin.",
                f"- Hair Highlights: Lush messy sketchy hair masses featuring {hl_text}.",
                "- Coloring & Background: High-contrast, vivid, punchy colors scribbled freely with a coarse dry oil-pastel / chalk brush — visible chunky directional scribble strokes, coarse white paper speckles clearly peeking through dark fills (black clothes/ribbons/accessories) and stroke edges, plus playful casual color overshoot & tiny uncolored white slivers along outlines. Strictly NO neat stay-inside-the-lines colored-pencil shading, NO smooth airbrushing, NO soft digital gradients, NO 3D glossy lighting, NO uniform flat cel fill — clean solid pure white (#FFFFFF) background.",
                "",
                f"Character & Pose: {subject}.{outfit_line}{prop_line} Pose: {pose_detail}.",
            ]
        )
        return "\n".join(lines).strip()

    # Default style: `puni`
    hl_color = hair_highlight or "a lighter milky pastel tint of the hair color"
    eye_phrase = (
        f"simple borderless two-tone flat cel-shaded {eye_color} vertical-oval irises (darker top half, brighter lower half; no dark iris outline ring and no dark center pupil dot)"
        if eye_color and eye_color != "matching"
        else "simple borderless two-tone flat cel-shaded vertical-oval irises matching the character's eye color (darker top half, brighter lower half; no dark iris outline ring and no dark center pupil dot)"
    )

    lines = []
    if mode == "img2chibi":
        lines.append(
            "Transform the subject from the CHARACTER REFERENCE image into a 1:1 square chest-up PuniChibi anime sticker portrait. "
            "Strictly preserve the character's recognizable identity (exact hair colors/highlights, hairstyle, bangs, ears/horns/glasses/headwear, eye color, and iconic upper-body outfit elements), "
            "while completely redrawing them from scratch in the PuniChibi art style below — discard the source image's original art style, realistic proportions, lighting, and background."
        )
    else:
        lines.append(
            "Generate a 1:1 square chest-up PuniChibi anime avatar sticker portrait on a solid pure white (#FFFFFF) background."
        )

    if use_style_ref:
        lines.append(
            "Style Reference Rule: Match ONLY the art style of the STYLE REFERENCE sheet (chunky bumpy dark charcoal-brown marker outlines, 2-head squishy chibi proportions, flat milky pastel cel coloring, unoutlined cloud-shaped hair highlight blobs, diagonal pink slash blushes, pure white background). Do NOT copy any character, hair, horns, or outfit from the style reference sheet."
        )

    lines.extend(
        [
            "",
            "Art Style Specification (PuniChibi):",
            "- Outlines: Very thick, chunky, slightly bumpy and aliased/pixel-edged hand-drawn dark charcoal-brown (#362B28) outer contour lines (rough felt-tip marker feel), with slightly thinner dark-brown inner lines and soft muted tinted lines for small clothing patterns. Never thin smooth anti-aliased vector lineart.",
            "- Proportions & Framing: Super-deformed 2-head squishy chibi with an oversized round head, plump mochi cheeks (no sharp anime chin), tiny neck, narrow shoulders, and cute stubby rounded chibi hands. Centered tight bust-up framing filling ~90% of the 1:1 square canvas, with the chest and lower hair extending flush to the very bottom border (no floating white gap underneath the bust).",
            f"- Face & Expression: Large rounded chibi eyes with a tiny thin double-eyelid crease line above each eye, {eye_detail}, {eye_phrase}; completely NO nose; {mouth_detail} outlined in warm muted rosy-brown; 2 to 3 neat short parallel diagonal salmon-pink slash blush strokes directly on clean flat skin (strictly no soft airbrushed pink cheek glow underneath).",
            f"- Hair Highlights: Fluffy chunky rounded hair locks featuring 2 to 3 flat, completely unoutlined, cloud-shaped/bubble-shaped pastel highlight blobs in {hl_color} placed on the upper crown and bangs.",
            "- Coloring & Background: Pure flat matte cel coloring (crisp solid flat color fills) in a soft milky pastel palette with creamy porcelain skin. Only minimal flat shadow behind the neck/back hair layer. Strictly NO soft airbrush shading, NO gradients, NO 3D rendering, NO glossy lighting, NO rim light, NO background scenery — pure solid #FFFFFF white background.",
            "",
            f"Character & Pose: {subject}.{outfit_line}{prop_line} Pose: {pose_detail}.",
        ]
    )
    return "\n".join(lines).strip()


def build_gpt_prompt(
    subject: str,
    eye_color: str = "matching",
    hair_highlight: str | None = None,
    expression: str = "smile",
    pose: str | None = None,
    outfit: str | None = None,
    prop: str | None = None,
    mode: str = "txt2chibi",
    use_style_ref: bool = False,
    style: str = "puni",
) -> str:
    base = build_nanobanana_prompt(
        subject=subject,
        eye_color=eye_color,
        hair_highlight=hair_highlight,
        expression=expression,
        pose=pose,
        outfit=outfit,
        prop=prop,
        mode=mode,
        use_style_ref=use_style_ref,
        style=style,
    )
    if style == "crayon":
        return (
            base
            + "\n\nSTRICT CONSTRAINTS: Keep heavy coarse crumbly dry-chalk / oil-pastel crayon brush grain, partially unoutlined colored outer hair tips, and vivid messy scribbled fills with coarse white paper speckles peeking through dark areas and casual edge overshoot (strictly NO thin delicate colored-pencil lines or neat stay-inside-the-lines shading); keep dainty ~2.5-to-3-head moe chibi proportions and floating bust-up vignette on pure #FFFFFF white; zero airbrush, zero smooth gradients, zero 3D gloss, no text or watermark."
        )
    return (
        base
        + "\n\nSTRICT CONSTRAINTS: Keep every color region 100% flat matte cel-shaded with zero soft gradients or specular gloss; keep outer lines chunky, dark espresso-brown, and slightly hand-drawn/textured; omit the nose completely; no text or watermark."
    )


def build_dreamina_prompt(
    subject: str,
    eye_color: str = "",
    expression: str = "smile",
    pose: str | None = None,
    outfit: str | None = None,
    prop: str | None = None,
    mode: str = "txt2chibi",
    style: str = "puni",
) -> str:
    preset = _get_preset(style, expression)
    pose_txt = f"，动作：{pose}" if pose else ""
    outfit_txt = f"，胸像服装：{outfit}" if outfit else ""
    prop_txt = f"，手持道具：{prop}" if prop else ""

    if style == "crayon":
        eye_txt = f"深浅通透、宝石感十足的{eye_color}瞳色（带中心小瞳孔与1~2颗清晰小白点高光）" if eye_color and eye_color != "matching" else "深浅通透、宝石感十足的对应瞳色（带中心小瞳孔与1~2颗清晰小白点高光）"
        header = (
            "请将参考图中的角色完整重绘为1:1正方形纯白背景（#FFFFFF）的日式粗颗粒干粉笔/蜡笔涂鸦萌系Q版胸像，彻底去除原图平滑数码画风、写实光影与背景，但严格保留角色发色发型、瞳色、头饰/耳角/眼镜、标志性服装与小道具特征。"
            if mode == "img2chibi"
            else "纯白背景（#FFFFFF），1:1正方形日式粗颗粒干粉笔/蜡笔涂鸦萌系Q版胸像。"
        )
        return (
            f"{header}\n"
            "笔触与蜡笔质感：全程使用粗糙多孔、带强烈飞白颗粒感的干粉笔/粗油画棒笔刷；深炭黑（#1E1B1A）粗粝不规则手绘线稿，外圈飘逸发梢与底部大量保留无黑边纯色蜡笔飞白笔触；高饱和高对比度随性涂鸦铺色，深色衣物/蝴蝶结透出大片粗糙白纸颗粒，边缘带俏皮涂色溢边；严禁工整细彩铅线、严禁平滑空气刷渐变、严禁3D立体光影与均匀平涂。\n"
            "头身与悬浮构图：精致灵动的2.5~3头身萌系日系Q版胸像（微歪精致小脸、蓬松硕大凌乱发量、纤细脖颈与灵动小手）；居中悬浮构图占画面约85%，四周保留纯白留白，底部以粗犷斜向蜡笔涂鸦笔触自然收尾。\n"
            f"五官与锯齿高光：大而闪亮的萌系大眼配粗颗粒蜡笔微翘上睫毛与细双眼皮线，{eye_txt}；脸中央点一颗极小巧清晰的黑色点状鼻（.）；双颊眼下3~4笔随性珊瑚粉蜡笔斜线或M形涂鸦腮红；刘海与头顶直接叠画醒目粗犷的不透明白色蜡笔W/M/N锯齿涂鸦高光（若为白发/浅发则用粗笔触淡紫或浅灰蜡笔斜涂阴影）。\n"
            f"角色与表情：{subject}{outfit_txt}{prop_txt}；表情与动作：{preset['desc_zh']}{pose_txt}。\n"
            "不要复杂背景，不要彩铅风，不要光滑渐变，不要厚涂3D，不要文字水印。"
        )

    eye_txt = f"上下两段平涂（上深下浅）的{eye_color}瞳色" if eye_color and eye_color != "matching" else "上下两段平涂（上深下浅）的对应瞳色"
    header = (
        "请将参考图中的角色完整重绘为1:1正方形纯白背景（#FFFFFF）的日式软萌粗线条平涂Q版胸像头像（PuniChibi风格），彻底去除原图画风、写实光影和背景，但严格保留角色发色发型、瞳色、头饰/耳角/眼镜与标志性服装特征。"
        if mode == "img2chibi"
        else "纯白背景（#FFFFFF），1:1正方形日式软萌粗线条平涂Q版胸像头像（PuniChibi贴纸风格）。"
    )
    return (
        f"{header}\n"
        "线条与平涂质感：极粗、厚重、边缘带轻微手绘锯齿颗粒与马克笔质感的深暖棕黑色（#362B28）外轮廓粗描边，内部细节使用稍细的同色线条；纯平涂色块，柔和奶油马卡龙粉彩色调，哑光纸感；仅在颈部和后发内侧有极简平涂暗面，严禁厚涂、严禁空气刷软渐变、严禁3D光影和油腻高光。\n"
        "头身与构图：超Q弹2头身软萌大头比例，圆润麻薯脸颊，极细小脖子和窄肩，小巧肉嘟嘟圆润小手靠近脸颊或胸前；画面居中饱满，人物占画面约90%，底部自然裁切至胸口。\n"
        f"五官与云朵高光：大圆Q版眼睛配粗深色上眼线与极细双眼皮短线，{eye_txt}；完全省略鼻子；眼下双颊各有2~3道干净利落的斜向粉红短斜线腮红（//）；蓬松粗大圆润的头发顶部点缀2~3块无描边、扁平的云朵/泡泡状浅色平涂高光色块。\n"
        f"角色与表情：{subject}{outfit_txt}{prop_txt}；表情与动作：{preset['desc_zh']}{pose_txt}。\n"
        "不要复杂背景，不要渐变阴影，不要细光滑矢量线稿，不要鼻子，不要写实五官，不要文字水印。"
    )


def build_midjourney_prompt(
    subject: str,
    eye_color: str = "matching",
    expression: str = "smile",
    pose: str | None = None,
    outfit: str | None = None,
    prop: str | None = None,
    style: str = "puni",
) -> str:
    preset = _get_preset(style, expression)
    pose_txt = pose or preset["pose_en"]
    outfit_txt = f", wearing {outfit}" if outfit else ""
    prop_txt = f", holding {prop}" if prop else ""

    if style == "crayon":
        eye_txt = f"large sparkling jewel-like multi-tone {eye_color} moe anime eyes with crisp white catchlights" if eye_color and eye_color != "matching" else "large sparkling jewel-like multi-tone moe anime eyes with crisp white catchlights"
        return (
            f"rough dry chalk and chunky oil pastel 2D moe anime chibi bust-up doodle portrait of {subject}{outfit_txt}{prop_txt}, {pose_txt}, {preset['eyes_en']}, {preset['mouth_en']}, "
            f"dainty 2.5-head moe anime chibi proportions with small gently tapered face and lush messy hair volume, "
            f"thick uneven crumbly porous charcoal-black crayon sketch outlines with unoutlined raw colored crayon strokes on outer hair tips, "
            f"vivid high-contrast messy oil pastel scribble coloring with coarse white paper speckles peeking through black areas and playful color overshoot past outlines, "
            f"bold chunky opaque white chalk zig-zag W-shaped scribble hair highlights on bangs, {eye_txt}, tiny single dot nose, "
            f"raw coral-pink crayon diagonal slash blush, floating bust-up vignette tapering off naturally with rough diagonal crayon strokes and clean white margin on all four sides, "
            f"pure solid white background, Japanese raw crayon doodle illustration "
            f"--niji 6 --ar 1:1 --stylize 150 --no realistic, 3d, colored pencil, fine pencil lineart, neat shading, smooth vector lineart, airbrush, soft gradient, glossy, flat cel fill, complex background, text"
        )

    eye_txt = f"simple two-tone flat {eye_color} chibi eyes" if eye_color and eye_color != "matching" else "simple two-tone flat chibi eyes"
    return (
        f"cute 2D chibi anime bust-up icon portrait of {subject}{outfit_txt}{prop_txt}, {pose_txt}, {preset['eyes_en']}, {preset['mouth_en']}, "
        f"super-deformed squishy 2-head mochi proportions, very thick chunky slightly jagged hand-drawn dark brown marker outer outline, "
        f"flat matte cel coloring, soft milky pastel palette, flat unoutlined cloud-shaped hair highlight blobs on upper bangs, "
        f"{eye_txt}, no nose, three diagonal pink slash blush marks on cheeks, centered tight square composition cropped at chest, "
        f"pure solid white background, Japanese doujin sticker illustration "
        f"--niji 6 --ar 1:1 --stylize 120 --no realistic, 3d, gradient shading, thin lineart, nose, glossy, complex background, text"
    )


def build_sdxl_prompt(
    subject: str,
    eye_color: str = "",
    expression: str = "smile",
    pose: str | None = None,
    outfit: str | None = None,
    prop: str | None = None,
    style: str = "puni",
) -> dict[str, str]:
    preset = _get_preset(style, expression)
    pose_txt = pose or preset["pose_en"]
    eye_tag = f"{eye_color} eyes, " if eye_color and eye_color != "matching" else ""
    outfit_tag = f", {outfit}" if outfit else ""
    prop_tag = f", holding {prop}" if prop else ""

    if style == "crayon":
        positive = (
            "chibi, solo, upper body, bust up, portrait, simple background, white background, "
            "(rough chalk brush:1.35), (oil pastel:1.35), (chunky dry crayon:1.4), (crumbly porous black outline:1.3), unoutlined hair tips, raw hand-drawn doodle, loose energetic sketch lines, "
            "vivid high-contrast colors, messy crayon scribble coloring, coarse white paper speckles, playful color overshoot, "
            f"bold opaque white zig-zag hair highlights, scribbled hair highlights, lush messy windswept hair, dainty moe chibi face, {eye_tag}large sparkling jewel-like eyes, tiny dot nose, raw coral-pink crayon blush strokes, "
            f"{subject}{outfit_tag}{prop_tag}, {pose_txt}, {preset['mouth_en']}, "
            "floating bust vignette, white margin around edges, rough diagonal crayon bottom edge, clean pure white background"
        )
        negative = (
            "realistic, photorealistic, 3d, cgi, semi-realistic, colored pencil, graphite pencil, fine crosshatching, neat coloring, delicate thin lineart, smooth digital art, clean vector lineart, airbrush, soft smooth shading, smooth gradient, glossy, shiny, specular highlight, rim lighting, bloom, "
            "flat solid vector fill, pixel art, monochrome, greyscale, squat 2-head baby proportions, adult proportions, full body, "
            "detailed background, patterned background, beige paper background, gradient background, text, signature, watermark, border, frame"
        )
        return {"positive": positive, "negative": negative}

    positive = (
        "chibi, solo, upper body, bust up, portrait, simple background, white background, "
        "(thick outline:1.35), (bold dark brown lineart:1.25), slightly rough marker outline, sticker style, flat color, flat cel shading, matte finish, pastel color palette, "
        f"2-head chibi, round mochi cheeks, no nose, {eye_tag}simple two-tone eyes, thick upper eyelashes, diagonal blush lines, blush stickers, "
        f"fluffy chunky hair, cloud-shaped hair highlights, flat hair highlights, {subject}{outfit_tag}{prop_tag}, {pose_txt}, {preset['mouth_en']}, "
        "centered composition, cropped torso, icon, avatar, clean pure white background"
    )
    negative = (
        "realistic, photorealistic, 3d, cgi, semi-realistic, painterly, watercolor, airbrush, soft shading, gradient shading, glossy, shiny, specular highlight, rim lighting, "
        "thin lineart, clean vector lineart, lineless, sketch, monochrome, nose, realistic lips, detailed jewel eyes, slender fingers, adult proportions, full body, "
        "detailed background, patterned background, gradient background, text, signature, watermark, border, frame"
    )
    return {"positive": positive, "negative": negative}


def encode_image(path: Path) -> tuple[str, str]:
    mime, _ = mimetypes.guess_type(str(path))
    if not mime:
        suffix = path.suffix.lower()
        mime = {
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".webp": "image/webp",
        }.get(suffix, "image/jpeg")
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return mime, data


def generate_nanobanana(
    prompt: str,
    output_path: Path,
    model: str,
    api_key: str,
    base_url: str,
    input_image: Path | None,
    style_ref: Path | None,
    style: str = "puni",
) -> Path:
    parts: list[dict[str, Any]] = []
    if style_ref:
        mime, b64 = encode_image(style_ref)
        role_text = STYLE_CONFIGS[style]["style_ref_role"]
        parts.append({"text": role_text})
        parts.append({"inline_data": {"mime_type": mime, "data": b64}})
    if input_image:
        mime, b64 = encode_image(input_image)
        parts.append({"text": "[CHARACTER REFERENCE IMAGE — preserve ONLY this subject's recognizable identity, hair, eye color, headwear/accessories, and upper-body outfit. Discard its art style and background.]"})
        parts.append({"inline_data": {"mime_type": mime, "data": b64}})
    parts.append({"text": prompt})

    payload: dict[str, Any] = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
            "imageConfig": {"aspectRatio": "1:1"},
        },
    }

    url = f"{base_url.rstrip('/')}/v1beta/models/{model}:generateContent"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_text = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Gemini/Nano Banana API error ({e.code}): {err_text}") from e

    candidates = body.get("candidates") or []
    for cand in candidates:
        for part in (cand.get("content") or {}).get("parts") or []:
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                img_bytes = base64.b64decode(inline["data"])
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_bytes(img_bytes)
                return output_path

    raise RuntimeError(f"No image returned by model {model}. Response keys: {list(body.keys())}")


def _build_multipart(fields: dict[str, str], files: list[tuple[str, Path]]) -> tuple[bytes, str]:
    boundary = f"----PuniChibiBoundary{uuid.uuid4().hex}"
    chunks: list[bytes] = []
    for name, val in fields.items():
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode())
        chunks.append(val.encode("utf-8"))
        chunks.append(b"\r\n")
    for field_name, fpath in files:
        mime, _ = mimetypes.guess_type(str(fpath))
        mime = mime or "image/jpeg"
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(
            f'Content-Disposition: form-data; name="{field_name}"; filename="{fpath.name}"\r\n'.encode()
        )
        chunks.append(f"Content-Type: {mime}\r\n\r\n".encode())
        chunks.append(fpath.read_bytes())
        chunks.append(b"\r\n")
    chunks.append(f"--{boundary}--\r\n".encode())
    return b"".join(chunks), f"multipart/form-data; boundary={boundary}"


def generate_openai(
    prompt: str,
    output_path: Path,
    model: str,
    api_key: str,
    base_url: str,
    input_image: Path | None,
    style_ref: Path | None,
) -> Path:
    ref_files: list[tuple[str, Path]] = []
    if input_image:
        ref_files.append(("image[]", input_image))
    if style_ref:
        ref_files.append(("image[]", style_ref))

    if ref_files:
        url = f"{base_url.rstrip('/')}/images/edits"
        body_bytes, content_type = _build_multipart(
            fields={"model": model, "prompt": prompt, "size": "1024x1024"},
            files=ref_files,
        )
    else:
        url = f"{base_url.rstrip('/')}/images/generations"
        body_bytes = json.dumps(
            {"model": model, "prompt": prompt, "size": "1024x1024"}
        ).encode("utf-8")
        content_type = "application/json"

    req = urllib.request.Request(
        url,
        data=body_bytes,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": content_type,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_text = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"OpenAI-compatible API error ({e.code}): {err_text}") from e

    first = (data.get("data") or [{}])[0]
    if first.get("b64_json"):
        img_bytes = base64.b64decode(first["b64_json"])
    elif first.get("url"):
        with urllib.request.urlopen(first["url"], timeout=60) as img_resp:
            img_bytes = img_resp.read()
    else:
        raise RuntimeError(f"No image returned by OpenAI API. Response: {data}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(img_bytes)
    return output_path


def add_common_prompt_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--style",
        default="puni",
        choices=list(STYLE_CONFIGS.keys()),
        help="Chibi art style: 'puni' (default chunky flat-cel) or 'crayon' (dry crayon / oil-pastel doodle)",
    )
    parser.add_argument("--subject", required=True, help="Character description or identity checklist")
    parser.add_argument("--eye-color", default="matching", help="Eye/iris color (e.g. 'sky blue', 'lavender purple', 'warm brown')")
    parser.add_argument("--hair-highlight", default=None, help="Custom hair highlight description (defaults per style)")
    parser.add_argument(
        "--expression",
        default="smile",
        choices=list(EXPRESSION_PRESETS_PUNI.keys()),
        help="Expression preset (sleepy, wave, smile, wink, shy, calm)",
    )
    parser.add_argument("--pose", default=None, help="Custom hand pose override")
    parser.add_argument("--outfit", default=None, help="Simplified chest-up outfit description")
    parser.add_argument("--prop", default=None, help="Optional small handheld prop (especially great for --style crayon)")


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="puni-chibi",
        description="PuniChibi universal multi-style prompt compiler and image generation CLI.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # Subcommand 1: prompt
    p_prompt = sub.add_parser("prompt", help="Compile model-optimized prompts without calling APIs")
    add_common_prompt_args(p_prompt)
    p_prompt.add_argument(
        "--mode",
        default="txt2chibi",
        choices=["txt2chibi", "img2chibi"],
        help="Generation mode: text-to-chibi or image-to-chibi",
    )
    p_prompt.add_argument(
        "--target",
        default="nanobanana",
        choices=["nanobanana", "gpt", "dreamina", "midjourney", "sdxl", "all"],
        help="Target model adapter",
    )
    p_prompt.add_argument("--with-style-ref", action="store_true", help="Include style-sheet reference instruction in prompt")

    # Subcommand 2: generate
    p_gen = sub.add_parser("generate", help="Generate a chibi image via Nano Banana (Gemini) or OpenAI-compatible API")
    add_common_prompt_args(p_gen)
    p_gen.add_argument("--input", type=Path, default=None, help="Optional character reference image path for Image-to-Chibi mode")
    p_gen.add_argument("--output", "-o", type=Path, default=Path("punichibi_output.png"), help="Output image path")
    p_gen.add_argument(
        "--backend",
        default="nanobanana",
        choices=["nanobanana", "openai"],
        help="Image generation backend (default: nanobanana)",
    )
    p_gen.add_argument("--model", default=None, help="Override model ID (default: gemini-2.5-flash-image or gpt-image-1)")
    p_gen.add_argument("--base-url", default=None, help="Override API base URL for proxies/gateways")
    p_gen.add_argument(
        "--style-ref",
        type=Path,
        default=None,
        help="Style reference image path (defaults automatically to the chosen style's bundled anchor sheet)",
    )
    p_gen.add_argument("--no-style-ref", action="store_true", help="Disable attaching style reference image (prompt-only style)")
    p_gen.add_argument("--dry-run", action="store_true", help="Print compiled prompt and payload summary without making API calls")

    args = parser.parse_args()

    if args.command == "prompt":
        targets = ["nanobanana", "gpt", "dreamina", "midjourney", "sdxl"] if args.target == "all" else [args.target]
        for idx, t in enumerate(targets):
            if idx > 0:
                print("\n" + "=" * 72 + "\n")
            if len(targets) > 1:
                print(f"### [{t.upper()} · style={args.style}]\n")
            if t == "nanobanana":
                print(
                    build_nanobanana_prompt(
                        args.subject, args.eye_color, args.hair_highlight, args.expression, args.pose, args.outfit, args.prop, args.mode, args.with_style_ref, args.style
                    )
                )
            elif t == "gpt":
                print(
                    build_gpt_prompt(
                        args.subject, args.eye_color, args.hair_highlight, args.expression, args.pose, args.outfit, args.prop, args.mode, args.with_style_ref, args.style
                    )
                )
            elif t == "dreamina":
                print(build_dreamina_prompt(args.subject, args.eye_color, args.expression, args.pose, args.outfit, args.prop, args.mode, args.style))
            elif t == "midjourney":
                print(build_midjourney_prompt(args.subject, args.eye_color, args.expression, args.pose, args.outfit, args.prop, args.style))
            elif t == "sdxl":
                sd = build_sdxl_prompt(args.subject, args.eye_color, args.expression, args.pose, args.outfit, args.prop, args.style)
                print("Positive:\n" + sd["positive"] + "\n\nNegative:\n" + sd["negative"])
        return 0

    # command == "generate"
    mode = "img2chibi" if args.input else "txt2chibi"
    if args.input and not args.input.exists():
        print(f"Error: input image not found: {args.input}", file=sys.stderr)
        return 1

    default_sheet: Path = STYLE_CONFIGS[args.style]["style_sheet"]
    style_ref: Path | None = None if args.no_style_ref else (args.style_ref or default_sheet)
    if style_ref and not style_ref.exists():
        print(f"Warning: style reference not found at {style_ref}; continuing prompt-only.", file=sys.stderr)
        style_ref = None

    if args.backend == "nanobanana":
        model = args.model or os.environ.get("PUNICHIBI_GEMINI_MODEL", "gemini-2.5-flash-image")
        base_url = args.base_url or os.environ.get("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com")
        prompt = build_nanobanana_prompt(
            args.subject, args.eye_color, args.hair_highlight, args.expression, args.pose, args.outfit, args.prop, mode, bool(style_ref), args.style
        )
    else:
        model = args.model or os.environ.get("PUNICHIBI_OPENAI_MODEL", "gpt-image-1")
        base_url = args.base_url or os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        prompt = build_gpt_prompt(
            args.subject, args.eye_color, args.hair_highlight, args.expression, args.pose, args.outfit, args.prop, mode, bool(style_ref), args.style
        )

    if args.dry_run:
        summary = {
            "style": args.style,
            "backend": args.backend,
            "model": model,
            "base_url": base_url,
            "mode": mode,
            "input_image": str(args.input) if args.input else None,
            "style_ref": str(style_ref) if style_ref else None,
            "output": str(args.output),
            "prompt": prompt,
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    if args.backend == "nanobanana":
        api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not api_key:
            print("Error: GEMINI_API_KEY (or GOOGLE_API_KEY) is not set. Use --dry-run or `prompt` subcommand instead.", file=sys.stderr)
            return 2
        saved = generate_nanobanana(prompt, args.output, model, api_key, base_url, args.input, style_ref, args.style)
    else:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            print("Error: OPENAI_API_KEY is not set. Use --dry-run or `prompt` subcommand instead.", file=sys.stderr)
            return 2
        saved = generate_openai(prompt, args.output, model, api_key, base_url, args.input, style_ref)

    print(f"Saved {STYLE_CONFIGS[args.style]['name_en']} image to: {saved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
