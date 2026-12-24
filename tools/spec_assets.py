"""Structured visual asset specification for Pendulum Rescue (Standard preset).

Single source for data/asset-register.csv, art-assets.md inventory summary and
asset-engine.md visual/store prompts. Every generated output is derived from an
entry in ASSETS or STORE. Source-only fonts live in FONTS.
"""
from __future__ import annotations

STYLE = "whimsical, tactile, brass-lit, storybook, hopeful"
LOOK2D = ("2D game art with a soft 3D-like diorama look (stays 2D, never a 3D render): fixed key light "
          "from top-left at 45 degrees, lit top-left edge highlight, shaded bottom-right, 3-layer construction "
          "(back shadow, body, highlight/rim), gentle 2-3 stop gradients, soft bottom-right drop shadow, "
          "4 px ink outline #05151C with rounded joins, subtle 3 percent grain")
PALETTE = ("deep teal #071C24, panel teal #123B45, raised teal #1B4C57, brass #D9A441, brass highlight #F2C96B, "
           "cream #F7EEDB, Past amber #F5A65B, Future aqua #55D6C2, Future glow #9FF3E6, Morrow violet #B58CFF, "
           "soft coral #FF8A8A, ink #05151C")
NEG = ("text, letters, gibberish lettering, watermark, signature, logo, existing IP or franchise characters, "
       "photorealism, actual 3D render, extra limbs, cropped subject, off-palette colours, harsh strobe or flash, "
       "gambling/slot/casino imagery, blur, jpeg artifacts, duplicate objects, wrong object count, background where "
       "transparency is required")
NEG_UI = NEG + ", flat unshaded rectangle, harsh outline only, glossy mobile-game look"
LICENCE = "Original project-owned art generated to prompt; record AI-content disclosure before release (LIC-013)"
SOURCE_PREFIX = "Generated per asset-engine.md "

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def _asset(id, name, cat, size, variants, subject, used, acceptance, *, palette=None, comp="", fmt=None,
           pivot="center (0.5, 0.5)", imp=None, rep="sprite", vsubject=None, extra_neg=None, slicing="",
           sorting="", batch=None):
    if isinstance(variants, str):
        variants = [variants]
    if fmt is None:
        fmt = "PNG, sRGB, alpha"
    if imp is None:
        imp = "Sprite (2D and UI), PPU 100, Filter Bilinear, Compression BC7, sRGB, Clamp, mipmaps off"
    return {
        "id": id, "name": name, "cat": cat, "size": size, "variants": variants, "subject": subject,
        "used": used, "acceptance": acceptance, "palette": palette or PALETTE, "comp": comp, "fmt": fmt,
        "pivot": pivot, "imp": imp, "rep": rep, "vsubject": vsubject or {}, "extra_neg": extra_neg or "",
        "slicing": slicing or "single sprite" if rep != "ui" else (slicing or "9-slice per stated border"),
        "sorting": sorting, "batch": batch, "licence": LICENCE, "dimension": "2.5D",
    }


def _ui(id, name, size, variants, subject, used, acceptance, *, palette=None, comp="", fmt="PNG, sRGB, alpha",
        pivot="center (0.5, 0.5)", imp="Sprite (2D and UI), PPU 100, Filter Bilinear, Compression BC7, sRGB, Clamp, mipmaps off, 9-slice border per stated size",
        vsubject=None, slicing="", sorting="UI canvas", extra_neg=None, batch="Batch 1 - Brand and UI"):
    a = _asset(id, name, "UI", size, variants, subject, used, acceptance, palette=palette, comp=comp, fmt=fmt,
               pivot=pivot, imp=imp, rep="ui", vsubject=vsubject, slicing=slicing, sorting=sorting,
               extra_neg=extra_neg, batch=batch)
    return a


def _icon(id, name, glyph, used, acceptance=None, batch="Batch 1 - Brand and UI"):
    return _asset(id, name, "UI", "128x128 px", [""],
                  f"single UI icon, centered line-and-fill glyph of {glyph}; thick rounded cream #F7EEDB and brass #D9A441 strokes with a teal #123B45 inner fill, 4-layer soft 2.5D reading with 3 px bevel, top-left highlight, bottom-right shadow; no text; readable at 32 px",
                  used, acceptance or "Glyph reads at 32 px; only cream/brass/teal palette; transparent corners; no text; 128x128 PNG.",
                  comp="Centered glyph with 12 px safe margin, transparent background", slicing="single sprite",
                  extra_neg="flat mono icon, thin 1 px lines, gradients outside palette", batch=batch)

ASSETS = []
A = ASSETS.append

# ---------------------------------------------------------------------------
# Batch 1 - Brand, buttons, components, icons
# ---------------------------------------------------------------------------
A(_ui("AST-UI-001", "App icon", "1024x1024 px opaque PNG", [""],
      "app icon, centered emblem: tiny round brass-and-teal clockwork hero Pendo (round body, big amber glass eyes, chest pendulum-heart, oversized winding key tilted like a pendulum arm) standing in front of a huge stylized brass pendulum bob and a warm crescent clock-tower arch; a small aqua-and-gold spark arcs from his key; deep teal #071C24 to #0D2B34 radial background with tiny star dots; bold simple silhouette that reads at 48 px",
      "Steam client/library icon, OS window icon, Credits", "Title-free emblem reads at 48 px; Pendo silhouette (round body + key + round head) clear; colors match palette; opaque 1024x1024; no baked text.",
      comp="Centered, 70 percent safe area, background fills square", fmt="PNG, sRGB, opaque", imp="Sprite (2D and UI), PPU 100, Compression BC7, sRGB, Clamp, no mipmaps", slicing="single sprite"))
A(_ui("AST-UI-002", "Emblem logo (text-free)", "1024x512 px transparent PNG", [""],
      "text-free brand emblem: a large brass pendulum bob shaped like a clock with two soft hands (no numerals), suspended by a teal ribbon who loops into the winding key of tiny Pendo below; a small amber circle and aqua diamond flank the bob like Past and Future badges; clean compact lockup with generous transparent margin; NO lettering, because title text is rendered live by the game font",
      "SCR-BOOT-01, SCR-MENU-01, SCR-CREDITS-01, store capsule hero", "Contains no letters or numerals; emblem reads at 300 px wide; amber circle and aqua diamond visible; transparent background; palette match.",
      comp="Horizontal lockup centered, 80 percent safe width, transparent background", slicing="single sprite"))
A(_ui("AST-UI-003", "Splash key art", "1920x1080 px opaque PNG", [""],
      "cinematic storybook splash illustration: view from inside a vast stopped clock tower at dusk, a colossal brass pendulum frozen at the centre of the hall, tiny Pendo standing on a wooden gear platform in the lower-left third looking up, a beam of honey-gold morning light breaking through a round clock window, floating dust, hanging chains, layered teal and brass architecture; calm, wondrous, no threat",
      "SCR-BOOT-01, SCR-LOAD-01", "16:9 1920x1080; Pendo readable at 5 percent of frame height; no UI or text; warm lamp/teal contrast; no motion blur baked.", comp="Wide establishing shot, strong diagonal pendulum arm, Pendo lower-left third, horizon light upper-right", fmt="PNG, sRGB, opaque", imp="Sprite (2D and UI), PPU 100, Compression BC7, sRGB, Clamp, no mipmaps", slicing="single sprite"))

# Primary button
_primary = {
    "DEFAULT": "default raised amber-brass plate: vertical 3-stop gradient #F2C96B top to #D9A441 bottom, 10 px extruded bevel with top-left highlight #FFF3C9 and bottom lip #8C6420, soft bottom-right drop shadow 0/6/12 px #04151C 35 percent, rounded rectangle radius 24 px, empty of text/icon",
    "HOVER": "hover state: slightly brighter top gradient #FFE08A to #E3AE4A, outer soft glow #F2C96B at 30 percent, same 10 px bevel and radius 24 px, empty of text/icon",
    "PRESSED": "pressed state: plate travels down 10 px, fill darkens to #C49235, top highlight dims, bottom lip shrinks to 4 px, inner shadow at top-left, no outer glow, radius 24 px, empty of text/icon",
    "FOCUSED": "focused state: default amber plate with a 4 px #8BE9FF focus ring and 2 px #05151C outer contour, soft cyan outer glow, radius 24 px, empty of text/icon",
    "DISABLED": "disabled state: desaturated slate-teal #6B858A to #566E73 gradient, 6 px shallow bevel, no glow or rim light, 60 percent opacity body, radius 24 px, empty of text/icon",
}
A(_ui("AST-UI-010", "Primary button plate", "512x256 px PNG, 9-slice border 48 px", list(_primary), "primary 9-slice button plate, empty center for live text, no letters", "All screens with PrimaryButton: SCR-MENU-01, SCR-MAP-01, SCR-PAUSE-01, SCR-COMPLETE-01, SCR-SETTINGS-01, SCR-HINT-01, SCR-ECHO-01, SCR-ERROR-01, SCR-CONFIRM-01", "Bevel 10 px visible on default; pressed travels exactly 10 px in layout; focus ring #8BE9FF >= 3:1 against teal; 48 px corners clean; no text baked.", vsubject=_primary, comp="Empty rounded-rectangle plate centered with 48 px 9-slice border, no text or icon", slicing="9-slice border 48 px", extra_neg="text, icon, harsh outline only, flat rectangle"))
# Secondary button
_secondary = {
    "DEFAULT": "default secondary plate: raised teal fill vertical gradient #1B4C57 to #123B45, 8 px bevel, top-left highlight #7FB7BC at 35 percent, bottom lip #081F27, brass #D9A441 2 px inner rim, soft shadow 0/6/12 px #04151C 35 percent, radius 24 px, empty of text/icon",
    "HOVER": "hover secondary: teal brightens #27606C to #174752, soft aqua inner rim #55D6C2 at 35 percent, 8 px bevel, radius 24 px, empty",
    "PRESSED": "pressed secondary: plate travels down 8 px, fill #0F3038, bottom lip 3 px, top inner shadow, radius 24 px, empty",
    "FOCUSED": "focused secondary: default teal plate with 4 px #8BE9FF focus ring and soft cyan glow, radius 24 px, empty",
    "DISABLED": "disabled secondary: #40565B to #34474C, 4 px shallow bevel, no rim light, 60 percent body, radius 24 px, empty",
}
A(_ui("AST-UI-011", "Secondary button plate", "512x256 px PNG, 9-slice border 48 px", list(_secondary), "secondary 9-slice button plate, empty center, no letters", "SCR-PAUSE-01, SCR-SETTINGS-01, SCR-ECHO-01, SCR-HINT-01, SCR-CREDITS-01, SCR-ERROR-01, SCR-CONFIRM-01", "8 px bevel; teal body clearly secondary to amber primary; focus ring visible; 48 px corners clean; no text.", vsubject=_secondary, comp="Empty rounded-rectangle plate centered with 48 px 9-slice border", slicing="9-slice border 48 px", extra_neg="text, icon, amber fill, flat rectangle"))
# Icon button
_iconbtn = {
    "DEFAULT": "default round icon button: raised brass-rimmed teal disc, fill #1B4C57 to #123B45, 8 px bevel, 4 px brass #D9A441 rim, empty center for live icon, radius 64 px (round)",
    "SELECTED": "selected round icon button: rim glows #F2C96B, center fill #27606C, small amber pip at bottom, 8 px bevel, radius 64 px, empty center",
    "PRESSED": "pressed round icon button: travels down 8 px, fill #0F3038, rim darkens #A87A2E, radius 64 px, empty",
    "FOCUSED": "focused round icon button: default disc with 4 px #8BE9FF focus ring and soft glow, radius 64 px, empty",
    "DISABLED": "disabled round icon button: #40565B fill, #6B858A rim, no glow, 60 percent body, radius 64 px, empty",
}
A(_ui("AST-UI-012", "Icon button plate", "256x256 px PNG", list(_iconbtn), "round icon button plate, empty center for live icon", "SCR-PLAY-01 HUD (pause, hint, undo, lanes), SCR-MAP-01, SCR-ECHO-01, SCR-PAUSE-01", "Round plate 64 px radius; bevel 8 px; rim and focus ring read at 48 px; no icon baked.", vsubject=_iconbtn, comp="Centered round 208 px disc with 24 px transparent margin", slicing="single sprite", extra_neg="icon baked in, text, square corners"))
# Toggle
_toggle = {
    "OFF": "toggle OFF: horizontal pill track 256x128 px, recessed teal #0B2730 with inner top shadow, brass knob at left in raised cream-to-brass gradient, 6 px bevel, small amber dot on knob, radius 64 px",
    "ON": "toggle ON: raised aqua-lit track #1F6F78 to #123B45 with soft aqua glow #55D6C2, knob at right in raised gold #FFD36E, small aqua pip, 6 px bevel, radius 64 px",
    "FOCUSED": "focused toggle: ON track with 4 px #8BE9FF focus ring and outer glow, knob right, radius 64 px",
    "DISABLED": "disabled toggle: slate #40565B track, #6B858A knob, 60 percent body, no glow, radius 64 px",
}
A(_ui("AST-UI-013", "Toggle switch", "256x128 px PNG", list(_toggle), "pill toggle switch with knob", "SCR-SETTINGS-01, SCR-PAUSE-01 (reduced motion quick toggle)", "On/off distinguished by knob position AND color; bevel 6 px; focus ring visible; 64 px radius.", vsubject=_toggle, comp="Centered pill, 128 px height, 16 px transparent margin", slicing="single sprite", extra_neg="text, square corners, ambiguous knob position"))
A(_ui("AST-UI-014", "Slider parts", "TRACK/FILL 512x64 px; KNOB 96x96 px", ["TRACK", "FILL", "KNOB_DEFAULT", "KNOB_FOCUSED", "KNOB_DISABLED"],
    "slider component part set: TRACK is a recessed 512x64 px rounded teal groove #0B2730 with 4 px inner shadow and brass end caps; FILL is the same groove filled with raised brass-to-aqua gradient #D9A441 to #55D6C2; KNOB_DEFAULT is a 96x96 px raised round cream/brass knob with 3 teeth like a tiny gear and 6 px bevel; KNOB_FOCUSED adds a 4 px #8BE9FF ring; KNOB_DISABLED is slate #6B858A at 60 percent. All empty of text.",
    "SCR-SETTINGS-01 sliders (music, SFX, haptics)", "Fill and track align at 64 px height; knob reads at 48 px; disabled knob distinguishable by value and shape; no text.",
    vsubject={
        "TRACK": "slider TRACK only: 512x64 px recessed rounded teal groove #0B2730 with inner top shadow, 4 px brass end caps, radius 32 px",
        "FILL": "slider FILL only: 512x64 px rounded groove filled with raised gradient #D9A441 left to #55D6C2 right, subtle top highlight, radius 32 px",
        "KNOB_DEFAULT": "slider knob only: 96x96 px round raised cream #F7EEDB and brass #D9A441 gear-like knob with 8 soft teeth and 6 px bevel, soft drop shadow",
        "KNOB_FOCUSED": "slider knob only: 96x96 px round cream/brass gear knob with 4 px #8BE9FF focus ring and soft cyan glow",
        "KNOB_DISABLED": "slider knob only: 96x96 px slate #6B858A knob, shallow 3 px bevel, no glow, 60 percent body",
    }, comp="Horizontal track/fill centered; knobs centered with 8 px transparent margin", slicing="single sprite", extra_neg="text, numerals, flat unshaded groove"))
# Tab
_tab = {
    "DEFAULT": "tab default: raised teal rounded-top plate #1B4C57 to #123B45, 6 px bevel, brass bottom rim, radius 20 px top corners, empty of text",
    "SELECTED": "tab selected: warm amber-brass plate gradient #F2C96B to #D9A441, bottom edge lifts 4 px with bright cream highlight, small aqua gem at center bottom, radius 20 px top corners, empty",
    "FOCUSED": "tab focused: default teal plate with 4 px #8BE9FF focus ring and outer glow, radius 20 px top corners, empty",
    "DISABLED": "tab disabled: slate #40565B plate, 4 px shallow bevel, 60 percent body, radius 20 px top corners, empty",
}
A(_ui("AST-UI-015", "Tab plate", "384x128 px PNG, 9-slice border 40 px", list(_tab), "tab plate, empty center for live label", "SCR-ECHO-01 tabs (Chapters / Vignettes / Epilogue), SCR-SETTINGS-01 tabs (Audio / Display / Accessibility / Controls)", "Selected tab differs by fill, lift and gem, not hue alone; 20 px radius; no text.", vsubject=_tab, comp="Top-rounded plate centered with 40 px 9-slice border", slicing="9-slice border 40 px", extra_neg="text, flat rectangle, square top corners"))
# Card
_card = {
    "DEFAULT": "card E1: raised rounded teal panel gradient #1B4C57 to #123B45, 12 px bevel, 2 px brass rim, soft shadow 0/12/24 px #04151C 45 percent, radius 28 px, subtle inner gear corner filigree, empty of content",
    "SELECTED": "selected card: raised teal panel with bright #F2C96B 3 px rim, warm inner glow, small amber pip at top-center, 12 px bevel, radius 28 px, empty",
    "LOCKED": "locked card: dark slate-teal #0F2A32 to #0B2027, 8 px shallow bevel, dashed brass stitching border, small dim padlock-shaped notch at center top, no glow, radius 28 px, empty",
}
A(_ui("AST-UI-016", "Card frame", "768x512 px PNG, 9-slice border 56 px", list(_card), "card 9-slice frame, empty center", "SCR-MAP-01 chapter cards, SCR-ECHO-01 vignette cards, SCR-CREDITS-01 role list", "12 px bevel on default; selected rim #F2C96B; locked clearly dashed and dark without relying on hue; corners clean for 9-slice.", vsubject=_card, comp="Empty rounded-rectangle frame centered with 56 px 9-slice border", slicing="9-slice border 56 px", extra_neg="text, images inside, flat rectangle"))
# Panel elevations
_panel = {
    "E1": "panel elevation 1: raised rounded teal panel gradient #1B4C57 to #123B45, 10 px bevel, 2 px #2F6A74 edge, soft drop shadow 0/6/12 px #04151C 35 percent, radius 28 px, empty",
    "E2": "panel elevation 2 (popup): slightly lighter header band #245D69 fading to #123B45, 12 px bevel, 2 px brass rim, soft drop shadow 0/12/24 px #04151C 45 percent, radius 32 px, empty",
    "E3": "panel elevation 3 (toast/top): warm cream-and-brass rim 3 px, body #1B4C57 to #123B45 with aqua inner glow, 14 px bevel, soft drop shadow 0/16/32 px #04151C 50 percent, radius 32 px, empty",
}
A(_ui("AST-UI-017", "Panel frame (elevations)", "512x512 px PNG, 9-slice border 64 px", list(_panel), "panel 9-slice frame, empty center for live content", "SCR-PAUSE-01, SCR-SETTINGS-01, SCR-HINT-01, SCR-CONFIRM-01, SCR-ECHO-01, SCR-ERROR-01, story overlay, toasts", "Elevation E1<E2<E3 differs by shadow, bevel and rim; 64 px border clean; no text.", vsubject=_panel, comp="Empty rounded-rectangle panel centered with 64 px 9-slice border", slicing="9-slice border 64 px", extra_neg="text, icons, flat rectangle"))
# Toast
_toast = {
    "INFO": "info toast: compact pill-panel #1B4C57 to #123B45 with aqua #55D6C2 2 px rim and a small round info-bubble icon shape at left; 8 px bevel; radius 28 px; no text",
    "SUCCESS": "success toast: compact pill-panel with mint #6FE0A8 3 px rim and a small check-check gear icon at left; 8 px bevel; radius 28 px; no text",
    "WARNING": "warning toast: compact pill-panel with warm #FFC266 3 px rim and a small rounded triangle alert icon at left; 8 px bevel; radius 28 px; no text",
}
A(_ui("AST-UI-018", "Toast frame", "768x192 px PNG, 9-slice border 48 px", list(_toast), "toast 9-slice frame, empty text area", "SCR-PLAY-01 toasts ('Progress saved', hint offer, save error), SCR-ECHO-01", "Status distinguished by rim color AND icon shape; 48 px border; no text.", vsubject=_toast, comp="Horizontal pill-panel centered with 48 px 9-slice border", slicing="9-slice border 48 px", extra_neg="text, flat rectangle"))
A(_ui("AST-UI-019", "HUD top bar frame", "1920x160 px PNG, 9-slice border 64 px", [""],
      "HUD top bar 9-slice frame: slim raised teal-and-brass ribbon #1B4C57 to #0D2B34, 8 px bevel, 3 px brass bottom rim, decorative tiny gears at both ends, center transparent enough for text, subtle drop shadow 0/6/12 px, radius 32 px, no text or icons",
      "SCR-PLAY-01 top HUD (room title, goal icons, state badge, save chip)", "Readable plate behind live TMP text; 64 px border clean; no baked text; contrast behind cream text >= 8:1.", comp="Horizontal bar centered with 64 px 9-slice border", slicing="9-slice border 64 px", extra_neg="text, icons, flat rectangle"))
# Rhythm lane frame
_lane = {
    "BASE": "rhythm lane frame base: slim horizontal raised teal trough 1024x96 px, fill #0B2730 with top inner shadow, 2 px #2F6A74 rim, brass end caps with tiny tick marks, radius 24 px, empty",
    "MATCH": "rhythm lane frame match: same trough but rim glows bright #9FF3E6, soft aqua inner wash, small linked-ring emblem at left cap, radius 24 px, empty",
    "PREVIEW_SYNC": "rhythm lane frame preview-sync: same trough with bright gold #FFE27A rim, soft gold inner glow, tiny four-point star emblem at left cap, radius 24 px, empty",
}
A(_ui("AST-UI-020", "Rhythm Lane frame", "1024x96 px PNG, 9-slice border 48 px", list(_lane), "Sync Lane trough frame, empty for live markers", "SCR-PLAY-01 Sync Lanes, SCR-PLAY-01 catch preview", "Base vs match vs preview-sync distinct by rim color AND left icon shape; markers remain readable on all; no text.", vsubject=_lane, comp="Horizontal narrow trough with 48 px 9-slice border", slicing="9-slice border 48 px", extra_neg="text, markers baked in, tall rectangle"))
# Beat markers
_marker = {
    "TICK": "beat marker normal: 128x128 px crisp 4-point diamond-star cream #F7EEDB with brass #D9A441 core and 4 px ink outline, soft glow",
    "TICK_CHRONAL": "beat marker chronal: 128x128 px split capsule, left half amber circle #F5A65B, right half aqua diamond #55D6C2, cream center seam, 4 px ink outline",
    "PREVIEW_GHOST": "beat marker catch preview: 128x128 px hollow dashed star in cream #F7EEDB with soft gold #FFE27A glow, translucent center, 3 px outline",
    "STRIKE_LINE": "strike line marker: 128x256 px tall thin rounded vertical bar, cream #F7EEDB center with brass #F2C96B glow and 4 px ink outline, small diamond caps top and bottom",
}
A(_ui("AST-UI-021", "Beat markers", "128x128 px (STRIKE_LINE 128x256 px)", list(_marker), "Sync Lane beat marker sprites", "SCR-PLAY-01 Sync Lanes, SCR-PLAY-01", "Shapes differ (star, split circle-diamond, hollow dashed star, bar) so not colour-only; read at 32 px; transparent background.", vsubject=_marker, comp="Centered marker with 8 px transparent margin", slicing="single sprite", extra_neg="text, numbers, thin 1 px lines"))
# Room node
_node = {
    "LOCKED": "locked room node: 256x256 px dark teal medallion #0F2A32 with recessed centre, dashed brass stitching ring, small padlock-shaped notch, 4 px ink outline, no glow",
    "OPEN": "open room node: 256x256 px raised teal medallion #1B4C57 to #123B45 with brass ring, warm keyhole-sized centre ready for a number label rendered live, soft top-left highlight",
    "CURRENT": "current room node: 256x256 px raised medallion with bright gold #FFE27A ring glow, small pendulum-bob marker on top edge, aqua gem centre, soft shadow",
    "COMPLETE": "complete room node: 256x256 px raised medallion with mint #6FE0A8 ring and a small brass checkmark-gear seal at bottom-right, gentle inner glow",
}
A(_ui("AST-UI-022", "Room node medallion", "256x256 px PNG", list(_node), "Atlas room node medallion, empty centre for live room number", "SCR-MAP-01 Atlas room nodes", "State distinguished by ring, lock/check shapes and glow, not hue alone; live number area high contrast; no baked numerals.", vsubject=_node, comp="Centered round medallion with 24 px transparent margin", slicing="single sprite", extra_neg="text, numerals, flat circle"))
# Region banner frames
_regions_banner = {
    "CLOCKTOWER": "Clocktower banner frame: brass gear corners and warm amber gem, deep teal silk ribbon, small clock-hand motif",
    "FOREST": "Forest banner frame: leaf-and-vine corners, moss green #3F7A5A silk ribbon, tiny blossom gem",
    "VILLAGE": "Village banner frame: snow-and-copper roof corners, frost-blue silk ribbon, tiny kettle-steam curl motif",
    "BRIDGE": "Bridge banner frame: rope-and-plank corners, canyon-rust silk ribbon, tiny lantern gem",
    "RAILWORKS": "Railworks banner frame: rail-and-signal corners, slate-teal silk ribbon, tiny aqua pulse gem",
    "GIANT": "Giant banner frame: mossy-stone and aurora corners, dusk-purple silk ribbon, tiny heart-lantern gem",
    "FIRSTCLOCK": "First Clock banner frame: sun-ray gear corners, indigo-and-gold silk ribbon, tiny dawn star gem",
}
A(_ui("AST-UI-023", "Region banner frame", "384x128 px PNG, 9-slice border 48 px", list(_regions_banner), "ornate 9-slice ribbon frame per region, empty centre for live chapter name", "SCR-MAP-01 region headers, SCR-COMPLETE-01, SCR-CHAPTER-01, SCR-ECHO-01", "Each region frame has distinct silhouette motif and gem shape; centre empty and readable behind cream text; 48 px border clean.", vsubject=_regions_banner, comp="Horizontal ornate ribbon with 48 px 9-slice border, transparent exterior", slicing="9-slice border 48 px", extra_neg="text, flat bar"))
# Key prompt chip
_chip = {
    "KEYBOARD": "keyboard key chip: 256x96 px raised cream keycap with brass bottom rim and 8 px bevel, top-left highlight, empty centre for live key label, radius 20 px",
    "GAMEPAD": "gamepad button chip: 256x96 px round-cornered teal chip with brass rim and a tiny gamepad glyph notch at left, empty centre for live button label, radius 28 px",
    "ACTIVE": "active prompt chip: 256x96 px glowing gold #FFE27A rim over teal fill, pressed 4 px, small four-point spark at top-right, empty centre for live label, radius 20 px",
}
A(_ui("AST-UI-024", "Key prompt chip", "256x96 px PNG, 9-slice border 32 px", list(_chip), "control prompt chip, empty for live key/gamepad label", "SCR-PLAY-01 Tempo Post prompts, SCR-PLAY-01, SCR-CONTROLS-01", "Keyboard vs gamepad vs active distinguished by shape/notch/glow; no baked labels; 32 px border clean.", vsubject=_chip, comp="Compact keycap or chip with 32 px 9-slice border", slicing="9-slice border 32 px", extra_neg="text, letters, keyboard symbols baked in, flat rectangle"))
# Tutorial hand
_tut = {
    "HAND_POINT": "tutorial hand pointer: 256x256 px soft cream-gloved clockwork helper hand with brass cuff and rounded pointing finger, top-left highlight, pointing down-right, 4 px ink outline, transparent, friendly and simple",
    "ARROW_LEFT": "tutorial arrow left: 256x256 px chunky brass-and-cream rounded arrow pointing left with 8 px bevel and soft glow",
    "ARROW_RIGHT": "tutorial arrow right: 256x256 px chunky brass-and-cream rounded arrow pointing right with 8 px bevel and soft glow",
    "RING_PULSE": "tutorial highlight ring: 256x256 px open concentric ring, cream #F7EEDB with gold #FFE27A inner glow and dashed outer ring, transparent centre",
}
A(_ui("AST-UI-025", "Tutorial hand and arrows", "256x256 px PNG", list(_tut), "tutorial coach pointer set", "SCR-PLAY-01 coach prompts, SCR-PLAY-01 hint highlights", "Hand points clearly; arrows have distinct direction shapes; ring is hollow; transparent background; no text; readable at 64 px.", vsubject=_tut, comp="Centered with 16 px transparent margin", slicing="single sprite", extra_neg="text, realistic human hand, photo fingers, pointer cursor"))
# Story overlay frames
_story = {
    "LEFT": "story overlay frame, speaker left: 1280x320 px wide raised teal-and-brass dialogue plate with a round portrait socket on the LEFT (256 px), nameplate tab above-left, subtle embedded gears at corners, 9-slice friendly edges, empty of text and portrait, radius 32 px",
    "RIGHT": "story overlay frame, speaker right: same dialogue plate but portrait socket on the RIGHT, nameplate tab above-right, empty of text and portrait, radius 32 px",
    "NARRATION": "story overlay narration frame: 1280x320 px slimmer centered raised teal scroll plate with cream-and-brass scroll bar top and bottom, no portrait socket, empty of text, radius 32 px",
}
A(_ui("AST-UI-026", "Story overlay frame", "1280x320 px PNG, 9-slice border 64 px", list(_story), "story beat dialogue frame, empty for live TMP text and portrait", "SCR-STORY-01", "Portrait socket 256 px; text safe area >= 760 px wide; no baked text; borders clean for 9-slice.", vsubject=_story, comp="Wide horizontal frame, transparent exterior, 64 px 9-slice border", slicing="9-slice border 64 px", extra_neg="text, portraits baked in, flat rectangle"))
# Completion ribbon/seals
_ribbon = {
    "ROOM_COMPLETE": "room-complete seal: 512x256 px brass-and-cream clock-bloom rosette with a small open-petal center and two ribbon tails, soft gold glow, empty banner centre for live text, no letters",
    "CHAPTER_RESTORE": "chapter-restore seal: 512x256 px larger rosette with teal-and-gold petals, concentric gear halo, ribbon tails, aurora accent, empty banner centre",
    "FULL_RESTORE": "full-restore grand seal: 512x256 px sunrise rosette with radiating brass rays, aqua-and-gold petals, three ribbon tails, tiny aurora ribbon, empty centre",
}
A(_ui("AST-UI-027", "Completion seal ribbon", "512x256 px PNG", list(_ribbon), "room/chapter/full restoration seal emblem, live title text overlaid", "SCR-COMPLETE-01, SCR-CHAPTER-01, SCR-CREDITS-01, SCR-ECHO-01", "Three tiers visibly distinct in complexity; centre empty for live text; no letters; transparent background.", vsubject=_ribbon, comp="Centered rosette with ribbon tails and 16 px transparent margin", slicing="single sprite", extra_neg="text, numerals, static ribbon without depth"))
# Echo card
_echo = {
    "BACK": "gallery card back: 512x768 px rounded card with deep teal leather texture, brass filigree frame, central embossed pendulum-and-blossom emblem, tiny question-mark-free empty slot motif (three small dots), 10 px bevel, soft shadow, no text",
    "FACE_BLOSSOM": "gallery card face for an Echo Blossom: rounded card with warm cream parchment centre framed in brass, top half a violet blossom emblem with golden center, lower third empty cream panel for live text, no text",
    "FACE_VIGNETTE": "gallery card face for a Memory Vignette: rounded card with ivory storybook page, top illustration window showing a tiny warm kettle and rising steam on a brass plate, bottom empty cream panel for live text, no text",
    "FACE_EPILOGUE": "gallery card face for the epilogue: rounded card in dusk-violet and dawn-gold, top window showing a gentle slender star-eyed traveller silhouette with a lavender-gold mantle beside a clock hand, bottom empty panel for live text, no text",
}
A(_ui("AST-UI-028", "Echo Shelf card", "512x768 px PNG, 9-slice border 48 px", list(_echo), "Echo Shelf collectible/vignette card, empty text areas", "SCR-ECHO-01 Echo Shelf, SCR-CHAPTER-01 vignette reveal", "Card faces clearly distinct; text panels high contrast for cream/ink; no baked text; 48 px border clean.", vsubject=_echo, comp="Vertical rounded card centered with 16 px transparent margin", slicing="9-slice border 48 px", extra_neg="text, letters, question marks baked in, flat rectangle"))
A(_ui("AST-UI-029", "Focus marker and selection spark", "128x128 px PNG", ["FOCUS", "SELECT_SPARK"],
      "UI selection helpers: FOCUS is a 128x128 px hollow rounded square focus bracket set in bright #8BE9FF with 3 px stroke and soft glow; SELECT_SPARK is a 128x128 px four-point cream star with gold glow",
      "All screens for keyboard/gamepad focus and hover emphasis", "Focus bracket color #8BE9FF >= 3:1 against all surfaces; hollow so it never hides content; selection spark distinct from focus; no text.",
      vsubject={
          "FOCUS": "focus bracket only: 128x128 px hollow rounded-square bracket, 3 px #8BE9FF stroke with 1 px #05151C outer contour, soft cyan glow, transparent centre",
          "SELECT_SPARK": "selection spark only: 128x128 px four-point star, cream #F7EEDB core, gold #FFE27A rim glow, transparent background",
      }, comp="Centered with 12 px transparent margin", slicing="single sprite", extra_neg="text, filled square, low-contrast lines"))

# Icons 030-060
_icons = [
    ("AST-UI-030", "Icon Play", "a chunky brass right-pointing triangle seated inside a round gear medallion with a soft cream highlight"),
    ("AST-UI-031", "Icon Continue", "a curved brass arrow sweeping clockwise around a tiny cream clock face with one hand"),
    ("AST-UI-032", "Icon Pause", "two rounded brass vertical bars inside a teal clock ring with a small gear notch"),
    ("AST-UI-033", "Icon Settings", "a rounded brass gear with a cream clock-hand centre and two small teeth highlighted"),
    ("AST-UI-034", "Icon Hint", "a small raised brass lantern with a bright cream spark inside and a tiny star above"),
    ("AST-UI-035", "Icon Undo", "a thick cream counter-clockwise curved arrow wrapping around a tiny brass pendulum bob"),
    ("AST-UI-036", "Icon Reset", "a circular brass clock arrow with a small key shape at its tail, teal centre"),
    ("AST-UI-037", "Icon Time Lock", "a brass padlock body merged with a round pendulum bob and a cream keyhole"),
    ("AST-UI-038", "Icon Nudge Left", "a brass pendulum bob with a bold cream chevron arrow pointing left and a small motion arc"),
    ("AST-UI-039", "Icon Nudge Right", "a brass pendulum bob with a bold cream chevron arrow pointing right and a small motion arc"),
    ("AST-UI-040", "Icon Jump", "two small spring-loaded clockwork feet with a cream upward hop arc and a tiny spark"),
    ("AST-UI-041", "Icon Atlas", "a folded teal map with brass edges and a round gear location pin"),
    ("AST-UI-042", "Icon Echo Blossom", "a five-petal violet blossom with a tiny brass gear centre and two cream leaves"),
    ("AST-UI-043", "Icon Lock", "a rounded brass padlock with a cream keyhole and a small teal gem"),
    ("AST-UI-044", "Icon Sound", "a brass speaker horn with three rounded cream sound arcs and a tiny gear at its base"),
    ("AST-UI-045", "Icon Music", "a cream music note whose stem becomes a brass clock hand, on a teal disc"),
    ("AST-UI-046", "Icon Reduced Motion", "a calm pendulum held inside a rounded cream frame with a small leaf and still wave lines"),
    ("AST-UI-047", "Icon High Contrast", "a circle split into cream and deep teal halves with a bold brass outline and small center dot"),
    ("AST-UI-048", "Icon Text Size", "three stacked horizontal cream bars growing larger from top to bottom, held between two brass corner brackets"),
    ("AST-UI-049", "Icon Game Speed", "a brass clock face with a shorter teal arc segment and a small slow-moving turtle-shell dot, no numerals"),
    ("AST-UI-050", "Icon Back", "a rounded cream curved arrow pointing left with a brass tail and soft teal base"),
    ("AST-UI-051", "Icon Close", "a bold rounded cream X with brass end caps on a dark teal disc"),
    ("AST-UI-052", "Icon Confirm", "a thick cream check mark inside a brass gear ring with a small aqua gem"),
    ("AST-UI-053", "Icon Gamepad", "a rounded teal gamepad silhouette with brass bumper accents and two cream buttons"),
    ("AST-UI-054", "Icon Keyboard", "a rounded cream keyboard slab with three rows of teal keys and brass corner rivets"),
    ("AST-UI-055", "Icon Mouse", "a rounded cream mouse silhouette with a brass centre wheel and teal split line"),
    ("AST-UI-056", "Icon Save", "a small brass lantern with a cream downward arrow resting on its glass and a soft spark"),
    ("AST-UI-057", "Icon Warning", "a soft rounded cream triangle with a brass exclamation mark and teal inset, friendly not harsh"),
    ("AST-UI-058", "Icon Rewind", "a thick aqua counter-clockwise circular arrow wrapped around a small cream pendulum"),
    ("AST-UI-059", "Icon Captions", "a rounded cream speech bubble containing three short teal lines and a brass corner clip"),
    ("AST-UI-060", "Icon Haptics", "a small teal gamepad with two rounded cream vibration waves on each side and a brass rim"),
]
for iid, nm, glyph in _icons:
    A(_icon(iid, nm, glyph, "SCR-PLAY-01 HUD, SCR-PAUSE-01, SCR-SETTINGS-01, SCR-CONTROLS-01, SCR-MAP-01, SCR-ECHO-01, SCR-ERROR-01"))

# ---------------------------------------------------------------------------
# Batch 2 - Map / Atlas
# ---------------------------------------------------------------------------
A(_asset("AST-MAP-001", "Chronora Atlas background", "MAP", "1920x1080 px opaque PNG", [""],
         "tactile clockwork relief map of Chronora seen from slightly above: a sea of soft teal clouds, seven clockwork region medallions connected by winding brass bead-paths, rivers of pale aqua, tiny carved mountains, a giant sleeping silhouette at the far edge and a great clock sun at the top; muted teal #0D2B34 fields, brass #D9A441 relief edges, cream highlights, like an embossed storybook pop-up map; no labels or text",
         "SCR-MAP-01 Atlas background", "Seven region medallions readable; paths visible; map centre calm enough for UI overlays; no text; 1920x1080 opaque.", comp="Top-down tilted storybook relief map with medallions evenly spaced and path strands connecting them", fmt="PNG, sRGB, opaque", imp="Sprite (2D and UI), PPU 100, Compression BC7, sRGB, Clamp, no mipmaps", slicing="single sprite", sorting="World/Parallax Far"))
for i, (reg, nm) in enumerate([("CLOCKTOWER", "Clocktower medallion"), ("FOREST", "Forgotten Forest medallion"), ("VILLAGE", "Frozen Village medallion"), ("BRIDGE", "Broken Bridge medallion"), ("RAILWORKS", "Resonance Railworks medallion"), ("GIANT", "Sleeping Giant medallion")], start=2):
    desc = {
        "CLOCKTOWER": "a round brass medallion showing a tiny clock tower with one turning gear and a pendulum window, deep teal enamel, warm amber gem",
        "FOREST": "a round brass medallion showing three stylized young trees and a curled leaf, moss-green enamel, blossom-pink gem",
        "VILLAGE": "a round brass medallion showing three copper-roofed cottages with one warm chimney curl, frost-blue enamel, cream snowflake gem",
        "BRIDGE": "a round brass medallion showing a rope-and-arch bridge joining two canyon ledges, rust enamel, lantern-gold gem",
        "RAILWORKS": "a round brass medallion showing crossed rails with a glowing aqua pulse line and signal arch, slate-teal enamel, aqua gem",
        "GIANT": "a round brass medallion showing a curled moss-and-stone giant silhouette with a small glowing heart-lantern, dusk-violet enamel, aurora gem",
    }[reg]
    A(_asset(f"AST-MAP-{i:03d}", nm, "MAP", "256x256 px PNG", [""],
             f"ornate round Atlas region medallion: {desc}; raised brass rim with 8 px bevel, top-left highlight, soft bottom-right shadow, enamel center; empty bottom tab for live room count text; no letters or numerals",
             "SCR-MAP-01 region medallions, SCR-ECHO-01 chapter tabs", "Medallion silhouette identifies region without colour alone; 8 px bevel; centre readable at 64 px; no text.", comp="Centered round medallion with 16 px transparent margin", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-MAP-008", "Atlas path bead", "MAP", "256x128 px PNG", ["DORMANT", "RESTORED"],
         "Atlas path bead segment: a short curving brass-and-teal chain of two rounded beads that connects region medallions, with small gear links at both ends, 8 px bevel, soft top-left highlight, empty of text",
         "SCR-MAP-01 path between region medallions", "DORMANT clearly dim/closed (dull slate-teal, slack beads); RESTORED warm brass with aqua pulse inlay; tiles seamlessly along curves; no text.",
         vsubject={
             "DORMANT": "dormant path segment: dull slate-teal #2A4650 beads with unlit brass links, slight slack, no glow, 6 px bevel",
             "RESTORED": "restored path segment: polished brass #D9A441 beads with glowing aqua #55D6C2 inlay line and tiny sparkles, taut elegant curve, 8 px bevel",
         }, comp="Horizontal segment centered with 16 px transparent margin, ends ready to tile", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-MAP-009", "Atlas Pendo marker", "MAP", "128x128 px PNG", [""],
         "tiny Atlas player marker: Pendo's round brass head with big amber eyes and oversized winding key as a map pin, round brass base with a small downward pointer, raised 8 px bevel, soft glow, no text",
         "SCR-MAP-01 current-room marker", "Reads as Pendo at 48 px; downward pointer clear; transparent background; no text.", comp="Centered pin marker with 12 px transparent margin", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-MAP-010", "First Clock summit medallion", "MAP", "256x256 px PNG", [""],
         "grand Atlas summit medallion: an open golden clock face with six soft rays like a sunrise, a tiny pendulum silhouette at its centre, indigo-and-gold enamel, ornate brass rim, 10 px bevel, soft glow; empty bottom tab; no letters or numerals",
         "SCR-MAP-01 First Clock summit node, SCR-ECHO-01 epilogue tab", "Largest/most ornate medallion at 64 px; distinct silhouette (rays); no text.", comp="Centered round medallion with 16 px transparent margin", slicing="single sprite", sorting="UI canvas"))

# ---------------------------------------------------------------------------
# Batch 3 - Characters (portraits and creature cards)
# ---------------------------------------------------------------------------
PENDO = ("Pendo, a palm-sized round clockwork hero: brushed brass round body with teal enamel belly plate #1F6F78, big warm amber glass eyes, "
         "round chest door showing a tiny glowing brass pendulum-heart, oversized winding key on his back, short stubby legs, clock-hand scarf in cream #F7EEDB; silhouette = round body + big head + key; friendly, never scary")
TOCK = ("Tock, a pocket-watch hummingbird companion: palm-sized brass watch-case body with cream face, teal enamel back #1F6F78, two tiny brass gear wings, one small round monocle lens over an eye, clock-hand tail; expressive, dry, affectionate")
WREN = ("Keeper Wren, an elderly clockmaker: silver hair in a brass gear-bun, patched teal-and-cream coat covered in tiny clock faces, amber shawl #F5A65B, round spectacles, warm brown skin, soot smudge on one cheek, holding a copper kettle; grandmotherly, kind")
MORROW = ("Morrow the Unraveler, a gentle lonely traveller made of layered dusk-violet #B58CFF and deep indigo translucent paper-thin clock pages, soft unfinished paper edges, two calm star-like cream eyes, a small satchel of borrowed moments (a sunbeam curl, a leaf, a tiny cup of steam), no sharp teeth, no weapon, not monstrous")
CREATURES = {
    "AST-CHAR-005": ("Frost Finch", "CRT-01", "a tiny round frost-blue #BFE7F2 songbird with a cream chest, amber beak, clockwork wing hinges and a curled teal crest", "FROZEN", "FREED"),
    "AST-CHAR-006": ("Bell Beetle", "CRT-02", "a small friendly round beetle with a polished brass bell shell, tiny gear legs, teal glass underbelly and a cream smiling face", "FROZEN", "FREED"),
    "AST-CHAR-007": ("Moss Snail", "CRT-03", "a gentle round snail with a mossy spiral shell shaped like a tiny geared fern, cream body and amber eye stalks", "FROZEN", "FREED"),
    "AST-CHAR-009": ("Lantern Moth", "CRT-04", "a small round friendly moth with dusk-violet wings painted with soft aqua eye-spots, a glowing amber lantern-like fuzzy body, tiny brass antennae and cream collar fur", "FROZEN", "FREED"),
    "AST-CHAR-010": ("Snow Hare", "CRT-05", "a plump round snow-white hare with powder-blue shaded fur, long brass-tipped ears, a tiny teal knitted scarf and soft moss-green paw pads", "FROZEN", "FREED"),
    "AST-CHAR-011": ("Dawn Tortoise", "CRT-06", "a gentle round tortoise with a sunrise-gold and aqua clock-face shell, mossy green feet, tiny gear-pattern scales and warm amber eyes", "FROZEN", "FREED"),
}
A(_asset("AST-CHAR-001", "Pendo dialogue portraits", "CHAR", "768x768 px transparent PNG", ["NEUTRAL", "DETERMINED", "JOYFUL"],
         f"dialogue portrait bust of {PENDO}. Framed chest-up, facing slightly right, looking toward the viewer with a warm expression, transparent background, 3-layer soft 2.5D rendering with top-left rim light and gentle gradients.",
         "SCR-STORY-01, SCR-ECHO-01, SCR-COMPLETE-01", "Pendo identity tokens (round brass body, teal belly, amber eyes, chest pendulum-heart, winding key, cream scarf) all present; three expressions clearly differ; transparent corners; no text.",
         vsubject={
             "NEUTRAL": "neutral curious expression, small soft smile, eyes wide and attentive, chest pendulum-heart glowing softly, one hand raised near the key",
             "DETERMINED": "determined expression, brows set gently, small smile, one fist raised, chest pendulum-heart glowing brighter, leaning forward",
             "JOYFUL": "joyful expression, eyes curved in a smile, little spring hop, key spinning, tiny four-point cream sparks around, chest pendulum-heart bright gold",
         }, comp="Chest-up bust centered, 12 percent transparent margin, face in upper third", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-CHAR-002", "Tock dialogue portraits", "CHAR", "768x768 px transparent PNG", ["NEUTRAL", "EXCITED", "WORRIED"],
         f"dialogue portrait bust of {TOCK}, hovering, facing slightly left, transparent background, 3-layer soft 2.5D rendering.",
         "SCR-STORY-01, SCR-ECHO-01, SCR-PLAY-01", "Hummingbird silhouette clear; monocle, watch-case body, gear wings present; expressions distinct; transparent corners; no text.",
         vsubject={
             "NEUTRAL": "neutral composed expression, wings folded at rest, monocle glinting softly, head tilted",
             "EXCITED": "excited expression, wings up and spread with tiny brass sparkles, beak open in a happy chirp, tail clock-hand raised",
             "WORRIED": "worried gentle expression, wings tucked, brows tilted up, holding a tiny key with both wings, no panic",
         }, comp="Centered hovering bust, 14 percent transparent margin, face upper third", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-CHAR-003", "Keeper Wren portraits", "CHAR", "768x768 px transparent PNG", ["PAST", "FUTURE", "THANKS"],
         f"dialogue portrait bust of {WREN}, waist-up, facing slightly right, transparent background, 3-layer soft 2.5D rendering.",
         "SCR-STORY-01, SCR-ECHO-01, SCR-COMPLETE-01", "Gear-bun, clock-face patch coat, amber shawl, kettle present; PAST and FUTURE differ by frost/melt detail; warm kindness; no text.",
         vsubject={
             "PAST": "Past-moment Wren: warm amber halo, kettle pouring a thin curl of steam that hangs frozen mid-air, tiny frost crystals on the window-like background edge, gentle stern smile",
             "FUTURE": "Future-moment Wren: thawed and smiling brighter, steam rising freely, icicles melting into tiny sparkles around her shoulders, kettle lid tilted, rosy cheeks",
             "THANKS": "grateful expression, both hands wrapped around the warm kettle, eyes softly closed, small amber sparkles, loose snowflakes turning to petals",
         }, comp="Waist-up bust centered, 12 percent transparent margin", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-CHAR-004", "Morrow portraits", "CHAR", "768x768 px transparent PNG", ["VEILED", "SOFT"],
         f"dialogue portrait bust of {MORROW}, upper body, facing slightly left, transparent background, 3-layer soft 2.5D rendering.",
         "SCR-STORY-01, SCR-ECHO-01", "Soft paper-thin layered dusk body, star-like eyes, satchel of small moments; VEILED more closed/faded; SOFT warmer with lavender-gold mantle hint; never scary; no text.",
         vsubject={
             "VEILED": "veiled and shy: edges more faded and paper-thin, star eyes dimmer, satchel clasped shut, small floating page silhouettes drifting away, cool violet palette",
             "SOFT": "softened and hopeful: warmer lavender-gold rim light, edges gently finished with tiny star stitches, faint smile in the eyes, satchel open showing a tiny sunbeam and leaf, small aura of steam and paper stars",
         }, comp="Upper-body bust centered, 14 percent transparent margin, face upper third", slicing="single sprite", sorting="UI canvas"))
for aid, (nm, cid, desc, froz, freed) in CREATURES.items():
    A(_asset(aid, f"{nm} card", "CHAR", "512x512 px transparent PNG", [froz, freed],
             f"friendly rescued-creature card of the {nm}: {desc}; shown twice in one set: FROZEN in a paused half-state with pale blue-grey frost tint, tiny icicle sparkles and a soft dashed outline; FREED in full warm colour, happy pose, tiny motion sparkles. 3-layer soft 2.5D rendering, transparent background.",
             f"Rescue Moment ({cid}), SCR-COMPLETE-01 afterglow, SCR-ECHO-01", "Both states clearly differ in colour and pose; species silhouette distinct at 64 px; never frightening; transparent background; no text.",
             vsubject={
                 froz: f"{nm} frozen half-state: paused mid-motion with pale frost-blue tint over colours, tiny icicle sparkles, soft dashed ghost outline, wide hopeful eyes, friendly",
                 freed: f"{nm} freed and happy: full warm palette, golden rim light, lively pose with tiny four-point sparkles, smiling, small motion arcs",
             }, comp="Centered character card, 14 percent transparent margin", slicing="single sprite", sorting="UI canvas"))
A(_asset("AST-CHAR-008", "Echo Wisp card", "CHAR", "512x512 px transparent PNG", ["DIM", "BRIGHT"],
         "friendly Echo Wisp, a tiny floating teardrop-shaped memory spirit made of warm cream-gold light #F7EEDB/#FFD36E with two small leaf-like wisps and tiny star freckles, soft and curious, no face beyond two gentle light-eyes; DIM version small and pale violet-grey with folded wings; BRIGHT version fuller, golden, trailing tiny page sparkles",
         "SCR-ECHO-01 vignette cards, SCR-STORY-01 memory echoes", "Wisp reads as warm companion, never ghostly/scary; DIM vs BRIGHT differs by size, brightness and wing pose; transparent background; no text.",
         vsubject={
             "DIM": "dim Echo Wisp: small pale violet-grey teardrop glow, folded leaf wisps, two soft dim eyes, little sparkle dust, quiet and shy",
             "BRIGHT": "bright Echo Wisp: warm cream-gold teardrop glow with aqua inner light, open leaf wisps, two happy eyes, trailing tiny page-shaped sparkles, gentle halo",
         }, comp="Centered with 16 percent transparent margin", slicing="single sprite", sorting="UI canvas"))

# ---------------------------------------------------------------------------
# Batch 4 - Environment layers: 7 regions x 4 layers x STOPPED/RESTORED
# ---------------------------------------------------------------------------
REGION_ENV = [
    ("CLOCKTOWER", "Clocktower of Chronora",
     "deep teal #0D2B34, brass #D9A441, warm oak #6B4A2F, honey window light #FFD98A, dark ink #05151C",
     "A vaulted clock tower interior of giant gears, pendulums, arched windows, chains and brass galleries",
     "gears still and dull, windows dark blue-grey, heavy cold dust, slack chains, a few dead lamps",
     "great gears turning with bright tooth glints, windows glowing honey-gold, dust motes sparkling in light shafts, brass rails polished warm"),
    ("FOREST", "The Forgotten Forest",
     "deep green #0F3B32, moss #3F7A5A, amber sun #F5A65B, blossom pink #F7B7C8, bark #5A4632",
     "An ancient giant-tree forest with winding roots, soft hills, a distant clock-shaped hill and shafts of warm light",
     "grey leafless branches, fallen bare saplings, dull amber haze, no blossoms or fireflies, dry moss",
     "young green canopies unfurling, blossoms, fireflies, lively ferns, amber-pink sunbeams and drifting petals"),
    ("VILLAGE", "The Frozen Village",
     "frost blue #BFE7F2, slate blue #17384A, copper #B8673F, warm glow #FFD98A, snow #F3FAFF",
     "A cozy hillside village square of copper-roofed cottages, a clock arch, cobblestones, a well and a kettle window",
     "icicles hanging, chimneys cold, windows grey-blue, snow piled in frozen swirls, no smoke, frozen fountain",
     "chimneys puffing warm smoke, windows golden, icicles melted to sparkles, footprints and little warm lamps, steam curls"),
    ("BRIDGE", "The Broken Bridge",
     "canyon rust #8C4A32, slate #2A3A45, rope #C9A36B, mist #A9C7CC, lantern #FFC266",
     "A great canyon spanned by an old stone-and-rope bridge with tall pylons, hanging lanterns and layered cliffs",
     "a wide broken gap in the span, dangling snapped ropes, cold mist, unlit lanterns, leaning loose stones",
     "the span mended with bright brass clasps and new planks, taut ropes, warm lanterns lit, mist thinned to sparkles"),
    ("RAILWORKS", "The Resonance Railworks",
     "slate teal #1A3C44, brass rail #C9953D, pulse aqua #55D6C2, signal amber #FFB866, dusk violet #6A5A9A",
     "A high workshop of arched brass rail bridges, gear lifts, signal gantries and hanging cables",
     "dark empty rails, dead signal lamps, motionless gear lifts, dull twilight, silent cables",
     "aqua pulse lines running along the rails, signal lamps glowing amber and aqua, gear lifts turning, warm steam wisps"),
    ("GIANT", "The Sleeping Giant valley",
     "moss green #4F7E62, stone grey #5B6B70, brass #C9953D, aurora aqua #55D6C2, aurora violet #B58CFF, dawn #FFC266",
     "A vast valley curled around a mountain-sized sleeping stone-and-brass giant with terraced ledges and a heart lantern cave",
     "the giant grey and still, dull thin aurora, closed eyes, leafless moss, dim heart lantern, cold night",
     "giant eyes softly open and warm, bright aurora ribbons flowing, moss blooming, heart lantern glowing gold-aqua, valley flowers waking"),
    ("FIRSTCLOCK", "The First Clock summit",
     "night indigo #141A3A, dawn gold #FFD36E, brass #D9A441, dawn rose #FFB0A0, aqua glow #8BE9FF",
     "The summit shrine of the First Clock: an immense open clock face ringed by pendulums, dais steps and star-lit arches",
     "closed dark clock face, stopped hands, cold indigo night, dim brass, quiet stars, no dawn light",
     "clock face open and glowing gold, hands sweeping, dawn rose-and-gold horizon, bright star rings, aqua dawn rays"),
]
LAYER_NAMES = ["FAR", "MID", "NEAR", "FOREGROUND"]
LAYER_PROMPT = {
    "FAR": "far background layer: painterly atmospheric backdrop with simple large shapes, lower saturation and soft contrast; no playable platforms; nearest objects at horizon; full-bleed opaque 16:9",
    "MID": "mid background layer: mid-distance architectural/natural structures with clearer detail and medium contrast; keeps the lower-middle 55 percent of the frame calm and low-clutter so gameplay silhouettes read; full-bleed opaque 16:9",
    "NEAR": "near background layer: foreground-side set dressing, ledges, posts and props around the edges with rich detail and top-left highlights; keep a clear silent band across the middle for the 2D gameplay plane; full-bleed opaque 16:9",
    "FOREGROUND": "foreground overlay layer: sparse silhouetted framing elements only at the extreme top/bottom/edges (vines, chains, rails, rays, drifting particles), mostly transparent centre, 35-55 percent opacity near edges; transparent PNG 16:9",
}
_parallax = {"FAR": "parallax 0.10, depth scale 0.75", "MID": "parallax 0.30, depth scale 0.88", "NEAR": "parallax 0.60, depth scale 0.96", "FOREGROUND": "parallax 1.25, depth scale 1.08"}
_env_index = 101
for reg, rname, rpal, rdesc, stopped, restored in REGION_ENV:
    for layer in LAYER_NAMES:
        aid = f"AST-ENV-{_env_index:03d}"
        _env_index += 1
        fmt = "PNG, sRGB, alpha" if layer == "FOREGROUND" else "PNG, sRGB, opaque"
        A(_asset(aid, f"{rname} - {layer.title()} layer", "ENV", "1920x1080 px", ["STOPPED", "RESTORED"],
                 f"environment layer for {rname}: {rdesc}. {LAYER_PROMPT[layer]}. Orthographic side-view theatre-diorama staging, 2.5D soft-3D look with top-left 45 degree light, 3-layer depth and soft atmosphere; no characters, UI, text or gameplay markers.",
                 f"Gameplay backdrop {reg} layer {layer} (SCR-PLAY-01, SCR-CHAPTER-01, SCR-MENU-01); {_parallax[layer]}",
                 f"1920x1080; {layer} reads as its own depth plane; STOPPED and RESTORED differ clearly (state story without text); foreground has transparent centre; palette matches {rpal}; no characters/UI/text; no baked gameplay objects.",
                 palette=rpal,
                 comp=("Full-bleed 16:9; " + ("edge framing only, transparent centre" if layer == "FOREGROUND" else "horizon/action bands as described")),
                 fmt=fmt,
                 imp=("Sprite (2D and UI), PPU 100, Compression BC7, sRGB, Clamp, no mipmaps" if layer != "FOREGROUND" else "Sprite (2D and UI), PPU 100, Compression BC7 (alpha), sRGB, Clamp, no mipmaps"),
                 vsubject={
                     "STOPPED": f"STOPPED-time state: {stopped}; cool muted light, stillness and suspended motion; still beautiful, never horror or decay-gross",
                     "RESTORED": f"RESTORED-time state: {restored}; warm active motion (rendered as crisp still-action glints, not blur), hopeful and alive",
                 }, slicing="single sprite", sorting=f"World/Parallax {layer.title()}", batch="Batch 4 - Environment layers"))
A(_asset("AST-ENV-201", "Sleeping Giant landmark", "ENV", "2048x1024 px transparent PNG", ["ASLEEP", "AWAKE"],
         "colossal landmark illustration of the Sleeping Giant: a mountain-sized gentle stone-and-brass giant curled around a valley, mossy terraces on its back, a glowing heart-lantern set into its chest, closed round eyes, brass pendulum pendant on a cord around its neck; ASLEEP state dim and resting; AWAKE state eyes softly open and warm, moss blossoms and tiny aurora ribbons, heart lantern glowing",
         "SCR-CHAPTER-01 milestone REST-06, SCR-STORY-01 background, SCR-ECHO-01 VIG-04", "Giant reads gentle and monumental, never menacing; ASLEEP vs AWAKE clear by eyes/lantern/aurora; transparent background; no text.",
         vsubject={
             "ASLEEP": "asleep: eyes closed in soft arcs, dim slate-moss body, thin faint aurora, heart lantern dark brass with a tiny ember, calm breathing posture",
             "AWAKE": "awake: round eyes open with warm gold pupils, moss blooms and tiny blossoms on ledges, bright aura ribbons of aqua and violet, heart lantern glowing gold-aqua with gentle rings, tiny flowers waking",
         }, comp="Wide horizontal landmark centered with 8 percent transparent margin, lower half grounded", slicing="single sprite", sorting="World/Landmark", batch="Batch 4 - Environment layers"))
A(_asset("AST-ENV-202", "First Clock face", "ENV", "1536x1536 px transparent PNG", ["STOPPED", "DAWN"],
         "the First Clock face: a huge ornate brass-and-cream clock face with rounded gear-frame, no numerals, only 12 soft brass dots and hand-shaped leaves; an ornate pendulum-heart at the centre; STOPPED state dark blue glass, hands resting at rest, dim rim; DAWN state glass glowing warm gold and rose, hands sweeping upward like wings, aqua-gold rays, open petal shutters around the rim",
         "SCR-PLAY-01 LVL-04-08 backdrop, SCR-CHAPTER-01 REST-07, SCR-MENU-01", "No numerals/text; clock reads as clock; STOPPED vs DAWN differs clearly; transparent outside round frame; 1536x1536.",
         vsubject={
             "STOPPED": "stopped state: dark indigo glass face, brass rim dull, hands resting closed together pointing down, petal shutters shut, no glow, soft star dots",
             "DAWN": "dawn state: warm gold-rose glass face with aqua inner rim, hands sweeping apart and upward, petal shutters open around rim, radiant soft rays, tiny four-point stars",
         }, comp="Centered round face with 8 percent transparent margin", slicing="single sprite", sorting="World/Landmark", batch="Batch 4 - Environment layers"))

# ---------------------------------------------------------------------------
# Batch 5 - Gameplay objects
# ---------------------------------------------------------------------------
def _obj(id, name, size, variants, subject, used, acceptance, **kw):
    a = _asset(id, name, "OBJ", size, variants, subject, used, acceptance, sorting=kw.pop("sorting", "World/Gameplay"), batch="Batch 5 - Gameplay objects", **kw)
    A(a)

_obj("AST-OBJ-001", "Pendulum bob (normal)", "256x256 px", ["DORMANT", "AWAKE", "MAX"],
     "normal ancient pendulum bob: heavy round polished-brass sun disc with concentric engraved rings, central brass boss, four soft gear-tooth nubs around the rim, no face, hanging hole at top; DORMANT is dull oxidized brass with a closed seam and dim center; AWAKE is polished warm brass with a soft amber center glow and visible reach-tick engravings; MAX adds a brighter three-ring gear halo and aqua-gold spark accents at the rim",
     "OBJ-001; all normal pendulums; SCR-PLAY-01", "Bob reads at 64 px; DORMANT/AWAKE/MAX distinct by glow and halo; 4 px ink outline; top pivot hole centered; transparent background.",
     vsubject={"DORMANT": "dormant: oxidized dull brass, closed center seam, faint dust, no glow", "AWAKE": "awake: polished brass, warm amber center glow, fine engraved reach ticks", "MAX": "max reach glow: brighter rim light, three-ring gear halo, tiny aqua-gold sparks around rim"})
_obj("AST-OBJ-002", "Pendulum arm", "512x64 px", [""],
     "slender ancient pendulum arm: straight brushed-brass rod with a round pivot ring at left end, small decorative gear collar mid-rod, hook cap at right end, soft top-left highlight and engraved measurement ticks; horizontal, no text",
     "OBJ-001/003 and all pendulum assemblies", "Fits pivot-to-bob 4-tile visual arm; tick marks evenly spaced; no text/numbers; transparent background.", pivot="left-center (0.0, 0.5)")
_obj("AST-OBJ-003", "Chronal pendulum bob", "320x320 px", ["PAST", "FUTURE", "SEAM", "PINNED"],
     "chronal ancient pendulum bob: large round clockwork disc split into two symbolic halves; PAST side is warm amber glass with a round sun-circle motif and soft leaf engraving; FUTURE side is aqua glass with a diamond-gear motif and clean geometric engraving; SEAM state shows a soft white seam line splitting amber and aqua while both sides glow; PINNED state wraps the bob in a brass lock ring with anchor brackets and steady warm-cool glow",
     "OBJ-003; Chronal pendulums; SCR-PLAY-01", "Past vs Future distinct by shape (circle vs diamond) and colour; seam visible; pin lock unmistakable; reads at 64 px; transparent background.",
     vsubject={"PAST": "PAST state: amber #F5A65B glass face, stamped round sun-circle motif, leafy warm etch, soft amber glow", "FUTURE": "FUTURE state: aqua #55D6C2 glass face, geometric diamond-gear motif, cool glow", "SEAM": "SEAM state: left amber circle and right aqua diamond with a glowing soft cream vertical seam and floating seam shards", "PINNED": "PINNED state: brass lock ring with two brackets clasped around the bob, small keyhole at top, amber or aqua glow steady, tiny lock bolts"})
_obj("AST-OBJ-004", "Tempo Post", "256x384 px", ["IDLE", "READY", "PINNED", "CHRONAL_IDLE", "CHRONAL_READY"],
     "Tempo Post: chest-high ornate brass service pedestal with a round footplate, a slanted top dial ring and small clockwork bolts; IDLE has a dim ring; READY has a glowing brass-aqua ring and two small upward chevrons; PINNED adds a clasped lock latch and steady glow; CHRONAL_IDLE has a small split Past/Future dial (amber circle left, aqua diamond right) dim; CHRONAL_READY has that split dial lit with an inviting ring; no text",
     "OBJ-002; all Tempo Posts; SCR-PLAY-01, SCR-PLAY-01", "Pedestal reads as interactable at 64 px; READY glow distinct; PINNED latch distinct; Chronal split dial unmistakable; no text; transparent background.",
     vsubject={"IDLE": "normal idle: dim unlit ring, dormant top dial, brass slightly dull", "READY": "in range ready: top ring glowing warm brass-aqua, two small upward chevrons, soft halo", "PINNED": "pinned: clasped brass lock latch over dial, steady amber-aqua glow, small lock keyhole", "CHRONAL_IDLE": "chronal idle: top dial split into amber circle and aqua diamond, dim, pedestal etched with tiny gear crescents", "CHRONAL_READY": "chronal ready: split circle/diamond dial brightly lit, glowing ring, two small soft chevrons"})
_obj("AST-OBJ-005", "Drive Drum", "320x320 px", ["IDLE", "TOOTH_1", "TOOTH_2", "FULL", "RELEASED"],
     "Drive Drum: sturdy horizontal brass ratchet drum on a teal iron cradle, three round tooth sockets in a row on its face, a curved contact arm on the side where a pendulum bob can strike, and a small output crank at the back; IDLE has all sockets empty; TOOTH_1 has one brass pip seated and glowing; TOOTH_2 has two; FULL has all three seated with bright gear-ring light; RELEASED shows the drum turned with a released spring lever and a brief aqua-gold burst; no text or numerals",
     "OBJ-005; DRUM-*; SCR-PLAY-01", "Three sockets countable at 64 px; pip count clear; FULL and RELEASED distinct; no numerals; transparent background.",
     vsubject={"IDLE": "idle: three empty sockets, dim brass, contact arm resting", "TOOTH_1": "one tooth: first socket filled with glowing brass pip, small warm ring", "TOOTH_2": "two teeth: two sockets filled with glowing pips, brighter gear ring", "FULL": "full: all three pips seated, full gold-aqua ring glow, contact arm bright", "RELEASED": "released: drum rotated with empty sockets, spring lever popped, soft aqua-gold radial burst, tiny sparkle"})
_obj("AST-OBJ-006", "Kicker Bell", "256x256 px", ["IDLE", "RING"],
     "Kicker Bell: small polished brass bell hanging from a curved teal metal bracket with a round clapper and a rail socket at its base; IDLE is calm with soft highlight; RING has the bell tilted with three cream-gold sound-arc ribbons and tiny sparks; no text",
     "OBJ-006; KICK-*; SCR-PLAY-01", "Bell silhouette clear at 48 px; RING state motion arcs readable without sound; no letters; transparent background.",
     vsubject={"IDLE": "idle bell: calm hanging bell, soft top-left highlight, clapper resting, dim socket", "RING": "ringing bell: tilted bell, three rounded cream-gold sound arcs, tiny sparks and vibration ticks"})
_obj("AST-OBJ-007", "Harmony Gate", "256x384 px", ["CLOSED", "OPENING", "OPEN", "LATCHED"],
     "Harmony Gate: ornate double-leaf brass-and-teal gate set in a rounded stone-and-brass arch, with two interlocked ring emblems across the seam; CLOSED leaves meet with a subtle dark seam; OPENING leaves are ajar with bright aqua light between; OPEN leaves folded fully back; LATCHED leaves open with two golden interlocked rings locked together at the top centre; no text",
     "OBJ-007; MECH-GATE; SCR-PLAY-01", "Open/closed read at 48 px by silhouette, not only colour; interlocked ring emblem clear; no text; transparent outside arch.",
     vsubject={"CLOSED": "closed: leaves shut, dim brass rings separate, small keyhole, solid", "OPENING": "opening: leaves ajar 40 percent, bright aqua inner light spilling out, rings separating", "OPEN": "open: leaves folded wide against arch, quiet aqua glow, no blocker", "LATCHED": "latched open: leaves wide, two interlocked golden rings joined at top centre with small aqua spark"})
_obj("AST-OBJ-008", "Clock Lift parts", "256x128 px (TOP), 256x384 px (BODY)", ["TOP", "BODY"],
     "Clock Lift component set: TOP is a rounded brass-and-oak platform 256x128 px with aqua gear inlay, short side rails and soft upward chevrons; BODY is a vertical ornamental telescoping column 256x384 px with stacked teal-and-brass gear rings and a hollow center; both 9-slice friendly vertically where applicable; no text",
     "OBJ-008; MECH-LIFT; SCR-PLAY-01", "Top and body align; platform top edge at y=0 pivot; gear pattern reads as lift; no text; transparent background.",
     vsubject={"TOP": "lift TOP platform: rounded oak-and-brass deck, aqua gear inlay, small side rails, two soft upward chevrons at front edge", "BODY": "lift BODY column: telescoping teal-and-brass diamond gear stack, hollow center, vertical 9-slice stretch, soft side shadows"},
     pivot="top-center for BODY; bottom-center (0.5, 0.0) for TOP")
_obj("AST-OBJ-009", "Swing Bridge segment", "512x96 px", ["MISSING", "GHOST", "SOLID", "MENDED"],
     "Swing Bridge 6-tile span segment: a flat brass-and-oak bridge section with rounded anchor caps at both ends and a row of brass rivets; MISSING is an empty dashed outline marker with two anchor posts; GHOST is a 35 percent translucent aqua blueprint bridge with dashed outline; SOLID is a solid oak-planed brass bridge with warm highlights; MENDED adds glowing golden mend-rivets and tiny blossom sprigs on the rail",
     "OBJ-009; MECH-BRIDGE / ST-BRIDGE; SCR-PLAY-01", "Segment tiles horizontally; states distinct by opacity/dash/solidity; 6-tile span; no text; transparent background.",
     vsubject={"MISSING": "missing: only two end anchor posts and a faint dashed empty span outline, no walkable deck", "GHOST": "ghost/future not active: 35 percent translucent aqua blueprint deck with dashed cream outline, shows where the bridge would be", "SOLID": "solid: full oak-and-brass deck with rivets, warm highlights, soft shadow", "MENDED": "recently mended: solid deck plus golden glowing rivet seams and tiny pink blossom sprigs on side rails"})
_obj("AST-OBJ-010", "Themed platform", "512x96 px", ["CLOCKTOWER", "FOREST", "VILLAGE", "BRIDGE", "RAILWORKS", "GIANT", "FIRSTCLOCK"],
     "themed gameplay platform slab 512x96 px, 3-tile-wide modular top with rounded ends, thick front edge and hidden underside, 8 px bevel, top-left highlight, palette per region: Clocktower oak-and-brass with rivets; Forest mossy log and flat stone with vines; Village cobble and copper snow-trimmed; Bridge plank-and-rope over stone; Railworks iron-and-brass rail plate; Giant mossy stone slab; First Clock ivory-and-brass dais tile; no text",
     "OBJ-004 (platforms) and room geometry across all 7 regions; SCR-PLAY-01", "Top surface at consistent height; tiles horizontally; region material differs clearly; bevel top-left; no text; transparent outside.",
     vsubject={
         "CLOCKTOWER": "Clocktower platform: warm oak deck with brass edge trim, round rivets, teal gear bracket beneath",
         "FOREST": "Forest platform: flat mossy stone slab wrapped with soft green vines and tiny leaves, warm amber top highlight",
         "VILLAGE": "Village platform: rounded cobble slabs with copper snow-trim edge and tiny icicle melts, frost-blue highlight",
         "BRIDGE": "Broken Bridge platform: thick oak planks bound with rope and stone support, lantern-gold top highlight",
         "RAILWORKS": "Railworks platform: dark iron base with polished brass rail plate and small aqua pulse inlay",
         "GIANT": "Sleeping Giant platform: moss-covered grey stone slab with brass inlay root, tiny blue flowers",
         "FIRSTCLOCK": "First Clock platform: polished ivory stone with gold-and-brass inlay sun rays, soft dawn highlight",
     }, slicing="9-slice vertically or tile horizontally; single sprite", pivot="top-center (0.5, 1.0)")
_obj("AST-OBJ-011", "Anchor Lantern", "192x320 px", ["UNLIT", "LIT"],
     "Anchor Lantern: wall-and-post lantern on a curved brass bracket, teardrop glass housing, small clock key finial; UNLIT has dim blue glass and no glow; LIT glows warm cream-gold with a soft halo, tiny rising motes and a bright inner flame-pendulum; no text",
     "OBJ-010; ANC-*; SCR-PLAY-01", "LIT/UNLIT distinct by glow and inner flame; lantern reads at 48 px; no text; transparent background.",
     vsubject={"UNLIT": "unlit lantern: dim blue-grey glass, empty inner cradle, dull brass, no glow", "LIT": "lit lantern: warm cream-gold flame shaped like a tiny pendulum, bright glass, soft halo, three rising gold motes"})
_obj("AST-OBJ-012", "Exit Chronolamp", "256x384 px", ["DIM", "READY", "COMPLETE"],
     "Exit Chronolamp: tall brass arch-lamp with petal-like glass shutters around a large teardrop glass, a small sun-gear prong on top and round stepped base; DIM has dark blue glass and closed petals; READY has glass glowing warm sunrise gold, petals open, small rotating gear halo and a tiny aqua gem; COMPLETE is fully bloomed bright gold-and-aqua with ribbon light; no text",
     "OBJ-011; EXIT-*; SCR-PLAY-01", "DIM/READY/COMPLETE distinct by petals, glow and bloom; reads at 48 px; no text; transparent background.",
     vsubject={"DIM": "dim: dark blue glass, petals closed, dull brass, no glow, small hint of gold inside", "READY": "ready: golden sunrise glass, petals open halfway, gear halo softly turning, small aqua gem, warm inviting glow", "COMPLETE": "complete: fully bloomed golden-aqua glass, petals wide, broad soft halo, ribbon of light, tiny stars"})
_obj("AST-OBJ-013", "Echo Blossom", "128x128 px", ["BUD", "BLOOM"],
     "Echo Blossom: small five-petal violet #B58CFF flower with a tiny brass gear center, two cream leaves and a slender stem with a curled clock-hand tendril; BUD is closed and dim with a soft violet glow; BLOOM is open with a bright golden center, tiny cream star freckles and a gentle petal sparkle; no text",
     "OBJ-012; BLOSSOM-001..012; SCR-PLAY-01, SCR-ECHO-01", "Reads at 32 px; BUD vs BLOOM distinct; violet+gold palette; no text; transparent background.",
     vsubject={"BUD": "bud: closed violet petals, dim violet glow, tiny closed brass center, two small leaves", "BLOOM": "bloom: open violet petals with bright gold gear center, cream star freckles, gentle petal sparkle, tiny curls of light"})
_obj("AST-OBJ-014", "Rescue ring", "256x256 px", ["WAITING", "RESCUED"],
     "Rescue Moment ground ring: soft glowing ring with a tiny heart-gear motif at front; WAITING is a dotted half-filled amber-and-aqua ring with a small hollow center and gentle up-pointing tick; RESCUED is a full bright ring blooming into tiny petals with gold-white sparkles and a filled heart-gear; no text",
     "OBJ-014; CRT-01..06; SCR-PLAY-01", "WAITING/RESCUED distinct by fill and petals; ring reads on varied backgrounds (double outline); no text; transparent background.",
     vsubject={"WAITING": "waiting ring: dotted amber-to-aqua ring, half-filled progress arc, small hollow heart-gear at front, gentle up tick", "RESCUED": "rescued ring: complete solid golden-aqua ring, blooming tiny violet/cream petals, filled glowing heart-gear, small sparkles"})
_obj("AST-OBJ-015", "Time seam ribbon", "512x128 px", ["PAST_TO_FUTURE", "FUTURE_TO_PAST"],
     "Time seam ribbon: wide translucent horizontal ribbon marking a 0.30 s field switch, rounded torn-paper ends, moving from amber Past symbols (soft circles) to aqua Future symbols (diamonds) with a bright cream seam line and tiny floating seam shards; PAST_TO_FUTURE flows amber left to aqua right; FUTURE_TO_PAST reverses the flow; no text",
     "OBJ-015; FIELD-* seam; SCR-PLAY-01", "Direction readable from motif order; translucent enough to see Pendo behind; no text; transparent background.",
     vsubject={"PAST_TO_FUTURE": "amber circles at left flowing into aqua diamonds at right, bright seam line slightly right of centre, cream seam shards", "FUTURE_TO_PAST": "aqua diamonds at left flowing into amber circles at right, bright seam line slightly right of centre, aqua-amber seam shards"})
_obj("AST-OBJ-016", "Temporal indicator tablet", "192x192 px", ["PAST", "FUTURE", "SEAM"],
     "Temporal indicator tablet for HUD/fields: rounded brass-rimmed medallion; PAST shows a stamped amber circle with a tiny sun-leaf glyph; FUTURE shows an aqua diamond with a tiny gear glyph; SEAM splits into both halves with a bright vertical seam line and tiny floating shards; no text (the UI renders live PAST/FUTURE captions beside it)",
     "OBJ-015; SCR-PLAY-01 HUD state badge; tutorial overlays", "Circle vs diamond shape distinct without hue; glyphs clear at 32 px; no letters baked in; transparent background.",
     vsubject={"PAST": "PAST tablet: warm amber #F5A65B round boss with embossed sun-circle and leaf glyph, brass rim, soft glow", "FUTURE": "FUTURE tablet: aqua #55D6C2 diamond boss with embossed gear glyph, brass rim, soft glow", "SEAM": "SEAM tablet: left amber circle half, right aqua diamond half, glowing cream seam line and tiny shards"})
_obj("AST-OBJ-017", "Static Rift wisp", "256x256 px", ["IDLE", "TOUCH"],
     "Static Rift wisp: a small swirling torn-paper anomaly of muted violet-grey and soft slate ribbons with a pale cream core, friendly and strange rather than frightening, no eyes or teeth; IDLE drifts in a loose spiral with tiny square paper flecks; TOUCH bursts into a soft round puff of paper bits and a circular ripple that fades; no text",
     "OBJ-013; RIFT-*; SCR-PLAY-01", "Reads as hazard without horror/gore; TOUCH distinct as soft puff; contrast on light and dark backgrounds; no text; transparent background.",
     vsubject={"IDLE": "idle rift: loose spiral of torn violet-grey paper ribbons around a pale cream core, small floating square flecks, soft dashed outer ring", "TOUCH": "touch burst: soft circular ripple and puff of paper flecks, core dimming, friendly starburst, no harsh red"})
_obj("AST-OBJ-018", "Forest branch ladder", "256x512 px", ["PAST", "FUTURE"],
     "Forest branch ladder: a tall climbing route of branch rungs; PAST shows young living branches with green mossy bark, round leaf clusters, small pink blossoms and glowing sap dewdrops, sturdy rung steps; FUTURE shows a grey dead twisted stump with no usable rungs, ghostly dashed outline, sparse dry twigs; no text",
     "OBJ-004; state-swapped forest ladders (LVL-02-03, 04-02)", "PAST rungs clearly climbable (evenly spaced); FUTURE visibly non-solid ghost; no text; transparent background.",
     vsubject={"PAST": "PAST branch ladder: lush green young branches with thick even rungs, leaf clusters, tiny blossoms and warm sap glow", "FUTURE": "FUTURE dead stump: grey twisted leafless branches, missing rungs, 35 percent ghost fade with dashed outline"})
_obj("AST-OBJ-019", "Village step stone", "256x96 px", ["PAST", "FUTURE"],
     "Village state step stone: a single rounded ledge piece; PAST is a warm cobblestone step with a tiny flower tuft and amber-highlighted top; FUTURE is a clean aqua-outlined mechanical step with a small brass gear hinge and cool glow; no text",
     "OBJ-004; state steps in Frozen Village rooms", "Top edge consistent; PAST/FUTURE differ by shape language (round/organic vs diamond/mechanical); no text; transparent background.",
     vsubject={"PAST": "PAST stone: rounded warm cobble step, cream mortar highlight, tiny orange flower tuft, soft amber glow", "FUTURE": "FUTURE mechanical step: slim aqua-edged diamond-pattern slab with brass gear hinge, cool aqua glow"})
_obj("AST-OBJ-020", "Bridge plank", "256x96 px", ["PAST", "FUTURE"],
     "Bridge state plank: one modular span piece; PAST is an intact oak plank bound in cream rope with a warm highlight and small brass nail heads; FUTURE is a short snapped plank with frayed rope, 35 percent ghost fade and dashed outline; no text",
     "OBJ-004; state spans in Broken Bridge rooms", "PAST solid vs FUTURE broken ghost obvious; no text; transparent background.",
     vsubject={"PAST": "PAST plank: solid oak plank with rope lashings, brass nails, warm lantern highlight, full opacity", "FUTURE": "FUTURE broken plank: short snapped half-plank, frayed rope ends, 35 percent ghost fade, dashed outline"})
_obj("AST-OBJ-021", "Railworks gear lift", "256x256 px", ["PAST", "FUTURE"],
     "Railworks state lift platform: PAST is a wooden-framed platform with rope pulley and warm oil-lamp, sturdy and simple; FUTURE is a brass gear-driven lift platform with aqua pulse inlay and round gear wheels at its corners; no text",
     "OBJ-004; state gear lifts in Railworks rooms", "Platform top consistent; PAST/FUTURE distinct materials and silhouette details; no text; transparent background.",
     vsubject={"PAST": "PAST lift: warm oak-framed platform, rope pulley and wooden wheel, small oil lamp with amber glow", "FUTURE": "FUTURE lift: brass platform with four round gear wheels, aqua pulse inlay lines, cool glow"})
_obj("AST-OBJ-022", "Giant heart lantern", "384x384 px", ["SLEEPING", "PULSE", "AWAKE"],
     "Sleeping Giant heart lantern: a round mossy stone-and-brass lantern shaped like a gentle heart, with four brass petals shutters, small root-legs and a warm core; SLEEPING is dim with petals closed and a faint ember; PULSE has petals half-open with warm amber-aqua pulse rings and gentle inner glow; AWAKE has petals fully open, a bright gold-aqua core with soft ridges, tiny blossoms at roots and small aurora ribbons; no text",
     "OBJ-016; MECH-GIANT; SCR-PLAY-01, SCR-CHAPTER-01 REST-06", "Gentle heartbeat lantern, not anatomical heart; states distinct; no text; transparent background.",
     vsubject={"SLEEPING": "sleeping: closed brass petal shutters around a dim warm ember, mossy stone rim, faint dust", "PULSE": "pulsing: petals half-open, warm amber-aqua glow with two soft ring ripples, small roots lifting, tiny sparks", "AWAKE": "awake: petals fully open, radiant gold-aqua core, tiny blossoms at roots, curving aurora ribbons, small halo"})
_obj("AST-OBJ-023", "First Clock plaque", "384x256 px", ["STOPPED", "READY"],
     "First Clock base plaque: a curved brass-and-ivory pedestal face with a small open-clock emblem, six radial petal notches and a tiny pendulum-heart; STOPPED is dim indigo with hands closed and petals shut; READY glows sunrise gold-rose with hands sweeping upward and petals open; no text or numerals",
     "LVL-04-08 First Clock pedestal, SCR-CHAPTER-01 REST-07", "No text/numerals; STOPPED vs READY distinct; reads at 64 px; transparent background.",
     vsubject={"STOPPED": "stopped plaque: dim indigo glass, hands resting down, petals shut, cool rim, tiny star dots", "READY": "ready plaque: sunrise gold-rose glow, hands sweeping upward, petals open, small radiating rays and aqua inner line"})
_obj("AST-OBJ-024", "Chrono arch doorway", "256x448 px", ["PAST", "FUTURE"],
     "Chrono arch doorway: a decorative room-exit threshold arch; PAST is a rounded amber-stone arch with sun-circle reliefs, warm cream light inside and tiny ivy; FUTURE is an angular aqua-brass arch with diamond fretwork, cool light and small gear keystones; no text",
     "Room exit transitions (non-colliding decoration); SCR-PLAY-01", "Both arches read as doorways; shape language circle vs diamond not colour-only; no text; transparent background.",
     vsubject={"PAST": "PAST arch: rounded amber-stone doorway arch with carved circle suns, warm cream inner light, tiny ivy sprigs", "FUTURE": "FUTURE arch: angular aqua-and-brass doorway arch with diamond fretwork, gear keystone, cool aqua inner light"})

# ---------------------------------------------------------------------------
# Batch 6 - VFX / particles
# ---------------------------------------------------------------------------
def _vfx(id, name, variants, subject, used, acceptance, **kw):
    A(_asset(id, name, "VFX", kw.pop("size", "256x256 px"), variants, subject, used, acceptance,
             rep="vfx", slicing="single sprite", sorting="World/VFX or UI/VFX", batch="Batch 6 - VFX", **kw))

_vfx("AST-VFX-001", "Spark tick", [""],
     "step-1 reward spark: crisp four-point star #F2C96B with cream #FFE7A8 core and brass #D9A441 edge, soft radial glow, clean transparent background, slightly chunky hand-crafted feel",
     "DM-001/003/015; ANM-VFX-001; colour-combo step 1", "4-point star count = 1; palette C5 step 1; reads at 16 px; transparent centre/background.", size="128x128 px")
_vfx("AST-VFX-002", "Pop ring", [""],
     "step-2 reward ring: thick rounded expanding ring #FFD28A to #F5A65B with four small cream dots at cardinal points and soft glow, hollow transparent centre",
     "DM-002/010; ANM-VFX-002; colour-combo step 2", "Ring is hollow, even thickness, 4 dots, step-2 palette; transparent centre and background.", size="256x256 px")
_vfx("AST-VFX-003", "Gear bloom", [""],
     "step-3 reward burst: stylized 8-tooth gear-bloom of aqua #55D6C2 and glow #9FF3E6 with cream triangular petal rays and a bright center, soft radial glow, stylized round teeth not sharp",
     "DM-004/005/007/014; ANM-VFX-003; colour-combo step 3", "8 rounded teeth; aqua palette; triangle pattern backup; transparent background.", size="256x256 px")
_vfx("AST-VFX-004", "Ribbon burst", [""],
     "step-4 reward ribbon burst: two interlocked ribbon loops and small chevron shards in bright aqua #8BE9FF, pale #D6FAFF highlight and ink outline, plus two linked ring shapes, soft glow",
     "DM-006/008/013; ANM-VFX-004; colour-combo step 4", "Ribbon links + chevrons visible; step-4 palette; transparent background.", size="256x256 px")
_vfx("AST-VFX-005", "Clock-bloom confetti", ["GOLD", "AQUA", "VIOLET"],
     "step-5 payoff confetti pieces: small chunky shapes mixing clock hands, tiny gears, petals and curved ribbon bits, soft hand-painted highlights, transparent background; GOLD sheet uses cream-gold #FFE27A/#FFF6C9; AQUA sheet uses #55D6C2/#8BE9FF; VIOLET sheet uses #B58CFF/#F7B7C8",
     "DM-017; ANM-VFX-005; colour-combo step 5", "8-12 distinct confetti pieces on a 4x3 grid, none touching edges; palette per variant; transparent background.",
     size="512x512 px", vsubject={"GOLD": "GOLD set: 12 confetti pieces in cream, sun-gold #FFE27A and #FFF6C9, warm highlights", "AQUA": "AQUA set: 12 confetti pieces in aqua #55D6C2, #8BE9FF, #D6FAFF, cool highlights", "VIOLET": "VIOLET set: 12 confetti pieces in violet #B58CFF, pink #F7B7C8, cream, soft highlights"})
_vfx("AST-VFX-006", "Milestone halo", [""],
     "step-6 milestone halo: large soft concentric ring halo with alternating dawn-amber #FFB86B and aqua #8BE9FF rim, gentle radial streaks, tiny petal and star notches, hollow transparent centre, soft outer glow",
     "DM-018/020/021/022; ANM-VFX-006; colour-combo step 6", "Concentric rings readable; hollow centre; dawn-amber to aqua gradient; transparent background.", size="512x512 px")
_vfx("AST-VFX-007", "Dust mote", [""],
     "tiny warm dust mote: soft cream-gold glowing speck with tiny highlight and faint tail, painterly, transparent background",
     "Ambient foreground layers; ANM-ENV-* particles", "Soft speck reads at 8-16 px; no hard edges; transparent background.", size="64x64 px")
_vfx("AST-VFX-008", "Firefly", [""],
     "friendly firefly mote: soft lime-gold core #FFE27A with tiny teal wing flecks and a gentle halo, hand-painted, transparent background",
     "Forest ambient layers; ANM-ENV-*", "Warm glow, tiny wings; readable at 12 px; transparent background.", size="64x64 px")
_vfx("AST-VFX-009", "Leaf particle", ["PAST", "FUTURE"],
     "leaf particle sheet: two rounded storybook leaves, one per variant in separate files; PAST is a fresh green leaf with a small pink blossom; FUTURE is a dry curled grey-amber leaf; both with soft top-left highlight and ink outline, transparent background",
     "Forest ambient layers; ANM-ENV-*", "Single leaf centered, not touching edges, distinct fresh vs dry silhouette; transparent background.", size="128x128 px",
     vsubject={"PAST": "PAST leaf: fresh rounded green leaf with cream midrib and tiny pink blossom at stem", "FUTURE": "FUTURE leaf: dry curled grey-amber leaf with a small tear and thin stem"})
_vfx("AST-VFX-010", "Snow crystal", [""],
     "soft snow sparkle particle: rounded six-arm cream-white #F3FAFF crystal with frosted aqua inner glint, minimal and chunky, transparent background",
     "Village ambient layers; ANM-ENV-*", "6 rounded arms, chunky enough for 16 px; transparent background.", size="64x64 px")
_vfx("AST-VFX-011", "Seam shard", ["AMBER", "AQUA"],
     "time seam shard sheet: small rounded paper-thin triangular/diamond shards with soft glow, one colour per file, transparent background; AMBER in #F5A65B/#FFD28A; AQUA in #55D6C2/#9FF3E6",
     "OBJ-015 seam ribbon; ANM-GP-013; DM-009", "5 shards on a 3x2 grid with gaps; palette per variant; transparent background.", size="128x128 px",
     vsubject={"AMBER": "AMBER shards: five small rounded paper-like shards in #F5A65B with cream #FFD28A edges", "AQUA": "AQUA shards: five small rounded paper-like shards in #55D6C2 with pale #9FF3E6 edges"})
_vfx("AST-VFX-012", "Rewind swirl", [""],
     "rewind comfort swirl: soft rounded counter-clockwise spiral of teal #123B45, aqua #8BE9FF and cream #F7EEDB wisps around a tiny calm lantern spark, translucent, gentle not dizzying, transparent background",
     "DM-012; ANM-UI-053; Rewind overlay", "Spiral reads as gentle clock rewind not vortex of doom; transparent centre; transparent background.", size="512x512 px")
_vfx("AST-VFX-013", "Hint arrow glow", [""],
     "hint pointer glow: soft rounded golden arrowhead #FFE27A with cream core, faint dotted trail and a small ring at the tail, gentle glow, transparent background",
     "DM-016; ANM-UI-058; Hint highlight", "Arrow points right (rotated in engine); clean shape; transparent background.", size="256x128 px")
_vfx("AST-VFX-014", "Sync pulse ring", [""],
     "sync pulse ring: thin bright aqua-white #D6FAFF ring with four tiny diamond nodes and a soft trailing arc like a ripple of linked beat, transparent centre",
     "DM-005; ANM-VFX-008; Sync pulse ribbon", "Hollow, thin enough to overlay without hiding markers; transparent background.", size="256x256 px")
_vfx("AST-VFX-015", "Blossom petal", [""],
     "tiny violet blossom petal particle: rounded teardrop petal in #B58CFF fading to cream-pink #F7B7C8 with soft highlight and tiny gold vein, transparent background",
     "DM-018/021/022; ANM-VFX-010/011; Echo Blossom particles", "Single petal, soft edges, transparent background.", size="64x64 px")
_vfx("AST-VFX-016", "Aurora ribbon", [""],
     "aurora ribbon strip: long soft translucent ribbon of aqua #55D6C2, violet #B58CFF and dawn gold #FFC266 with gentle inner star specks, feathered ends, transparent background",
     "DM-018/020/021; REST-06/07; ANM-VFX-006", "Soft feathered ribbon; no hard rectangle edges; transparent background.", size="1024x256 px")
_vfx("AST-VFX-017", "Brass spark trail", [""],
     "brass spark trail texture: short curved trail of fading golden spark dots and two tiny gear flecks, cream core to transparent tail, painterly, transparent background",
     "Nudge arc ripples, Kicker rail pulses, DOM-001", "Trail fades cleanly to transparent; no hard box; usable rotated.", size="256x64 px")
_vfx("AST-VFX-018", "Soft light shaft", [""],
     "soft light shaft: warm cream-gold diagonal volumetric beam with feathered rounded edges and faint dust specks, translucent, transparent background",
     "Foreground ambient layers; Clocktower/First Clock light shafts", "Feathered, no visible rectangle edge, alpha <= 45 percent at centre; transparent background.", size="512x1024 px")

# ---------------------------------------------------------------------------
# Batch 7 - Store / launch assets (generated)
# ---------------------------------------------------------------------------
STORE = [
    _asset("AST-STORE-001", "Main capsule", "STORE", "1232x706 px opaque PNG", [""],
           "Steam main capsule art, painterly storybook 2.5D key art: tiny Pendo (round brass body, teal belly, big amber eyes, chest pendulum-heart, oversized winding key, cream scarf) standing on a foreground brass gear, looking up at an enormous ornate Chronal pendulum bob split into warm amber Past on the left and cool aqua Future on the right, with the teal-and-brass clock tower interior opening to a young green forest and a thawing copper-roofed village on either side, dawn light behind; strong readable silhouette, title text area kept calm in upper third; NO lettering in image",
           "Steam store main capsule; store page", "1232x706 opaque; Pendo readable at 200 px wide; amber/aqua pendulum unmistakable; centre-left composition safe under store overlays; no text baked.", fmt="PNG, sRGB, opaque", comp="Pendo lower-left, giant split pendulum centre-right, calm upper third for live title overlay", imp="PNG source at 1232x706; sRGB; opaque; no mipmaps", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-002", "Small capsule", "STORE", "462x174 px opaque PNG", [""],
           "compact Steam small capsule: close-up of Pendo's joyful face and chest pendulum-heart at left, a huge split amber/aqua Chronal bob with small clock hand at right, deep teal background with warm dawn rim; bold simple shapes readable tiny; NO lettering",
           "Steam small capsule; library lists", "Reads at 231x87; Pendo and split pendulum visible; no text; palette match.", fmt="PNG, sRGB, opaque", comp="Close-up Pendo left third, split bob right two-thirds, uncluttered center", imp="PNG source at 462x174; sRGB; opaque", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-003", "Header capsule", "STORE", "920x430 px opaque PNG", [""],
           "Steam header capsule: wide diorama cross-section, Pendo tiny at lower-left on a brass rail, giant clock tower with turning gears and a glowing pendulum in the middle, forest and frozen village cameos at right, honey light rays; calm dark-teal band at top and bottom for overlays; NO lettering",
           "Steam header capsule; store widgets", "920x430 opaque; key art reads at 460x215; Pendo silhouette and clock tower clear; no text.", fmt="PNG, sRGB, opaque", comp="Wide layered diorama, Pendo lower-left, tower center, calm top band", imp="PNG source at 920x430; sRGB; opaque", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-004", "Library capsule (vertical)", "STORE", "600x900 px opaque PNG", [""],
           "vertical Steam library capsule: Pendo standing at the bottom of a tall clock-tower shaft looking up at a massive glowing pendulum bob that arcs between amber Past light at left and aqua Future light at right; gears frame the top, a tiny door of dawn at the very top; rich teal and brass, strong vertical composition; NO lettering",
           "Steam library capsule", "600x900 opaque; reads at 200x300; vertical arc composition; no text; palette consistent with main capsule.", fmt="PNG, sRGB, opaque", comp="Tall vertical tower shaft, Pendo bottom third, bob upper third, dawn door top", imp="PNG source at 600x900; sRGB; opaque", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-005", "Library hero panorama", "STORE", "3840x1240 px opaque PNG", [""],
           "ultra-wide Steam library hero panorama: a sweeping cutaway of Chronora's regions arranged left to right - clock tower, young forest, thawing village, mended bridge, glowing railworks, waking giant, and the First Clock summit at far right - connected by a graceful arc of a giant pendulum's golden light; tiny Pendo silhouette walking along a foreground brass rail near the left third; rich teal, brass, amber and aqua palette, dawn at the right; NO lettering, no logos",
           "Steam library hero banner; store page background", "3840x1240 opaque; all seven regions recognizable; left third has clear calm space for live logo; no text; seamless panoramic composition.", fmt="PNG, sRGB, opaque", comp="Ultra-wide panorama, calm left third, region progression left to right, dawn far right", imp="PNG source at 3840x1240; sRGB; opaque; downsample carefully", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-006", "Library logo emblem", "STORE", "1280x720 px transparent PNG", [""],
           "store logo lockup emblem, text-free version: a large ornate brass pendulum bob shaped like a clock with soft hands (no numerals) swinging on a teal ribbon that curls into Pendo's winding key; amber circle and aqua diamond badges flank the bob; subtle gear and blossom ornaments; transparent background, generous safe margins; NO lettering (title is typeset live by the store page/capsule team using Fraunces)",
           "Steam library logo slot, press kit, store page logo area", "Transparent background; reads at 256 px wide; no letters/numerals; clean edges; palette match.", fmt="PNG, sRGB, alpha", comp="Centered emblem with 15 percent transparent margin", imp="PNG source at 1280x720; sRGB; alpha; no mipmaps", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-007", "Preview video (30 s)", "STORE", "30 s, 1920x1080, 60 fps MP4 (H.264) + timed storyboard/audio brief", [""],
           "30-second preview video storyboard and generation brief (video editor/animation brief, not a single still): 0-3 s hook - Pendo pushes a huge pendulum and time blooms through a dead forest; 3-8 s nudge/pump/catch demo with clear 'PUMP +1' / 'CATCH' labels as live text; 8-14 s Frozen Village rescue with Past/Future badge; 14-20 s Kicker chain and Drive Drum extending the Broken Bridge; 20-26 s Sleeping Giant wake + four-pendulum First Clock dawn; 26-30 s logo emblem, restored world, 'Wishlist / Out now' call-to-action card (copy added in editing, not generated). No fake gameplay, no misleading claims, no unearned rewards.",
           "Steam store page preview video, social/press", "30.0 s duration; gameplay is real capture or matches shipped mechanics; first 3 s contain the nudge+world-bloom hook; no text baked by generator (added in edit); no guaranteed claims; audio -16 LUFS.", fmt="MP4 (H.264), 1920x1080, 60 fps, stereo AAC 320 kbps", comp="16:9, gameplay capture framed with 5 percent safe margins, storyboard timings above", imp="Upload per store specification; keep 60 fps master and 1080p delivery", batch="Batch 7 - Store and launch assets"),
    _asset("AST-STORE-008", "Preview video thumbnail", "STORE", "1920x1080 px opaque PNG", [""],
           "preview video thumbnail: Pendo mid-nudge at a Tempo Post, the giant pendulum bob above glowing amber-to-aqua, a looping arc of light spreading into a restored young forest behind, bright four-point brass spark at the post, cinematic storybook lighting, bold readable composition, NO lettering (title overlay added by store/video team)",
           "Steam preview video thumbnail, press kit", "1920x1080; Pendo and arc readable at 320x180; no text; matches shipped palette and 2.5D look.", fmt="PNG, sRGB, opaque", comp="Pendo lower-left, arc leading to glowing restored world upper-right, spark at action point", imp="PNG source at 1920x1080; sRGB; opaque", batch="Batch 7 - Store and launch assets"),
]

# Source-only assets: fonts and captured screenshots.
FONTS = [
    {"id": "AST-FONT-001", "name": "Fraunces (variable; SemiBold 600 & Bold 700 instances)", "type": "Display font", "source": "Undercase Type / Google Fonts; SIL Open Font License 1.1", "target": "TTF/OTF static instances 600, 700 + fallback Georgia/serif", "used": "Titles, chapter names, logo live text, big numerals, seals", "status": "Source only - no prompt"},
    {"id": "AST-FONT-002", "name": "Atkinson Hyperlegible (Regular 400 & Bold 700)", "type": "Body/UI font", "source": "Braille Institute of America / Google Fonts; SIL Open Font License 1.1", "target": "TTF static 400, 700 + fallback Arial/sans-serif", "used": "All body text, UI labels, dialogue, hints, captions, settings", "status": "Source only - no prompt"},
]

# Screenshots are captured from the release build; plan owned by release-legal.md.
SCREENSHOTS = [
    {"id": "SHOT-01", "caption": "A tiny Keeper, a very big swing", "feature": "Nudge and catch pendulum control", "source": "In-game LVL-01-05 with live HUD"},
    {"id": "SHOT-02", "caption": "Hold the Past. Cross the bridge.", "feature": "Chronal pendulum and Time Lock", "source": "In-game LVL-02-01"},
    {"id": "SHOT-03", "caption": "Free a moment between times", "feature": "Frost Finch rescue in Frozen Village", "source": "In-game LVL-02-05"},
    {"id": "SHOT-04", "caption": "One swing wakes the next", "feature": "Kicker chain and Drive Drum", "source": "In-game LVL-03-03"},
    {"id": "SHOT-05", "caption": "Three heartbeats, one breath", "feature": "Three-pendulum Grand Harmony", "source": "In-game LVL-04-03"},
    {"id": "SHOT-06", "caption": "Make the first swing", "feature": "Four-Beat Dawn finale and restoration", "source": "In-game LVL-04-08"},
]

CATEGORY_LABEL = {
    "UI": "UI and brand", "MAP": "Atlas / map", "CHAR": "Characters and creatures", "ENV": "Environment layers and landmarks",
    "OBJ": "Gameplay objects", "VFX": "VFX and particles", "STORE": "Store and launch art",
}


def output_ids(asset):
    vs = asset["variants"]
    if len(vs) == 1 and vs[0] == "":
        return [asset["id"]]
    return [f"{asset['id']}-{v}" for v in vs]


def count_visual():
    c = {}
    for a in ASSETS + STORE:
        c[a["cat"]] = c.get(a["cat"], 0) + len(output_ids(a))
    c["base_assets"] = len(ASSETS) + len(STORE)
    c["total_outputs"] = sum(len(output_ids(a)) for a in ASSETS + STORE)
    return c


if __name__ == "__main__":
    ids = [a["id"] for a in ASSETS + STORE]
    assert len(ids) == len(set(ids)), "duplicate base asset ids"
    for a in ASSETS + STORE:
        assert a["id"] not in ("AST-019-replaced",)
    print(count_visual())
