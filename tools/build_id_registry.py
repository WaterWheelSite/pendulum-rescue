#!/usr/bin/env python3
"""Build registers/id-registry.md from canonical package specs and registers."""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
import spec_assets as SA  # noqa: E402
import spec_anim as SN  # noqa: E402
import spec_audio as AU  # noqa: E402
import spec_levels as SL  # noqa: E402

ROWS = []

def add(id_, category, owner, status, notes=""):
    ROWS.append({"id": id_, "category": category, "owner": owner, "status": status, "notes": notes})


def table_ids(rel, prefix):
    txt = (DOCS / rel).read_text(encoding="utf-8")
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9-]*)`?\s*\|", txt, re.M)


def main():
    # Registers
    for i in table_ids("registers/requirements.md", "REQ-"):
        add(i, "Requirement", "registers/requirements.md", "Specified (verification HOLD)")
    for i in table_ids("registers/assumptions.md", "ASM-"):
        add(i, "Assumption", "registers/assumptions.md", "Open")
    for i in table_ids("registers/decision-log.md", "DEC-"):
        add(i, "Decision", "registers/decision-log.md", "Recorded")
    for i in table_ids("registers/open-questions.md", "OQ-"):
        add(i, "Open question", "registers/open-questions.md", "Open")
    for i in table_ids("registers/risk-register.md", "RSK-"):
        add(i, "Risk", "registers/risk-register.md", "Active")
    for i in table_ids("registers/policy-register.md", "POL-"):
        add(i, "Policy rule", "registers/policy-register.md", "Checked 2026-12-24")
    for i in table_ids("ethics-audit.md", "ETH-"):
        add(i, "Ethics audit row", "ethics-audit.md", "PASS (design) - RC re-audit pending")
    for n in range(1, 22):
        add(f"EQ-{n:02d}", "Ethics question", "references/ethics.md; ethics-audit.md", "Covered by PASS rows")

    # Tests
    for i in table_ids("test-notes.md", "TC-"):
        add(i, "Test case", "test-notes.md", "Specified - execution HOLD")

    # Rewards
    for i in table_ids("reward-map.md", "DM-"):
        add(i, "Reward moment", "reward-map.md", "Specified")

    # Screens & resolutions
    screens = ["SCR-BOOT-01", "SCR-LOAD-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-GOAL-01", "SCR-PLAY-01",
               "SCR-PAUSE-01", "SCR-SETTINGS-01", "SCR-CONTROLS-01", "SCR-HINT-01", "SCR-STORY-01",
               "SCR-COMPLETE-01", "SCR-CHAPTER-01", "SCR-ECHO-01", "SCR-CREDITS-01", "SCR-CONFIRM-01",
               "SCR-ERROR-01", "SCR-NOTICE-01"]
    for s in screens:
        add(s, "Screen", "screens-and-ui.md", "Specified")
    for n in range(1, 7):
        add(f"RES-{n:02d}", "Resolution test", "screens-and-ui.md", "Specified")

    # Levels / chapters / regions / story / economy
    for lv in SL.LEVELS:
        add(lv[0], "Room", "levels.md; data/rooms (samples)", "Specified - runtime replay HOLD",
            f"{lv[4]} ({lv[5]}, {lv[6]}, {lv[1]}/{lv[2]})")
    for ch in SL.CHAPTERS:
        add(ch["id"], "Chapter", "levels.md; narrative.md", "Specified", ch["title"])
    for reg, name in SL.REGIONS.items():
        add(reg, "Region", "levels.md; art-assets.md", "Specified", name)
    for n in range(1, 33):
        stb = f"STB-{n:03d}"
        add(stb, "Story beat", "narrative.md", "Specified", f"exit beat for room {n:02d}")
    for n in range(1, 6):
        add(f"ARC-{n:02d}", "Story arc", "narrative.md", "Specified")
    for n in range(1, 8):
        add(f"REST-{n:02d}", "Restoration milestone", "narrative.md", "Specified")
    for n in range(1, 6):
        add(f"VIG-{n:02d}", "Memory vignette", "narrative.md; economy.md", "Specified")
    for n in range(1, 13):
        lv = next((x[0] for x in SL.LEVELS if x[13] == f"BLOSSOM-{n:03d}"), "?")
        add(f"BLOSSOM-{n:03d}", "Echo Blossom collectible", "levels.md; economy.md", "Specified", f"in {lv}")
    for n in range(1, 7):
        lv = next((x[0] for x in SL.LEVELS if x[14] == f"CRT-{n:02d}"), "?")
        add(f"CRT-{n:02d}", "Rescue creature", "levels.md; mechanics.md; narrative.md", "Specified", f"required rescue in {lv}")
    for n in range(1, 12):
        add(f"UNL-{n:02d}", "Unlock", "economy.md", "Specified")

    # Mechanics entities
    for n in range(1, 13):
        add(f"MECH-{n:03d}", "Mechanic", "mechanics.md", "Specified")
    for n in range(1, 18):
        add(f"OBJ-{n:03d}", "Gameplay object", "mechanics.md", "Specified")
    for n in range(1, 15):
        add(f"CTRL-{n:02d}", "Control", "mechanics.md", "Specified")
    for st in ["STATE-LOADING", "STATE-PLAYING", "STATE-HINT", "STATE-STORY", "STATE-PAUSED", "STATE-REWINDING",
               "STATE-COMPLETE", "STATE-UNLOADING"]:
        add(st, "Room state", "mechanics.md", "Specified")
    for n in range(1, 19):
        add(f"SYS-{n:03d}", "System", "technical-plan.md", "Specified")
    for n in range(1, 19):
        add(f"PARAM-{n:03d}", "Tuning parameter", "simulation.md", "ASM starting value")
    for n in range(1, 8):
        add(f"VAL-SIM-{n:02d}", "Simulation validation scenario", "simulation.md", "Specified - execution HOLD")

    # Reuse/component & policy/licence IDs
    reg = list(csv.DictReader((DOCS / "reuse-register.csv").open(encoding="utf-8")))
    for r in reg:
        add(r["component_id"], "Reuse/component candidate", "reuse-register.csv", f"Decision: {r['decision']}", r["name"][:90])
    for n in range(1, 17):
        if n == 13:
            note = "AI-content disclosure/provenance record"
        elif n == 11:
            note = "Original SFX and music"
        elif n == 12:
            note = "Original visual art/animation"
        else:
            note = ""
        add(f"LIC-{n:03d}", "Licence register row", "release-legal.md", "Recorded (verify proofs at production)" if n >= 11 else "Recorded (verify at bootstrap)", note)
    for n in range(1, 7):
        add(f"SHOT-{n:02d}", "Store screenshot (captured)", "release-legal.md; asset-engine.md", "Specified - capture from release build")

    # Assets
    for a in SA.ASSETS + SA.STORE:
        outs = SA.output_ids(a)
        add(a["id"], f"Asset ({a['cat']})", "data/asset-register.csv; asset-engine.md", "Specified - prompt written; production HOLD",
            f"{len(outs)} output(s): " + ", ".join(outs[:4]) + (" ..." if len(outs) > 4 else ""))
    for f in SA.FONTS:
        add(f["id"], "Font (source-only)", "data/asset-register.csv; release-legal.md", "Specified - source-only", f["name"])

    # Animations
    for a in SN.ANIMS:
        note = f"target: {a['target']}; {'sheet' if a['kind']=='sheet' else 'procedure'}"
        if a["kind"] == "sheet":
            note += f", {a['frames']} frames {a['cols']}x{a['rows']} {a['frame_size']} @ {a['fps']} fps"
        add(a["id"], "Animation", "animation-audio.md; asset-engine.md", "Specified - production/runtime HOLD", note)

    # Audio
    for s in AU.SFX:
        add(s["id"], "SFX base", "animation-audio.md; asset-engine.md", "Specified - production/runtime HOLD",
            f"{len(s['variants'])} variant(s): {', '.join(s['variants'])}")
    for m in AU.MUSIC:
        add(m["id"], "Music cue", "animation-audio.md; asset-engine.md", "Specified - production/runtime HOLD",
            f"stems: {', '.join(x[0] for x in m['layers'])}")
    for h in AU.HAPTICS:
        add(h[0], "Haptic pattern", "animation-audio.md; asset-engine.md", "Specified - optional gamepad rumble", h[1][:80])

    # N/A screen patterns documented in screens-and-ui.md §1 (not built; registered for traceability)
    for s_na in ["SCR-SHOP-01", "SCR-PURCHASE-01", "SCR-RESTORE-01", "SCR-AD-01", "SCR-CONSENT-01", "SCR-DAILY-01",
                 "SCR-DAILY-PUZZLE-01", "SCR-STREAK-01", "SCR-RATE-01", "SCR-PARENT-GATE-01", "SCR-NOTIFY-01",
                 "SCR-LANGUAGE-01"]:
        add(s_na, "Screen (N/A - not built)", "screens-and-ui.md §1 N/A list", "N/A - not built", "Documented as not applicable; no screen exists")
    # Sample-room mechanism instance UIDs
    for m_uid in ["MECH-BRIDGE", "MECH-CLOCK", "MECH-GATE", "MECH-GIANT", "MECH-LIFT"]:
        add(m_uid, "Sample mechanism UID", "data/rooms; levels.md; asset-engine.md", "Specified", "Instance UID inside sample room JSON (not a mechanic entity)")

    # Deduplicate, sort by category then natural ID
    seen = {}
    for r in ROWS:
        if r["id"] not in seen:
            seen[r["id"]] = r
    order = ["Requirement", "Assumption", "Decision", "Open question", "Risk", "Policy rule", "Ethics audit row", "Ethics question",
             "Test case", "Reward moment", "Screen", "Resolution test", "Chapter", "Region", "Room", "Story beat", "Story arc",
             "Restoration milestone", "Memory vignette", "Echo Blossom collectible", "Rescue creature", "Unlock", "Mechanic",
             "Gameplay object", "Control", "Room state", "System", "Tuning parameter", "Simulation validation scenario",
             "Reuse/component candidate", "Asset (UI)", "Asset (MAP)", "Asset (CHAR)", "Asset (ENV)", "Asset (OBJ)", "Asset (VFX)", "Asset (STORE)",
             "Font (source-only)", "Animation", "SFX base", "Music cue", "Haptic pattern", "Licence register row", "Store screenshot (captured)"]
    def sort_key(r):
        cat = r["category"]
        ci = order.index(cat) if cat in order else 999
        m = re.search(r"(\d+)$", r["id"])
        num = int(m.group(1)) if m else 0
        return (ci, r["id"].rsplit("-", 1)[0] if "-" in r["id"] else r["id"], num)
    rows = sorted(seen.values(), key=sort_key)
    from collections import Counter, defaultdict
    counts = Counter(r["category"] for r in rows)
    # Summary grouped by prefix
    pref = defaultdict(Counter)
    for r in rows:
        cat = r["category"]
        if cat.startswith("Asset") or cat.startswith("Font"):
            p = "AST"
        elif cat == "Animation":
            p = "ANM"
        elif cat == "SFX base":
            p = "SFX"
        elif cat == "Music cue":
            p = "MUS"
        elif cat == "Haptic pattern":
            p = "HAP"
        else:
            p = r["id"].split("-")[0] if "-" in r["id"] else r["id"]
        pref[p][cat] += 1

    L = []
    A = L.append
    A("# ID Registry — Pendulum Rescue: The Clock That Forgot Time\n")
    A("Owner: SKILL registers. Every entity ID used in the package is listed here with its owning file and status. ID formats are owned by the module that defines each entity. No undecided placeholder entity ID is used; `TEMP-ASSET-*` prototype stand-ins are intentionally excluded from the final registry and mapped in `test-notes.md` §5.\n")
    A(f"**Total registered entity IDs: {len(rows)}.** Status values: `Specified`, `Open`, `Recorded`, `Active`, `PASS (design) - RC re-audit pending`, `Specified - execution HOLD`, `Specified - prompt written; production HOLD`, `Specified - production/runtime HOLD`, `Specified - runtime replay HOLD`, `Checked 2026-12-24`, `ASM starting value`, `Source-only`. No entity is marked `Tested` because no build/test execution exists yet.\n")
    A("## Summary by prefix\n")
    A("| Prefix / family | Count | Categories | Owning file(s) | Status summary |")
    A("|---|---|---|---|---|")
    owner_by_pref = {
        "REQ": "registers/requirements.md", "ASM": "registers/assumptions.md", "DEC": "registers/decision-log.md", "OQ": "registers/open-questions.md",
        "RSK": "registers/risk-register.md", "POL": "registers/policy-register.md", "ETH": "ethics-audit.md", "EQ": "references/ethics.md; ethics-audit.md",
        "TC": "test-notes.md", "DM": "reward-map.md", "SCR": "screens-and-ui.md", "RES": "screens-and-ui.md", "CH": "levels.md; narrative.md",
        "REG": "levels.md; art-assets.md", "LVL": "levels.md; data/rooms", "STB": "narrative.md", "ARC": "narrative.md", "REST": "narrative.md",
        "VIG": "narrative.md; economy.md", "BLOSSOM": "levels.md; economy.md", "CRT": "levels.md; mechanics.md", "UNL": "economy.md",
        "MECH": "mechanics.md", "OBJ": "mechanics.md", "CTRL": "mechanics.md", "STATE": "mechanics.md", "SYS": "technical-plan.md",
        "PARAM": "simulation.md", "VAL": "simulation.md", "AST": "data/asset-register.csv; asset-engine.md", "ANM": "animation-audio.md; asset-engine.md",
        "SFX": "animation-audio.md; asset-engine.md", "MUS": "animation-audio.md; asset-engine.md", "HAP": "animation-audio.md; asset-engine.md",
        "LIC": "release-legal.md", "SHOT": "release-legal.md; asset-engine.md",
    }
    for p in sorted(pref):
        cats = ", ".join(f"{k} ({v})" for k, v in sorted(pref[p].items()))
        n = sum(pref[p].values())
        owner = owner_by_pref.get(p, "reuse-register.csv")
        if p in ("GAME", "ENG", "ORG"):
            owner = "reuse-register.csv"
        def _pfx(r):
            c = r["category"]
            if c.startswith("Asset") or c.startswith("Font"): return "AST"
            if c == "Animation": return "ANM"
            if c == "SFX base": return "SFX"
            if c == "Music cue": return "MUS"
            if c == "Haptic pattern": return "HAP"
            return r["id"].split("-")[0] if "-" in r["id"] else r["id"]
        statuses = sorted({r["status"] for r in rows if _pfx(r) == p})
        A(f"| `{p}-*` | {n} | {cats} | {owner} | {'; '.join(statuses)[:160]} |")
    A(f"| **Total** | **{len(rows)}** | — | — | — |")
    A("")
    A("## Full ID table\n")
    A("| Entity ID | Category | Owning file | Status | Notes |")
    A("|---|---|---|---|---|")
    for r in rows:
        A(f"| `{r['id']}` | {r['category']} | {r['owner']} | {r['status']} | {str(r['notes']).replace('|', '/')} |")
    A("")
    A("## Notes on families\n")
    A("- **Variant output IDs** for assets and SFX are not separate rows: for `AST-<AREA>-<NNN>` the output rows are `<base>-<VARIANT>` (listed in `data/asset-register.csv` and `asset-engine.md`); for `SFX-*` the variants are `v1..vN` (listed in the Notes column and Batch 9). `MUS-*` stems use `<cue>-<LAYER>` in Batch 10. The package validator resolves these against the structured specs.\n- **`GAME-*`, `ENG-*`, `ORG-*`** component IDs come from `reuse-register.csv` (23 rows after adding `GAME-PLAYER-01`). They are engineering/component candidates, not content entities.\n- **`TEMP-ASSET-*`** are prototype stand-ins only (mapping in `test-notes.md` §5); they must not ship and are not final IDs.\n")
    (DOCS / "registers" / "id-registry.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote id-registry.md: {len(rows)} IDs; categories={len(counts)}")


if __name__ == "__main__":
    main()
