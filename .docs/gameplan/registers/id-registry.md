# ID Registry — Pendulum Rescue: The Clock That Forgot Time

Owner: SKILL registers. Every entity ID used in the package is listed here with its owning file and status. ID formats are owned by the module that defines each entity. No undecided placeholder entity ID is used; `TEMP-ASSET-*` prototype stand-ins are intentionally excluded from the final registry and mapped in `test-notes.md` §5.

**Total registered entity IDs: 1033.** Status values: `Specified`, `Open`, `Recorded`, `Active`, `PASS (design) - RC re-audit pending`, `Specified - execution HOLD`, `Specified - prompt written; production HOLD`, `Specified - production/runtime HOLD`, `Specified - runtime replay HOLD`, `Checked 2026-12-24`, `ASM starting value`, `Source-only`. No entity is marked `Tested` because no build/test execution exists yet.

## Summary by prefix

| Prefix / family | Count | Categories | Owning file(s) | Status summary |
|---|---|---|---|---|
| `ANM-*` | 171 | Animation (171) | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD |
| `ARC-*` | 5 | Story arc (5) | narrative.md | Specified |
| `ASM-*` | 25 | Assumption (25) | registers/assumptions.md | Open |
| `AST-*` | 157 | Asset (CHAR) (11), Asset (ENV) (30), Asset (MAP) (10), Asset (OBJ) (24), Asset (STORE) (8), Asset (UI) (54), Asset (VFX) (18), Font (source-only) (2) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD; Specified - source-only |
| `BLOSSOM-*` | 12 | Echo Blossom collectible (12) | levels.md; economy.md | Specified |
| `CH-*` | 4 | Chapter (4) | levels.md; narrative.md | Specified |
| `CRT-*` | 6 | Rescue creature (6) | levels.md; mechanics.md | Specified |
| `CTRL-*` | 14 | Control (14) | mechanics.md | Specified |
| `DEC-*` | 19 | Decision (19) | registers/decision-log.md | Recorded |
| `DM-*` | 22 | Reward moment (22) | reward-map.md | Specified |
| `ENG-*` | 7 | Reuse/component candidate (7) | reuse-register.csv | Decision: CONFIGURE; Decision: REUSE |
| `EQ-*` | 21 | Ethics question (21) | references/ethics.md; ethics-audit.md | Covered by PASS rows |
| `ETH-*` | 56 | Ethics audit row (56) | ethics-audit.md | PASS (design) - RC re-audit pending |
| `GAME-*` | 14 | Reuse/component candidate (14) | reuse-register.csv | Decision: NEW |
| `HAP-*` | 6 | Haptic pattern (6) | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble |
| `LIC-*` | 16 | Licence register row (16) | release-legal.md | Recorded (verify at bootstrap); Recorded (verify proofs at production) |
| `LVL-*` | 32 | Room (32) | levels.md; data/rooms | Specified - runtime replay HOLD |
| `MECH-*` | 17 | Mechanic (12), Sample mechanism UID (5) | mechanics.md | Specified |
| `MUS-*` | 13 | Music cue (13) | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD |
| `OBJ-*` | 17 | Gameplay object (17) | mechanics.md | Specified |
| `OQ-*` | 14 | Open question (14) | registers/open-questions.md | Open |
| `ORG-*` | 2 | Reuse/component candidate (2) | reuse-register.csv | Decision: CONFIGURE; Decision: REUSE |
| `PARAM-*` | 18 | Tuning parameter (18) | simulation.md | ASM starting value |
| `POL-*` | 11 | Policy rule (11) | registers/policy-register.md | Checked 2026-12-24 |
| `REG-*` | 7 | Region (7) | levels.md; art-assets.md | Specified |
| `REQ-*` | 34 | Requirement (34) | registers/requirements.md | Specified (verification HOLD) |
| `RES-*` | 6 | Resolution test (6) | screens-and-ui.md | Specified |
| `REST-*` | 7 | Restoration milestone (7) | narrative.md | Specified |
| `RSK-*` | 18 | Risk (18) | registers/risk-register.md | Active |
| `SCR-*` | 30 | Screen (18), Screen (N/A - not built) (12) | screens-and-ui.md | N/A - not built; Specified |
| `SFX-*` | 68 | SFX base (68) | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD |
| `SHOT-*` | 6 | Store screenshot (captured) (6) | release-legal.md; asset-engine.md | Specified - capture from release build |
| `STATE-*` | 8 | Room state (8) | mechanics.md | Specified |
| `STB-*` | 32 | Story beat (32) | narrative.md | Specified |
| `SYS-*` | 18 | System (18) | technical-plan.md | Specified |
| `TC-*` | 97 | Test case (97) | test-notes.md | Specified - execution HOLD |
| `UNL-*` | 11 | Unlock (11) | economy.md | Specified |
| `VAL-*` | 7 | Simulation validation scenario (7) | simulation.md | Specified - execution HOLD |
| `VIG-*` | 5 | Memory vignette (5) | narrative.md; economy.md | Specified |
| **Total** | **1033** | — | — | — |

## Full ID table

| Entity ID | Category | Owning file | Status | Notes |
|---|---|---|---|---|
| `REQ-001` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-002` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-003` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-004` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-005` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-006` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-007` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-008` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-009` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-010` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-011` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-012` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-013` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-014` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-015` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-016` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-017` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-018` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-019` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-020` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-021` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-022` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-023` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-024` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-025` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-026` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-027` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-028` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-029` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-030` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-031` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-032` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-033` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `REQ-034` | Requirement | registers/requirements.md | Specified (verification HOLD) |  |
| `ASM-001` | Assumption | registers/assumptions.md | Open |  |
| `ASM-002` | Assumption | registers/assumptions.md | Open |  |
| `ASM-003` | Assumption | registers/assumptions.md | Open |  |
| `ASM-004` | Assumption | registers/assumptions.md | Open |  |
| `ASM-005` | Assumption | registers/assumptions.md | Open |  |
| `ASM-006` | Assumption | registers/assumptions.md | Open |  |
| `ASM-007` | Assumption | registers/assumptions.md | Open |  |
| `ASM-008` | Assumption | registers/assumptions.md | Open |  |
| `ASM-009` | Assumption | registers/assumptions.md | Open |  |
| `ASM-010` | Assumption | registers/assumptions.md | Open |  |
| `ASM-011` | Assumption | registers/assumptions.md | Open |  |
| `ASM-012` | Assumption | registers/assumptions.md | Open |  |
| `ASM-013` | Assumption | registers/assumptions.md | Open |  |
| `ASM-014` | Assumption | registers/assumptions.md | Open |  |
| `ASM-015` | Assumption | registers/assumptions.md | Open |  |
| `ASM-016` | Assumption | registers/assumptions.md | Open |  |
| `ASM-017` | Assumption | registers/assumptions.md | Open |  |
| `ASM-018` | Assumption | registers/assumptions.md | Open |  |
| `ASM-019` | Assumption | registers/assumptions.md | Open |  |
| `ASM-020` | Assumption | registers/assumptions.md | Open |  |
| `ASM-021` | Assumption | registers/assumptions.md | Open |  |
| `ASM-022` | Assumption | registers/assumptions.md | Open |  |
| `ASM-023` | Assumption | registers/assumptions.md | Open |  |
| `ASM-024` | Assumption | registers/assumptions.md | Open |  |
| `ASM-025` | Assumption | registers/assumptions.md | Open |  |
| `DEC-001` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-002` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-003` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-004` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-005` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-006` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-007` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-008` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-009` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-010` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-011` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-012` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-013` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-014` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-015` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-016` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-017` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-018` | Decision | registers/decision-log.md | Recorded |  |
| `DEC-019` | Decision | registers/decision-log.md | Recorded |  |
| `OQ-001` | Open question | registers/open-questions.md | Open |  |
| `OQ-002` | Open question | registers/open-questions.md | Open |  |
| `OQ-003` | Open question | registers/open-questions.md | Open |  |
| `OQ-004` | Open question | registers/open-questions.md | Open |  |
| `OQ-005` | Open question | registers/open-questions.md | Open |  |
| `OQ-006` | Open question | registers/open-questions.md | Open |  |
| `OQ-007` | Open question | registers/open-questions.md | Open |  |
| `OQ-008` | Open question | registers/open-questions.md | Open |  |
| `OQ-009` | Open question | registers/open-questions.md | Open |  |
| `OQ-010` | Open question | registers/open-questions.md | Open |  |
| `OQ-011` | Open question | registers/open-questions.md | Open |  |
| `OQ-012` | Open question | registers/open-questions.md | Open |  |
| `OQ-013` | Open question | registers/open-questions.md | Open |  |
| `OQ-014` | Open question | registers/open-questions.md | Open |  |
| `RSK-001` | Risk | registers/risk-register.md | Active |  |
| `RSK-002` | Risk | registers/risk-register.md | Active |  |
| `RSK-003` | Risk | registers/risk-register.md | Active |  |
| `RSK-004` | Risk | registers/risk-register.md | Active |  |
| `RSK-005` | Risk | registers/risk-register.md | Active |  |
| `RSK-006` | Risk | registers/risk-register.md | Active |  |
| `RSK-007` | Risk | registers/risk-register.md | Active |  |
| `RSK-008` | Risk | registers/risk-register.md | Active |  |
| `RSK-009` | Risk | registers/risk-register.md | Active |  |
| `RSK-010` | Risk | registers/risk-register.md | Active |  |
| `RSK-011` | Risk | registers/risk-register.md | Active |  |
| `RSK-012` | Risk | registers/risk-register.md | Active |  |
| `RSK-013` | Risk | registers/risk-register.md | Active |  |
| `RSK-014` | Risk | registers/risk-register.md | Active |  |
| `RSK-015` | Risk | registers/risk-register.md | Active |  |
| `RSK-016` | Risk | registers/risk-register.md | Active |  |
| `RSK-017` | Risk | registers/risk-register.md | Active |  |
| `RSK-018` | Risk | registers/risk-register.md | Active |  |
| `POL-001` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-002` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-003` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-004` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-005` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-006` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-007` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-008` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-009` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-010` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `POL-011` | Policy rule | registers/policy-register.md | Checked 2026-12-24 |  |
| `ETH-001` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-002` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-003` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-004` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-005` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-006` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-007` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-008` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-009` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-010` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-011` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-012` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-013` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-014` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-015` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-016` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-017` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-018` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-019` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-020` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-021` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-022` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-023` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-024` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-025` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-026` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-027` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-028` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-029` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-030` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-031` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-032` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-033` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-034` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-035` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-036` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-037` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-038` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-039` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-040` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-041` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-042` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-043` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-044` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-045` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-046` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-047` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-048` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-049` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-050` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-051` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-052` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-053` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-054` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-055` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `ETH-056` | Ethics audit row | ethics-audit.md | PASS (design) - RC re-audit pending |  |
| `EQ-01` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-02` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-03` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-04` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-05` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-06` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-07` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-08` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-09` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-10` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-11` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-12` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-13` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-14` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-15` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-16` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-17` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-18` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-19` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-20` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `EQ-21` | Ethics question | references/ethics.md; ethics-audit.md | Covered by PASS rows |  |
| `TC-A11Y-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-008` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-009` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-010` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-011` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-A11Y-012` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-008` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ANM-009` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ASSET-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ASSET-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ASSET-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ASSET-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CONT-008` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-008` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-009` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-010` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-011` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-012` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-013` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-014` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-015` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-016` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-CORE-017` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-DAT-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ETH-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ETH-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-ETH-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-NAR-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-NAR-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-NAR-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-NAR-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-NAR-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PERF-008` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PT-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-PT-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-REL-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-REL-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-REL-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-REL-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-REL-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SAVE-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SIM-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SIM-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SIM-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SIM-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SIM-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-SIM-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-001` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-002` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-003` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-004` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-005` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-006` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-007` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-008` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-009` | Test case | test-notes.md | Specified - execution HOLD |  |
| `TC-UI-010` | Test case | test-notes.md | Specified - execution HOLD |  |
| `DM-001` | Reward moment | reward-map.md | Specified |  |
| `DM-002` | Reward moment | reward-map.md | Specified |  |
| `DM-003` | Reward moment | reward-map.md | Specified |  |
| `DM-004` | Reward moment | reward-map.md | Specified |  |
| `DM-005` | Reward moment | reward-map.md | Specified |  |
| `DM-006` | Reward moment | reward-map.md | Specified |  |
| `DM-007` | Reward moment | reward-map.md | Specified |  |
| `DM-008` | Reward moment | reward-map.md | Specified |  |
| `DM-009` | Reward moment | reward-map.md | Specified |  |
| `DM-010` | Reward moment | reward-map.md | Specified |  |
| `DM-011` | Reward moment | reward-map.md | Specified |  |
| `DM-012` | Reward moment | reward-map.md | Specified |  |
| `DM-013` | Reward moment | reward-map.md | Specified |  |
| `DM-014` | Reward moment | reward-map.md | Specified |  |
| `DM-015` | Reward moment | reward-map.md | Specified |  |
| `DM-016` | Reward moment | reward-map.md | Specified |  |
| `DM-017` | Reward moment | reward-map.md | Specified |  |
| `DM-018` | Reward moment | reward-map.md | Specified |  |
| `DM-019` | Reward moment | reward-map.md | Specified |  |
| `DM-020` | Reward moment | reward-map.md | Specified |  |
| `DM-021` | Reward moment | reward-map.md | Specified |  |
| `DM-022` | Reward moment | reward-map.md | Specified |  |
| `SCR-BOOT-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-CHAPTER-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-COMPLETE-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-CONFIRM-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-CONTROLS-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-CREDITS-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-ECHO-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-ERROR-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-GOAL-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-HINT-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-LOAD-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-MAP-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-MENU-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-NOTICE-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-PAUSE-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-PLAY-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-SETTINGS-01` | Screen | screens-and-ui.md | Specified |  |
| `SCR-STORY-01` | Screen | screens-and-ui.md | Specified |  |
| `RES-01` | Resolution test | screens-and-ui.md | Specified |  |
| `RES-02` | Resolution test | screens-and-ui.md | Specified |  |
| `RES-03` | Resolution test | screens-and-ui.md | Specified |  |
| `RES-04` | Resolution test | screens-and-ui.md | Specified |  |
| `RES-05` | Resolution test | screens-and-ui.md | Specified |  |
| `RES-06` | Resolution test | screens-and-ui.md | Specified |  |
| `CH-01` | Chapter | levels.md; narrative.md | Specified | The First Swing |
| `CH-02` | Chapter | levels.md; narrative.md | Specified | The Lost Moments |
| `CH-03` | Chapter | levels.md; narrative.md | Specified | The Endless Swing |
| `CH-04` | Chapter | levels.md; narrative.md | Specified | The Final Moment |
| `REG-CLOCKTOWER` | Region | levels.md; art-assets.md | Specified | Clocktower of Chronora |
| `REG-FOREST` | Region | levels.md; art-assets.md | Specified | The Forgotten Forest |
| `REG-VILLAGE` | Region | levels.md; art-assets.md | Specified | The Frozen Village |
| `REG-BRIDGE` | Region | levels.md; art-assets.md | Specified | The Broken Bridge |
| `REG-RAILWORKS` | Region | levels.md; art-assets.md | Specified | The Resonance Railworks |
| `REG-GIANT` | Region | levels.md; art-assets.md | Specified | The Sleeping Giant |
| `REG-FIRSTCLOCK` | Region | levels.md; art-assets.md | Specified | The First Clock |
| `LVL-01-01` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | A Small Push (Tutorial, tutorial, CH-01/REG-CLOCKTOWER) |
| `LVL-01-02` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Left Bell (Tutorial, tutorial, CH-01/REG-CLOCKTOWER) |
| `LVL-01-03` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Higher, Little Clock (Easy, tutorial, CH-01/REG-CLOCKTOWER) |
| `LVL-01-04` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Softer, Please (Tutorial, tutorial, CH-01/REG-CLOCKTOWER) |
| `LVL-01-05` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Two Clocks, One Breath (Easy, standard, CH-01/REG-CLOCKTOWER) |
| `LVL-01-06` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Whisper Rail (Easy, standard, CH-01/REG-CLOCKTOWER) |
| `LVL-01-07` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | One Breath, One Step (Easy, standard, CH-01/REG-CLOCKTOWER) |
| `LVL-01-08` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Clocktower Rift (Medium, standard, CH-01/REG-CLOCKTOWER) |
| `LVL-02-01` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Sleeping Sap (Medium, standard, CH-02/REG-FOREST) |
| `LVL-02-02` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Window Walk (Medium, standard, CH-02/REG-FOREST) |
| `LVL-02-03` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Young Branches (Medium, standard, CH-02/REG-FOREST) |
| `LVL-02-04` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Listening Glade (Relax, relax, CH-02/REG-FOREST) |
| `LVL-02-05` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Kettle That Waited (Medium, standard, CH-02/REG-VILLAGE) |
| `LVL-02-06` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Bell and the Beetle (Medium, standard, CH-02/REG-VILLAGE) |
| `LVL-02-07` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Unfinished Step (Medium, standard, CH-02/REG-VILLAGE) |
| `LVL-02-08` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | A Warm Morning (Hard, standard, CH-02/REG-VILLAGE) |
| `LVL-03-01` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Both Sides of the Gap (Medium, standard, CH-03/REG-BRIDGE) |
| `LVL-03-02` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Hold the Stone (Medium, standard, CH-03/REG-BRIDGE) |
| `LVL-03-03` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Long Span (Hard, standard, CH-03/REG-BRIDGE) |
| `LVL-03-04` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Quiet Crossing (Relax, relax, CH-03/REG-BRIDGE) |
| `LVL-03-05` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Gear-Lift Gallery (Medium, standard, CH-03/REG-RAILWORKS) |
| `LVL-03-06` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Borrowed Sunrise (Hard, standard, CH-03/REG-RAILWORKS) |
| `LVL-03-07` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Missing Measure (Hard, standard, CH-03/REG-RAILWORKS) |
| `LVL-03-08` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Railworks Heart (Expert, standard, CH-03/REG-RAILWORKS) |
| `LVL-04-01` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Giant's Breath (Medium, standard, CH-04/REG-GIANT) |
| `LVL-04-02` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Snow Hare's Valley (Medium, standard, CH-04/REG-GIANT) |
| `LVL-04-03` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | Three Heartbeats (Expert, standard, CH-04/REG-GIANT) |
| `LVL-04-04` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Giant Wakes (Relax, relax, CH-04/REG-GIANT) |
| `LVL-04-05` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The First Stair (Hard, standard, CH-04/REG-FIRSTCLOCK) |
| `LVL-04-06` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Borrowed Minute (Expert, standard, CH-04/REG-FIRSTCLOCK) |
| `LVL-04-07` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The Last Quiet (Expert, standard, CH-04/REG-FIRSTCLOCK) |
| `LVL-04-08` | Room | levels.md; data/rooms (samples) | Specified - runtime replay HOLD | The First Swing (Expert, story_spectacle, CH-04/REG-FIRSTCLOCK) |
| `STB-001` | Story beat | narrative.md | Specified | exit beat for room 01 |
| `STB-002` | Story beat | narrative.md | Specified | exit beat for room 02 |
| `STB-003` | Story beat | narrative.md | Specified | exit beat for room 03 |
| `STB-004` | Story beat | narrative.md | Specified | exit beat for room 04 |
| `STB-005` | Story beat | narrative.md | Specified | exit beat for room 05 |
| `STB-006` | Story beat | narrative.md | Specified | exit beat for room 06 |
| `STB-007` | Story beat | narrative.md | Specified | exit beat for room 07 |
| `STB-008` | Story beat | narrative.md | Specified | exit beat for room 08 |
| `STB-009` | Story beat | narrative.md | Specified | exit beat for room 09 |
| `STB-010` | Story beat | narrative.md | Specified | exit beat for room 10 |
| `STB-011` | Story beat | narrative.md | Specified | exit beat for room 11 |
| `STB-012` | Story beat | narrative.md | Specified | exit beat for room 12 |
| `STB-013` | Story beat | narrative.md | Specified | exit beat for room 13 |
| `STB-014` | Story beat | narrative.md | Specified | exit beat for room 14 |
| `STB-015` | Story beat | narrative.md | Specified | exit beat for room 15 |
| `STB-016` | Story beat | narrative.md | Specified | exit beat for room 16 |
| `STB-017` | Story beat | narrative.md | Specified | exit beat for room 17 |
| `STB-018` | Story beat | narrative.md | Specified | exit beat for room 18 |
| `STB-019` | Story beat | narrative.md | Specified | exit beat for room 19 |
| `STB-020` | Story beat | narrative.md | Specified | exit beat for room 20 |
| `STB-021` | Story beat | narrative.md | Specified | exit beat for room 21 |
| `STB-022` | Story beat | narrative.md | Specified | exit beat for room 22 |
| `STB-023` | Story beat | narrative.md | Specified | exit beat for room 23 |
| `STB-024` | Story beat | narrative.md | Specified | exit beat for room 24 |
| `STB-025` | Story beat | narrative.md | Specified | exit beat for room 25 |
| `STB-026` | Story beat | narrative.md | Specified | exit beat for room 26 |
| `STB-027` | Story beat | narrative.md | Specified | exit beat for room 27 |
| `STB-028` | Story beat | narrative.md | Specified | exit beat for room 28 |
| `STB-029` | Story beat | narrative.md | Specified | exit beat for room 29 |
| `STB-030` | Story beat | narrative.md | Specified | exit beat for room 30 |
| `STB-031` | Story beat | narrative.md | Specified | exit beat for room 31 |
| `STB-032` | Story beat | narrative.md | Specified | exit beat for room 32 |
| `ARC-01` | Story arc | narrative.md | Specified |  |
| `ARC-02` | Story arc | narrative.md | Specified |  |
| `ARC-03` | Story arc | narrative.md | Specified |  |
| `ARC-04` | Story arc | narrative.md | Specified |  |
| `ARC-05` | Story arc | narrative.md | Specified |  |
| `REST-01` | Restoration milestone | narrative.md | Specified |  |
| `REST-02` | Restoration milestone | narrative.md | Specified |  |
| `REST-03` | Restoration milestone | narrative.md | Specified |  |
| `REST-04` | Restoration milestone | narrative.md | Specified |  |
| `REST-05` | Restoration milestone | narrative.md | Specified |  |
| `REST-06` | Restoration milestone | narrative.md | Specified |  |
| `REST-07` | Restoration milestone | narrative.md | Specified |  |
| `VIG-01` | Memory vignette | narrative.md; economy.md | Specified |  |
| `VIG-02` | Memory vignette | narrative.md; economy.md | Specified |  |
| `VIG-03` | Memory vignette | narrative.md; economy.md | Specified |  |
| `VIG-04` | Memory vignette | narrative.md; economy.md | Specified |  |
| `VIG-05` | Memory vignette | narrative.md; economy.md | Specified |  |
| `BLOSSOM-001` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-01-05 |
| `BLOSSOM-002` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-01-07 |
| `BLOSSOM-003` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-01-08 |
| `BLOSSOM-004` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-02-03 |
| `BLOSSOM-005` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-02-06 |
| `BLOSSOM-006` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-02-07 |
| `BLOSSOM-007` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-03-02 |
| `BLOSSOM-008` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-03-05 |
| `BLOSSOM-009` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-03-07 |
| `BLOSSOM-010` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-04-02 |
| `BLOSSOM-011` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-04-05 |
| `BLOSSOM-012` | Echo Blossom collectible | levels.md; economy.md | Specified | in LVL-04-07 |
| `CRT-01` | Rescue creature | levels.md; mechanics.md; narrative.md | Specified | required rescue in LVL-02-05 |
| `CRT-02` | Rescue creature | levels.md; mechanics.md; narrative.md | Specified | required rescue in LVL-02-07 |
| `CRT-03` | Rescue creature | levels.md; mechanics.md; narrative.md | Specified | required rescue in LVL-03-02 |
| `CRT-04` | Rescue creature | levels.md; mechanics.md; narrative.md | Specified | required rescue in LVL-03-05 |
| `CRT-05` | Rescue creature | levels.md; mechanics.md; narrative.md | Specified | required rescue in LVL-04-02 |
| `CRT-06` | Rescue creature | levels.md; mechanics.md; narrative.md | Specified | required rescue in LVL-04-06 |
| `UNL-01` | Unlock | economy.md | Specified |  |
| `UNL-02` | Unlock | economy.md | Specified |  |
| `UNL-03` | Unlock | economy.md | Specified |  |
| `UNL-04` | Unlock | economy.md | Specified |  |
| `UNL-05` | Unlock | economy.md | Specified |  |
| `UNL-06` | Unlock | economy.md | Specified |  |
| `UNL-07` | Unlock | economy.md | Specified |  |
| `UNL-08` | Unlock | economy.md | Specified |  |
| `UNL-09` | Unlock | economy.md | Specified |  |
| `UNL-10` | Unlock | economy.md | Specified |  |
| `UNL-11` | Unlock | economy.md | Specified |  |
| `MECH-001` | Mechanic | mechanics.md | Specified |  |
| `MECH-002` | Mechanic | mechanics.md | Specified |  |
| `MECH-003` | Mechanic | mechanics.md | Specified |  |
| `MECH-004` | Mechanic | mechanics.md | Specified |  |
| `MECH-005` | Mechanic | mechanics.md | Specified |  |
| `MECH-006` | Mechanic | mechanics.md | Specified |  |
| `MECH-007` | Mechanic | mechanics.md | Specified |  |
| `MECH-008` | Mechanic | mechanics.md | Specified |  |
| `MECH-009` | Mechanic | mechanics.md | Specified |  |
| `MECH-010` | Mechanic | mechanics.md | Specified |  |
| `MECH-011` | Mechanic | mechanics.md | Specified |  |
| `MECH-012` | Mechanic | mechanics.md | Specified |  |
| `OBJ-001` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-002` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-003` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-004` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-005` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-006` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-007` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-008` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-009` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-010` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-011` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-012` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-013` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-014` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-015` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-016` | Gameplay object | mechanics.md | Specified |  |
| `OBJ-017` | Gameplay object | mechanics.md | Specified |  |
| `CTRL-01` | Control | mechanics.md | Specified |  |
| `CTRL-02` | Control | mechanics.md | Specified |  |
| `CTRL-03` | Control | mechanics.md | Specified |  |
| `CTRL-04` | Control | mechanics.md | Specified |  |
| `CTRL-05` | Control | mechanics.md | Specified |  |
| `CTRL-06` | Control | mechanics.md | Specified |  |
| `CTRL-07` | Control | mechanics.md | Specified |  |
| `CTRL-08` | Control | mechanics.md | Specified |  |
| `CTRL-09` | Control | mechanics.md | Specified |  |
| `CTRL-10` | Control | mechanics.md | Specified |  |
| `CTRL-11` | Control | mechanics.md | Specified |  |
| `CTRL-12` | Control | mechanics.md | Specified |  |
| `CTRL-13` | Control | mechanics.md | Specified |  |
| `CTRL-14` | Control | mechanics.md | Specified |  |
| `STATE-LOADING` | Room state | mechanics.md | Specified |  |
| `STATE-PLAYING` | Room state | mechanics.md | Specified |  |
| `STATE-HINT` | Room state | mechanics.md | Specified |  |
| `STATE-STORY` | Room state | mechanics.md | Specified |  |
| `STATE-PAUSED` | Room state | mechanics.md | Specified |  |
| `STATE-REWINDING` | Room state | mechanics.md | Specified |  |
| `STATE-COMPLETE` | Room state | mechanics.md | Specified |  |
| `STATE-UNLOADING` | Room state | mechanics.md | Specified |  |
| `SYS-001` | System | technical-plan.md | Specified |  |
| `SYS-002` | System | technical-plan.md | Specified |  |
| `SYS-003` | System | technical-plan.md | Specified |  |
| `SYS-004` | System | technical-plan.md | Specified |  |
| `SYS-005` | System | technical-plan.md | Specified |  |
| `SYS-006` | System | technical-plan.md | Specified |  |
| `SYS-007` | System | technical-plan.md | Specified |  |
| `SYS-008` | System | technical-plan.md | Specified |  |
| `SYS-009` | System | technical-plan.md | Specified |  |
| `SYS-010` | System | technical-plan.md | Specified |  |
| `SYS-011` | System | technical-plan.md | Specified |  |
| `SYS-012` | System | technical-plan.md | Specified |  |
| `SYS-013` | System | technical-plan.md | Specified |  |
| `SYS-014` | System | technical-plan.md | Specified |  |
| `SYS-015` | System | technical-plan.md | Specified |  |
| `SYS-016` | System | technical-plan.md | Specified |  |
| `SYS-017` | System | technical-plan.md | Specified |  |
| `SYS-018` | System | technical-plan.md | Specified |  |
| `PARAM-001` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-002` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-003` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-004` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-005` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-006` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-007` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-008` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-009` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-010` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-011` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-012` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-013` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-014` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-015` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-016` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-017` | Tuning parameter | simulation.md | ASM starting value |  |
| `PARAM-018` | Tuning parameter | simulation.md | ASM starting value |  |
| `VAL-SIM-01` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `VAL-SIM-02` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `VAL-SIM-03` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `VAL-SIM-04` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `VAL-SIM-05` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `VAL-SIM-06` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `VAL-SIM-07` | Simulation validation scenario | simulation.md | Specified - execution HOLD |  |
| `ENG-ADDR-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | Unity Addressables |
| `ENG-CINE-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | Unity Cinemachine |
| `ENG-INPUT-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | Unity Input System |
| `ENG-LOC-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | Unity Localization |
| `ENG-TEST-01` | Reuse/component candidate | reuse-register.csv | Decision: REUSE | Unity Test Framework |
| `ENG-TEXT-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | TextMeshPro / UGUI |
| `ENG-URP2D-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | Unity URP 2D Renderer |
| `GAME-AUDIO-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Audio manager + adaptive stem mixer + captions bus |
| `GAME-CONTENT-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Room definition loader and schema validator |
| `GAME-HARMONY-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Harmony link evaluator + Sync Lane preview |
| `GAME-HINT-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Hint service (tiered from validated solution) |
| `GAME-MECH-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Mechanism drivers (Drive Drum, Kicker rail, Harmony Gate, Clock Lift, Swing Bridge) |
| `GAME-PEND-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Deterministic pendulum core (phase, amplitude, nudge resolver) |
| `GAME-PLAYER-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Kinematic Pendo character controller |
| `GAME-PRESENT-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | 2.5D pendulum/time presentation adapter (views, VFX, shaders) |
| `GAME-SAVE-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Versioned local save + suspend snapshot |
| `GAME-SESSION-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Room session state machine + undo/history + goal evaluator |
| `GAME-TIME-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Chronal field controller + safe-position resolver |
| `GAME-TOOLS-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Pendulum Rescue spec generators + package validator |
| `GAME-TUTORIAL-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | Tutorial coach state machine |
| `GAME-UI-01` | Reuse/component candidate | reuse-register.csv | Decision: NEW | UI manager, screen stack, rhythm lanes, focus manager |
| `ORG-PUBPIPE-01` | Reuse/component candidate | reuse-register.csv | Decision: CONFIGURE | WaterWheelSite/unity-publishing-pipeline |
| `ORG-SKILLS-01` | Reuse/component candidate | reuse-register.csv | Decision: REUSE | WaterWheelSite/game-dev-unity-skills |
| `AST-UI-001` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-001 |
| `AST-UI-002` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-002 |
| `AST-UI-003` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-003 |
| `AST-UI-010` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 5 output(s): AST-UI-010-DEFAULT, AST-UI-010-HOVER, AST-UI-010-PRESSED, AST-UI-010-FOCUSED ... |
| `AST-UI-011` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 5 output(s): AST-UI-011-DEFAULT, AST-UI-011-HOVER, AST-UI-011-PRESSED, AST-UI-011-FOCUSED ... |
| `AST-UI-012` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 5 output(s): AST-UI-012-DEFAULT, AST-UI-012-SELECTED, AST-UI-012-PRESSED, AST-UI-012-FOCUSED ... |
| `AST-UI-013` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-UI-013-OFF, AST-UI-013-ON, AST-UI-013-FOCUSED, AST-UI-013-DISABLED |
| `AST-UI-014` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 5 output(s): AST-UI-014-TRACK, AST-UI-014-FILL, AST-UI-014-KNOB_DEFAULT, AST-UI-014-KNOB_FOCUSED ... |
| `AST-UI-015` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-UI-015-DEFAULT, AST-UI-015-SELECTED, AST-UI-015-FOCUSED, AST-UI-015-DISABLED |
| `AST-UI-016` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-016-DEFAULT, AST-UI-016-SELECTED, AST-UI-016-LOCKED |
| `AST-UI-017` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-017-E1, AST-UI-017-E2, AST-UI-017-E3 |
| `AST-UI-018` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-018-INFO, AST-UI-018-SUCCESS, AST-UI-018-WARNING |
| `AST-UI-019` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-019 |
| `AST-UI-020` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-020-BASE, AST-UI-020-MATCH, AST-UI-020-PREVIEW_SYNC |
| `AST-UI-021` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-UI-021-TICK, AST-UI-021-TICK_CHRONAL, AST-UI-021-PREVIEW_GHOST, AST-UI-021-STRIKE_LINE |
| `AST-UI-022` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-UI-022-LOCKED, AST-UI-022-OPEN, AST-UI-022-CURRENT, AST-UI-022-COMPLETE |
| `AST-UI-023` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 7 output(s): AST-UI-023-CLOCKTOWER, AST-UI-023-FOREST, AST-UI-023-VILLAGE, AST-UI-023-BRIDGE ... |
| `AST-UI-024` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-024-KEYBOARD, AST-UI-024-GAMEPAD, AST-UI-024-ACTIVE |
| `AST-UI-025` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-UI-025-HAND_POINT, AST-UI-025-ARROW_LEFT, AST-UI-025-ARROW_RIGHT, AST-UI-025-RING_PULSE |
| `AST-UI-026` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-026-LEFT, AST-UI-026-RIGHT, AST-UI-026-NARRATION |
| `AST-UI-027` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-UI-027-ROOM_COMPLETE, AST-UI-027-CHAPTER_RESTORE, AST-UI-027-FULL_RESTORE |
| `AST-UI-028` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-UI-028-BACK, AST-UI-028-FACE_BLOSSOM, AST-UI-028-FACE_VIGNETTE, AST-UI-028-FACE_EPILOGUE |
| `AST-UI-029` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-UI-029-FOCUS, AST-UI-029-SELECT_SPARK |
| `AST-UI-030` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-030 |
| `AST-UI-031` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-031 |
| `AST-UI-032` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-032 |
| `AST-UI-033` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-033 |
| `AST-UI-034` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-034 |
| `AST-UI-035` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-035 |
| `AST-UI-036` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-036 |
| `AST-UI-037` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-037 |
| `AST-UI-038` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-038 |
| `AST-UI-039` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-039 |
| `AST-UI-040` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-040 |
| `AST-UI-041` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-041 |
| `AST-UI-042` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-042 |
| `AST-UI-043` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-043 |
| `AST-UI-044` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-044 |
| `AST-UI-045` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-045 |
| `AST-UI-046` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-046 |
| `AST-UI-047` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-047 |
| `AST-UI-048` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-048 |
| `AST-UI-049` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-049 |
| `AST-UI-050` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-050 |
| `AST-UI-051` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-051 |
| `AST-UI-052` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-052 |
| `AST-UI-053` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-053 |
| `AST-UI-054` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-054 |
| `AST-UI-055` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-055 |
| `AST-UI-056` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-056 |
| `AST-UI-057` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-057 |
| `AST-UI-058` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-058 |
| `AST-UI-059` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-059 |
| `AST-UI-060` | Asset (UI) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-UI-060 |
| `AST-MAP-001` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-001 |
| `AST-MAP-002` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-002 |
| `AST-MAP-003` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-003 |
| `AST-MAP-004` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-004 |
| `AST-MAP-005` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-005 |
| `AST-MAP-006` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-006 |
| `AST-MAP-007` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-007 |
| `AST-MAP-008` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-MAP-008-DORMANT, AST-MAP-008-RESTORED |
| `AST-MAP-009` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-009 |
| `AST-MAP-010` | Asset (MAP) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-MAP-010 |
| `AST-CHAR-001` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-CHAR-001-NEUTRAL, AST-CHAR-001-DETERMINED, AST-CHAR-001-JOYFUL |
| `AST-CHAR-002` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-CHAR-002-NEUTRAL, AST-CHAR-002-EXCITED, AST-CHAR-002-WORRIED |
| `AST-CHAR-003` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-CHAR-003-PAST, AST-CHAR-003-FUTURE, AST-CHAR-003-THANKS |
| `AST-CHAR-004` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-004-VEILED, AST-CHAR-004-SOFT |
| `AST-CHAR-005` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-005-FROZEN, AST-CHAR-005-FREED |
| `AST-CHAR-006` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-006-FROZEN, AST-CHAR-006-FREED |
| `AST-CHAR-007` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-007-FROZEN, AST-CHAR-007-FREED |
| `AST-CHAR-008` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-008-DIM, AST-CHAR-008-BRIGHT |
| `AST-CHAR-009` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-009-FROZEN, AST-CHAR-009-FREED |
| `AST-CHAR-010` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-010-FROZEN, AST-CHAR-010-FREED |
| `AST-CHAR-011` | Asset (CHAR) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-CHAR-011-FROZEN, AST-CHAR-011-FREED |
| `AST-ENV-101` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-101-STOPPED, AST-ENV-101-RESTORED |
| `AST-ENV-102` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-102-STOPPED, AST-ENV-102-RESTORED |
| `AST-ENV-103` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-103-STOPPED, AST-ENV-103-RESTORED |
| `AST-ENV-104` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-104-STOPPED, AST-ENV-104-RESTORED |
| `AST-ENV-105` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-105-STOPPED, AST-ENV-105-RESTORED |
| `AST-ENV-106` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-106-STOPPED, AST-ENV-106-RESTORED |
| `AST-ENV-107` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-107-STOPPED, AST-ENV-107-RESTORED |
| `AST-ENV-108` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-108-STOPPED, AST-ENV-108-RESTORED |
| `AST-ENV-109` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-109-STOPPED, AST-ENV-109-RESTORED |
| `AST-ENV-110` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-110-STOPPED, AST-ENV-110-RESTORED |
| `AST-ENV-111` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-111-STOPPED, AST-ENV-111-RESTORED |
| `AST-ENV-112` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-112-STOPPED, AST-ENV-112-RESTORED |
| `AST-ENV-113` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-113-STOPPED, AST-ENV-113-RESTORED |
| `AST-ENV-114` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-114-STOPPED, AST-ENV-114-RESTORED |
| `AST-ENV-115` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-115-STOPPED, AST-ENV-115-RESTORED |
| `AST-ENV-116` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-116-STOPPED, AST-ENV-116-RESTORED |
| `AST-ENV-117` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-117-STOPPED, AST-ENV-117-RESTORED |
| `AST-ENV-118` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-118-STOPPED, AST-ENV-118-RESTORED |
| `AST-ENV-119` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-119-STOPPED, AST-ENV-119-RESTORED |
| `AST-ENV-120` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-120-STOPPED, AST-ENV-120-RESTORED |
| `AST-ENV-121` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-121-STOPPED, AST-ENV-121-RESTORED |
| `AST-ENV-122` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-122-STOPPED, AST-ENV-122-RESTORED |
| `AST-ENV-123` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-123-STOPPED, AST-ENV-123-RESTORED |
| `AST-ENV-124` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-124-STOPPED, AST-ENV-124-RESTORED |
| `AST-ENV-125` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-125-STOPPED, AST-ENV-125-RESTORED |
| `AST-ENV-126` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-126-STOPPED, AST-ENV-126-RESTORED |
| `AST-ENV-127` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-127-STOPPED, AST-ENV-127-RESTORED |
| `AST-ENV-128` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-128-STOPPED, AST-ENV-128-RESTORED |
| `AST-ENV-201` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-201-ASLEEP, AST-ENV-201-AWAKE |
| `AST-ENV-202` | Asset (ENV) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-ENV-202-STOPPED, AST-ENV-202-DAWN |
| `AST-OBJ-001` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-OBJ-001-DORMANT, AST-OBJ-001-AWAKE, AST-OBJ-001-MAX |
| `AST-OBJ-002` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-OBJ-002 |
| `AST-OBJ-003` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-OBJ-003-PAST, AST-OBJ-003-FUTURE, AST-OBJ-003-SEAM, AST-OBJ-003-PINNED |
| `AST-OBJ-004` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 5 output(s): AST-OBJ-004-IDLE, AST-OBJ-004-READY, AST-OBJ-004-PINNED, AST-OBJ-004-CHRONAL_IDLE ... |
| `AST-OBJ-005` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 5 output(s): AST-OBJ-005-IDLE, AST-OBJ-005-TOOTH_1, AST-OBJ-005-TOOTH_2, AST-OBJ-005-FULL ... |
| `AST-OBJ-006` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-006-IDLE, AST-OBJ-006-RING |
| `AST-OBJ-007` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-OBJ-007-CLOSED, AST-OBJ-007-OPENING, AST-OBJ-007-OPEN, AST-OBJ-007-LATCHED |
| `AST-OBJ-008` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-008-TOP, AST-OBJ-008-BODY |
| `AST-OBJ-009` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 4 output(s): AST-OBJ-009-MISSING, AST-OBJ-009-GHOST, AST-OBJ-009-SOLID, AST-OBJ-009-MENDED |
| `AST-OBJ-010` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 7 output(s): AST-OBJ-010-CLOCKTOWER, AST-OBJ-010-FOREST, AST-OBJ-010-VILLAGE, AST-OBJ-010-BRIDGE ... |
| `AST-OBJ-011` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-011-UNLIT, AST-OBJ-011-LIT |
| `AST-OBJ-012` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-OBJ-012-DIM, AST-OBJ-012-READY, AST-OBJ-012-COMPLETE |
| `AST-OBJ-013` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-013-BUD, AST-OBJ-013-BLOOM |
| `AST-OBJ-014` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-014-WAITING, AST-OBJ-014-RESCUED |
| `AST-OBJ-015` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-015-PAST_TO_FUTURE, AST-OBJ-015-FUTURE_TO_PAST |
| `AST-OBJ-016` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-OBJ-016-PAST, AST-OBJ-016-FUTURE, AST-OBJ-016-SEAM |
| `AST-OBJ-017` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-017-IDLE, AST-OBJ-017-TOUCH |
| `AST-OBJ-018` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-018-PAST, AST-OBJ-018-FUTURE |
| `AST-OBJ-019` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-019-PAST, AST-OBJ-019-FUTURE |
| `AST-OBJ-020` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-020-PAST, AST-OBJ-020-FUTURE |
| `AST-OBJ-021` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-021-PAST, AST-OBJ-021-FUTURE |
| `AST-OBJ-022` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-OBJ-022-SLEEPING, AST-OBJ-022-PULSE, AST-OBJ-022-AWAKE |
| `AST-OBJ-023` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-023-STOPPED, AST-OBJ-023-READY |
| `AST-OBJ-024` | Asset (OBJ) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-OBJ-024-PAST, AST-OBJ-024-FUTURE |
| `AST-VFX-001` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-001 |
| `AST-VFX-002` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-002 |
| `AST-VFX-003` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-003 |
| `AST-VFX-004` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-004 |
| `AST-VFX-005` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 3 output(s): AST-VFX-005-GOLD, AST-VFX-005-AQUA, AST-VFX-005-VIOLET |
| `AST-VFX-006` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-006 |
| `AST-VFX-007` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-007 |
| `AST-VFX-008` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-008 |
| `AST-VFX-009` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-VFX-009-PAST, AST-VFX-009-FUTURE |
| `AST-VFX-010` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-010 |
| `AST-VFX-011` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 2 output(s): AST-VFX-011-AMBER, AST-VFX-011-AQUA |
| `AST-VFX-012` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-012 |
| `AST-VFX-013` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-013 |
| `AST-VFX-014` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-014 |
| `AST-VFX-015` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-015 |
| `AST-VFX-016` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-016 |
| `AST-VFX-017` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-017 |
| `AST-VFX-018` | Asset (VFX) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-VFX-018 |
| `AST-STORE-001` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-001 |
| `AST-STORE-002` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-002 |
| `AST-STORE-003` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-003 |
| `AST-STORE-004` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-004 |
| `AST-STORE-005` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-005 |
| `AST-STORE-006` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-006 |
| `AST-STORE-007` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-007 |
| `AST-STORE-008` | Asset (STORE) | data/asset-register.csv; asset-engine.md | Specified - prompt written; production HOLD | 1 output(s): AST-STORE-008 |
| `AST-FONT-001` | Font (source-only) | data/asset-register.csv; release-legal.md | Specified - source-only | Fraunces (variable; SemiBold 600 & Bold 700 instances) |
| `AST-FONT-002` | Font (source-only) | data/asset-register.csv; release-legal.md | Specified - source-only | Atkinson Hyperlegible (Regular 400 & Bold 700) |
| `ANM-CHAR-001` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 6 frames 6x1 512x512 @ 8 fps |
| `ANM-CHAR-002` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 8 frames 8x1 512x512 @ 12 fps |
| `ANM-CHAR-003` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 4 frames 4x1 512x512 @ 12 fps |
| `ANM-CHAR-004` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 2 frames 2x1 512x512 @ 10 fps |
| `ANM-CHAR-005` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 3 frames 3x1 512x512 @ 12 fps |
| `ANM-CHAR-006` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 5 frames 5x1 512x512 @ 12 fps |
| `ANM-CHAR-007` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 5 frames 5x1 512x512 @ 12 fps |
| `ANM-CHAR-008` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 6 frames 6x1 512x512 @ 8 fps |
| `ANM-CHAR-009` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 6 frames 6x1 512x512 @ 10 fps |
| `ANM-CHAR-010` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 5 frames 5x1 512x512 @ 10 fps |
| `ANM-CHAR-011` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo; sheet, 2 frames 2x1 512x512 @ 5 fps |
| `ANM-CHAR-012` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tock; sheet, 4 frames 4x1 256x256 @ 5 fps |
| `ANM-CHAR-013` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tock; sheet, 4 frames 4x1 256x256 @ 10 fps |
| `ANM-CHAR-014` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tock; sheet, 4 frames 4x1 256x256 @ 8 fps |
| `ANM-CHAR-015` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tock; sheet, 3 frames 3x1 256x256 @ 7 fps |
| `ANM-CHAR-016` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Wren; sheet, 4 frames 4x1 384x384 @ 5 fps |
| `ANM-CHAR-017` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Wren; sheet, 4 frames 4x1 384x384 @ 5 fps |
| `ANM-CHAR-018` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Wren; sheet, 6 frames 6x1 384x384 @ 7 fps |
| `ANM-CHAR-019` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Morrow; sheet, 4 frames 4x1 512x512 @ 3 fps |
| `ANM-CHAR-020` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Morrow; sheet, 6 frames 6x1 512x512 @ 5 fps |
| `ANM-CHAR-021` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Frost Finch; sheet, 4 frames 4x1 256x256 @ 7 fps |
| `ANM-CHAR-022` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Bell Beetle; sheet, 4 frames 4x1 256x256 @ 7 fps |
| `ANM-CHAR-023` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Moss Snail; sheet, 4 frames 4x1 256x256 @ 7 fps |
| `ANM-CHAR-024` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Lantern Moth; sheet, 4 frames 4x1 256x256 @ 7 fps |
| `ANM-CHAR-025` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Snow Hare; sheet, 4 frames 4x1 256x256 @ 7 fps |
| `ANM-CHAR-026` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Dawn Tortoise; sheet, 4 frames 4x1 256x256 @ 7 fps |
| `ANM-CHAR-027` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Giant; sheet, 8 frames 4x2 1024x512 @ 2 fps |
| `ANM-ENV-001` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Clocktower - Far ambient; procedure |
| `ANM-ENV-002` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Clocktower - Mid ambient; procedure |
| `ANM-ENV-003` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Clocktower - Near ambient; procedure |
| `ANM-ENV-004` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Clocktower - Foreground ambient; procedure |
| `ANM-ENV-005` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Forest - Far ambient; procedure |
| `ANM-ENV-006` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Forest - Mid ambient; procedure |
| `ANM-ENV-007` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Forest - Near ambient; procedure |
| `ANM-ENV-008` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Forest - Foreground ambient; procedure |
| `ANM-ENV-009` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Village - Far ambient; procedure |
| `ANM-ENV-010` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Village - Mid ambient; procedure |
| `ANM-ENV-011` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Village - Near ambient; procedure |
| `ANM-ENV-012` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Village - Foreground ambient; procedure |
| `ANM-ENV-013` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Bridge - Far ambient; procedure |
| `ANM-ENV-014` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Bridge - Mid ambient; procedure |
| `ANM-ENV-015` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Bridge - Near ambient; procedure |
| `ANM-ENV-016` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Bridge - Foreground ambient; procedure |
| `ANM-ENV-017` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Railworks - Far ambient; procedure |
| `ANM-ENV-018` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Railworks - Mid ambient; procedure |
| `ANM-ENV-019` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Railworks - Near ambient; procedure |
| `ANM-ENV-020` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Railworks - Foreground ambient; procedure |
| `ANM-ENV-021` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Giant - Far ambient; procedure |
| `ANM-ENV-022` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Giant - Mid ambient; procedure |
| `ANM-ENV-023` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Giant - Near ambient; procedure |
| `ANM-ENV-024` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Giant - Foreground ambient; procedure |
| `ANM-ENV-025` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: FirstClock - Far ambient; procedure |
| `ANM-ENV-026` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: FirstClock - Mid ambient; procedure |
| `ANM-ENV-027` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: FirstClock - Near ambient; procedure |
| `ANM-ENV-028` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: FirstClock - Foreground ambient; procedure |
| `ANM-GP-001` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All pendulums; procedure |
| `ANM-GP-002` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Reach ring around pivot; procedure |
| `ANM-GP-003` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Nudge arc ripple; procedure |
| `ANM-GP-004` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pump feedback; procedure |
| `ANM-GP-005` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Brake feedback; procedure |
| `ANM-GP-006` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Catch / reverse feedback; procedure |
| `ANM-GP-007` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tempo Post range highlight; procedure |
| `ANM-GP-008` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Drive Drum release lever; procedure |
| `ANM-GP-009` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Kicker rail pulse; procedure |
| `ANM-GP-010` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Swing Bridge extension; procedure |
| `ANM-GP-011` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Clock Lift movement; procedure |
| `ANM-GP-012` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Harmony Gate doors; procedure |
| `ANM-GP-013` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chronal field layers; procedure |
| `ANM-GP-014` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pendo safe push-out; procedure |
| `ANM-GP-015` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chronal bob pin lock; procedure |
| `ANM-GP-016` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chronal bob unpin; procedure |
| `ANM-GP-017` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: First Clock hand / clock face; procedure |
| `ANM-GP-018` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Finale camera and world; procedure |
| `ANM-GP-019` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Gameplay camera; procedure |
| `ANM-OBJ-001` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Drive Drum; sheet, 4 frames 4x1 256x256 @ 12 fps |
| `ANM-OBJ-002` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Kicker Bell; sheet, 4 frames 4x1 256x256 @ 12 fps |
| `ANM-OBJ-003` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Harmony Gate; sheet, 6 frames 6x1 384x512 @ 10 fps |
| `ANM-OBJ-004` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Swing Bridge; sheet, 5 frames 5x1 512x128 @ 10 fps |
| `ANM-OBJ-005` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Echo Blossom; sheet, 4 frames 4x1 128x128 @ 8 fps |
| `ANM-OBJ-006` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Anchor Lantern; sheet, 4 frames 4x1 192x320 @ 8 fps |
| `ANM-OBJ-007` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Exit Chronolamp; sheet, 4 frames 4x1 256x384 @ 7 fps |
| `ANM-OBJ-008` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chronal pendulum bob; sheet, 4 frames 4x1 320x320 @ 5 fps |
| `ANM-OBJ-009` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: First Clock hand; sheet, 4 frames 4x1 512x512 @ 5 fps |
| `ANM-OBJ-010` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Giant heart lantern; sheet, 4 frames 4x1 384x384 @ 3 fps |
| `ANM-OBJ-011` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Static Rift wisp; sheet, 4 frames 4x1 256x256 @ 5 fps |
| `ANM-OBJ-012` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Static Rift wisp; sheet, 3 frames 3x1 256x256 @ 10 fps |
| `ANM-OBJ-013` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Time seam ribbon; sheet, 5 frames 5x1 512x128 @ 17 fps |
| `ANM-OBJ-014` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tempo Post; sheet, 4 frames 4x1 256x384 @ 11 fps |
| `ANM-OBJ-015` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Platform / state object; sheet, 4 frames 4x1 512x96 @ 7 fps |
| `ANM-UI-001` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Screen root; procedure |
| `ANM-UI-002` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Screen root; procedure |
| `ANM-UI-003` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Popup panel; procedure |
| `ANM-UI-004` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Popup panel; procedure |
| `ANM-UI-005` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Toast; procedure |
| `ANM-UI-006` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Toast; procedure |
| `ANM-UI-007` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All buttons; procedure |
| `ANM-UI-008` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All buttons; procedure |
| `ANM-UI-009` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All buttons; procedure |
| `ANM-UI-010` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All buttons; procedure |
| `ANM-UI-011` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All buttons; procedure |
| `ANM-UI-012` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: All buttons; procedure |
| `ANM-UI-013` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Locked buttons/cards/nodes; procedure |
| `ANM-UI-014` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Buttons / confirm actions; procedure |
| `ANM-UI-015` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Buttons / forms; procedure |
| `ANM-UI-016` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Icon buttons; procedure |
| `ANM-UI-017` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Toggle; procedure |
| `ANM-UI-018` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Toggle; procedure |
| `ANM-UI-019` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tabs; procedure |
| `ANM-UI-020` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Slider knob; procedure |
| `ANM-UI-021` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Cards / list rows; procedure |
| `ANM-UI-022` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Locked card; procedure |
| `ANM-UI-023` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Scroll view; procedure |
| `ANM-UI-024` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Progress bars / phrase pips; procedure |
| `ANM-UI-025` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync Lane markers; procedure |
| `ANM-UI-026` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync Lane frame; procedure |
| `ANM-UI-027` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync Lane ghost preview; procedure |
| `ANM-UI-028` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync Lane marker; procedure |
| `ANM-UI-029` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync Lanes panel; procedure |
| `ANM-UI-030` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync Lanes panel; procedure |
| `ANM-UI-031` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chapter stamp / seal; procedure |
| `ANM-UI-032` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Echo Shelf card; procedure |
| `ANM-UI-033` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Echo Shelf card; procedure |
| `ANM-UI-034` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Save chip; procedure |
| `ANM-UI-035` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tutorial hand; procedure |
| `ANM-UI-036` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tutorial arrow; procedure |
| `ANM-UI-037` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tutorial highlight ring; procedure |
| `ANM-UI-038` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Tutorial nudge; procedure |
| `ANM-UI-039` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Key prompt chip; procedure |
| `ANM-UI-040` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Time state badge; procedure |
| `ANM-UI-041` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pin badge; procedure |
| `ANM-UI-042` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Hint offer chip; procedure |
| `ANM-UI-043` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Story overlay; procedure |
| `ANM-UI-044` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Story overlay; procedure |
| `ANM-UI-045` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Story text; procedure |
| `ANM-UI-046` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Canvas / layout; procedure |
| `ANM-UI-047` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Focus marker; procedure |
| `ANM-UI-048` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chapter restoration overlay; procedure |
| `ANM-UI-049` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Chapter restoration overlay; procedure |
| `ANM-UI-050` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Room complete sequence; procedure |
| `ANM-UI-051` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Room complete ribbons; procedure |
| `ANM-UI-052` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Afterglow buttons; procedure |
| `ANM-UI-053` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Rewind overlay; procedure |
| `ANM-UI-054` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Rewind overlay; procedure |
| `ANM-UI-055` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Rewind overlay; procedure |
| `ANM-UI-056` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Undo action; procedure |
| `ANM-UI-057` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Reset action; procedure |
| `ANM-UI-058` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Hint highlight; procedure |
| `ANM-UI-059` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Hint card; procedure |
| `ANM-UI-060` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pause overlay; procedure |
| `ANM-UI-061` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Pause overlay; procedure |
| `ANM-UI-062` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Loading spinner; procedure |
| `ANM-UI-063` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Credits; procedure |
| `ANM-UI-064` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Atlas room node; procedure |
| `ANM-UI-065` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Atlas path; procedure |
| `ANM-UI-066` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Atlas Pendo marker; procedure |
| `ANM-UI-067` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Atlas region; procedure |
| `ANM-UI-068` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Atlas ambient; procedure |
| `ANM-UI-069` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Main menu ambient; procedure |
| `ANM-UI-070` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Main menu Continue chip; procedure |
| `ANM-VFX-001` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Colour-combo step 1 Tick; procedure |
| `ANM-VFX-002` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Colour-combo step 2 Pop; procedure |
| `ANM-VFX-003` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Colour-combo step 3 Burst; procedure |
| `ANM-VFX-004` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Colour-combo step 4 Chain; procedure |
| `ANM-VFX-005` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Colour-combo step 5 Payoff; procedure |
| `ANM-VFX-006` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Colour-combo step 6 Milestone; procedure |
| `ANM-VFX-007` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Quiet dip; procedure |
| `ANM-VFX-008` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Sync pulse ribbon; procedure |
| `ANM-VFX-009` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Time seam wash; procedure |
| `ANM-VFX-010` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Rescue swirl; procedure |
| `ANM-VFX-011` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Blossom collect burst; procedure |
| `ANM-VFX-012` | Animation | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | target: Hint path shimmer; procedure |
| `SFX-CHAR-001` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-CHAR-002` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-CHAR-003` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-004` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-005` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-CHAR-006` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-007` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-008` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-009` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-010` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-CHAR-011` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-CHAR-012` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-013` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-014` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-015` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-016` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-CHAR-017` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-001` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-002` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-003` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-004` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-005` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-006` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-007` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-008` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-009` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-010` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-011` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-012` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-013` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-014` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-015` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-016` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-017` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-018` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-019` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-020` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-021` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-022` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-023` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 1 variant(s): v1 |
| `SFX-GP-024` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 3 variant(s): v1, v2, v3 |
| `SFX-GP-025` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-026` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-GP-027` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 1 variant(s): v1 |
| `SFX-GP-028` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 1 variant(s): v1 |
| `SFX-UI-001` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-002` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-003` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-004` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-005` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-006` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-007` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-008` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-009` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-010` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-011` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-012` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-013` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-014` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-015` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-016` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-017` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-018` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 1 variant(s): v1 |
| `SFX-UI-019` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-020` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-021` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-022` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `SFX-UI-023` | SFX base | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | 2 variant(s): v1, v2 |
| `MUS-001` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, CLOCKWORK, MELODY |
| `MUS-002` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, TICK, MELODY |
| `MUS-003` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, STRINGS, BELLS |
| `MUS-004` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, MUSICBOX, WARM_SWELL |
| `MUS-005` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, RAIL_PULSE, MELODY |
| `MUS-006` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, RHYTHM, BRASS |
| `MUS-007` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, HEARTBEAT, CHOIR_PAD |
| `MUS-008` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, CLOCKWORK, FULL_ORCHESTRA |
| `MUS-009` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: SINGLE |
| `MUS-010` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: SINGLE |
| `MUS-011` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, MELODY, CHOIR |
| `MUS-012` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: BASE, MUSICBOX |
| `MUS-013` | Music cue | animation-audio.md; asset-engine.md | Specified - production/runtime HOLD | stems: LAYER_1, LAYER_2, LAYER_3, LAYER_4 |
| `HAP-001` | Haptic pattern | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble | Light tick (nudge/toggle/drum tooth/anchor) |
| `HAP-002` | Haptic pattern | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble | Confirm pulse (nudge accepted, pin, max reach) |
| `HAP-003` | Haptic pattern | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble | Mechanism pulse (drum release, gate, lift, phrase complete, clock quarter) |
| `HAP-004` | Haptic pattern | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble | Warm double pulse (rescue, blossom, thanks) |
| `HAP-005` | Haptic pattern | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble | Celebration wave (room complete, chapter restore, ending) |
| `HAP-006` | Haptic pattern | animation-audio.md; asset-engine.md | Specified - optional gamepad rumble | Comfort puff (rewind, reset) |
| `LIC-001` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-002` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-003` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-004` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-005` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-006` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-007` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-008` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-009` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-010` | Licence register row | release-legal.md | Recorded (verify at bootstrap) |  |
| `LIC-011` | Licence register row | release-legal.md | Recorded (verify proofs at production) | Original SFX and music |
| `LIC-012` | Licence register row | release-legal.md | Recorded (verify proofs at production) | Original visual art/animation |
| `LIC-013` | Licence register row | release-legal.md | Recorded (verify proofs at production) | AI-content disclosure/provenance record |
| `LIC-014` | Licence register row | release-legal.md | Recorded (verify proofs at production) |  |
| `LIC-015` | Licence register row | release-legal.md | Recorded (verify proofs at production) |  |
| `LIC-016` | Licence register row | release-legal.md | Recorded (verify proofs at production) |  |
| `SHOT-01` | Store screenshot (captured) | release-legal.md; asset-engine.md | Specified - capture from release build |  |
| `SHOT-02` | Store screenshot (captured) | release-legal.md; asset-engine.md | Specified - capture from release build |  |
| `SHOT-03` | Store screenshot (captured) | release-legal.md; asset-engine.md | Specified - capture from release build |  |
| `SHOT-04` | Store screenshot (captured) | release-legal.md; asset-engine.md | Specified - capture from release build |  |
| `SHOT-05` | Store screenshot (captured) | release-legal.md; asset-engine.md | Specified - capture from release build |  |
| `SHOT-06` | Store screenshot (captured) | release-legal.md; asset-engine.md | Specified - capture from release build |  |
| `MECH-BRIDGE` | Sample mechanism UID | data/rooms; levels.md; asset-engine.md | Specified | Instance UID inside sample room JSON (not a mechanic entity) |
| `MECH-CLOCK` | Sample mechanism UID | data/rooms; levels.md; asset-engine.md | Specified | Instance UID inside sample room JSON (not a mechanic entity) |
| `MECH-GATE` | Sample mechanism UID | data/rooms; levels.md; asset-engine.md | Specified | Instance UID inside sample room JSON (not a mechanic entity) |
| `MECH-GIANT` | Sample mechanism UID | data/rooms; levels.md; asset-engine.md | Specified | Instance UID inside sample room JSON (not a mechanic entity) |
| `MECH-LIFT` | Sample mechanism UID | data/rooms; levels.md; asset-engine.md | Specified | Instance UID inside sample room JSON (not a mechanic entity) |
| `SCR-AD-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-CONSENT-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-DAILY-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-DAILY-PUZZLE-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-LANGUAGE-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-NOTIFY-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-PARENT-GATE-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-PURCHASE-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-RATE-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-RESTORE-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-SHOP-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |
| `SCR-STREAK-01` | Screen (N/A - not built) | screens-and-ui.md §1 N/A list | N/A - not built | Documented as not applicable; no screen exists |

## Notes on families

- **Variant output IDs** for assets and SFX are not separate rows: for `AST-<AREA>-<NNN>` the output rows are `<base>-<VARIANT>` (listed in `data/asset-register.csv` and `asset-engine.md`); for `SFX-*` the variants are `v1..vN` (listed in the Notes column and Batch 9). `MUS-*` stems use `<cue>-<LAYER>` in Batch 10. The package validator resolves these against the structured specs.
- **`GAME-*`, `ENG-*`, `ORG-*`** component IDs come from `reuse-register.csv` (23 rows after adding `GAME-PLAYER-01`). They are engineering/component candidates, not content entities.
- **`TEMP-ASSET-*`** are prototype stand-ins only (mapping in `test-notes.md` §5); they must not ship and are not final IDs.

