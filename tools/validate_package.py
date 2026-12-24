#!/usr/bin/env python3
"""Validate the Pendulum Rescue Standard design package.

Checks: files, registers, screens, levels/JSON, narrative, assets/prompt pack,
animations/audio, traceability, ID resolution, manifest and forbidden placeholders.
Exits 0 on success, 1 on any error.
"""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
import spec_assets as SA  # noqa: E402
import spec_anim as SN  # noqa: E402
import spec_audio as AU  # noqa: E402
import spec_levels as SL  # noqa: E402
import build_tests as BT  # noqa: E402

errors: list[str] = []

def err(msg):
    errors.append(msg)

def read(rel):
    return (DOCS / rel).read_text(encoding="utf-8")

def ids_from_table(rel, prefix):
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9-]*)`?\s*\|", read(rel), re.M)

def ids_from_table_col(rel, prefix, col=2):
    """Extract ID in a specific 1-based table column."""
    out = []
    for line in read(rel).splitlines():
        if line.startswith("|") and not set(line.replace("|", "").strip()) <= set("-: "):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= col:
                m = re.match(r"^`?(" + prefix + r"[A-Za-z0-9-]*)`?$", cells[col - 1])
                if m:
                    out.append(m.group(1))
    return out

# ---------------------------------------------------------------------------
# 1. Files
# ---------------------------------------------------------------------------
REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "economy.md", "simulation.md", "art-assets.md", "animation-audio.md",
    "technical-plan.md", "accessibility-localization.md", "release-legal.md", "asset-engine.md",
    "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv",
    "data/asset-register.csv",
] + [f"data/rooms/{lid}.json" for lid in sorted(SL.SAMPLES)] + [
    "data/rooms/README.md",
]
for rel in REQUIRED:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 60:
        err(f"missing or tiny deliverable: {rel}")
for rel in ["README.md", ".gitignore"]:
    p = ROOT / rel
    if not p.exists() or p.stat().st_size < 20:
        err(f"missing repo support file: {rel}")
for rel in ["ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]:
    if (DOCS / rel).exists():
        err(f"inactive module file should not exist (marked N/A): {rel}")

# ---------------------------------------------------------------------------
# 2. Registers
# ---------------------------------------------------------------------------
req_ids = ids_from_table("registers/requirements.md", "REQ-")
asm_ids = ids_from_table("registers/assumptions.md", "ASM-")
dec_ids = ids_from_table("registers/decision-log.md", "DEC-")
oq_ids = ids_from_table("registers/open-questions.md", "OQ-")
rsk_ids = ids_from_table("registers/risk-register.md", "RSK-")
pol_ids = ids_from_table("registers/policy-register.md", "POL-")
eth_ids = ids_from_table("ethics-audit.md", "ETH-")
dm_ids = ids_from_table("reward-map.md", "DM-")
tc_rows = ids_from_table("test-notes.md", "TC-")
for name, ids_, exp in [("REQ", req_ids, 34), ("ASM", asm_ids, 25), ("DEC", dec_ids, 18), ("OQ", oq_ids, 14),
                        ("RSK", rsk_ids, 18), ("POL", pol_ids, 11), ("ETH", eth_ids, 56), ("DM", dm_ids, 22)]:
    if len(ids_) != exp or len(set(ids_)) != exp:
        err(f"{name}: expected {exp} unique rows, got {len(ids_)} rows / {len(set(ids_))} unique")
req_set, asm_set, dec_set, oq_set, rsk_set, pol_set, eth_set, dm_set = map(set, [req_ids, asm_ids, dec_ids, oq_ids, rsk_ids, pol_ids, eth_ids, dm_ids])
tc_set = set(tc_rows)
if len(tc_rows) != 97 or len(tc_set) != 97:
    err(f"test-notes: expected 97 unique tests, got {len(tc_rows)} rows / {len(tc_set)} unique")
# IDs contiguous
for prefix, ids_, width in [("REQ", req_ids, 3), ("ASM", asm_ids, 3), ("DEC", dec_ids, 3), ("OQ", oq_ids, 3),
                            ("RSK", rsk_ids, 3), ("POL", pol_ids, 3), ("ETH", eth_ids, 3), ("DM", dm_ids, 3)]:
    nums = sorted(int(x.split("-")[-1]) for x in ids_)
    if nums != list(range(1, len(nums) + 1)):
        err(f"{prefix} IDs not contiguous 1..N: {nums[:5]}...{nums[-5:]}")
# Risk count >= 10 (satisfied 18)
# Policy register all rows have source/date
for row in read("registers/policy-register.md").splitlines():
    if re.match(r"^\|\s*`POL-\d{3}`", row):
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) < 8 or not cells[3].startswith("https://") or "2026-12-24" not in cells[4] or not cells[6] or not cells[7]:
            err(f"POL row incomplete: {cells[0] if cells else row[:40]}")
# Ethics: all rows PASS, 0 FIX, all EQ-01..21 covered
eq_seen = set()
for line in read("ethics-audit.md").splitlines():
    m = re.match(r"^\|\s*`(ETH-\d{3})`\s*\|", line)
    if m:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 7:
            err(f"ETH row malformed: {m.group(1)}")
            continue
        if cells[3] != "PASS":
            err(f"{m.group(1)} result is not PASS: {cells[3]}")
        eq_seen.add(cells[2].strip("`"))
if eq_seen != {f"EQ-{i:02d}" for i in range(1, 22)}:
    err(f"Ethics audit EQ coverage mismatch: missing {sorted({f'EQ-{i:02d}' for i in range(1,22)} - eq_seen)}")
if "0 open FIX" not in read("ethics-audit.md"):
    err("ethics audit missing 0 open FIX statement")

# ---------------------------------------------------------------------------
# 3. Screens
# ---------------------------------------------------------------------------
SCREENS = ["SCR-BOOT-01", "SCR-LOAD-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-GOAL-01", "SCR-PLAY-01",
           "SCR-PAUSE-01", "SCR-SETTINGS-01", "SCR-CONTROLS-01", "SCR-HINT-01", "SCR-STORY-01",
           "SCR-COMPLETE-01", "SCR-CHAPTER-01", "SCR-ECHO-01", "SCR-CREDITS-01", "SCR-CONFIRM-01",
           "SCR-ERROR-01", "SCR-NOTICE-01"]
ui_txt = read("screens-and-ui.md")
for s in SCREENS:
    if not re.search(r"^###\s*`" + re.escape(s) + r"`", ui_txt, re.M):
        err(f"screen spec section missing: {s}")
for n in range(1, 7):
    if f"`RES-{n:02d}`" not in ui_txt:
        err(f"resolution test row missing RES-{n:02d}")
# Every screen table has required fields
for s in SCREENS:
    m = re.search(r"^###\s*`" + re.escape(s) + r"`.*?(?=^###\s|\Z)", ui_txt, re.M | re.S)
    if m:
        block = m.group(0)
        for field in ["Screen ID / purpose", "Requirement IDs", "Preconditions", "Layout", "Elements", "States", "Actions", "Animations in / out", "Sounds", "Back", "Edge cases", "Accessibility", "Analytics / data"]:
            if f"| {field} |" not in block:
                err(f"{s} missing field: {field}")

# ---------------------------------------------------------------------------
# 4. Levels & JSON
# ---------------------------------------------------------------------------
ids = [lv[0] for lv in SL.LEVELS]
expected_lvl = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 9)]
if ids != expected_lvl:
    err("spec_levels IDs are not exactly LVL-01-01..LVL-04-08")
cnt = SL.counts()
if cnt != {"total": 32, "tutorial": 4, "standard": 24, "relax": 3, "story_spectacle": 1, "blossoms": 12, "creatures": 6}:
    err(f"level type/count mismatch: {cnt}")
if sorted(SL.SAMPLES) != ["LVL-01-01", "LVL-01-03", "LVL-02-01", "LVL-02-04", "LVL-02-05", "LVL-03-03", "LVL-04-03", "LVL-04-08"]:
    err("sample set mismatch")
for lv in SL.LEVELS:
    lid, ch, reg, idx, title, tier, typ, new, summ, sol, mins, beat, mus, blossom, creature = lv
    if beat != f"STB-{len([x for x in SL.LEVELS if x[0] <= lid]):03d}":
        err(f"{lid}: beat {beat} does not match room index")
    if mus not in {m["id"] for m in AU.MUSIC}:
        err(f"{lid}: unknown music {mus}")
    if typ == "relax" and (blossom or creature):
        pass  # optional, no relax blossom present
blossoms = [lv[13] for lv in SL.LEVELS if lv[13]]
creatures = [lv[14] for lv in SL.LEVELS if lv[14]]
if blossoms != [f"BLOSSOM-{i:03d}" for i in range(1, 13)]:
    err(f"blossom mapping mismatch: {blossoms}")
if creatures != [f"CRT-{i:02d}" for i in range(1, 7)]:
    err(f"creature mapping mismatch: {creatures}")
# JSON sample validation
for lid in sorted(SL.SAMPLES):
    p = DOCS / "data" / "rooms" / f"{lid}.json"
    if not p.exists():
        continue
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        err(f"{lid}.json invalid JSON: {e}")
        continue
    if data != SL.build_json(lid):
        err(f"{lid}.json does not match spec_levels.build_json output")
    if data.get("schema") != "pendulum-room/1":
        err(f"{lid}.json wrong schema")
    for key in ["id", "chapter", "region", "index", "title", "tier", "type", "teaching", "bounds", "spawn", "goal",
                "solution", "hints", "story_beat", "music", "expected_time_s", "anchors", "exit", "posts",
                "pendulums", "fields", "state_objects", "harmony_links", "kickers", "drive_drums", "mechanisms",
                "creatures", "blossoms", "rifts"]:
        if key not in data or data[key] in (None, "", []):
            if key in ("fields", "state_objects", "harmony_links", "kickers", "drive_drums", "mechanisms", "creatures", "blossoms", "rifts") and data.get(key) == []:
                continue
            err(f"{lid}.json missing/empty required field {key}")
    # goal consistency
    goal_req = set(data["goal"]["required"])
    if set(data["exit"].get("requires", [])) != goal_req:
        err(f"{lid}: exit.requires differs from goal.required")
    # entity UID index
    uids = set()
    for coll in ["posts", "pendulums", "fields", "state_objects", "harmony_links", "kickers", "drive_drums", "mechanisms", "creatures", "blossoms", "rifts", "anchors"]:
        for o in data.get(coll, []):
            if "uid" in o:
                if o["uid"] in uids:
                    err(f"{lid}: duplicate uid {o['uid']}")
                uids.add(o["uid"])
    uids.add(data["exit"]["uid"])
    mech_uids = {m["uid"] for m in data.get("mechanisms", [])}
    pend_uids = {p["uid"] for p in data.get("pendulums", [])}
    field_uids = {f["uid"] for f in data.get("fields", [])}
    for g in goal_req:
        if g not in mech_uids and g not in {c["uid"] for c in data.get("creatures", [])}:
            err(f"{lid}: goal requirement {g} not a mechanism/creature in room")
    for p in data.get("pendulums", []):
        if p.get("kind") == "chronal" and p.get("field_uid") not in field_uids:
            err(f"{lid}: chronal pendulum {p['uid']} missing valid field_uid")
    for f in data.get("fields", []):
        if f.get("controller_uid") not in pend_uids:
            err(f"{lid}: field {f['uid']} controller not a pendulum")
    for h in data.get("harmony_links", []):
        for pu in h.get("pend_uids", []):
            if pu not in pend_uids:
                err(f"{lid}: harmony {h['uid']} unknown pendulum {pu}")
        if h.get("target_mech_uid") not in mech_uids:
            err(f"{lid}: harmony {h['uid']} unknown mechanism")
    for k in data.get("kickers", []):
        if k.get("source_uid") not in pend_uids:
            err(f"{lid}: kicker {k['uid']} unknown source")
        if k.get("effect") == "NUDGE" and k.get("target_uid") not in pend_uids:
            err(f"{lid}: kicker {k['uid']} unknown target pendulum")
        if k.get("effect") == "LATCH" and k.get("target_mech_uid") not in mech_uids:
            err(f"{lid}: kicker {k['uid']} unknown target mechanism")
    for d in data.get("drive_drums", []):
        if d.get("source_uid") not in pend_uids or d.get("target_mech_uid") not in mech_uids:
            err(f"{lid}: drum {d['uid']} unknown source/target")
    for so in data.get("state_objects", []):
        if so.get("field_uid") not in field_uids:
            err(f"{lid}: state object {so['uid']} unknown field")
    for cr in data.get("creatures", []):
        if cr.get("field_uid") not in field_uids:
            err(f"{lid}: creature {cr['uid']} unknown field")
    # solution target references
    valid_targets = uids | {"PLATFORM-MID", "LEDGE-TOP", "MECH-GATE"}
    for st in data.get("solution", []):
        for key in ("target",):
            if key in st and st[key] not in valid_targets and not st[key].startswith("ST-"):
                err(f"{lid}: solution step {st.get('step')} unknown target {st[key]}")
        for t in st.get("targets", []):
            if t not in valid_targets:
                err(f"{lid}: solution step {st.get('step')} unknown align target {t}")
    hints = data.get("hints", {})
    if not all(hints.get(k) for k in ("tier1", "tier2", "tier3")):
        err(f"{lid}: incomplete hints")

# ---------------------------------------------------------------------------
# 5. Narrative
# ---------------------------------------------------------------------------
narr = read("narrative.md")
ds = narr.index("## 4. Story delivery table")
de = narr.index("## 5. Mystery boxes", ds)
delivery = []
for line in narr[ds:de].splitlines():
    m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
    if m and '"' in line:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        quoted = re.findall(r'"([^"]*)"', cells[3]) if len(cells) > 3 else []
        delivery.append((m.group(1), cells[1] if len(cells) > 1 else "", quoted))
if len(delivery) != 32:
    err(f"narrative delivery table: expected 32 beats, got {len(delivery)}")
seen = set()
for bid, level_cell, quoted in delivery:
    if bid in seen:
        err(f"duplicate story beat {bid}")
    seen.add(bid)
    if len(quoted) != 2:
        err(f"{bid}: expected exactly 2 quoted lines, got {len(quoted)}")
    for q in quoted:
        if len(q) > 72:
            err(f"{bid}: line over 72 chars ({len(q)}): {q}")
        if len(q.strip()) < 3:
            err(f"{bid}: empty line")
    # beat index -> room index
    n = int(bid.split("-")[1])
    exp_lid = f"LVL-{((n-1)//8)+1:02d}-{((n-1)%8)+1:02d}"
    if exp_lid not in level_cell:
        err(f"{bid}: level cell '{level_cell}' does not contain expected {exp_lid}")
if seen != {f"STB-{i:03d}" for i in range(1, 33)}:
    err("story beat IDs are not exactly STB-001..STB-032")
for cid in ["CH-01", "CH-02", "CH-03", "CH-04"]:
    if f"`{cid}`" not in narr:
        err(f"cast member missing in narrative: {cid}")
for mr in [f"`REST-{i:02d}`" for i in range(1, 8)]:
    if mr not in narr:
        err(f"restoration milestone missing in narrative: {mr}")
for vg in [f"`VIG-{i:02d}`" for i in range(1, 6)]:
    if vg not in narr:
        err(f"vignette missing in narrative: {vg}")

# ---------------------------------------------------------------------------
# 6. Assets / prompts
# ---------------------------------------------------------------------------
c = SA.count_visual()
if c["base_assets"] != 155 or c["total_outputs"] != 303:
    err(f"visual asset counts changed unexpectedly: {c}")
sheets = [a for a in SN.ANIMS if a["kind"] == "sheet"]
procs = [a for a in SN.ANIMS if a["kind"] == "procedure"]
sfx_outputs = [f"{s['id']}-{v}" for s in AU.SFX for v in s["variants"]]
mus_outputs = [f"{m['id']}-{suffix}" for m in AU.MUSIC for suffix, _, _ in m["layers"]]
if len(sheets) != 42 or len(procs) != 129 or len(SN.ANIMS) != 171:
    err(f"animation counts mismatch: total {len(SN.ANIMS)}, sheets {len(sheets)}, procs {len(procs)}")
if len(AU.SFX) != 68 or len(sfx_outputs) != 145:
    err(f"SFX counts mismatch: bases {len(AU.SFX)}, outputs {len(sfx_outputs)}")
if len(AU.MUSIC) != 13 or len(mus_outputs) != 35:
    err(f"music counts mismatch: cues {len(AU.MUSIC)}, stems {len(mus_outputs)}")
if len(AU.HAPTICS) != 6:
    err("haptics count mismatch")
eng = read("asset-engine.md")
row_ids = re.findall(r"^\|\s*`([A-Z0-9][A-Za-z0-9_-]*)`\s*\|", eng, re.M)
row_count = Counter(row_ids)
visual_outputs = []
for a in SA.ASSETS + SA.STORE:
    visual_outputs.extend(SA.output_ids(a))
expected_rows = visual_outputs + [a["id"] for a in sheets] + sfx_outputs + mus_outputs + [a["id"] for a in procs] + [f["id"] for f in SA.FONTS] + [sh["id"] for sh in SA.SCREENSHOTS] + [h[0] for h in AU.HAPTICS]
for oid in expected_rows:
    if row_count.get(oid, 0) != 1:
        err(f"asset-engine row count for {oid} is {row_count.get(oid,0)}, expected exactly 1")
for oid, n in row_count.items():
    if oid not in set(expected_rows):
        err(f"asset-engine has unexpected row ID: {oid} (count {n})")
if "Total generated outputs | **525**" not in eng:
    err("asset-engine summary missing total generated outputs 525")
if "Missing assets (must be 0) | **0**" not in eng:
    err("asset-engine summary missing Missing assets = 0")
if "Prompt check failures (must be 0) | **0**" not in eng:
    err("asset-engine summary missing Prompt check failures = 0")
if "PASS — zero missing prompts" not in eng:
    err("asset-engine coverage result is not PASS")
if "TEMP-ASSET" in " ".join(re.findall(r"^\|\s*`(TEMP-ASSET[^`]*)`", eng, re.M)):
    err("TEMP-ASSET prompt row present in asset-engine")
# register CSV
with (DOCS / "data" / "asset-register.csv").open(encoding="utf-8") as fh:
    reg_rows = list(csv.DictReader(fh))
if len(reg_rows) != 157:
    err(f"asset-register rows expected 157, got {len(reg_rows)}")
asset_reg_ids = {r["asset_id"] for r in reg_rows}
for a in SA.ASSETS + SA.STORE:
    if a["id"] not in asset_reg_ids:
        err(f"missing in asset-register.csv: {a['id']}")
for f in SA.FONTS:
    if f["id"] not in asset_reg_ids:
        err(f"missing font in asset-register.csv: {f['id']}")
for r in reg_rows:
    for k in ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check"]:
        if not r.get(k):
            err(f"asset-register missing {k} for {r.get('asset_id')}")
# animation-audio document rows
aa = read("animation-audio.md")
for a in SN.ANIMS:
    if not re.search(r"^\|\s*`" + re.escape(a["id"]) + r"`\s*\|", aa, re.M):
        err(f"animation-audio missing ANM row {a['id']}")
for s in AU.SFX:
    if not re.search(r"^\|\s*`" + re.escape(s["id"]) + r"`\s*\|", aa, re.M):
        err(f"animation-audio missing SFX row {s['id']}")
for m in AU.MUSIC:
    if f"`{m['id']}`" not in aa:
        err(f"animation-audio missing MUS cue {m['id']}")
for h in AU.HAPTICS:
    if not re.search(r"^\|\s*`" + re.escape(h[0]) + r"`\s*\|", aa, re.M):
        err(f"animation-audio missing HAP row {h[0]}")
# art-assets base asset rows + mentions
art = read("art-assets.md")
for a in SA.ASSETS + SA.STORE:
    if f"`{a['id']}`" not in art:
        err(f"art-assets missing base asset {a['id']}")
for f in SA.FONTS:
    if f"`{f['id']}`" not in art:
        err(f"art-assets missing font {f['id']}")

# ---------------------------------------------------------------------------
# 7. Traceability
# ---------------------------------------------------------------------------
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs = set()
links = 0
comp_ids = {r["component_id"] for r in csv.DictReader((DOCS / "reuse-register.csv").open(encoding="utf-8"))}
sys_ids = {f"SYS-{i:03d}" for i in range(1, 19)}
with trace_path.open(encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        links += 1
        if not all(str(r.get(k, "")).strip() for k in ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]):
            err(f"traceability incomplete row: {r.get('entity_id')}")
        if r["requirement_id"] not in req_set:
            err(f"traceability unknown requirement {r['requirement_id']}")
        trace_reqs.add(r["requirement_id"])
        if r["test_id"] not in tc_set:
            err(f"traceability unknown test {r['test_id']} for {r['requirement_id']}")
        if r["system_id"] not in sys_ids:
            err(f"traceability unknown system {r['system_id']} for {r['requirement_id']}")
        if r["component_id"] not in comp_ids:
            err(f"traceability unknown component {r['component_id']} for {r['requirement_id']}")
if links < 160:
    err(f"traceability too few links: {links}")
for req in req_ids:
    if req not in trace_reqs:
        err(f"traceability missing requirement {req}")
# every requirement referenced by >=1 test row (REQ column)
tc_req_coverage = defaultdict(set)
for line in read("test-notes.md").splitlines():
    m = re.match(r"^\|\s*`(TC-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3})`\s*\|([^|]*)\|", line)
    if m:
        for rq in re.findall(r"REQ-\d{3}", m.group(2)):
            tc_req_coverage[rq].add(m.group(1))
for req in req_ids:
    if not tc_req_coverage.get(req):
        err(f"requirement not referenced by any test case: {req}")
# stale test references in requirements
for line in read("registers/requirements.md").splitlines():
    if re.match(r"^\|\s*`REQ-\d{3}`", line):
        for tc in re.findall(r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}", line):
            if tc not in tc_set:
                err(f"requirements references unknown test {tc}")

# ---------------------------------------------------------------------------
# 8. ID registry & global ID resolution
# ---------------------------------------------------------------------------
reg_txt = read("registers/id-registry.md")
reg_table_ids = re.findall(r"^\|\s*`([A-Z][A-Z0-9-]+)`\s*\|", reg_txt, re.M)
registered = set(reg_table_ids)
if len(registered) < 1000:
    err(f"id-registry too small: {len(registered)}")
for name, ids_ in [("REQ", req_ids), ("ASM", asm_ids), ("DEC", dec_ids), ("OQ", oq_ids), ("RSK", rsk_ids),
                   ("POL", pol_ids), ("ETH", eth_ids), ("DM", dm_ids), ("TC", tc_rows), ("LVL", ids),
                   ("STB", [f"STB-{i:03d}" for i in range(1, 33)]), ("SCR", SCREENS)]:
    missing = [i for i in ids_ if i not in registered]
    if missing:
        err(f"id-registry missing {name} IDs: {missing[:5]}")
# Components, systems, assets, animations, SFX, MUS, HAP
for cid in comp_ids:
    if cid not in registered:
        err(f"id-registry missing component {cid}")
for sid in sys_ids:
    if sid not in registered:
        err(f"id-registry missing system {sid}")
base_ast = {a["id"] for a in SA.ASSETS + SA.STORE} | {f["id"] for f in SA.FONTS}
allowed_ast_outputs = set(visual_outputs) | base_ast
for aid in base_ast:
    if aid not in registered:
        err(f"id-registry missing asset {aid}")
for a in SN.ANIMS:
    if a["id"] not in registered:
        err(f"id-registry missing animation {a['id']}")
for s in AU.SFX:
    if s["id"] not in registered:
        err(f"id-registry missing SFX {s['id']}")
for m in AU.MUSIC:
    if m["id"] not in registered:
        err(f"id-registry missing MUS {m['id']}")
for h in AU.HAPTICS:
    if h[0] not in registered:
        err(f"id-registry missing HAP {h[0]}")

# Scan all docs + README for IDs and verify they resolve.
TOKEN_RE = re.compile(
    r"\b(?:REQ|ASM|DEC|OQ|RSK|POL|ETH|EQ|DM|SCR|RES|LVL|STB|ARC|CH|REG|BLOSSOM|CRT|VIG|REST|UNL|MECH|OBJ|CTRL|STATE|SYS|PARAM|VAL-SIM|ANM|SFX|MUS|HAP|AST|SHOT|LIC)(?:-[A-Z0-9_]+)+\b|\b(?:GAME|ENG|ORG)-[A-Z0-9]+-\d{2}\b"
    r"|\bTC-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}\b"
)
# extra valid tokens that are not entity IDs in the registry table
allowed_extra = set()
sfx_allowed = {s["id"]: set(s["variants"]) for s in AU.SFX}
mus_stems = {m["id"]: {suf for suf, _, _ in m["layers"]} for m in AU.MUSIC}
unknown = defaultdict(set)
files_to_scan = [p for p in DOCS.rglob("*.md")] + [DOCS / "data" / "asset-register.csv", DOCS / "reuse-register.csv", DOCS / "registers" / "traceability.csv", ROOT / "README.md"]
for p in files_to_scan:
    if not p.exists():
        continue
    txt = p.read_text(encoding="utf-8")
    for m in TOKEN_RE.finditer(txt):
        tok = m.group(0)
        after = txt[m.end():m.end() + 2]
        if after.startswith("-*"):
            continue
        ok = False
        if tok.startswith("TC-"):
            ok = tok in tc_set
        elif tok.startswith("AST-"):
            mm = re.match(r"^(AST-(?:UI|MAP|CHAR|ENV|OBJ|VFX|STORE|FONT)-\d{3})(?:-(.+))?$", tok)
            if mm:
                base, suf = mm.group(1), mm.group(2)
                ok = base in allowed_ast_outputs and (suf is None or tok in allowed_ast_outputs)
        elif tok.startswith("SFX-"):
            mm = re.match(r"^(SFX-(?:CHAR|GP|UI)-\d{3})(?:-(v\d+))?$", tok)
            if mm:
                base, suf = mm.group(1), mm.group(2)
                ok = base in sfx_allowed and (suf is None or suf in sfx_allowed[base])
        elif tok.startswith("MUS-"):
            mm = re.match(r"^(MUS-\d{3})(?:-([A-Z0-9_]+))?$", tok)
            if mm:
                base, suf = mm.group(1), mm.group(2)
                ok = base in mus_stems and (suf is None or suf in mus_stems[base])
        elif tok.startswith("VAL-SIM-"):
            ok = tok in registered
        else:
            ok = tok in registered
        if not ok:
            unknown[tok].add(str(p.relative_to(ROOT)))
if unknown:
    for tok, files in sorted(unknown.items()):
        err(f"unresolved ID reference {tok} in {sorted(files)[:3]}")

# ---------------------------------------------------------------------------
# 9. Deliverable manifest & forbidden placeholders
# ---------------------------------------------------------------------------
manifest = read("deliverable-manifest.md")
del_rows = []
for line in manifest.splitlines():
    m = re.match(r"^\|\s*`?(DEL-\d{3})`?\s*\|", line)
    if m:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 8:
            del_rows.append((m.group(1), cells))
if len(del_rows) < 28:
    err(f"manifest has too few DEL rows: {len(del_rows)}")
for did, cells in del_rows:
    status = cells[4]
    if not (status.startswith("Written") or status.startswith("N/A")):
        err(f"{did} manifest status not Written/N/A: {status}")
    # check backticked filenames mentioned in the File column exist somewhere
    if status.startswith("N/A"):
        continue
    for fn in re.findall(r"`([^`]+)`", cells[1]):
        if fn.endswith("/") or "*" in fn or " " in fn:
            continue
        if fn.startswith("tools/"):
            cand = ROOT / fn
        elif fn in ("README.md", ".gitignore"):
            cand = ROOT / fn
        else:
            cand = DOCS / fn
        if not cand.exists():
            if "." in fn:
                err(f"{did} manifest references missing file: {fn}")
for did in ["DEL-001", "DEL-002", "DEL-003", "DEL-004", "DEL-005", "DEL-006", "DEL-007", "DEL-008", "DEL-009",
            "DEL-010", "DEL-011", "DEL-012", "DEL-013", "DEL-014", "DEL-015", "DEL-016", "DEL-017", "DEL-018",
            "DEL-019", "DEL-020", "DEL-021", "DEL-022", "DEL-023", "DEL-024", "DEL-025"]:
    if did not in {d for d, _ in del_rows}:
        err(f"manifest missing {did}")

# forbidden placeholder patterns in docs (case sensitive-ish)
for p in DOCS.rglob("*.md"):
    txt = p.read_text(encoding="utf-8")
    for pat in [r"\bTBD\b", r"\bTODO\b", r"\bFIXME\b", r"\bXXX\b", r"\?\? no\b", r"\bplaceholder ID\b"]:
        if re.search(pat, txt):
            err(f"forbidden placeholder-like text /{pat}/ in {p.relative_to(DOCS)}")

# GAME-DESIGN completeness markers
master = read("GAME-DESIGN.md") if (DOCS / "GAME-DESIGN.md").exists() else ""
for needle in ["Gate 1", "Gate 2", "Gate 3", "Gate 4", "Gate 5", "Gate 6", "Self-check", "HOLD"]:
    if needle not in master:
        err(f"GAME-DESIGN.md missing marker: {needle}")
if len(master) < 12000:
    err("GAME-DESIGN.md suspiciously small")

if errors:
    print(f"VALIDATION FAILED: {len(errors)} error(s)")
    for e in errors[:500]:
        print(" -", e)
    if len(errors) > 500:
        print(f" ... and {len(errors)-500} more")
    sys.exit(1)
print("VALIDATION PASS")
print(f"  deliverables: {len(REQUIRED)} docs/data files present; manifest rows: {len(del_rows)}")
print(f"  registers: REQ {len(req_ids)}, ASM {len(asm_ids)}, DEC {len(dec_ids)}, OQ {len(oq_ids)}, RSK {len(rsk_ids)}, POL {len(pol_ids)}, ETH {len(eth_ids)}, DM {len(dm_ids)}, TC {len(tc_rows)}")
print(f"  content: {len(SL.LEVELS)} rooms, {len(SL.SAMPLES)} full samples/JSON, {len(delivery)} story beats")
print(f"  assets: {c['base_assets']} base visual assets -> {c['total_outputs']} outputs; {len(sheets)} generated sheets; {len(procs)} procedural ANMs; {len(sfx_outputs)} SFX outputs; {len(mus_outputs)} music stems; 525 prompt rows; 157 register rows")
print(f"  traceability links: {links}; traceability requirements: {len(trace_reqs)}; global IDs registered: {len(registered)}")
sys.exit(0)
