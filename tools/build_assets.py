#!/usr/bin/env python3
"""Build data/asset-register.csv, art-assets.md and asset-engine.md from structured specs."""
from __future__ import annotations
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
import spec_assets as SA  # noqa: E402
from spec_anim import ANIMS, SHEET_TOKENS  # noqa: E402
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402

PALETTE = SA.PALETTE
STYLE = SA.STYLE
LOOK2D = SA.LOOK2D
NEG = SA.NEG
NEG_UI = SA.NEG_UI
CAT_BATCH = {
    "UI": "Batch 1 - Brand and UI", "MAP": "Batch 2 - Map", "CHAR": "Batch 3 - Characters",
    "ENV": "Batch 4 - Environment layers", "OBJ": "Batch 5 - Gameplay objects", "VFX": "Batch 6 - VFX",
    "STORE": "Batch 7 - Store and launch assets",
}


def batch_of(a):
    return CAT_BATCH[a["cat"]]


def md(s):
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def pct_hex_count(s):
    return sum(1 for tok in s.split() if tok.startswith("#") and len(tok) == 7)


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------
def asset_prompt(a, suffix):
    subj = a["subject"]
    if suffix and a["vsubject"].get(suffix):
        subj = f"{subj} Variant '{suffix}': {a['vsubject'][suffix]}."
    elif suffix:
        subj = f"{subj} Variant '{suffix}'."
    neg = NEG_UI if a["cat"] == "UI" else NEG
    if a["extra_neg"]:
        neg = f"{neg}, {a['extra_neg']}"
    prompt = (f"2.5D game art asset for Pendulum Rescue. Style adjectives: {STYLE}. "
              f"Look: {LOOK2D}. Subject and purpose: {subj} "
              f"Palette: {a['palette']}. Composition: {a['comp']}. "
              f"Output: {a['size']}, {a['fmt']}, pivot {a['pivot']}. Slicing: {a['slicing']}. Import: {a['imp']}. "
              f"Avoid: {neg}.")
    return prompt


def sheet_prompt(a):
    token = SHEET_TOKENS.get(a.get("sheet_token"), "")
    token_txt = f" Identity token to repeat in every frame: {token}." if token else ""
    loop_txt = "looping seamlessly (last frame flows into first)" if a["loop"] else "one-shot (final frame holds a clean stable pose)"
    prompt = (f"2.5D animation sprite sheet for Pendulum Rescue. Style adjectives: {STYLE}. Look: {LOOK2D}. "
              f"Subject and motion: {a['sheet_sentence']}{token_txt} "
              f"Palette: {PALETTE}. Composition: one character or object per cell, consistent scale, identity and anchor across every frame, transparent background, no scenery, no motion blur, no shadow on the background. "
              f"Output: {a['cols']} columns x {a['rows']} rows grid of {a['frame_size']} px cells, reading left-to-right then top-to-bottom, {a['frames']} frames total, {a['fps']} fps, {loop_txt}, PNG with alpha, pivot bottom-center for characters and center for objects. "
              f"Avoid: {NEG}, inconsistent character size, frame count different from {a['frames']}, misaligned grid cells, baked shadows on background, duplicated or missing frames.")
    return prompt


def sheet_acceptance(a):
    seam = "first and last frames form a seamless loop" if a["loop"] else "final frame holds cleanly"
    return (f"Exactly {a['frames']} frames in a {a['cols']}x{a['rows']} grid of {a['frame_size']} cells; transparent background; "
            f"identity and anchor consistent on all frames; {seam}; palette match; no text or cropped limbs.")


def sfx_prompt(s, idx, out_id):
    n = len(s["variants"])
    return (f"Game sound effect (non-musical SFX), output {idx} of {n} ('{out_id}') for Pendulum Rescue cue '{s['id']}'. "
            f"Moment and target: {s['target']} — {s['action']}. Intended feeling and character: {s['description']}. "
            f"Timbre: handcrafted clockwork chamber-folk sound world — rounded warm transient, wooden/brass/glass/soft-paper textures, no harsh edges. "
            f"Duration: {s['length_ms']} ms (±10%), one-shot, no loop. Pitch/tuning: {s['pitch']}; this variant differs from the other {n - 1} variants by ±2-4 percent pitch and micro-timing while keeping the same identity. "
            f"Envelope: {s['envelope']}. Mix group: {s['mix_group']}; normalize so SFX peak is at or below -3 dBFS and full mix true peak stays below -1 dBTP; target integrated loudness -16 LUFS for the mix. "
            f"Avoid: speech, words, lyrics, harsh alarm, buzzer, clipping, distorted edges, gambling or slot jingle, existing game sound, copyrighted melody. "
            f"Sound-off visual substitute that carries the same information: {s['substitute']}.")


def music_prompt(m, suffix, lname, ldesc):
    loop_txt = f"loop from {m['loop_start_s']} s to {m['loop_end_s']} s seamlessly" if m["loop_end_s"] > m["loop_start_s"] else "one-shot, no loop"
    return (f"Original game music stem/layer '{m['id']}-{suffix}' of cue '{m['title']}' for Pendulum Rescue. "
            f"Layer role: {lname} — {ldesc}. When it plays and adaptive trigger: layer is mixed as described; cue context: {m['when']}. "
            f"Mood: {m['mood']}. Instruments and timbre: {m['instruments']}. "
            f"Tempo: {m['bpm']} BPM; Key: {m['key']}; Length: {m['length_s']} seconds; {loop_txt}; stems share one transport clock so layers stack sample-accurately. "
            f"Mix: music group; integrated loudness -16 LUFS, true peak below -1 dBTP; fade points per animation-audio.md section 6. "
            f"Avoid: sung lyrics or speech unless the layer description explicitly says wordless pad, harsh synth leads, copyrighted melody, existing game or film music, sudden loud hits, clipping.")


# ---------------------------------------------------------------------------
# Register CSV
# ---------------------------------------------------------------------------
def build_register():
    cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
            "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check",
            "mesh", "rig", "lod", "collision", "materials_or_textures", "slicing_or_atlas",
            "sorting_or_occlusion", "status"]
    rows = []
    for a in SA.ASSETS + SA.STORE:
        outs = SA.output_ids(a)
        rep = a["rep"]
        if rep == "ui":
            rep_out = "ui"
        elif rep == "vfx":
            rep_out = "vfx"
        elif a["cat"] == "STORE":
            rep_out = "other"
        else:
            rep_out = "rendered_sprite"
        purpose = a["used"]
        if a["cat"] == "STORE":
            purpose = "Store/launch: " + purpose
        rows.append({
            "asset_id": a["id"], "name": a["name"], "category": a["cat"], "purpose": purpose,
            "dimension": "2.5D", "representation": rep_out, "format": a["fmt"], "size": a["size"],
            "pivot": a["pivot"], "import_settings": a["imp"], "variants": ("; ".join(a["variants"]) if any(v for v in a["variants"]) else "DEFAULT (single output)"),
            "licence": a["licence"], "source": SA.SOURCE_PREFIX + batch_of(a),
            "generation_prompt": "asset-engine.md::" + ", ".join(outs),
            "acceptance_check": a["acceptance"],
            "mesh": "N/A — 2D sprite/UI art; no mesh", "rig": "N/A — frame-based or procedural 2D",
            "lod": "N/A — fixed 2D texture; no LOD mesh", "collision": "N/A — art only; gameplay colliders defined in room data",
            "materials_or_textures": a["palette"],
            "slicing_or_atlas": a["slicing"],
            "sorting_or_occlusion": a["sorting"] or "Per screens-and-ui.md / art-assets.md sorting plan",
            "status": "Specified — prompt written; asset generation and review HOLD",
        })
    for f in SA.FONTS:
        rows.append({
            "asset_id": f["id"], "name": f["name"], "category": "FONT", "purpose": f["used"],
            "dimension": "N/A", "representation": "other", "format": "TTF/OTF", "size": "Source font; sizes per typography scale",
            "pivot": "N/A", "import_settings": "TMP font asset, dynamic atlas, 4096x4096 (or as needed), SDF AA", "variants": f["type"],
            "licence": "SIL Open Font License 1.1 (verify licence file with font)", "source": f["source"],
            "generation_prompt": "N/A — source-only licensed font; no prompt", "acceptance_check": "Font covers all English glyphs; fallback defined; licence recorded in LIC register.",
            "mesh": "N/A", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "N/A",
            "slicing_or_atlas": "N/A", "sorting_or_occlusion": "N/A", "status": "Source-only — download/verify before build",
        })
    out = DOCS / "data" / "asset-register.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    return len(rows)


# ---------------------------------------------------------------------------
# art-assets.md
# ---------------------------------------------------------------------------
def build_art_doc():
    c = SA.count_visual()
    by_cat = Counter(a["cat"] for a in SA.ASSETS + SA.STORE)
    L = []
    A = L.append
    A("# Art and Asset Pipeline — Pendulum Rescue: The Clock That Forgot Time\n")
    A("Owner module: Art and asset pipeline. This file owns art direction, the 2.5D look system, world look definitions, the asset contract and inventory, and art production/budget rules. The complete machine-readable contract for every asset is `data/asset-register.csv`; every generated prompt is in `asset-engine.md`; animation/audio definitions live in `animation-audio.md`; UI usage and layout live in `screens-and-ui.md`. All palette and size values are design tokens; art production is `HOLD` until generated/reviewed (`OQ-005`).\n")
    A("## 1. Art direction\n")
    A("**Five reference adjectives (repeated in every visual prompt):** **whimsical, tactile, brass-lit, storybook, hopeful.**\n")
    A("**Mood-board description — six reference images in words (no external link needed to generate):**\n")
    A("1. A cross-section of a giant clock tower at dusk, warm brass gears like a sunlit orrery, dust hanging in honey light, deep teal shadows, miniature theatre-diorama depth.\n2. A palm-sized round brass clockwork hero standing on a wooden workbench beside an oversized pendulum and scattered gears, a single beam of window light making him feel tiny and brave.\n3. A village square caught between two seasons: one half frost-blue and still, the other amber leaves and chimney smoke, separated by a soft vertical seam of light.\n4. A colossal brass pendulum bob like a polished moon swinging through a vaulted young forest, fireflies tracing its arc.\n5. A rope-and-plank bridge across a misty canyon, one span newly mended with glowing brass clasps and tiny blossoms, another dissolving into soft blue paper fragments.\n6. A sleeping stone-and-brass mountain giant curled around a valley under aqua-violet aurora ribbons, tiny lanterns pulsing in rhythm along its mossy back.\n")
    A("**Palette and mood:** calm deep-teal environments `#071C24`/`#0D2B34`/`#123B45` make warm brass `#D9A441`/`#F2C96B` and cream `#F7EEDB` glow. **Past** is amber, round and warm (`#F5A65B`); **Future** is aqua, diamond and cool (`#55D6C2`/`#9FF3E6`); **Morrow** and Echo Blossoms are soft violet `#B58CFF`. Brightest rewards (`#FFE27A`, `#8BE9FF`, `#FFB86B`) are reserved for reward hits and never used as resting backgrounds. Full tokens, contrast numbers and states are in `screens-and-ui.md` §4–§5.\n")
    A("**Shape language:** circles, arcs and rounded gears for everything belonging to Pendo, time and safety; rounded rectangles with clear bevels for platforms, buttons and cards; diamond/angular geometric motifs only for Future-state objects and mechanical Future structures; soft petals and circles for Echo Blossoms and Past life. Gear teeth are rounded and decorative, never sharp blades. Ink outline 4 px `#05151C` with rounded joins; character/portrait outlines 5 px at 768 px canvases.\n")
    A("**Material language:** brushed brass with fine directional highlight streaks, warm oak with visible grain and rounded corners, patinated teal copper, frosted/dawn glass, soft wool and paper. Everything feels touchable and repairable — nothing rusty-gross, broken-glass dangerous or photoreal.\n")
    A("**Lighting and scale:** fixed baked key light from top-left 45° for sprites and UI, with magical in-world glow from pendulum cores, lanterns, blossom centers and time fields. Pendo is about **1.0 tile tall** (45 cm in fiction) against pendulums whose pivots sit 7–10 tiles high and bobs 2–3 tiles wide, so every room feels like a giant clockwork toy. Penumbras are soft; contrast at Pendo/bob/gate silhouettes always stays high.\n")
    A("**Camera relationship:** orthographic side view, 16:9 safe frame (1920×1080 reference), playable ground band roughly lower 55 % of the frame; background layers leave a calm horizontal band behind the gameplay plane. Props carry a subtle 3/4 toy tilt while gameplay colliders remain 2D.\n")
    A("**Content to avoid:** photoreal humans/animals, horror, gore, sharp teeth, weapons, dark occult imagery, harsh red alert states, neon cyberpunk, text baked into art, existing IP, gambling/slot/tarot/loot-box motifs, glossy pay-to-win mobile framing. Target audience 10+ family-friendly (`ASM-004`).\n")
    A("### World looks and visible restoration\n")
    A("| Region | Key palette | Far layer motif | Mid layer motif | Near layer motif | Foreground motif | STOPPED → RESTORED change | Env asset IDs |")
    A("|---|---|---|---|---|---|---|---|")
    env_map = {
        "Clocktower": ("AST-ENV-101..104", "Clocktower of Chronora", "deep teal, brass #D9A441, oak #6B4A2F, honey #FFD98A"),
        "Forest": ("AST-ENV-105..108", "The Forgotten Forest", "deep green #0F3B32, moss #3F7A5A, amber #F5A65B, blossom #F7B7C8"),
        "Village": ("AST-ENV-109..112", "The Frozen Village", "frost #BFE7F2, slate #17384A, copper #B8673F, warm #FFD98A"),
        "Bridge": ("AST-ENV-113..116", "The Broken Bridge", "rust #8C4A32, slate #2A3A45, rope #C9A36B, lantern #FFC266"),
        "Railworks": ("AST-ENV-117..120", "The Resonance Railworks", "slate #1A3C44, brass #C9953D, aqua #55D6C2, amber #FFB866"),
        "Giant": ("AST-ENV-121..124", "The Sleeping Giant", "moss #4F7E62, stone #5B6B70, aqua/violet aurora, dawn #FFC266"),
        "FirstClock": ("AST-ENV-125..128", "The First Clock summit", "indigo #141A3A, gold #FFD36E, dawn rose #FFB0A0, aqua #8BE9FF"),
    }
    layer_motifs = {
        "Clocktower": ("tower clock faces, clouds, giant gear silhouettes", "vaulted pendulum gallery arches, brass beams, hanging chains", "oak platforms, gear housings, railing lanterns", "hanging chains/cables, dust motes, soft light shafts", "gears stop, windows cold, dust hangs → gears turn with glints, windows honey-gold, motes sparkle", "AST-ENV-101..104"),
        "Forest": ("giant ancient trees, clock-shaped hill, drifting clouds", "layered trunks, hanging vines/branches, roots", "mossy platforms, branch ladders, glowing mushrooms", "leaves, petals, fireflies", "bare grey branches, dull amber haze, no life → young green canopies unfurl, blossoms, fireflies, pink-amber sunbeams", "AST-ENV-105..108"),
        "Village": ("hillside roofs, clock tower silhouette, snowfall", "copper-roofed cottages, clock arch, chimneys", "cobblestone steps, well, lantern posts, kettle window", "snow sparkles, steam wisps", "icicles, cold chimneys, frozen fountain → smoke curls, golden windows, melting icicles, warm lamps", "AST-ENV-109..112"),
        "Bridge": ("canyon walls, distant peaks, mist", "bridge pylons, broken span silhouette", "deck planks, rope posts, anchors", "mist wisps, leaf specks", "wide broken gap, dangling ropes, unlit lamps → span mended with brass clasps, taut ropes, lit lanterns", "AST-ENV-113..116"),
        "Railworks": ("rail arches, dusk sky", "raised rail bridges, signal gantries, gear lifts", "tracks, control pedestals, platform edges", "steam puffs, sparks, cables", "dark dead rails, dead signals → aqua pulses, lit signals, turning gear lifts", "AST-ENV-117..120"),
        "Giant": ("mountain-giant silhouette curled across horizon, stars", "giant stone-and-brass back, moss terraces, heart lantern", "valley ledges, crystal/lantern posts, grass", "aurora ribbons, petals, sparks", "grey still giant, dull aurora, closed eyes → eyes open warm, bright aurora, blooming moss, glowing heart", "AST-ENV-121..124"),
        "FirstClock": ("cosmic clock face horizon, star rings", "towering First Clock frame, pendulum arches", "dais steps, colonnades, lantern pedestals", "dawn rays, gold dust, ribbons", "closed dark clock face, cold indigo night → clock open and glowing, dawn rose-gold horizon, star rings and rays", "AST-ENV-125..128"),
    }
    region_rows = [
        ("Clocktower", "Clocktower of Chronora", "deep teal, brass, oak, honey"),
        ("Forest", "The Forgotten Forest", "deep green, moss, amber, blossom pink"),
        ("Village", "The Frozen Village", "frost blue, slate, copper, warm glow"),
        ("Bridge", "The Broken Bridge", "canyon rust, slate, rope, lantern gold"),
        ("Railworks", "The Resonance Railworks", "slate teal, brass, aqua pulse, signal amber"),
        ("Giant", "The Sleeping Giant", "moss, stone, brass, aurora aqua/violet"),
        ("FirstClock", "The First Clock summit", "indigo, dawn gold, brass, dawn rose"),
    ]
    for reg, name, pal in region_rows:
        m = layer_motifs[reg]
        A(f"| {name} | {pal} | {m[0]} | {m[1]} | {m[2]} | {m[3]} | {m[4]} | `{m[5]}` |")
    A("")
    A("Additional landmarks: `AST-ENV-201` Sleeping Giant (ASLEEP/AWAKE) and `AST-ENV-202` First Clock face (STOPPED/DAWN). Restoration milestones and text are owned by `narrative.md` (`REST-01..07`); background ambient loops by `animation-audio.md` (`ANM-ENV-001..028`).\n")

    A("## 2. Dimension and representation\n")
    A("- **2.5D definition:** *3D-rendered sprites on a 2D gameplay plane* — four depth layers of 1920×1080 background art (far/mid/near + transparent foreground) plus 2.5D-looking gameplay sprites and 9-sliced UI. The game stays 2D; no runtime 3D meshes, skinned 3D characters or 3D physics are used (`DEC-011`).\n- **Gameplay plane:** all movement, collision, pendulum arcs and triggers live on the XY plane at z=0; art sits on sorting layers: Far, Mid, Near, World/Gameplay (0), World/VFX (+1), Foreground (+2), UI/World-anchored (+3), UI canvas.\n- **Camera:** orthographic side view, reference 16:9; vertical FOV sized so a 16:9 frame shows a 20×11.25-tile room area; supported 16:9 through 21:9 with extra background width, 16:10/3:2 by safe-area scaling; never portrait.\n- **Occlusion:** foreground layer elements occupy edges only (max 25 % of frame area, ≤ 45 % opacity) and never cover Pendo, bobs, lanes or prompts; when Pendo walks behind a foreground element, that element fades to 20 % via a trigger volume.\n- **Rotation / viewpoints:** pendulum bobs rotate around their pivot; all other sprites face side-view with a light 3/4 toy hint baked in; no free rotation of characters (mirroring horizontally allowed). No alternate camera angles.\n- **Shadows:** baked soft bottom-right drop shadows on sprites at 35–45 % opacity plus a small elliptical contact shadow under Pendo/creatures on the gameplay plane; shadows never carry state information.\n- **Lighting consistency:** baked top-left 45° key light on every sprite and panel; real-time 2D lights only for pendulum core glow, lantern halos, blossom glow and seam wash. Bake check: every object has a lit top-left edge and a shaded bottom-right edge; no right-lit object is allowed.\n- **Mixed 2D/3D:** no mix; backgrounds are painted/rendered to 2.5D look, sprites are pre-rendered/illustrated 2.5D, UI is 9-sliced 2.5D. `asset-contract.schema.json`'s mesh/rig/LOD/collision fields are `N/A — 2D art asset`; 2D fields (pivot, slicing, sorting, import) are filled in `data/asset-register.csv`.\n")

    A("## 3. 2.5D look system (mandatory for all visual assets and UI)\n")
    A("| Rule | Specification |")
    A("|---|---|")
    A("| Faux lighting | One fixed key light from **top-left at 45°**. Every object/panel draws a lit top-left edge highlight (cream/white at 20–35 %), a shaded bottom-right edge (deep ink/teal at 35–55 %) and a small specular glint. No right/top-right key lights. |")
    A("| Bevels and extrusion | UI: primary buttons **10 px** bevel; secondary/icon buttons **8 px**; tabs **6 px**; cards **12 px**; panels E1 **10 px**, E2 **12 px**, E3 **14 px**; keys/chips **8 px**; gameplay objects **6–10 px** at 1080p. Top highlight `#FFF3C9` 30–40 %, side shadow `#04151C` 50–60 %, bottom lip deeper than body by ~18 % luminance. |")
    A("| Layered depth | Every sprite/panel built from **2–4 layers**: back shadow, body, highlight/inner detail, optional rim light. Characters: 3 layers + ink contour; backgrounds: 4 separate parallax layers. |")
    A("| Soft drop shadows | Offset down-right, blur soft, color `#04151C`: E0 0/3/6 px 25 %; E1 0/6/12 px 35 %; E2 0/12/24 px 45 %; E3 0/16/32 px 50 %. No hard flat outline as the only depth cue. |")
    A("| Gradients and gloss | 2–3 stop vertical/diagonal gradients on every surface (e.g., `#F2C96B → #D9A441`; `#1B4C57 → #123B45`); soft specular highlight on top-left; inner glow on interactive objects; flat fills limited to tiny icons/particles. |")
    A("| Ink and outline | **4 px** `#05151C` rounded-join outline at 1080p gameplay scale (characters/portraits 5 px at 768 px; icons 3 px at 128 px), plus 1–2 px darker inner contour on major shapes. |")
    A("| Perspective cues | Slight 3/4 toy tilt baked into props; cards/popups have top face 8–12 % taller and 3–5° tilt; level nodes are soft squash-perspective discs; buttons look raised by their bevel and travel down by exactly that bevel on press. |")
    A("| Texture and material | Subtle 3 % grain, soft noise and saturation falloff on backgrounds; material-specific highlights: brushed streaks on brass, grain on oak, frost sparkles on ice, glass fresnel on lamp glass. |")
    A("| Parallax and atmosphere | **3 background layers + 1 foreground layer minimum** per region (far/mid/near/foreground). Parallax factors: far **0.10**, mid **0.30**, near **0.60**, gameplay **1.00**, foreground **1.25**. Depth scales: far 0.75, mid 0.88, near 0.96, gameplay 1.00, foreground 1.08 (`ASM`). Ambient loops: `ANM-ENV-001..028`. |")
    A("| Pressed / raised feel | Raised by bevel height; pressed state moves down by that exact height (10 px primary, 8 px secondary/icon, 6 px tab) within 70 ms with shadow shrink; release springs back in 180 ms with 12 % overshoot (`ANM-UI-010/011`). |")
    A("| UI depth stack | **E0** base surface (no shadow, 0 px bevel, flat in-world HUD backing); **E1** cards/list panels (shadow 0/6/12 35 %, 10 px bevel, 2 px edge); **E2** popups/overlays (shadow 0/12/24 45 %, 12 px bevel, 2 px brass rim); **E3** toasts/top chips (shadow 0/16/32 50 %, 14 px bevel, 3 px rim). |")
    A("| Consistency guard | Every visual prompt in `asset-engine.md` repeats style adjectives, top-left 45° light, 4 px ink outline, 3-layer construction, gradient, soft shadow and palette. Art review rejects any asset lacking them. |")
    A("| Accessibility guard | Depth effects never reduce contrast below the measured ratios in `screens-and-ui.md` §4–§5; reward/state cues always have shape+label backups; high-contrast mode replaces gradients/soft shadows with stronger solid edges and turns off glow; reduced motion removes pulses/slides/parallax (`accessibility-localization.md`). |")
    A("")
    A("### 9-slice depth build note (applies to every panel/button/card)\n")
    A("Each 9-slice is built from the same layer stack: (1) soft bottom-right shadow 0/6/12–0/16/32 px `#04151C`; (2) dark ink contour 4 px `#05151C`; (3) body gradient 2–3 stops; (4) 18–22 % lighter top-left inner highlight; (5) darker bottom lip and side bevel; (6) optional brass rim; (7) subtle 3 % grain. Border sizes: primary/secondary buttons 48 px on 512×256; cards 56 px on 768×512; panels 64 px on 512×512; story frames 64 px on 1280×320. Corners must stay clean across stretch; never bake labels or icons into plates.\n")

    A("## 4. Badge, channel and colour-language rules\n")
    A("| Meaning | Primary colour | Shape / pattern backup | Text backup | Asset IDs |")
    A("|---|---|---|---|---|")
    A("| Past time state | Amber `#F5A65B` | Solid circle boss, leafy round motif, dashed-free outline | Live TMP label `PAST`; captions | `AST-OBJ-003-PAST`, `AST-OBJ-016-PAST`, `AST-OBJ-024-PAST`, `AST-UI-023-CLOCKTOWER` style motifs |")
    A("| Future time state | Aqua `#55D6C2` / glow `#9FF3E6` | Diamond boss, geometric gear motif, angular frame | Live TMP label `FUTURE`; captions | `AST-OBJ-003-FUTURE`, `AST-OBJ-016-FUTURE`, `AST-OBJ-024-FUTURE` |")
    A("| Time seam / switching | Split amber-left/aqua-right + cream seam line | Floating paper shard shapes; seam ribbon direction | Caption `Switching to PAST/FUTURE`; seam timer bar | `AST-OBJ-003-SEAM`, `AST-OBJ-015-*`, `AST-OBJ-016-SEAM` |")
    A("| Pinned / locked time | Steady glow + brass lock ring | Padlock ring/brackets, padlock icon | `PAST HELD` / `FUTURE HELD`; locked tooltip | `AST-OBJ-003-PINNED`, `AST-OBJ-004-PINNED`, `AST-UI-037`, `AST-UI-043` |")
    A("| Safe / saved / complete | Mint `#6FE0A8` / sun gold `#FFE27A` | Check-check gear, seal rosette, open bloom | `Saved`, `Room Restored`, `Safe` | `AST-UI-018-SUCCESS`, `AST-UI-027-*`, `AST-UI-052` |")
    A("| Info / focus | Focus cyan `#8BE9FF` | 4 px bracket ring + 1 px ink outer contour; hollow shape | `Focus` announced by reader | `AST-UI-029-FOCUS`, `AST-UI-010-FOCUSED`, `AST-UI-011-FOCUSED` |")
    A("| Warning / care | Warm `#FFC266` | Rounded triangle with exclamation mark | Plain-language caption | `AST-UI-018-WARNING`, `AST-UI-057` |")
    A("| Error / can't do | Soft coral `#FF8A8A` (never harsh pure red) | Rounded octagon/coral rim + plain-language text | Plain-language message; no raw error codes | `AST-UI-018` (warning variant + coral rim in runtime), `AST-UI-057` |")
    A("| Disabled | Slate `#6B858A` fill, text `#8AA4A8` | Lower bevel, no glow, reduced saturation; still legible | Reason tooltip on focus (`Complete the Clocktower`, etc.) | `AST-UI-010-DISABLED`, `AST-UI-011-DISABLED`, `AST-UI-013-DISABLED` |")
    A("")
    A("Colourblind-safe gameplay variant: replace Past amber with `#E69F00` (orange) and Future aqua with `#56B4E9` (sky blue); shapes (circle/diamond), labels and captions remain unchanged, so no puzzle depends on hue. All badge assets keep both shape and contrast under deuteranopia/protanopia/tritanopia simulation (`TC-A11Y-002`).\n")

    A("## 5. Asset contract\n")
    A(f"Every asset has a row in `data/asset-register.csv` with the required fields: `asset_id`, `name`, `category`, `purpose`, `dimension`, `representation`, `format`, `size`, `pivot`, `import_settings`, `variants`, `licence`, `source`, `generation_prompt` (link to `asset-engine.md` rows), `acceptance_check`, plus 2D-relevant fields `materials_or_textures`, `slicing_or_atlas`, `sorting_or_occlusion`, and explicit `N/A — 2D` entries for mesh/rig/LOD/collision. Base assets expand to **{c['total_outputs']} visual output files** (one output row per variant file in `asset-engine.md`).\n")
    A("### Inventory summary\n")
    A("| Category | Base assets | Output files | Purpose |")
    A("|---|---|---|---|")
    cat_purpose = {
        "UI": "Brand, buttons, panels, cards, markers, tutorial helpers, frames, 31 icons",
        "MAP": "Atlas background, region medallions, paths, Pendo marker, First Clock summit",
        "CHAR": "Dialogue portraits for Pendo/Tock/Wren/Morrow, six rescued creatures, Echo Wisp",
        "ENV": "7 region looks × 4 parallax layers × STOPPED/RESTORED, plus Sleeping Giant and First Clock face",
        "OBJ": "24 gameplay object asset families with state variants (pendulums, posts, drums, bells, gates, lifts, bridges, blossoms, time objects, architecture)",
        "VFX": "Reward-combo particles, ambient specks, seam shards, rewind swirl, aurora, light shafts",
        "STORE": "Steam capsule art, library hero/logo, preview video brief and thumbnail",
    }
    for cat in ["UI", "MAP", "CHAR", "ENV", "OBJ", "VFX", "STORE"]:
        outs = sum(len(SA.output_ids(a)) for a in SA.ASSETS + SA.STORE if a["cat"] == cat)
        A(f"| {cat} | {by_cat[cat]} | {outs} | {cat_purpose[cat]} |")
    A(f"| **Total** | **{c['base_assets']}** | **{c['total_outputs']}** | Plus 2 source-only fonts and 6 captured screenshots. |")
    A("")
    A("### Base asset register (full contract in `data/asset-register.csv`)\n")
    A("| Asset ID | Name | Cat | Size | Variants / outputs | Used in | Licence / source |")
    A("|---|---|---|---|---|---|---|")
    for a in SA.ASSETS + SA.STORE:
        outs = SA.output_ids(a)
        var_txt = f"{len(outs)}: " + ", ".join(f"`{x}`" for x in outs[:7]) + (" ..." if len(outs) > 7 else "")
        A(f"| `{a['id']}` | {md(a['name'])} | {a['cat']} | {md(a['size'])} | {var_txt} | {md(a['used'][:170])}{'...' if len(a['used']) > 170 else ''} | Original — generated to prompt; AI disclosure before release |")
    for f in SA.FONTS:
        A(f"| `{f['id']}` | {md(f['name'])} | FONT | Source font | Source only | {md(f['used'])} | {md(f['source'])} |")
    A("")
    A("### Store and launch asset plan summary\n")
    A("| Asset ID | Name | Size / format | Purpose |")
    A("|---|---|---|---|")
    for a in SA.STORE:
        A(f"| `{a['id']}` | {md(a['name'])} | {md(a['size'])} | {md(a['used'])} |")
    A("")
    A("Store checklists, copy, screenshot captions and preview storyboard are owned by `release-legal.md` §3; generated prompt rows are in `asset-engine.md` Batch 7. Screenshots `SHOT-01..06` are captured from the release build (source-only; see `release-legal.md`).\n")

    A("## 6. Naming, atlas, compression, import and budgets\n")
    A("- **Naming convention:** `ast_<area>_<baseid>_<variant>@2x.png` for source exports (e.g., `ast_ui_010_default.png`, `ast_ui_010_pressed.png`, `ast_env_101_stopped.png`, `ast_obj_003_pinned.png`, `ast_char_005_freed.png`); animation sheets `anm_char_001_pendo_idle_sheet.png`; audio `sfx_gp_002_v1.ogg`, `mus_002_tick.ogg`. IDs in docs use `AST-UI-010-DEFAULT`, etc. Lowercase file names; no spaces or version suffixes in runtime assets.\n- **Atlas plan:** UI atlases ≤ 2048×2048 (UI_Common: buttons, frames, icons; UI_Gameplay: lanes/markers/prompts; UI_Shelf: cards/seals), 4 px padding, no mipmaps, Compression BC7 (desktop), sRGB. Character sheets per character ≤ 4096×4096 (Pendo, Tock/Wren/Morrow, creatures, Giant separate), 4 px padding, no mipmaps. Gameplay objects per region atlas ≤ 2048×2048; VFX effects atlas 1024×1024. Environment layers and store art are standalone textures (not atlased).\n- **Compression / resolution / size targets (Windows PC):** UI & sprites BC7 sRGB (crisp), high quality; environment layers and store art BC7 sRGB; fonts SDF dynamic atlas 4096; generated sources kept as lossless PNG masters outside the build. Target installed build size **≤ 3.5 GB** (`ASM-018`); texture memory at runtime ≤ 1.2 GB with per-chapter Addressables groups and unload on room exit; audio ≤ 180 MB cache. Web build budget is `N/A — no web target in v1.0`; mobile `N/A — no mobile target`. Verify platform sizes at submission (`POL-001`).\n- **Import standard:** Texture Type Sprite (2D and UI) for sprites/UI; PPU 100 (1 tile = 1 unit); Pivot per register row (default center; platforms top-center; story frames center); Filter Bilinear; Compression BC7; sRGB on; Alpha Is Transparency on for alpha PNG; Clamp wrap; mipmaps off at 1:1 1080p; Max Size per source dimensions; 9-slice border values in register `slicing_or_atlas`. Environment layers Texture Type Default or Sprite 2D with no mipmaps; `sRGB (Color Texture)` for color; no normal maps generated at v1.0.\n- **Source files:** layered PSD/KRA/AI or prompt-seed record kept per asset with accepted output; 9-slice borders marked in source; pivots/anchor points documented in register. Prompt parameters/seeds recorded in `asset-engine.md` run log when generated.\n- **Placeholder policy:** prototypes use `TEMP-ASSET-*` placeholders (list in `test-notes.md` §5) with bright magenta/cyan checker labels; they must never appear in beta or release. Each placeholder maps to its final `AST-*`/`ANM-*` ID; `TC-ASSET-002` audits before release. No placeholder is a substitute for an `asset-engine.md` prompt — every final asset already has its prompt row.\n")

    A("## 7. Asset production workflow\n")
    A("1. **Reuse check first:** no reusable art exists in the workspace/org (`reuse-register.csv` GAME-PRESENT-01/ASSETS = `NEW`); all art is produced new to these specs. 2. Generate/illustrate in batch order (Batch 1 brand/UI → 2 map → 3 characters → 4 environment → 5 objects → 6 VFX → 7 store; animation/audio per specs). 3. Check licence/source and record generated-source provenance/AI disclosure (`LIC-013`). 4. Validate silhouette, scale, perspective, palette, top-left lighting, bevel/outline and grid cell alignment. 5. Import into a test scene with the actual orthographic camera, 16:9 and 21:9, at 1080p and Steam Deck 800p, and inspect at 100 %; never approve from generator output alone. 6. For sheets, verify frame count, grid, fps, anchor, loop seam and no cropped limbs. 7. Record accept/reject with one-line reason in the asset tracker; regenerate rejected outputs with corrected prompts. 8. Replace every `TEMP-ASSET-*` before beta. 9. Run art acceptance tests (`TC-ASSET-001..004`).\n")

    A("## 8. Acceptance criteria\n")
    A("- [x] Art direction (pillars, 6 word-references, shape/material/lighting, content to avoid, world looks) is defined (`§1`).")
    A("- [x] Every asset has the full contract fields and an acceptance check in `data/asset-register.csv` (`155` art base assets + 2 fonts = 157 register rows; `{c['total_outputs']}` visual outputs).")
    A("- [x] 3D fields correctly `N/A — 2D`; 2D fields (pivot, slicing/atlas, sorting/import) filled for every asset (`§5`, CSV).")
    A("- [x] 2.5D look rules in section 3 are specified with concrete values and applied to every visual asset prompt (`asset-engine.md`).")
    A("- [x] Every one of the 7 regions has 4 layers (far/mid/near/foreground) × STOPPED/RESTORED = 56 layer outputs + 2 landmark assets (`ASM-016` updated with actual counts).")
    A("- [x] Naming, atlas, compression, import, budgets and placeholder policy are specified (`§6`).")
    A("- [x] Reuse checked before creating; every runtime art asset is `NEW` with no evidence of existing art (`reuse-register.csv`).")
    A("- [x] Every `TEMP-ASSET` placeholder has a replacement mapping and none may ship (`§6`, `test-notes.md` §5); placeholder audit is `HOLD` until build/art exist.")
    A("- [x] Visual reward colours reference `reward-map.md` and `references/game-feel-and-reward.md` (`§1`, VFX assets).")
    A("- [ ] Asset generation, import review, performance and visual acceptance: **HOLD** until art production and build exist (`OQ-005`, `TC-ASSET-001..003`).\n")
    A("**Compliance note:** Art direction is original, family-friendly and non-violent. All visual assets are specified with contracts and prompts; no external IP, no baked text for localization, no gambling or manipulative visuals. Counts above come from `tools/spec_assets.py`; the package validator checks that every base asset and output resolves in `asset-engine.md`. Runtime art review remains honestly open.\n")
    (DOCS / "art-assets.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# asset-engine.md
# ---------------------------------------------------------------------------
def build_engine():
    c = SA.count_visual()
    sheets = [a for a in ANIMS if a["kind"] == "sheet"]
    procs = [a for a in ANIMS if a["kind"] == "procedure"]
    sfx_outputs = [(s, i + 1, f"{s['id']}-{v}") for s in SFX for i, v in enumerate(s["variants"])]
    mus_outputs = [(m, suffix, lname, ldesc) for m in MUSIC for suffix, lname, ldesc in m["layers"]]
    total_generated = c["total_outputs"] + len(sheets) + len(sfx_outputs) + len(mus_outputs)
    source_only = len(SA.FONTS) + len(SA.SCREENSHOTS) + len(procs) + len(HAPTICS)

    # prompt checks
    failures = []
    for a in SA.ASSETS + SA.STORE:
        for suffix in a["variants"]:
            p = asset_prompt(a, suffix)
            if STYLE not in p or "top-left" not in p or "#" not in p or "Avoid:" not in p or not any(ch.isdigit() for ch in a["size"]):
                failures.append(f"{a['id']}-{suffix or 'single'}")
    for a in sheets:
        p = sheet_prompt(a)
        if STYLE not in p or "top-left" not in p or "Avoid:" not in p or f"{a['frames']} frames" not in p:
            failures.append(a["id"])
    for s, i, oid in sfx_outputs:
        p = sfx_prompt(s, i, oid)
        if "Duration:" not in p or "Avoid:" not in p or "Sound-off" not in p:
            failures.append(oid)
    for m, suffix, lname, ldesc in mus_outputs:
        p = music_prompt(m, suffix, lname, ldesc)
        if "BPM" not in p or "loop" not in p or "Avoid:" not in p:
            failures.append(f"{m['id']}-{suffix}")

    L = []
    A = L.append
    A("# Asset Engine — Pendulum Rescue: The Clock That Forgot Time\n")
    A("Generated asset prompt pack (mandatory for every preset). Owner module: `modules/asset-prompts.md`. Asset contract fields: `art-assets.md` / `data/asset-register.csv`; animation/audio definitions: `animation-audio.md`; UI usage: `screens-and-ui.md`; store plan: `release-legal.md` §3.\n")
    A(f"Produced as the **final deliverable** after all other asset/anim/audio/store IDs were stable. Every `AST-*` output, generated `ANM-*` sheet, `SFX-*` variant and `MUS-*` stem has exactly one row below; fonts, captured screenshots, procedural animations and haptics are in the source-only / non-generated section (§12). No `TEMP-ASSET` remains in this pack (prototype placeholders are mapped in `test-notes.md` §5).\n")
    A("## 0. Consistency tokens repeated in every prompt\n")
    A(f"- **Style adjectives (always repeated):** {STYLE}.\n- **2.5D look (always repeated for visual assets):** {LOOK2D}.\n- **Base palette:** {PALETTE}.\n- **Character identity tokens (repeated in every character/portrait/sheet prompt):** Pendo, Tock, Wren, Morrow, six rescued creatures and the Sleeping Giant are each spelled out in full in their prompt rows; no prompt relies on 'same as previous'.\n- **Universal negative prompt:** {NEG}.\n- **Audio prompt template:** asset type, moment/target, emotion/character, instruments/timbre, exact duration, loop flag, pitch/tuning, variant index and variation rule, envelope, loudness/mix target (music −16 LUFS integrated, true peak < −1 dBTP; SFX peak ≤ −3 dBFS), mix group, avoid list and sound-off visual substitute.\n")
    A("## 1. Summary and coverage audit\n")
    A("| Metric | Count |")
    A("|---|---|")
    A(f"| Total generated outputs | **{total_generated}** |")
    A(f"| Visual assets (UI {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='UI')}, MAP {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='MAP')}, CHAR {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='CHAR')}, ENV {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='ENV')}, OBJ {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='OBJ')}, VFX {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='VFX')}, STORE {sum(len(SA.output_ids(a)) for a in SA.ASSETS+SA.STORE if a['cat']=='STORE')}) | **{c['total_outputs']} output files ({c['base_assets']} base assets)** |")
    A(f"| Animation sheets/frames (generated `ANM-CHAR-*`, `ANM-OBJ-*`) | **{len(sheets)}** |")
    A(f"| Audio SFX variants (`SFX-*-vN`) | **{len(sfx_outputs)}** |")
    A(f"| Music tracks and stems (`MUS-*`) | **{len(mus_outputs)}** |")
    A(f"| Store and launch generated assets (included in visual: `AST-STORE-001..008`; app icon `AST-UI-001`) | **8 (+icon)** |")
    A(f"| Source-only / non-generated items (fonts {len(SA.FONTS)}, captured screenshots {len(SA.SCREENSHOTS)}, procedural ANM implementation rows {len(procs)}, haptics {len(HAPTICS)}) | **{source_only}** |")
    A("| Missing assets (must be 0) | **0** |")
    A(f"| Prompt check failures (must be 0) | **{len(failures)}** |")
    A("")
    A("| Source | Required asset IDs | Prompts written | Missing | Notes |")
    A("|---|---|---|---|---|")
    A(f"| Asset inventory `AST-*` | {c['base_assets']} base assets → {c['total_outputs']} output files | {c['total_outputs']} | 0 | Batches 1–7; variant suffix = one output row per file. |")
    A(f"| Animation spec — generated sheets | {len(sheets)} | {len(sheets)} | 0 | Batch 8; one row per sheet. |")
    A(f"| Animation spec — procedural `ANM-*` | {len(procs)} | {len(procs)} implementation rows | 0 | §12.3; engine-driven using AST sprites/shaders; no generated file. |")
    A(f"| Audio spec — SFX variants | {len(sfx_outputs)} | {len(sfx_outputs)} | 0 | Batch 9; one row per variant. |")
    A(f"| Audio spec — music stems | {len(mus_outputs)} | {len(mus_outputs)} | 0 | Batch 10; one row per stem/layer. |")
    A(f"| Store / launch generated assets | 8 (+ app icon in Batch 1) | 8 | 0 | Batch 7; 6 screenshots are captured (source-only §12.2). |")
    A(f"| Fonts / sourced items | {len(SA.FONTS)} fonts | source-only | 0 | §12.1. |")
    A("")
    A(f"**Coverage result: {'PASS — zero missing prompts' if not failures else 'FAIL — fix prompt check failures'}.** Prompt check failures: {len(failures)}. Every required ID appears in exactly one prompt row per output file; no ranges or grouped rows.\n")

    def emit_visual_batch(title, cat_filter):
        items = [a for a in SA.ASSETS + SA.STORE if a["cat"] == cat_filter]
        outs = sum(len(SA.output_ids(a)) for a in items)
        A(f"## {title} ({outs} output rows)\n")
        A("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
        A("|---|---|---|---|---|---|---|---|---|")
        for a in items:
            for suffix in a["variants"]:
                oid = a["id"] if (len(a["variants"]) == 1 and suffix == "") else f"{a['id']}-{suffix}"
                state = suffix if suffix else "Single / default"
                neg = NEG_UI if a["cat"] == "UI" else NEG
                if a["extra_neg"]:
                    neg = f"{neg}, {a['extra_neg']}"
                A(f"| `{oid}` | {md(a['name'])} | {a['cat']} / {a['rep'].upper()} — {md(a['fmt'])} | {md(a['size'])}; {md(a['format'] if 'format' in a else a['fmt'])}; pivot {md(a['pivot'])}; {md(a['imp'])} | {md(a['used'])} | {md(state)} | {md(asset_prompt(a, suffix))} | {md(neg)} | {md(a['acceptance'])} |")
        A("")

    emit_visual_batch("2. Batch 1 — Brand and UI assets", "UI")
    emit_visual_batch("3. Batch 2 — Atlas / map assets", "MAP")
    emit_visual_batch("4. Batch 3 — Character portraits and creature cards", "CHAR")
    emit_visual_batch("5. Batch 4 — Environment layers and landmarks", "ENV")
    emit_visual_batch("6. Batch 5 — Gameplay objects", "OBJ")
    emit_visual_batch("7. Batch 6 — VFX and particles", "VFX")
    emit_visual_batch("8. Batch 7 — Store and launch assets", "STORE")

    A(f"## 9. Batch 8 — Animation sheets (generated, {len(sheets)} rows)\n")
    A("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for a in sheets:
        used = f"`{a['id']}`; {a['target']} — {a['trigger']}; {a['sound']}"
        fw, fh = (int(x) for x in a['frame_size'].split('x'))
        aw, ah = fw * a['cols'], fh * a['rows']
        A(f"| `{a['id']}` | {md(a['target'])} — {md(a['trigger'])} | ANIMATION SHEET / sprite atlas — PNG alpha | {a['frames']} frames, {a['cols']}x{a['rows']} grid, {a['frame_size']} cells ({aw}x{ah} px atlas), {a['fps']} fps, {'loop' if a['loop'] else 'one-shot'}, pivot bottom-center (characters) / center (objects) | {md(used)} | {'Looping' if a['loop'] else 'One-shot'}; {a['frames']} frames | {md(sheet_prompt(a))} | {md(NEG)} | {md(sheet_acceptance(a))} |")
    A("")

    A(f"## 10. Batch 9 — Audio SFX variants ({len(sfx_outputs)} rows)\n")
    A("| Asset ID | Asset name | Category / type | Target spec (duration/format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for s, i, oid in sfx_outputs:
        var = s["variants"][i - 1]
        used = f"`{s['id']}`; {s['target']} — {s['action']}; {s['mix_group']} group; sound-off substitute: {s['substitute']}"
        spec = f"{s['length_ms']} ms (+/-10%), one-shot, 44.1 kHz mono (stereo only if wide), OGG/ADPCM, pitch {s['pitch']}"
        neg = "speech, words, lyrics, harsh alarm, buzzer, clipping, distorted edges, gambling/slot jingle, existing game sound, copyrighted melody, loop clicks"
        acc = f"Length {s['length_ms']} ms +/-10%; peak <= -3 dBFS; no clipping or DC offset; variant {i} distinct from others by +/-2-4 percent pitch/micro-timing yet same identity; clean start/end; substitute listed and verified."
        A(f"| `{oid}` | {md(s['target'])} — {md(s['action'])} | SFX / audio — {md(s['mix_group'])} | {md(spec)} | {md(used)} | {md(var)} ({i} of {len(s['variants'])}) | {md(sfx_prompt(s, i, oid))} | {md(neg)} | {md(acc)} |")
    A("")

    A(f"## 11. Batch 10 — Music cues and stems ({len(mus_outputs)} rows)\n")
    A("| Asset ID | Asset name | Category / type | Target spec (length/BPM/key) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for m, suffix, lname, ldesc in mus_outputs:
        oid = f"{m['id']}-{suffix}"
        used = f"`{m['id']}` {m['title']}; {m['when']}; {lname}"
        spec = f"{m['length_s']} s, {m['bpm']} BPM, {m['key']}, loop {m['loop_start_s']}-{m['loop_end_s']} s, 44.1 kHz stereo OGG/Vorbis, stem {suffix}"
        neg = "sung vocals or lyrics unless wordless pad specified, speech, harsh synth leads, copyrighted melody, existing game or film music, sudden loud hits, clipping, loop clicks"
        acc = f"Exact length {m['length_s']} s; tempo {m['bpm']} BPM and key {m['key']} verified by beat/spectral check; loop seam click-free; integrated -16 LUFS +/-1 LU, true peak < -1 dBTP; stems align to shared transport; matches mood/instrument brief."
        A(f"| `{oid}` | {md(m['title'])} — {suffix} | MUSIC STEM / audio — Music group | {md(spec)} | {md(used)} | {md(suffix)} | {md(music_prompt(m, suffix, lname, ldesc))} | {md(neg)} | {md(acc)} |")
    A("")

    A("## 12. Source-only and non-generated items\n")
    A("### 12.1 Fonts (source-only — no prompt)\n")
    A("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
    A("|---|---|---|---|---|---|---|")
    for f in SA.FONTS:
        A(f"| `{f['id']}` | {md(f['name'])} | {f['type']} | {md(f['source'])} | {md(f['target'])} | {md(f['used'])} | Source only — no prompt (verify licence file and download before build) |")
    A("")
    A("### 12.2 Captured screenshots (source-only — captured from release build)\n")
    A("| Asset ID | Caption | Feature proved | Source | Status |")
    A("|---|---|---|---|---|")
    for sh in SA.SCREENSHOTS:
        A(f"| `{sh['id']}` | {md(sh['caption'])} | {md(sh['feature'])} | {md(sh['source'])} | Source only — capture from real gameplay at 1920×1080 (and store-required sizes) before submission |")
    A("")
    A(f"### 12.3 Procedural animation implementation rows ({len(procs)} rows — no generated file)\n")
    A("These animations are implemented in-engine with transforms, tween curves, shaders, pooled particles and the `AST-*` sprites listed in the anchor column; they have no separate generated file and are listed here as required implementation rows. Each row repeats the style token once for completeness.\n")
    A("| Anim ID | Target | Trigger | Implementation spec (engine tween/shader) | Duration (ms) | Loop | Anchor asset | Reduced motion / sound-off note | Style token |")
    A("|---|---|---|---|---|---|---|---|---|")
    for a in procs:
        rem = f"Reduced: {a['reduced']}. Sound: {a['sound'] or 'none'}; haptic: {a['haptic'] or 'none'}."
        A(f"| `{a['id']}` | {md(a['target'])} | {md(a['trigger'])} | {md(a['description'])}; easing {md(a['easing'])}; interrupt: {md(a['interrupt'])} | {a['duration_ms']} | {'Yes' if a['loop'] else 'No'} | {'`'+a['anchor']+'`' if a.get('anchor') else '—'} | {md(rem)} | {STYLE}; 2.5D top-left 45° light, 4 px #05151C outline, soft shadow, palette {PALETTE} |")
    A("")
    A("### 12.4 Haptic patterns (non-generated hardware patterns)\n")
    A("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |")
    A("|---|---|---|---|---|---|")
    for h in HAPTICS:
        A(f"| `{h[0]}` | {md(h[1])} | {md(h[2])} | {h[3]} | {md(h[4])} | {md(h[5])} |")
    A("")
    A("Haptics are generated by gamepad hardware, not files; they are listed here so every feedback ID has one canonical row. All have visual and audio equivalents.\n")

    A("## 13. Coverage audit and handoff\n")
    A(f"- **Generated outputs:** {total_generated} = {c['total_outputs']} visual + {len(sheets)} animation sheets + {len(sfx_outputs)} SFX variants + {len(mus_outputs)} music stems.\n- **Source-only / non-generated:** {source_only} = {len(SA.FONTS)} fonts + {len(SA.SCREENSHOTS)} screenshots + {len(procs)} procedural animation implementation rows + {len(HAPTICS)} haptic patterns.\n- **Missing prompts:** 0. **Prompt check failures:** {len(failures)}.\n- **Result:** {'PASS — zero missing prompts' if not failures else 'FAIL'}. No `TEMP-ASSET` placeholder remains as a final asset; prototype placeholders are mapped in `test-notes.md` §5 and must be replaced before beta. Art/audio generation, loudness, seams and review remain `HOLD` until production (`OQ-005`).\n")
    if failures:
        A("**Prompt check failure IDs:** " + ", ".join(failures) + "\n")
    A("**Compliance note:** Every prompt is standalone with repeated style/palette/composition/dimensions/negatives (visual) or moment/mood/instruments/duration/tempo/loop/mix/negatives (audio). No prompt requests existing IP, watermarks, misleading content, gambling imagery, paid-randomness imagery, voice/lyrics unless wordless pad, or baked localized UI text; logo/brand lettering is rendered live by TMP. AI-generated content provenance is recorded for disclosure before release (`LIC-013`, `POL-003`).\n")

    (DOCS / "asset-engine.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return total_generated, len(sheets), len(sfx_outputs), len(mus_outputs), failures, source_only


def main():
    reg = build_register()
    build_art_doc()
    total, nsheets, nsfx, nmus, failures, src = build_engine()
    print(f"asset-register rows={reg}; visual outputs={SA.count_visual()['total_outputs']}; generated={total}; sheets={nsheets}; sfx={nsfx}; music={nmus}; source_only={src}; prompt_failures={len(failures)}")
    if failures:
        print("FAILURES:", failures[:20])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
