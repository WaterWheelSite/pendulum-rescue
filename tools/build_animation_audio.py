#!/usr/bin/env python3
"""Build animation-audio.md from tools/spec_anim.py and tools/spec_audio.py."""
from __future__ import annotations
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_anim import ANIMS  # noqa: E402
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402


def md(s):
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def build():
    L = []
    A = L.append
    sheets = [a for a in ANIMS if a["kind"] == "sheet"]
    procs = [a for a in ANIMS if a["kind"] == "procedure"]
    cnt = Counter(a["id"].split("-")[1] for a in ANIMS)
    sfx_out = sum(len(s["variants"]) for s in SFX)
    stems = sum(len(m["layers"]) for m in MUSIC)
    A("# Animation and Audio — Pendulum Rescue: The Clock That Forgot Time\n")
    A("Owner module: Animation and audio. This file owns animation definitions, character/object/UI/ambient motion specs, SFX/music assets, mixing, sound-off substitutes and haptics. The intensity ladder, pitch-escalation psychology, quiet-dip rule and colour-combo values are owned by `references/game-feel-and-reward.md` and `reward-map.md`; art direction and asset tokens by `art-assets.md`; measurable motion/flash/sound limits by `accessibility-localization.md`. All durations are `ASM` starting values unless measured.\n")
    A(f"**Coverage:** {len(ANIMS)} animations ({cnt['UI']} UI/map, {cnt['CHAR']} character sheets, {cnt['OBJ']} object sheets, {cnt['GP']} gameplay timelines, {cnt['VFX']} VFX timelines, {cnt['ENV']} ambient layer loops), {len(SFX)} SFX bases = **{sfx_out} SFX variant outputs**, {len(MUSIC)} music cues = **{stems} stems/layers**, and **{len(HAPTICS)} haptic patterns**. {len(sheets)} animations are frame-based sprite sheets with prompts in `asset-engine.md` Batch 8; {len(procs)} are engine-tweened/shaders/pooled-particle procedures with implementation rows in `asset-engine.md` §12.3. Every ID also resolves in `registers/id-registry.md`.\n")
    A("**Feedback latency:** every accepted input begins visible feedback within **100 ms** (game-feel hard rule). Button press travel starts immediately and completes in ≤ 80 ms. No animation is the sole carrier of gameplay information: every state also has a shape, text, icon or caption backup.\n")

    A("## 1. Animation principles and 2.5D motion rules\n")
    A("- **Animate what communicates** state, character, input or payoff; decorative loops are cheap and pausable. No motion blur baked into sprites.\n- **Anticipation → action → follow-through:** object animations use a small pre-move (1–2 frames), a clear action, and a soft overshoot; loops return seamlessly to frame 1.\n- **Depth from the 2.5D look:** sprites carry baked top-left 45° lighting, 3-layer construction (shadow/body/highlight), 4 px ink outline and soft bottom-right shadow (`art-assets.md`). Runtime motion adds parallax at fixed factors (far 0.10, mid 0.30, near 0.60, gameplay 1.00, foreground 1.25) and depth scale (0.75, 0.88, 0.96, 1.00, 1.08).\n- **Buttons:** every button uses real state animation: idle breathing (subtle 1.5 px, 1.8 s loop), hover, focus ring pulse, press-down travelling exactly its bevel height (primary 10 px in 70 ms), release spring-back with 12 % overshoot in 180 ms, disabled (instant plate + no loop), locked wiggle (300 ms), success flash (350 ms), error shake (280 ms). Primary/secondary/icon/tab/level-node components share these ANM IDs (`ANM-UI-007..016`, `ANM-UI-022`, `ANM-UI-064`) so no interactive component is colour-change-only.\n- **No animation may stick:** every row specifies an interrupt and a deterministic end state; the domain state is authoritative (e.g., pendulum transforms read domain phase). Pause/Hint/Story freeze all gameplay/ambient transforms at their current values.\n- **Reduced motion** replaces shake, zoom, slow-motion, bounce, parallax drift, ambient loops, particles and flash with static outlines, final-state sprite swaps, colour cards and captions. Essential timing information (Sync Lane marker positions, bob position, seam countdown) **remains exact** because it is gameplay information, not decoration; trails/glow pulses are removed.\n- **Photosensitivity:** no more than 3 flashes per second, no full-screen white flashes, no rapid alternating full-field luminance; brightest reward flashes are small local sprites. Review frame-by-frame (`TC-A11Y-005`).\n")

    A("## 2. Animation table (all animations)\n")
    A("`Kind`: **sheet** = generated frame sheet (one prompt each in `asset-engine.md` Batch 8); **procedure** = engine timeline/shader/pooled particles with implementation row in `asset-engine.md` §12.3. Frame-based rows list frames, grid, cell size and fps in the Description.\n")
    A("| Anim ID | Target | Trigger | Description (sheet: frames / grid / cell / fps) | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for a in ANIMS:
        desc = a["description"]
        if a["kind"] == "sheet":
            desc = f"{desc} [SHEET: {a['frames']} frames, {a['cols']}x{a['rows']} grid, {a['frame_size']} cells, {a['fps']} fps, {'loop' if a['loop'] else 'once'}]"
        A(f"| `{a['id']}` | {md(a['target'])} | {md(a['trigger'])} | {md(desc)} | {a['duration_ms']} | {md(a['easing'])} | {'Yes' if a['loop'] else 'No'} | {md(a['layers'])} | {md(a['interrupt'])} | {md(a['reduced'])} | {md(a['sound'] or '—')} | {md(a['haptic'] or '—')} | {a['priority']} |")
    A("")

    A("## 3. Coverage map and key sequences\n")
    A("| Required category | Covered by | Count / note |")
    A("|---|---|---|")
    A(f"| App / screen transitions | `ANM-UI-001..006`, `ANM-UI-060..061`, `ANM-UI-062` | Fade in/out, popup, toast, pause, loading; every screen has at least one transition (`screens-and-ui.md`). |")
    A(f"| Menu and UI controls | `ANM-UI-007..024`, `ANM-UI-029..042`, `ANM-UI-046..047`, `ANM-UI-056..059`, `ANM-UI-062..063` | Full button/toggle/slider/tab/card/progress/focus/scroll/confirmation state set; focus ring shared by all interactive elements. |")
    A(f"| Atlas / map | `ANM-UI-064..068`, `ANM-UI-069..070` | Node unlock, path draw, Pendo marker move, region reveal, ambient shimmer, menu gear drift. |")
    A(f"| Gameplay objects | `ANM-OBJ-001..015` (sheets) + `ANM-GP-001..019` | Every gameplay object has idle/action/spawn/remove equivalents: pendulum swing, bob pulse, posts, drum, bell, gate, lift, bridge, blossom, lantern, exit lamp, wisp idle/touch, seam, post, platform restore. |")
    A(f"| Characters | `ANM-CHAR-001..027` | Pendo 11, Tock 4, Wren 3, Morrow 2, six rescued creatures 6, Sleeping Giant 1; portraits/creature cards in `ast-art` (`AST-CHAR-*`). |")
    A(f"| Feedback juice | `ANM-GP-002..006`, `ANM-VFX-001..012` | Squash/arc ripples, rings, gear bloom, ribbon, confetti, halo, quiet dip, slow-mo (`ANM-UI-050`), camera drift (`ANM-GP-019`). |")
    A(f"| Win and rewind sequences | `ANM-UI-050..052`, `ANM-UI-053..055`, `ANM-CHAR-008`, `ANM-VFX-005`, `ANM-GP-018` | Complete: quiet dip → slow-mo 0.35× 600 ms → cheer → confetti/ribbons → seal/summary → buttons at 2.0 s; Rewind: swirl 0.5 s → fade in 0.3 s → cleanup 0.25 s; input by ≤ 0.8 s. |")
    A(f"| Tutorial | `ANM-UI-035..039`, `ANM-CHAR-013` | Hand tap, arrows, ring pulse, wrong-input wobble, key-chip press, Tock guide-point; skip/replay are UI controls. |")
    A(f"| Reward moments | `ANM-UI-048..052`, `ANM-UI-031..034`, `ANM-VFX-001..012`, `ANM-CHAR-008`, `ANM-CHAR-012..027` | Chapter restoration, seals, Echo cards, count-ups, creature rescues, Giant wake. |")
    A(f"| Ambient layers | `ANM-ENV-001..028` | 7 regions × 4 layers (far/mid/near/foreground), each with parallax factor, loop length, STOPPED/RESTORED switch, pause rule and reduced-motion static alternative. |")
    A(f"| Colour-combo steps | `ANM-VFX-001..006` paired with `DM-001..DM-022` | Step 1 Tick, 2 Pop, 3 Burst, 4 Chain, 5 Payoff, 6 Milestone; pitches C5/D5/E5/G5/A5/C6; sounds and shapes per `reward-map.md`. |")
    A("")
    A("### Win sequence (room complete) timeline\n")
    A("| Window | Event | IDs |")
    A("|---|---|---|")
    A("| −200–0 ms | Quiet dip: music ducks −6 dB to pad; emitters pause; slight world dim | `ANM-VFX-007` |")
    A("| 0–200 ms | Complete latches; input locked; slow-mo begins (0.35× presentation for 600 ms); HUD fades to 70 % | `ANM-UI-050` |")
    A("| 200–800 ms | Slow-motion holds; Pendo cheer starts; seal begins press; exit chronolamp blooms | `ANM-CHAR-008`, `ANM-UI-031`, `ANM-OBJ-007` |")
    A("| 800–2000 ms | Confetti/ribbons fan; seal presses; afterglow summary counts rescued/Blossoms; music swell peaks | `ANM-VFX-005`, `ANM-UI-051`, `ANM-UI-031` |")
    A("| 2000 ms | Summary holds; Continue (focused) and Atlas/skip buttons rise in | `ANM-UI-052` |")
    A("| 2000–4500 ms | Afterglow window (3–6 s): player reads results, then continues or stops cleanly; save already committed | `SCR-COMPLETE-01` |")
    A("| After continue | Exit story beat card (skippable, max 2 lines); then next room or Atlas; chapter 8 rooms lead to `DM-018` restoration | `ANM-UI-043..045`, `ANM-UI-048..049` |")
    A("")
    A("### Rewind sequence timeline\n")
    A("| Window | Event | IDs |")
    A("|---|---|---|")
    A("| 0–500 ms | Soft swirl closes; lantern spark at centre; input ignored; HUD fades | `ANM-UI-053`, `ANM-VFX-012` |")
    A("| 500–650 ms | Snapshot restored at tick; Pendo at Anchor; domain settle begins | 0.5 s swirl ends; domain restore instant |")
    A("| 650–800 ms | Fade back in with lantern bloom; settle; input enabled at ≤ 0.8 s | `ANM-UI-054`, `ANM-OBJ-006` |")
    A("| 800–1050 ms | Residual vignette clears; HUD restored; total budget < 1.0 s to control (PARAM-014) | `ANM-UI-055` |")
    A("")

    A("## 4. Performance rules\n")
    A("- **Sprites vs skeletal:** all generated character/object animation is frame-based sprite sheets (no runtime skeletal skinning), favoring predictable cost and clean 2.5D bakes. UI and VFX are engine-tweened/shaders/pooled particles.\n- **Particles:** pools per type; max 64 active foreground particles and 96 active VFX particles in gameplay (payoff burst max 56 confetti sprites + 24 sparks); zero allocations after warm-up. Ambient particles: ≤ 24 on foreground, ≤ 8 on near/mid/far per region. All particles pause when offscreen, paused, in Hint/Story/Pause, or reduced motion is on.\n- **Ambient loops:** shader/transform-driven; only visible layers tick; far layer updates at 30 Hz (every other frame); SpriteRenderer/material property blocks avoid per-frame material instancing. No per-frame allocation in `LateUpdate` hot paths (GC target 0 B/frame steady state, PARAM/REQ-027).\n- **Atlas limits:** UI atlases 2048×2048 max; character sheets kept in per-character atlases ≤ 4096×4096; environment layers individual (not atlased) at 1920×1080 BC7; padding 4 px; no mipmaps for 1:1 2D UI; background layers no mipmaps at 1080p target, mip chain only for 21:9 downscale if needed (verify in profile).\n- **Update budget:** animation/VFX update ≤ 1.5 ms/frame at 1080p 60 FPS on min-spec target; audio DSP ≤ 10 % of frame on target hardware (`ASM-018`).\n- **Pause/visibility:** ambient, menu gears and lane motion stop on focus loss; audio ducks/mutes and restores (`ANM-UI-069`, `ANM-ENV-*`).\n")

    A("## 5. Audio direction and SFX specification\n")
    A("**Direction:** a handcrafted **clockwork chamber-folk** palette — music box/celesta, marimba, harp, felt piano, warm strings, mellow brass, glass bells, soft hand percussion and gentle clock ticks. Tempo 64–92 BPM; keys centered on C/G/D/F/A with major-pentatonic and lydian warmth. Nothing harsh, buzzy or industrial; even warnings are soft wooden notes. Every character has a non-verbal signature (Pendo: spring ticks and marimba; Tock: quick tuning-fork chirps; Wren: kettle/hum; Morrow: glasswind warming from minor to major). No sung lyrics; wordless pad/choir only where specified. No copyrighted melodies; all cues original.\n")
    A("### SFX base table\n")
    A("| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for s in SFX:
        A(f"| `{s['id']}` | {md(s['target'])} | {md(s['action'])} | {md(s['description'])} | {len(s['variants'])} ({', '.join(s['variants'])}) | {s['length_ms']} | {md(s['pitch'])} | {s['priority']} | {s['mix_group']} | {md(s['substitute'])} |")
    A("")
    A("**SFX rules:** each variant is the same sound identity with ±2–4 % pitch/timing and a different micro-texture so repeated actions do not fatigue (`references/game-feel-and-reward.md`); chain/pulse notes climb C5→D5→E5→G5→A5→C6; soft descending tones for comfort/rewind, never harsh; all critical cues have listed visual substitutes. Individual variant prompts are in `asset-engine.md` Batch 9.\n")

    A("## 6. Music system\n")
    A("| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |")
    A("|---|---|---|---|---|---|---|---|---|")
    for m in MUSIC:
        for suffix, lname, ldesc in m["layers"]:
            if len(m["layers"]) == 1:
                track = f"{m['id']} {m['title']}"
                when = m["when"]
            else:
                track = f"{m['id']}-{suffix} {m['title']} / {suffix.lower()}"
                when = f"{m['when']} — {ldesc}"
            loop_txt = f"{m['loop_start_s']}–{m['loop_end_s']} s" if m["loop_end_s"] > m["loop_start_s"] else "none (one-shot)"
            A(f"| `{m['id']}` / `{m['id']}-{suffix}` | {md(track)} | {md(when)} | {md(m['mood'])} | {m['bpm']} | {md(m['key'])} | {m['length_s']} s | {loop_txt} | 1200 in / 800 out (menu enter 1000/700; pause duck 250; one-shots 50 in / 300 out) |")
    A("")
    A("**Adaptive rules:**\n- **Region rooms:** base stem loops on room load; secondary stem enters when the listed gameplay condition fires (first wake, Past state, rescue, mechanism, harmony pulses) with a 400 ms fade; melody/brass stem enters after the room's first insight (25 % progress or first phrase) so the music grows with understanding. Stems never reset on a wrong attempt; they stay aligned to the same transport clock.\n- **Finale (`MUS-013`):** `LAYER_1` starts on the first dawn pulse; `LAYER_2`, `LAYER_3`, `LAYER_4` each add on subsequent clock quarters with 300 ms fades; on the fourth quarter `MUS-011` begins with a 1200 ms crossfade while `MUS-013` sustains under the ending for 4 s then fades 1500 ms.\n- **Room complete:** current music ducks −6 dB and low-passes over 200 ms (quiet dip); `MUS-010` stinger (or `SFX-GP-023` payoff swell layered under it at lower volume) plays; after afterglow current/next region music restores over 800 ms.\n- **Chapter restoration:** quiet dip 200 ms → `MUS-009` (24 s, can end at 12 s if skipped) over the `DM-018` overlay; then Atlas/menu music fades in 1200 ms.\n- **Ending:** `MUS-013` layers stack → `MUS-011` (3:00 loop) through credits → `MUS-012` or menu fade in 1500 ms when returning to Atlas.\n- **Pause/Hint/Story:** music ducks −6 dB and low-passes (first-order 800 Hz) over 250 ms; resumes over 250 ms. Focus loss mutes master and resumes only after pause confirmation.\n- **Silence/quiet-dip points:** 200 ms before `DM-017`, `DM-018`, `DM-020`, `DM-022` first open; 120–180 ms before `DM-004` release accent and rescue final note (value owned by `references/game-feel-and-reward.md`).\n")

    A("## 7. Mixing, technical, sound-off and haptics\n")
    A("### Mixer groups and levels\n")
    A("| Group | Default level | Contents | Ducking / rules |")
    A("|---|---|---|---|")
    A("| Master | 0 dB (user 0–100 %, default 80 %) | Everything | Hard limiter at −1 dBTP; mute on focus loss until resume; master toggle in Settings. |")
    A("| Music | −6 dB (user slider) | `MUS-*` stems, region loops | Ducks −6 dB over 80 ms under payoffs/milestones, releases over 450 ms; low-pass 800 Hz and −6 dB in pause/hint/story. |")
    A("| SFX (gameplay) | −3 dB (user slider) | `SFX-GP-*`, `SFX-CHAR-016/017` | One payoff/chapter swell at a time; no stacking more than 2 simultaneous loud stingers; voice-steal oldest low-priority. |")
    A("| UI | −8 dB (user slider) | `SFX-UI-*` | Never louder than gameplay feedback; one focus tick at a time. |")
    A("| Characters | −6 dB (user slider, under SFX) | `SFX-CHAR-001..015`, `SFX-GP-024` | Chatty/non-verbal only; priority-steal oldest. |")
    A("| Captions / Accessibility bus | 0 dB (not user-adjustable; follows Master) | All critical cues mapped to `SFX`/`MUS` IDs | Feeds caption queue and sound-off visual substitutes; never blocked by muting SFX. |")
    A("")
    A("- **Loudness target:** integrated **−16 LUFS** (`ASM-020`), true peak below **−1 dBTP** for music/stingers; SFX mastered with individual peaks ≤ **−3 dBFS** so the full mix stays below −1 dBTP. Verify on every platform/device output mode (`TC-ANM-007`).\n- **Voice limit:** 24 simultaneous voices (16 one-shot SFX + 4 character + 4 music/ambient) with priority tiers P0–P3; when full, steal oldest lowest-priority voice (never steal P0 payoff or an active critical cue); per-sound instance limit 2 (except UI focus tick 1).\n- **Formats and import:** music and ambient loops OGG Vorbis quality ~0.6–0.7 (or platform-equivalent), 44.1 kHz stereo; SFX 44.1 kHz mono (stereo only for wide stingers), OGG or ADPCM; preload menu UI SFX and current region base layer; stream long music/ambient; decompress on load for low-latency SFX. Loop metadata: set loop start/end samples in importer for every looping cue; seam-check `TC-ANM-006`. Total audio memory budget ≤ 180 MB decoded/streaming cache (`ASM-018`).\n- **Audio focus / lifecycle:** on focus loss or app switch, master fades to −80 dB over 150 ms and pauses; on return resume only after the auto-Pause is acknowledged/continued. Web/touch are N/A (PC). Controller headphone/device changes rebind output gracefully (engine default).\n- **Sound-off mode:** toggling SFX/Music to 0 or muting Master leaves the whole game completable: Sync Lanes, beat markers, ghost preview, state badges, captions, outcome labels, rescue ring, mechanism animations and screen-reader announcements carry every critical cue. `TC-A11Y-003` is a full-game sound-off playthrough. Caption rules and text alternatives live in `accessibility-localization.md`.\n- **Pitch variation / anti-repetition:** per-sound variants rotate without immediate repeat; ±2–4 % random pitch (and ±3 % timing on footsteps) applied by the audio manager using a seeded presentation-only RNG that never touches domain state; variants and pitch variation stop under sound-off (no state effect).\n")
    A("### Haptics map\n")
    A("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |")
    A("|---|---|---|---|---|---|")
    for h in HAPTICS:
        A(f"| `{h[0]}` | {md(h[1])} | {md(h[2])} | {h[3]} | {md(h[4])} | {md(h[5])} |")
    A("")
    A("Haptics are optional and never the sole feedback: every haptic row has a visual/audio equivalent; the independent toggle is in Settings (`REQ-033`, `TC-A11Y-012`). Keyboard-only and mouse-only players receive the same visual/audio feedback.\n")
    A("### Audio asset list and naming\n")
    A(f"- **SFX bases:** `SFX-CHAR-001..017` ({sum(len(s['variants']) for s in SFX if s['id'].startswith('SFX-CHAR'))} outputs), `SFX-GP-001..028` ({sum(len(s['variants']) for s in SFX if s['id'].startswith('SFX-GP'))} outputs), `SFX-UI-001..023` ({sum(len(s['variants']) for s in SFX if s['id'].startswith('SFX-UI'))} outputs).\n- **Music cues/stems:** `MUS-001..013` ({stems} stems).\n- **File naming:** `sfx_char_001_v1.ogg`, `mus_002_tick.ogg`, `hap_*` are hardware patterns not files. SFX and music are original, produced to `asset-engine.md` prompts or commissioned under written work-for-hire terms (licence register `LIC-011/LIC-012`; proof kept). No third-party sound libraries are specified for launch.\n- **Acceptance:** every SFX base has variants and a substitute; every music cue has stems/loop metadata; loudness, seam, no-clipping, voice limit and sound-off are tested (`TC-ANM-005..009`).\n")

    A("## 8. Acceptance criteria\n")
    A("- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute where relevant (`§2`, `§5`).")
    A("- [x] Every category that exists (screens, buttons, objects, characters, win/rewind, tutorial, ambient layers) has real `ANM` IDs with required columns (`§2`, `§3`).")
    A("- [x] Buttons have the full state animation set with exact ms timings and depth travel (`§1`, `ANM-UI-007..016`).")
    A("- [x] Every background/foreground layer has an ambient loop ID in all 7 regions (`ANM-ENV-001..028`).")
    A("- [x] Every colour-combo step has its animation and pitch pairing (`§3`, `ANM-VFX-001..006`, `reward-map.md`).")
    A("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set (`§6`, `§7`).")
    A("- [x] Loudness target and per-platform verification are stated (`§7`; ASM-020).")
    A("- [x] Reduced-motion alternatives, photosensitivity limits and sound-off path are complete (`§1`, `§7`).")
    A("- [x] Haptics have a map, toggle and non-haptic fallback (`§7`).")
    A("- [x] Licences are recorded for every sound, track and font (`release-legal.md` licence register; fonts source-only in `asset-engine.md`).")
    A("- [ ] Runtime verification (frame timing, loop seams, loudness scan, sound-off playthrough, audio focus): **HOLD** until build exists (`OQ-005`, `TC-ANM-001..009`, `TC-A11Y-003`).\n")
    A("**Compliance note:** All animation/audio values are design specifications with honest `HOLD` runtime status. No sound or motion is the sole carrier of gameplay information; no harsh failure sounds, gambling-like jingles, ads, voices or copyrighted melodies exist. The pack lists every `ANM`, `SFX` base/variant, `MUS` cue/stem and `HAP` pattern with IDs that resolve in `asset-engine.md` and the ID registry.\n")

    (DOCS / "animation-audio.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote animation-audio.md ({len(L)} lines); ANMs={len(ANIMS)}, SFX outputs={sfx_out}, MUS stems={stems}")


if __name__ == "__main__":
    build()
