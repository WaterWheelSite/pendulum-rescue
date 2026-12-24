# Pendulum Rescue — The Clock That Forgot Time

A **2.5D story-driven puzzle adventure** about **Pendo**, a tiny clockwork creature who wakes a world frozen between past and future by nudging, catching and synchronising enormous ancient pendulums.

> **Time never truly stopped. It was simply waiting for someone to make the first swing.**

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package — not a Unity project or a playable build.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document, register snapshots, traceability summary and self-check.
- **Progress, gates & next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — 525 generated-output prompts + 143 source-only/non-generated rows; zero missing prompts.

## Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, nudge/catch rules, objects, tutorial, hints, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Deterministic pendulum/beat/time model, update order, validation scenarios | [`simulation.md`](.docs/gameplan/simulation.md) |
| 4 chapters, 32 rooms, 8 fully specified samples, room schema | [`levels.md`](.docs/gameplan/levels.md), [`data/rooms/`](.docs/gameplan/data/rooms/) |
| Premise, cast, 32 story beats, mysteries, 7 restorations, ending | [`narrative.md`](.docs/gameplan/narrative.md) |
| Progression-only plan (no currency/shop), Echo Blossoms, unlocks | [`economy.md`](.docs/gameplan/economy.md) |
| 6-step reward colour ladder and 22 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 18 screens, tokens, typography, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, 2.5D look, 7 region looks, asset inventory | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 171 animations, 145 SFX outputs, 35 music stems, 6 haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS/URP 2D baseline, systems, save, budgets, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility, sound-off/reduced-motion maps, English localization | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| 97 test cases, coverage, 2 playtest rounds, prototype protocol, gates | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Ethics audit (`EQ-01..EQ-21`, 56 rows) and Thank You Test | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Store, legal, privacy, licences, production plan, 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Reuse audit (23 candidates) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers (requirements, IDs, assumptions, decisions, OQs, risks, policy, traceability) | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; 3D-rendered sprites on layered 2D diorama sets.
- **Core actions:** move/jump; Nudge Left/Right at a Tempo Post (wake, pump, brake, reverse, catch); Time Lock on Chronal pendulums; sync Harmony links, drive drums, Kicker chains; rescue trapped creatures.
- **Unique twist:** Chronal pendulums set Past (amber circle) or Future (aqua diamond) for their field; hold a moment with Time Lock, cross solid ground, and free creatures caught between eras.
- **No-fail calm design:** no fail screen, lives, score, stars, timers or currency; Rewind to the last Anchor Lantern in under 1 s, unlimited Undo/Reset, free unlimited tiered hints, optional 0.75× game speed.
- **Scope:** 4 chapters × 8 rooms = 32 handcrafted rooms; 12 optional Echo Blossoms; 5 Memory Vignettes + Echo epilogue; 7 restoration milestones; one warm ending.
- **Platform / model (assumption, pending confirmation):** Windows PC via Steam, keyboard+mouse and gamepad, English launch, premium one-time purchase; no ads, IAP, subscriptions, accounts, live ops, notifications, telemetry or personal data collection.
- **Assets:** 155 base visual assets → 303 visual outputs; 42 generated animation sheets + 129 procedural animations; 145 SFX variants; 35 music stems; 8 store assets; 2 SIL OFL fonts; **525 generated prompts + 143 non-generated rows, zero missing**.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3 and 5 pass; `tools/validate_package.py` passes).
- **Prototype result:** `HOLD — awaiting prototype test results` (no prototype build or playtest has been run; `OQ-004`).
- **Release readiness:** `HOLD — verification pending` (no Unity project, build, automated test execution, hardware run, legal/trademark/rating sign-off yet; `OQ-005`).
- **Next step:** confirm `ASM-001..ASM-025` and the open questions in `registers/open-questions.md`, then bootstrap the Unity project and run the 4-room Gate 4 prototype playtest.

## Validate and regenerate the package

Requires Python 3.10+ (standard library only).

```powershell
python tools/validate_package.py
```

`validate_package.py` checks required files, registers, 18 screens, 32 rooms and 8 JSON samples, 32 story beats (2 lines ≤72 chars), 171 animations, 525 prompt rows, the asset register, traceability, global ID resolution, the manifest and forbidden placeholder text.

Regenerate generated docs after changing structured specs:

```powershell
python tools/build_levels_doc.py
python tools/build_animation_audio.py
python tools/build_assets.py
python tools/build_tests.py
python tools/build_traceability.py
python tools/build_id_registry.py
```

## Working assumptions

All values marked `ASM` in `.docs/gameplan/registers/assumptions.md` are starting assumptions pending user confirmation or measured evidence — notably the Standard preset, Windows PC/Steam launch, premium model, audience (10+), team size/timeline, pendulum/rhythm constants, 2.5D rendered-sprite pipeline and English-only launch. See `registers/decision-log.md` for decisions and `registers/open-questions.md` for items awaiting owners. This is a design package, not legal advice or a claim of runtime/perf/accessibility results.
