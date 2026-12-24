# Module Activation Report — Pendulum Rescue: The Clock That Forgot Time

- Preset: **Standard** (`ASM-001`, `DEC-001`)
- Classification summary: puzzle (primary) + narrative adventure; level-session rooms; 4 chapters × 8 rooms; 2.5D side-view; 3D-rendered sprites on 2D plane; keyboard+gamepad; Windows PC (Steam); premium one-time purchase; small team.
- Experience Hypothesis: see `profile.md` §5 (falsifiable; Gate 4 thresholds).
- **Counts: 19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED** (23 catalog modules; multiplayer/network is not requested and no module exists for it).

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core; turn the brief into a testable profile. | User brief (`FACT-USER`), skill references | `profile.md` | Gate 1 review; hypothesis falsifiable |
| Mechanics and interaction | ACTIVE | Core; nudge/catch rules, Time Lock, controls, objects, tutorial, recovery. | `profile.md`, game-feel reference | `mechanics.md` | Mechanics acceptance checklist; `TC-CORE-*`, `TC-SIM-*` |
| UI and screens | ACTIVE | 18 screens, Sync Lanes, HUD, menus, accessibility states. | `mechanics.md`, `art-assets.md`, a11y rules | `screens-and-ui.md` | UI acceptance checklist; `TC-UI-*`, `TC-A11Y-*` |
| Player experience | ACTIVE | Always-loaded player lens; needs, psych rationale, hypothesis. | `profile.md` | Needs profile + rationale in `profile.md` and each mechanic row | Design review; Gate 4 playtest |
| Prototype and validation | ACTIVE | Gate 4 protocol, pass test, honest `HOLD` outcomes. | `profile.md`, QA module | `test-notes.md` §5–§7 | Gate 4 thresholds; `TC-PT-001` |
| Reuse audit | ACTIVE | Gate 2; inspect workspace/org before specifying new systems. | Local repo + org inspection | `reuse-register.csv` | Gate 2 pass; evidence per row |
| Technical architecture | ACTIVE | Unity baseline, deterministic domain, save, budgets, CI, build. | `mechanics.md`, `simulation.md`, Unity standards | `technical-plan.md` | Technical acceptance checklist; `TC-SIM-*`, `TC-SAVE-*`, `TC-PERF-*` |
| Art and asset pipeline | ACTIVE | 2.5D look, six region layers, asset register, budgets, placeholder policy. | `profile.md`, dimension guide, art module | `art-assets.md`, `data/asset-register.csv` | Art acceptance checklist; `TC-ASSET-*` |
| QA and playtesting | ACTIVE | Actual test cases, coverage, playtests, device matrix, smoke list. | Requirements, all modules | `test-notes.md` | QA acceptance checklist; test suite execution `HOLD` |
| Accessibility and localization | ACTIVE | Measurable accessibility, English launch, key workflow. | `screens-and-ui.md`, `animation-audio.md`, ethics rule 13 | `accessibility-localization.md` | A11y acceptance checklist; `TC-A11Y-*` |
| Ethics | ACTIVE | Full `EQ-01..EQ-21` audit, Thank You Test. | All features | `ethics-audit.md` | Standard full audit; all PASS at design; re-audit at RC |
| Game feel and reward | ACTIVE | 6-step colour combo and `DM` reward map. | Game-feel reference, mechanics, animation/audio | `reward-map.md` | Reward-map checklist; `TC-ANM-004` |
| Level and content design | ACTIVE | 4 chapters, 32 rooms, 8 full samples, schema, pipeline. | Mechanics, simulation, narrative | `levels.md`, `data/rooms/*.json` | Level acceptance checklist; `TC-CONT-*`, `TC-DAT-*` |
| Narrative and world | ACTIVE | Story-rich brief; cast, 32 beats, mystery boxes, restoration milestones. | User brief, levels | `narrative.md` | Narrative acceptance checklist; `TC-NAR-*` |
| Progression and economy | ACTIVE (progression-only) | Linear chapter/room unlocks and 12 optional Echo Blossoms exist; **no currency, shop, upgrades, resource decisions or economy**. | Levels, narrative | `economy.md` (progression plan; no-currency statement) | Progression checklist; `TC-CONT-005`, `TC-NAR-005`, `TC-ETH-002`; simulator `N/A — no currency` |
| Simulation and systems | ACTIVE | Deterministic pendulum/beat/time-field model with update order and invariants. | Mechanics, Unity standards | `simulation.md` | Simulation checklist; `TC-SIM-001..006` |
| AI and procedural systems | NOT APPLICABLE | All 32 rooms are handcrafted; no runtime AI, adaptive challenge, procedural generation or opponent. Authoring validator is a QA tool owned by `levels.md`/`technical-plan.md`. | — | — | — |
| Animation and audio | ACTIVE | Character, object, UI, ambient, VFX animations; SFX, music stems, mixing, sound-off, haptics. | Art register, mechanics, reward map | `animation-audio.md` | Animation/audio checklist; `TC-ANM-*` |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase (`ASM-003`, `DEC-014`); no ads, IAP, subscriptions, events, live ops or external services. | — | — | — |
| Retention | NOT APPLICABLE | Single-player premium story adventure; no daily loop, streaks, notifications or live events requested. Natural stopping points live in `mechanics.md` and `screens-and-ui.md`. | — | — | — |
| Analytics and privacy | NOT APPLICABLE | v1.0 ships with no runtime analytics, telemetry, crash reporting, accounts or personal-data collection. Local save only; privacy notice and data inventory live in `release-legal.md` §5. | — | — | — |
| Release and legal | ACTIVE | Store checklist, policy register, privacy, age rating, licences, IP, production plan, risk, 90-day plan. | All modules, assumptions | `release-legal.md` | Release checklist; `TC-REL-001..005`; legal sign-off `HOLD` |
| Asset prompts | ACTIVE (mandatory) | Every `AST`, generated `ANM`, `SFX` variant, `MUS` stem and store asset needs one standalone prompt. | All asset/anim/audio/store specs | `asset-engine.md` | Coverage audit PASS, missing 0, prompt failures 0; `TC-ASSET-001` |

## Notes

- Every conditional module has a status and a reason; no module is silently omitted.
- **Multiplayer / network:** not requested; no network module exists in the skill, so it is not designed here.
- **Inactive deliverable files intentionally absent:** `ai-procedural.md`, `monetization.md`, `retention.md`, `analytics-privacy.md`. Their reasons are copied into `deliverable-manifest.md` and `GAME-DESIGN.md`.
- **Gate 2 update:** reuse audit inspected the local workspace and the `WaterWheelSite` org. No reusable runtime game code, art, audio or data exists; the org release pipeline and skill handbook are reference/tooling only. See `reuse-register.csv`.
- **Gate 3 update:** `economy.md` is active for progression only (no currency); `simulation.md` is active for the deterministic pendulum/beat/time model. All other active modules delivered in one pass under one-go mode (`DEC-016`).
