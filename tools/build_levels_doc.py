#!/usr/bin/env python3
"""Build levels.md and the 8 sample room JSON files from tools/spec_levels.py."""
from __future__ import annotations
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
import spec_levels as SL  # noqa: E402

CHAPTER_INFO = {
    "CH-01": ("The First Swing", "Clocktower of Chronora", "Move/Jump, Nudge, pump/brake, Drive Drum, Catch & Harmony, Kicker, Lift, Rift/Rewind"),
    "CH-02": ("The Lost Moments", "Forgotten Forest -> Frozen Village", "Chronal pendulum, Past/Future, Time Lock, time windows, Rescue Moments"),
    "CH-03": ("The Endless Swing", "Broken Bridge -> Resonance Railworks", "Dual-state spans, pin-and-switch, Kicker+Harmony chains, 3-pendulum mixed-period sync"),
    "CH-04": ("The Final Moment", "Sleeping Giant -> The First Clock", "Grand Harmony, multi-field/pin routing, 4-pendulum Four-Beat Dawn finale"),
}
CHAPTER_MILESTONES = {
    "CH-01": "`REST-01` (Clocktower, after `LVL-01-08`)",
    "CH-02": "`REST-02` (Forest, after `LVL-02-04`) + `REST-03` (Village, after `LVL-02-08`)",
    "CH-03": "`REST-04` (Bridge, after `LVL-03-04`) + `REST-05` (Railworks, after `LVL-03-08`)",
    "CH-04": "`REST-06` (Giant, after `LVL-04-04`) + `REST-07` (First Clock/ending, after `LVL-04-08`)",
}
TYPE_LABEL = {"tutorial": "Tutorial", "standard": "Standard", "relax": "Relax", "story_spectacle": "Story spectacle"}
TIER_TARGET = {
    "Tutorial": "90-95%",
    "Easy": "75-85%",
    "Medium": "55-70%",
    "Hard": "40-55%",
    "Expert": "30-45%",
    "Relax": "95% (no fail state exists)",
}
TIER_PSYCH = {
    "Tutorial": "Safety, clarity, first competence",
    "Easy": "Confidence through one-variable change",
    "Medium": "Insight and composition of two rules",
    "Hard": "Planning, sequencing, reading relationships",
    "Expert": "Mastery, synthesis, pride; quiet story beat follows",
    "Relax": "Calm, exploration, zero pressure",
}

def chapter_of(level):
    return CHAPTER_INFO[level[1]]

def pct_by_tier():
    out = {}
    for lv in SL.LEVELS:
        out.setdefault(lv[5], []).append(lv)
    return out

def build():
    c = SL.counts()
    tiers = pct_by_tier()
    L = []
    A = L.append
    A("# Level and Content Design — Pendulum Rescue: The Clock That Forgot Time\n")
    A("Owner module: Level and content design. This file owns chapter/room structure, difficulty curve, content unit format (`pendulum-room/1`), the 32-room launch map, the 8 fully specified sample rooms, and the content pipeline. Mechanics and numbers referenced here are owned by `mechanics.md` and `simulation.md`; story beats/music IDs are owned by `narrative.md` and `animation-audio.md`. All times and difficulty targets are `ASM` until measured in playtest.\n")
    A("## 1. Structure\n")
    A(f"**Launch content: 4 chapters × 8 handcrafted rooms = {c['total']} rooms.** Every room is a self-contained side-view diorama with a goal card, optional Echo Blossom in 12 designated rooms, a short exit story beat (`STB-001..032`), and region music. No procedural levels, endless mode, daily puzzle or post-launch live content exists in v1.0 (`DEC-010`, `DEC-014`).\n")
    A("| Chapter | Title | Regions | Rooms | New mechanics introduced | Milestone played after chapter |")
    A("|---|---|---|---|---|---|")
    for ch in SL.CHAPTERS:
        info = CHAPTER_INFO[ch["id"]]
        A(f"| `{ch['id']}` | {ch['title']} | {info[1]} | 8 (`LVL-{ch['id'][3:]}-01..08`) | {info[2]} | {CHAPTER_MILESTONES[ch['id']]} |")
    A("")
    A("### Content types and counts\n")
    A("| Type | Count | Levels | Definition |")
    A("|---|---|---|---|")
    tut = [lv[0] for lv in SL.LEVELS if lv[6] == "tutorial"]
    rel = [lv[0] for lv in SL.LEVELS if lv[6] == "relax"]
    spec = [lv[0] for lv in SL.LEVELS if lv[6] == "story_spectacle"]
    A(f"| `tutorial` | {c['tutorial']} | {', '.join('`'+x+'`' for x in tut)} | Guided first lessons; coach prompts, safe practice, no timer/fail; skippable/replayable. |")
    A(f"| `standard` | {c['standard']} | All rooms not listed as tutorial, relax or story spectacle (24 rooms) | Normal handcrafted puzzle room; optional blossom in 12 of them. |")
    A(f"| `relax` | {c['relax']} | {', '.join('`'+x+'`' for x in rel)} | No Rifts, no out-of-bounds drop, no possible Rewind; continuous safe ground and generous windows. |")
    A(f"| `story_spectacle` | {c['story_spectacle']} | {', '.join('`'+x+'`' for x in spec)} | Finale with authored dawn sequence, four-pendulum phrase and ending; still one room, no combat. |")
    A(f"| **Total** | **{c['total']}** | — | — |")
    A("")
    A("**Relief cadence:** Relax rooms are placed after each hard ramp: `LVL-02-04` after the first Chronal/rescue ramp, `LVL-03-04` between the Broken Bridge and Railworks ramps, and `LVL-04-04` between the Giant Grand Harmony and First Clock ramps. Each hard room is followed by a shorter room or a story beat.\n")
    A("**New-element cadence:** Chapter 1 front-loads the facets of one control system (one idea per room in `mechanics.md` §6). After onboarding, genuinely new mechanics/objects appear at `LVL-02-01` (Chronal/Time Lock, room 9), `LVL-02-05` (Rescue + unpinned windows, room 13), `LVL-03-01` (dual-state spans, room 17), `LVL-03-03` (Kicker+Harmony chain, room 19), `LVL-03-05` (clock lift + Future post, room 21), `LVL-04-03` (3-pendulum Grand Harmony, room 27) and `LVL-04-08` (4-pendulum finale, room 32). Visual twists occur at every region change (7 region looks; see `art-assets.md`).\n")
    A("### Difficulty tiers\n")
    A("| Tier | Rooms | Levels | Target first-try success (`ASM`) | Avg. target time (`ASM`) | Moves / time limit | Psych target |")
    A("|---|---|---|---|---|---|---|")
    for tier in ["Tutorial", "Easy", "Medium", "Hard", "Expert", "Relax"]:
        lvs = tiers.get(tier, [])
        if not lvs:
            continue
        mins = [lv[10] for lv in lvs]
        avg = sum(mins) / len(mins)
        ids = ", ".join(f"`{x[0]}`" for x in lvs[:8]) + (" ..." if len(lvs) > 8 else "")
        A(f"| {tier} | {len(lvs)} | {ids} | {TIER_TARGET[tier]} | {avg:.1f} min | None — no fail, timer or move limit | {TIER_PSYCH[tier]} |")
    A("")
    A("**Sawtooth curve:** Ramps combine at most two familiar rules plus one new twist; a relief level/room with lower cognitive load follows. Every room follows the emotional arc (Setup 0–10 s → Struggle → Insight → Payoff 2–5 s → Afterglow 3–6 s → Teaser 1–2 s) owned by `references/game-feel-and-reward.md`. First 10 rooms aim for ~90 % first-try success; mid-game aims for 50–70 % with hints available; Expert rooms aim 30–45 %. These are starting targets to validate in Gate 4 and Round 2 playtests, never promises.\n")
    A("## 2. Launch map — all 32 rooms\n")
    A("| ID | Title | Chapter / region | Tier | Type | New element | Puzzle summary | Canonical solution (brief) | Est. min | Story beat | Music | Optional |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for lv in SL.LEVELS:
        lid, ch, reg, idx, title, tier, typ, new, summ, sol, mins, beat, mus, blossom, creature = lv
        opt = []
        if blossom:
            opt.append(f"`{blossom}`")
        if creature:
            opt.append(f"`{creature}`")
        opt_txt = " + ".join(opt) if opt else "—"
        A(f"| `{lid}` | {title} | `{ch}` / {SL.REGIONS[reg]} | {tier} | {TYPE_LABEL[typ]} | {new} | {summ} | {sol} | {mins:.1f} | `{beat}` | `{mus}` | {opt_txt} |")
    A("")
    A("**Optional Echo Blossoms (12):** `BLOSSOM-001` `LVL-01-05`; `BLOSSOM-002` `LVL-01-07`; `BLOSSOM-003` `LVL-01-08`; `BLOSSOM-004` `LVL-02-03`; `BLOSSOM-005` `LVL-02-06`; `BLOSSOM-006` `LVL-02-07`; `BLOSSOM-007` `LVL-03-02`; `BLOSSOM-008` `LVL-03-05`; `BLOSSOM-009` `LVL-03-07`; `BLOSSOM-010` `LVL-04-02`; `BLOSSOM-011` `LVL-04-05`; `BLOSSOM-012` `LVL-04-07`. Each is placed on an optional but reachable route, never on the only path, never behind a hazard that forces a rewind, and never required for exit, chapter unlock or ending.\n")
    A("**Required rescues (6):** `CRT-01` Frost Finch `LVL-02-05` (Past); `CRT-02` Bell Beetle `LVL-02-07` (Future); `CRT-03` Moss Snail `LVL-03-02` (Past); `CRT-04` Lantern Moth `LVL-03-05` (Future); `CRT-05` Snow Hare `LVL-04-02` (Past); `CRT-06` Dawn Tortoise `LVL-04-06` (Future). All six use the exact rescue rule in `mechanics.md` §3.6 (hold 0.50 s within 1.25 tiles in the required state).\n")
    A("## 3. Content unit specification — `pendulum-room/1`\n")
    A("Every room is authored as a ScriptableObject for the Unity editor and exported/imported as JSON with `schema: \"pendulum-room/1\"`. Machine-readable samples live in `data/rooms/` (8 files). The loader validates before a room can be entered; the build validator rejects invalid rooms in CI.\n")
    A("| Field | Rule |")
    A("|---|---|")
    A("| `schema` | Exactly `\"pendulum-room/1\"`; bump version for breaking changes; migration required. |")
    A("| `id` | `LVL-<WW>-<NN>` unique; chapter/region/index must match the launch map. |")
    A("| `chapter`, `region`, `index`, `title` | Existing `CH-*`/`REG-*`; index 1–8; unique title within chapter. |")
    A("| `tier`, `type` | Enum from §1 (`Tutorial/Easy/Medium/Hard/Expert/Relax`; `tutorial/standard/relax/story_spectacle`). |")
    A("| `teaching` | One sentence naming the single idea or combination taught. |")
    A("| `bounds` | `width` 12–24, `height` 8–12, `x_min`/`y_min`; all entities inside bounds. |")
    A("| `spawn` | On solid ground at room start, no overlap, inside bounds. |")
    A("| `goal.required` | Array of prerequisite IDs (mechanism UIDs, creature UIDs); empty means exit is ready when reached. Every required ID must exist in the room; no required field-only condition without a reachable pin. |")
    A("| `exit` | Exactly one; pos in bounds; `requires` equals `goal.required`; trigger default 1.5×1.5. |")
    A("| `anchors` | 1–2; entrance anchor at/near spawn; solid ground, no overlap. |")
    A("| `rifts` | 0+; rects inside bounds or just below a gap; Relax rooms must have zero rifts and no drop below `y_min−2`. |")
    A("| `posts` | One per pendulum at its accessible floor; post horizontal/vertical within room; no two posts closer than 3 tiles unless nearest-post tie-break tested. |")
    A("| `pendulums` | `uid`, `kind` normal/chronal, `pivot`, `post`, `period ∈ {2,3,4}`, `mode ∈ {STOPPED,SWINGING}`, `phase ∈ [0,1)`, `k ∈ {1,2,3}`, optional `field_uid` for chronal; ≤ 4 normal + 2 chronal. At most one chronal per field. |")
    A("| `fields` | `uid`, `controller_uid` (a chronal pendulum), `initial_state ∈ {PAST,FUTURE}`; unique per room; controller's initial bob side consistent with initial state. |")
    A("| `state_objects` | `uid`, `field_uid`, `active_state ∈ {PAST,FUTURE,BOTH}`, `kind`, `rects`; solid only when active; must not overlap spawn/anchors/posts in a way that traps them. |")
    A("| `harmony_links` | 2–4 distinct pendulum UIDs, `required_pulses ∈ {1,2,3}`, `mode ∈ {LATCH,STEP}`, `target_mech_uid`, `max_steps`; all links have at least one authored solution reaching required pulses. |")
    A("| `kickers` | `source_uid`, `side`, `reach_required 0.5–3.0`, `effect ∈ {NUDGE,LATCH}`, target pendulum or mechanism, `pulse_dir`; source and target distinct; chains ≤ 3 hops in authored rooms. |")
    A("| `drive_drums` | `source_uid`, `side`, `reach_required 0.5–3.0`, `teeth` starts 0, `target_mech_uid`; max 3 per room. |")
    A("| `mechanisms` | `uid`, `type ∈ {GATE,LIFT,BRIDGE,CLOCK_HAND,GIANT_HEART}`, `max_steps ≥ 1`, rects/segments; no mechanism may create a required unreachable state when reset. |")
    A("| `creatures` | `uid` (`CRT-01..06`), `field_uid` required, `rescue_state`, `pos`, `required_for_goal`; exactly 6 required across launch content. |")
    A("| `blossoms` | Optional `BLOSSOM-001..012`, at most one per designated room, pos reachable; triggers active in all states unless a `field_uid` is given. |")
    A("| `solution` | Ordered canonical steps using only legal actions; every step references an existing UID or action; must reach `Complete` from the initial snapshot. |")
    A("| `hints` | `tier1` insight, `tier2` next action, `tier3` exact step; no hint reveals a step beyond the requested tier; must match `solution`. |")
    A("| `story_beat`, `music` | Existing `STB-001..032` matching the room index; existing `MUS-*`. |")
    A("| `expected_time_s`, `accessibility_variant` | Positive int; accessibility variant key/reference or `standard`. |")
    A("| **Traversal rule** | Every gap requiring a bridge/stone path is ≥ 6 tiles wide (max jump ≈ 4.4 tiles); no required gap is in the ambiguous 3.5–5.5-tile band. Relax rooms have continuous safe ground beneath every jump. |")
    A("| **Entity limits** | ≤ 40 dynamic domain entities; ≤ 4 normal + 2 Chronal pendulums; ≤ 3 kickers; ≤ 3 drums; ≤ 2 harmony gates; ≤ 2 lifts; ≤ 1 bridge; ≤ 6 state objects; ≤ 3 creatures; ≤ 3 blossoms; ≤ 2 anchors; ≤ 2 rifts; 1 exit. |")
    A("")
    A("**JSON excerpt (`data/rooms/LVL-02-01.json`, top-level keys):**\n")
    sample = SL.build_json("LVL-02-01")
    excerpt = {k: sample[k] for k in ["schema", "id", "chapter", "region", "index", "title", "tier", "type", "teaching", "bounds", "spawn", "goal", "story_beat", "music", "expected_time_s", "accessibility_variant"]}
    A("```json")
    A(json.dumps(excerpt, indent=2, ensure_ascii=False))
    A("```\n")
    A("The full sample files (including entities, solution and hints) are in `data/rooms/`: `LVL-01-01.json`, `LVL-01-03.json`, `LVL-02-01.json`, `LVL-02-04.json`, `LVL-02-05.json`, `LVL-03-03.json`, `LVL-04-03.json`, `LVL-04-08.json`. `tools/validate_package.py` checks that all 8 parse, carry `pendulum-room/1`, reference existing UIDs, and match `spec_levels.py`.\n")
    A("## 4. Sample content — 8 rooms in full\n")
    A("The Standard preset requires 5–10 sample rooms in full; **8** are specified below, covering every tier (Tutorial, Easy, Medium ×2, Relax, Hard, Expert ×2) and every existing type (tutorial, standard, relax, story_spectacle). Each sample includes layout, objects, goal, intended solution, hints, expected difficulty/time, teaching purpose, psych rationale and accessibility notes; machine-readable versions are in `data/rooms/`.\n")
    for lid in ["LVL-01-01", "LVL-01-03", "LVL-02-01", "LVL-02-04", "LVL-02-05", "LVL-03-03", "LVL-04-03", "LVL-04-08"]:
        lv = next(x for x in SL.LEVELS if x[0] == lid)
        s = SL.SAMPLES[lid]
        A(f"### {lid} — {lv[4]} ({lv[5]} / {TYPE_LABEL[lv[6]]})\n")
        A(f"- **Chapter / region:** `{lv[1]}` {chapter_of(lv)[0]} / `{lv[2]}` {SL.REGIONS[lv[2]]}")
        A(f"- **Goal:** {s['goal_human']}")
        A(f"- **Required goals (data):** {', '.join('`'+x+'`' for x in s['goal_required']) if s['goal_required'] else 'none — reach exit (or see data)'} · **Exit:** `EXIT-01` at {s['entities']['exit']['pos']}")
        A(f"- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)")
        A(f"- **Story beat / music:** `{lv[11]}` / `{lv[12]}` · **Optional:** {lv[13] or '—'} {(' / ' + lv[14]) if lv[14] else ''}")
        A(f"- **Expected difficulty:** {lv[5]} · **Target first-try success:** {TIER_TARGET[lv[5]]} (ASM) · **Expected time:** {s['expected_s']} s ({s['expected_s']/60:.1f} min; ASM)")
        A(f"- **Teaching purpose / new element:** {lv[7]}. {s['why']}")
        A("- **Psych rationale:** " + {
            "LVL-01-01": "Competence and safety (clear cause and effect, zero hazards; self-efficacy **Research**); gentle onboarding reduces threat (**Heuristic**).",
            "LVL-01-03": "Competence through visible accumulation (goal-gradient **Limited**) and clear reach feedback; pump is the core skill being celebrated (**Heuristic**).",
            "LVL-02-01": "Curiosity and autonomy: the player chooses to hold a moment; multimodal Past/Future signals support state clarity (**Research** for redundancy, **Heuristic** for design).",
            "LVL-02-04": "Calm and exploration: no fail state, no rifts; familiar time badges let the player rest and observe (**Heuristic**).",
            "LVL-02-05": "Relatedness/empathy (freeing the finch) and competence (sequencing three state needs); prosocial reward (**Limited**).",
            "LVL-03-03": "Competence and curiosity: understanding how a 4 s source wakes and aligns a 2 s target, then transferring momentum via the drum (systems insight **Limited**).",
            "LVL-04-03": "Mastery and relatedness: three swings breathing together wake the Giant's heart; quiet reflective beat after a hard chain (flow **Heuristic**, narrative warmth **Heuristic**).",
            "LVL-04-08": "Climax: synthesis of catch, pin and four-pendulum rhythm into an authored dawn; closure and awe (**Limited** closure, **Heuristic** peak-end).",
        }[lid])
        A("- **Layout:**")
        for line in s["layout"]:
            A(f"  - {line}")
        A("- **Objects and entities:**")
        e = s["entities"]
        A(f"  - Anchors: {', '.join(x['uid']+' '+str(x['pos']) for x in e['anchors'])}; Exit: {e['exit']['uid']} {e['exit']['pos']} (requires {e['exit']['requires'] or 'none'})")
        A(f"  - Posts: {', '.join(x['uid']+' ('+str(x['x'])+', '+str(x['y'])+')' for x in e['posts'])}")
        A(f"  - Pendulums: " + "; ".join(f"{p['uid']} {p['kind']} T={p['period']}s mode={p['mode']} k={p['k']} phase={p['phase']}" + (f" field={p.get('field_uid')}" if p.get('field_uid') else '') for p in e['pendulums']))
        if e["fields"]:
            A("  - Fields: " + "; ".join(f"{f['uid']} controlled by {f['controller_uid']} initial {f['initial_state']}" for f in e["fields"]))
        if e["state_objects"]:
            A("  - State objects: " + "; ".join(f"{o['uid']} active={o['active_state']} kind={o['kind']} rects={o['rects']}" for o in e["state_objects"]))
        if e["kickers"]:
            A("  - Kickers: " + "; ".join(f"{k['uid']} {k['source_uid']} {k['side']} reach≥{k['reach_required']} -> {k.get('pulse_dir')} {k.get('target_uid') or k.get('target_mech_uid')} ({k['effect']})" for k in e["kickers"]))
        if e["drive_drums"]:
            A("  - Drive drums: " + "; ".join(f"{d['uid']} {d['source_uid']} {d['side']} reach≥{d['reach_required']} teeth={d['teeth']} -> {d['target_mech_uid']}" for d in e["drive_drums"]))
        if e["harmony_links"]:
            A("  - Harmony links: " + "; ".join(f"{h['uid']} {h['pend_uids']} required={h['required_pulses']} {h['mode']} -> {h['target_mech_uid']}" for h in e["harmony_links"]))
        if e["mechanisms"]:
            A("  - Mechanisms: " + "; ".join(f"{m['uid']} {m['type']} max_steps={m['max_steps']}" + (f" rect={m['rect']}" if 'rect' in m else '') + (f" segments={m['segments']}" if 'segments' in m else '') for m in e["mechanisms"]))
        if e["creatures"]:
            A("  - Creatures: " + "; ".join(f"{x['uid']} {x['name']} at {x['pos']} rescue_state={x['rescue_state']} required={x['required_for_goal']}" for x in e["creatures"]))
        if e["blossoms"]:
            A("  - Blossoms: " + "; ".join(f"{b['uid']} at {b['pos']}" for b in e["blossoms"]))
        if e["rifts"]:
            A("  - Rifts: " + "; ".join(f"{r['uid']} rect={r['rect']} ({r.get('note','triggers Rewind')})" for r in e["rifts"]))
        if not any([e["fields"], e["state_objects"], e["kickers"], e["drive_drums"], e["harmony_links"], e["mechanisms"], e["creatures"], e["blossoms"], e["rifts"]]):
            A("  - No fields, state objects, links, kickers, drums, mechanisms, creatures, blossoms or rifts (pure wake-and-tell tutorial).")
        A("- **Intended solution:**")
        for st in s["solution"]:
            act = st.get("action", "")
            extra = ""
            if st.get("target"):
                extra += f" {st['target']}"
            if st.get("targets"):
                extra += f" {', '.join(st['targets'])}"
            if st.get("dir"):
                extra += f" {st['dir']}"
            if st.get("state"):
                extra += f" -> {st['state']}"
            A(f"  {st['step']}. **{act}{extra}** — {st.get('note','')}")
        A("- **Hints (free, unlimited, tiered):**")
        A(f"  - Tier 1 (insight): \"{s['hints']['tier1']}\"")
        A(f"  - Tier 2 (next action): \"{s['hints']['tier2']}\"")
        A(f"  - Tier 3 (exact step): \"{s['hints']['tier3']}\"")
        A(f"- **Accessibility variants:** {s['accessibility']}")
        A(f"- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/{lid}.json`; `story_beat` = `{lv[11]}`, `music` = `{lv[12]}`.\n")
    A("## 5. Content pipeline\n")
    A("1. **Authoring:** rooms are built in a Unity editor tool from prefabs/templates for the standard room shapes (bridge gap, two-post sync, Chronal bridge, rescue ledge, dual-state span, chain bay, finale dais). Designers fill the same fields as `pendulum-room/1`; the editor exports JSON. Designers do not hand-edit JSON in production.\n")
    A("2. **Template grammar before volume:** 7 reusable room templates (wake-and-tell, pump-and-drum, catch-and-sync, Chronal-pin, time-window/rescue, kicker-chain, dual-state/finale stage) are built and validated in M2 on the 8 sample rooms before authoring the remaining 24.\n")
    A("3. **Automated validation:** schema/ID/bounds/overlap/traversal-gap checks; reference checks; determinism replay of `solution` from initial snapshot (`VAL-SIM-07`); a solver/hint checker confirms that the canonical solution is legal and that hints match the solution; Echo Blossom reachability check; Relax-room no-Rift/no-drop check. Runs in editor and CI.\n")
    A("4. **Human play check:** designer plays at 0.75× and 1.0× with sound off and reduced motion; QA runs the room 5 times; game designer signs off the 'one idea' statement and reads copy aloud. Every room must be solvable from scratch without hints by at least one tester before Round 2 sign-off.\n")
    A("5. **Rejection criteria (any one rejects a room):** unsolvable or soft-lockable from initial snapshot; solution needs a mechanic not yet taught; hint contradicts solution; an unjumpable gap is in the 3.5–5.5-tile band; required rescue/blossom unreachable; Relax room can trigger Rewind; puzzle depends on sound only or on one colour only; target time out of tier tolerance by > 50 % in Round 2; duplicate idea with no new twist; goal card or copy confuses testers in ≥ 2/5 sessions.\n")
    A("6. **Production rate (`ASM`):** 2–3 finished rooms per designer-week once templates and validator exist (8 sample rooms in M2; remaining 24 rooms in 10–14 weeks including playtests and art/audio integration). Re-estimate at M2.\n")
    A("7. **Versioning and rollback:** room schema `1.0`; content packaged per chapter (`content-ch01`..`content-ch04`) with semantic build numbers; every change goes through git and the validator. A bad room in a patch is rolled back by reverting that chapter package to the previous build (no live service; update via store patch). Save data stores room IDs/flags, not scene indices, so rollback never corrupts progress. Hotfix policy in `release-legal.md` §4.\n")
    A("8. **Quality bar for release:** all 32 rooms pass automated validation; 100 % of sample solutions replay; all 32 rooms signed off in Round 2 playtest; zero open P0/P1 room defects; all hints reviewed; all 8 regions' audio/art integrated; save/suspend tested in each chapter.\n")
    A("## 6. Post-launch content\n")
    A("**N/A — no live-ops plan in v1.0 (`DEC-014`).** Pendulum Rescue is a complete premium single-player game at launch. No daily puzzle, seasonal event, paid level pack or timed content is promised. Optional post-launch backlog (soundtrack/art book, extra rooms, languages) is listed as proposals only in `release-legal.md` §2; any future content would follow the same schema, validator, ethics audit and free-completion rule. `OQ-012` owns that decision.\n")
    A("## 7. Level acceptance criteria\n")
    A("- [x] Every level has an ID, tier, type, intended solution and (where applicable) optional Blossom/rescue IDs (`§2`). Stars are N/A — no score system (`DEC-008`).")
    A("- [ ] Every launch level passes automated solver/replay or documented manual check — **HOLD**: specified in `§5`; execution awaits build/validator (`OQ-005`). Design-level canonical solutions are written for all 32 rooms and fully specified for 8 samples.")
    A(f"- [x] Required sample count (Standard 5–10) met with 8 fully specified samples (`§4`), covering Tutorial, Easy, Medium, Relax, Hard, Expert and story_spectacle.")
    A("- [x] Hint tiers are defined for all 8 samples and required for all 32 rooms in data; each matches its canonical solution at design level.")
    A("- [x] Difficulty curve shows sawtooth ramps, relief levels after hard ramps, and a new-element cadence (`§1`, `§2`).")
    A("- [x] No level requires a paid hint or purchase; hints are free and unlimited (`mechanics.md` §7).")
    A("- [x] Relax rooms have no Rift, no out-of-bounds drop and no possible Rewind (`LVL-02-04`, `LVL-03-04`, `LVL-04-04`).")
    A("- [ ] Every level's target duration is validated in playtest within tolerance — **HOLD** (`TC-CONT-006`, Round 2).")
    A("- [ ] All content units checked for solvability, soft locks and broken data — spec checks pass at package validation; runtime solver/replay **HOLD** (`TC-CONT-002/003`, `VAL-SIM-07`).")
    A("")
    A("**Compliance note:** All 32 rooms are handcrafted; no procedural generation or AI opponent exists. Room data is deterministic, ID-stable and validator-driven. Every room's solution works without payment, chance, sound-only cues or colour-only cues. Canonical solutions and timing values are design specifications pending prototype and build verification, not claimed test results.\n")
    text = "\n".join(L)
    (DOCS / "levels.md").write_text(text + "\n", encoding="utf-8")
    # JSON samples
    rdir = DOCS / "data" / "rooms"
    rdir.mkdir(parents=True, exist_ok=True)
    for lid in sorted(SL.SAMPLES):
        data = SL.build_json(lid)
        (rdir / f"{lid}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote levels.md ({len(L)} lines) and {len(SL.SAMPLES)} room JSON files")

if __name__ == "__main__":
    build()
