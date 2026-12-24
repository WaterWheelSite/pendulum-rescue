#!/usr/bin/env python3
"""Build registers/traceability.csv for Pendulum Rescue (Standard preset, all requirements + core entity IDs)."""
from __future__ import annotations
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
import spec_levels as SL  # noqa: E402

COLS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
        "asset_or_data_id", "test_id", "status", "evidence"]
ROWS = []


def row(etype, eid, req, design, system, comp, asset, test, evidence, status="Specified"):
    ROWS.append({"entity_type": etype, "entity_id": eid, "requirement_id": req, "design_id": design,
                 "system_id": system, "component_id": comp, "asset_or_data_id": asset, "test_id": test,
                 "status": status, "evidence": evidence})


# Requirement -> design/system/component/data/test mapping
REQ_ROWS = [
    ("REQ-001", "screens-and-ui.md §1-§2", "SYS-001", "ENG-INPUT-01", "AST-UI-024", "TC-UI-006", "Windows PC keyboard/mouse+gamepad flows specified; platform ASM-002."),
    ("REQ-002", "mechanics.md §2,§5", "SYS-003", "GAME-PLAYER-01", "data/rooms/LVL-01-01.json", "TC-CORE-001", "Walk/jump/coyote/buffer constants PARAM-012; placeholder sample room."),
    ("REQ-003", "mechanics.md §3.2", "SYS-003", "GAME-PEND-01", "data/rooms/LVL-01-01.json", "TC-CORE-002", "Wake/pump/brake/reverse/catch/cooldown rules; simulation §4.2."),
    ("REQ-004", "mechanics.md §3.3", "SYS-003", "GAME-PEND-01", "AST-OBJ-005", "TC-CORE-003", "k=1..3 reach; drum 3 contacts release one step."),
    ("REQ-005", "mechanics.md §3.4", "SYS-003", "GAME-HARMONY-01", "AST-UI-020", "TC-CORE-004", "W=0.20 s, LATCH/STEP, Sync Lanes + catch preview."),
    ("REQ-006", "mechanics.md §3.5", "SYS-003", "GAME-MECH-01", "AST-OBJ-006", "TC-CORE-005", "Kicker once per half-swing; UID order; 4-hop cap."),
    ("REQ-007", "mechanics.md §3.6", "SYS-003", "GAME-TIME-01", "AST-OBJ-003", "TC-CORE-006", "Chronal side polarity, 0.30 s seam, ghost/solid layers, safe push-out."),
    ("REQ-008", "mechanics.md §3.6", "SYS-003", "GAME-TIME-01", "AST-OBJ-004", "TC-CORE-007", "Time Lock only at Chronal post outside seam; unpin same phase."),
    ("REQ-009", "mechanics.md §3.6", "SYS-003", "GAME-TIME-01", "AST-CHAR-005", "TC-CORE-009", "Rescue hold 0.50 s in required state within 1.25 tiles."),
    ("REQ-010", "mechanics.md §3.1,§3.7", "SYS-004", "GAME-SESSION-01", "data/rooms/LVL-04-08.json", "TC-CORE-010", "No fail; Rewind <1 s; Undo/Reset unlimited; Complete latch/order."),
    ("REQ-011", "mechanics.md §7", "SYS-005", "GAME-HINT-01", "data/rooms/LVL-03-03.json", "TC-CORE-012", "Free unlimited tiered hints from solution; 3-rewind chip."),
    ("REQ-012", "mechanics.md §6", "SYS-006", "GAME-TUTORIAL-01", "data/rooms/LVL-01-01.json", "TC-CORE-014", "First 10 lessons, skip/replay, no timer/fail/ad."),
    ("REQ-013", "levels.md §1-§4", "SYS-002", "GAME-CONTENT-01", "data/rooms/LVL-01-01.json", "TC-CONT-001", "4x8=32 rooms; 8 samples; schema, solution, hints, types."),
    ("REQ-014", "economy.md §3-§4", "SYS-004", "GAME-SESSION-01", "AST-UI-028", "TC-CONT-005", "Linear unlocks; 12 Echo Blossoms; 5 vignettes; no currency/shop."),
    ("REQ-015", "narrative.md §4-§7", "SYS-009", "GAME-UI-01", "STB-001", "TC-NAR-001", "4 cast, 32 skippable 2-line beats, 4 mysteries, 7 restorations, one ending."),
    ("REQ-016", "reward-map.md §1-§2", "SYS-013", "GAME-AUDIO-01", "AST-VFX-005", "TC-ANM-004", "6-step colour combo C5-C6; quiet dips; reduced-motion per DM."),
    ("REQ-017", "screens-and-ui.md §1-§3", "SYS-009", "GAME-UI-01", "AST-UI-017", "TC-UI-001", "18 screens, flow, back/pause/debounce/lifecycle."),
    ("REQ-018", "screens-and-ui.md §4-§8", "SYS-010", "GAME-UI-01", "AST-UI-010", "TC-A11Y-001", "Tokens, measured contrast, typography, 2.5D depth, components."),
    ("REQ-019", "art-assets.md §1-§6", "SYS-013", "GAME-PRESENT-01", "data/asset-register.csv", "TC-ASSET-001", "5 adjectives, 6 refs, 2.5D look, 7 region looks, 155 base assets."),
    ("REQ-020", "animation-audio.md §2-§7", "SYS-008", "GAME-AUDIO-01", "ANM-CHAR-001", "TC-ANM-001", "171 ANM, 145 SFX outputs, 35 music stems, 6 haptics; full coverage map."),
    ("REQ-021", "animation-audio.md §7", "SYS-008", "GAME-AUDIO-01", "MUS-010", "TC-ANM-007", "Mixer levels, -16 LUFS, true peak < -1 dBTP, stems/ducking, haptic toggle."),
    ("REQ-022", "accessibility-localization.md §1-§5", "SYS-010", "GAME-UI-01", "AST-OBJ-016", "TC-A11Y-001", "Measured contrast, colourblind, sound-off, reduced motion, 150%, SR, captions, flash."),
    ("REQ-023", "accessibility-localization.md §6", "SYS-012", "ENG-LOC-01", "AST-FONT-002", "TC-A11Y-011", "English launch, keyed strings, Fraunces+Atkinson OFL, 40% expansion."),
    ("REQ-024", "technical-plan.md §2", "SYS-002", "GAME-CONTENT-01", "data/asset-register.csv", "TC-CONT-002", "Domain/Application/Presentation separation; ScriptableObjects+JSON; no services."),
    ("REQ-025", "simulation.md §3-§5", "SYS-003", "GAME-PEND-01", "data/rooms/LVL-02-01.json", "TC-SIM-004", "60 Hz analytic deterministic model; 100 runs x 2 device classes; snapshot digest."),
    ("REQ-026", "technical-plan.md §4", "SYS-007", "GAME-SAVE-01", "data/rooms/LVL-02-01.json", "TC-SAVE-001", "Atomic save+backup+checksum, migration, suspend snapshot, recovery UI."),
    ("REQ-027", "technical-plan.md §6", "SYS-013", "GAME-PRESENT-01", "data/asset-register.csv", "TC-PERF-001", "60 FPS target/30 floor, memory/build/load/GC budgets, 30-min soak."),
    ("REQ-028", "test-notes.md §5-§6", "SYS-016", "GAME-TOOLS-01", "test-notes.md", "TC-PT-001", "97 test cases, 2 playtest rounds, Gate 4 thresholds, 12-case smoke."),
    ("REQ-029", "ethics-audit.md §1", "SYS-009", "GAME-UI-01", "ethics-audit.md", "TC-ETH-001", "56 audit rows, EQ-01..21 PASS design, 0 FIX; no ads/IAP/random/guilt."),
    ("REQ-030", "asset-engine.md §1", "SYS-016", "GAME-TOOLS-01", "asset-engine.md", "TC-ASSET-001", "525 generated prompts + 143 non-generated rows; zero missing/prompt failures."),
    ("REQ-031", "reuse-register.csv", "SYS-016", "GAME-TOOLS-01", "reuse-register.csv", "TC-ASSET-004", "23 candidates: NEW core systems, CONFIGURE/REUSE engine packages/org tooling; evidence per row."),
    ("REQ-032", "release-legal.md §1-§5", "SYS-016", "ORG-PUBPIPE-01", "AST-STORE-001", "TC-REL-001", "Policy, store, copy, beta gates, 90-day plan, privacy, licences, IP, sign-off."),
    ("REQ-033", "screens-and-ui.md §2 settings", "SYS-010", "GAME-UI-01", "AST-UI-013", "TC-UI-010", "Independent persisted settings incl. reduced motion, high contrast, 150%, speed, captions."),
    ("REQ-034", "technical-plan.md §4,§10", "SYS-015", "GAME-SAVE-01", "data/rooms/LVL-01-01.json", "TC-PERF-008", "Local-only save, no network/PII/paths in logs; privacy inventory no data."),
]
for req, design, sysid, comp, asset, test, evidence in REQ_ROWS:
    row("requirement", req, req, design, sysid, comp, asset, test, evidence, "Specified (verification HOLD)")

# Mechanics
MECH = [
    ("MECH-001", "REQ-002", "mechanics.md §9", "SYS-003", "GAME-PLAYER-01", "ANM-CHAR-002", "TC-CORE-001"),
    ("MECH-002", "REQ-003", "mechanics.md §3.2", "SYS-003", "GAME-PEND-01", "ANM-GP-004", "TC-CORE-002"),
    ("MECH-003", "REQ-004", "mechanics.md §3.3", "SYS-003", "GAME-PEND-01", "AST-OBJ-001", "TC-CORE-003"),
    ("MECH-004", "REQ-005", "mechanics.md §3.4", "SYS-003", "GAME-HARMONY-01", "AST-UI-020", "TC-CORE-004"),
    ("MECH-005", "REQ-006", "mechanics.md §3.5", "SYS-003", "GAME-MECH-01", "AST-OBJ-006", "TC-CORE-005"),
    ("MECH-006", "REQ-004", "mechanics.md §3.3", "SYS-003", "GAME-MECH-01", "AST-OBJ-005", "TC-CORE-003"),
    ("MECH-007", "REQ-007", "mechanics.md §3.6", "SYS-003", "GAME-TIME-01", "AST-OBJ-003", "TC-CORE-006"),
    ("MECH-008", "REQ-009", "mechanics.md §3.6", "SYS-003", "GAME-TIME-01", "AST-CHAR-005", "TC-CORE-009"),
    ("MECH-009", "REQ-010", "mechanics.md §3.7", "SYS-004", "GAME-SESSION-01", "AST-UI-036", "TC-CORE-011"),
    ("MECH-010", "REQ-011", "mechanics.md §7", "SYS-005", "GAME-HINT-01", "AST-UI-034", "TC-CORE-012"),
    ("MECH-011", "REQ-005", "mechanics.md §3.4", "SYS-009", "GAME-UI-01", "AST-UI-021", "TC-UI-008"),
    ("MECH-012", "REQ-014", "mechanics.md §9", "SYS-004", "GAME-SESSION-01", "AST-OBJ-013", "TC-CONT-005"),
]
for mid, req, design, sysid, comp, asset, test in MECH:
    row("mechanic", mid, req, design, sysid, comp, asset, test, f"{mid} specified in mechanics.md §9 with rationale and tests.")

# Screens (18)
SCREENS = [
    ("SCR-BOOT-01", "AST-UI-003"), ("SCR-LOAD-01", "AST-UI-002"), ("SCR-MENU-01", "AST-UI-010"),
    ("SCR-MAP-01", "AST-MAP-001"), ("SCR-GOAL-01", "AST-UI-017"), ("SCR-PLAY-01", "AST-UI-019"),
    ("SCR-PAUSE-01", "AST-UI-017"), ("SCR-SETTINGS-01", "AST-UI-015"), ("SCR-CONTROLS-01", "AST-UI-024"),
    ("SCR-HINT-01", "AST-UI-013"), ("SCR-STORY-01", "AST-UI-026"), ("SCR-COMPLETE-01", "AST-UI-027"),
    ("SCR-CHAPTER-01", "AST-ENV-201"), ("SCR-ECHO-01", "AST-UI-028"), ("SCR-CREDITS-01", "AST-UI-002"),
    ("SCR-CONFIRM-01", "AST-UI-017"), ("SCR-ERROR-01", "AST-UI-057"), ("SCR-NOTICE-01", "AST-UI-017"),
]
for sid, asset in SCREENS:
    row("screen", sid, "REQ-017", "screens-and-ui.md §2", "SYS-009", "GAME-UI-01", asset, "TC-UI-001", f"{sid} spec includes layout/elements/states/back/a11y; flow in §1.")

# Story beats (32)
for i in range(1, 33):
    stb = f"STB-{i:03d}"
    row("story_beat", stb, "REQ-015", "narrative.md §4", "SYS-009", "GAME-UI-01", stb, "TC-NAR-001", f"{stb} mapped to room {i:02d}; two skippable lines; exact text in narrative.md §4.")

# Sample levels (8)
for lid in sorted(SL.SAMPLES):
    row("level_sample", lid, "REQ-013", "levels.md §4", "SYS-002", "GAME-CONTENT-01", f"data/rooms/{lid}.json", "TC-CONT-003", f"{lid} fully specified sample; JSON in data/rooms; canonical solution.")

# Restorations (7)
for i in range(1, 8):
    rid = f"REST-{i:02d}"
    row("restoration", rid, "REQ-014", "narrative.md §6", "SYS-009", "GAME-UI-01", "AST-UI-027", "TC-NAR-005", f"{rid} region layers STOPPED->RESTORED; overlay spec in screens-and-ui.md.")

# Blossoms (12)
for i in range(1, 13):
    bid = f"BLOSSOM-{i:03d}"
    lv = next((x[0] for x in SL.LEVELS if x[13] == bid), "?")
    row("collectible", bid, "REQ-014", "economy.md §4", "SYS-004", "GAME-SESSION-01", "AST-OBJ-013", "TC-CONT-005", f"{bid} optional in {lv}; reachability/validation required.")

# Vignettes (5)
for i in range(1, 6):
    vid = f"VIG-{i:02d}"
    row("vignette", vid, "REQ-014", "narrative.md §7", "SYS-004", "GAME-UI-01", "AST-UI-028", "TC-NAR-005", f"{vid} unlock condition in economy.md §4/narrative.md §7; no ending change.")

# Creatures (6)
for i in range(1, 7):
    cid = f"CRT-{i:02d}"
    lv = next((x[0] for x in SL.LEVELS if x[14] == cid), "?")
    row("creature", cid, "REQ-009", "mechanics.md §3.6", "SYS-003", "GAME-TIME-01", "ANM-CHAR-021", "TC-CORE-009", f"{cid} required rescue in {lv}; hold 0.5 s in required state.")

# Rewards (22)
DM_ASSET = {
    1: "AST-VFX-001", 2: "AST-VFX-002", 3: "AST-VFX-001", 4: "AST-VFX-003", 5: "AST-VFX-003", 6: "AST-VFX-004",
    7: "AST-OBJ-006", 8: "AST-VFX-004", 9: "AST-OBJ-015", 10: "AST-VFX-002", 11: "AST-UI-025", 12: "AST-VFX-012",
    13: "AST-VFX-010", 14: "AST-VFX-011", 15: "AST-OBJ-011", 16: "AST-VFX-013", 17: "AST-VFX-005", 18: "AST-VFX-006",
    19: "AST-UI-026", 20: "AST-VFX-006", 21: "AST-UI-028", 22: "AST-UI-028",
}
for i in range(1, 23):
    did = f"DM-{i:03d}"
    row("reward", did, "REQ-016", "reward-map.md §2", "SYS-013", "GAME-PRESENT-01", DM_ASSET[i], "TC-ANM-004", f"{did} row complete with timing/level/need/reduced-motion/colour step.")

# Key controls (14)
CTRL_REQ = {"CTRL-01": "REQ-002", "CTRL-02": "REQ-002", "CTRL-03": "REQ-003", "CTRL-04": "REQ-003", "CTRL-05": "REQ-008",
            "CTRL-06": "REQ-005", "CTRL-07": "REQ-010", "CTRL-08": "REQ-010", "CTRL-09": "REQ-011", "CTRL-10": "REQ-017",
            "CTRL-11": "REQ-015", "CTRL-12": "REQ-017", "CTRL-13": "REQ-022", "CTRL-14": "REQ-015"}
CTRL_TEST = {"CTRL-01": "TC-CORE-001", "CTRL-02": "TC-CORE-001", "CTRL-03": "TC-CORE-002", "CTRL-04": "TC-CORE-002",
             "CTRL-05": "TC-CORE-007", "CTRL-06": "TC-UI-008", "CTRL-07": "TC-CORE-013", "CTRL-08": "TC-CORE-013",
             "CTRL-09": "TC-CORE-012", "CTRL-10": "TC-UI-002", "CTRL-11": "TC-NAR-003", "CTRL-12": "TC-UI-006",
             "CTRL-13": "TC-CORE-016", "CTRL-14": "TC-NAR-003"}
for i in range(1, 15):
    cid = f"CTRL-{i:02d}"
    row("control", cid, CTRL_REQ[cid], "mechanics.md §2", "SYS-001", "ENG-INPUT-01", "AST-UI-024", CTRL_TEST[cid], f"{cid} input mapping/feedback/edge cases in mechanics.md §2.")


def main():
    out = DOCS / "registers" / "traceability.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(ROWS)
    print(f"wrote traceability.csv: {len(ROWS)} rows; requirements={len({r['requirement_id'] for r in ROWS})}")


if __name__ == "__main__":
    main()
