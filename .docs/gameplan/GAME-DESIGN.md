# GAME-DESIGN — Pendulum Rescue: The Clock That Forgot Time

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Pendulum Rescue: The Clock That Forgot Time** |
| Slug | `pendulum-rescue` |
| Repository | `https://github.com/WaterWheelSite/pendulum-rescue` (public, branch `main`; visibility changed from private at user request, `DEC-019`) |
| Output root | `C:\Work\Game-dev\pendulum-rescue\.docs\gameplan\` |
| Preset | **Standard** (`ASM-001`; `DEC-001`) |
| Package version | 1.0.0 (Gate 1 + Gate 2 + Gate 3 + Gate 5 complete at design level; Gate 4 and Gate 6 honestly `HOLD`) |
| Date | 2026-12-24 |
| Mode | One-go — Checkpoints 1–3 completed without waiting for `"continue"`, as explicitly authorized by the user |
| Source material | User brief "Pendulum Rescue — The Clock That Forgot Time" (`FACT-USER`, 2026-12-24) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` (+ psychology strength Research / Limited / Heuristic) |
| Owning files | Each section file owns its rules and numbers; this document is the complete master snapshot rebuilt at handoff. If this snapshot and an owning file disagree, the owning file wins and the snapshot must be rebuilt. |
| Status line | **Design complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`.** |

**Build state:** No Unity project, build, automated test execution, hardware/performance run, moderated playtest or legal/trademark sign-off exists in this session. Gates 1, 2, 3 and 5 pass at design level; Gates 4 and 6 are recorded with honest `HOLD` evidence status. The package is delivered under `pendulum-rescue/.docs/gameplan/` and published to the public repository `WaterWheelSite/pendulum-rescue`; the outer workspace root (which holds the Laser Escape package and unrelated folders) is untouched.

---

## 1. Executive summary

**Pendulum Rescue: The Clock That Forgot Time** is a **2.5D story-driven puzzle adventure** (puzzle primary, narrative adventure influence). In **Chronora**, time is kept by enormous ancient pendulums whose swings carry each region between **Past** and **Future**. When every pendulum stops, villages freeze mid-step, forests hold their breath and creatures slip "between moments". You play **Pendo**, a palm-sized clockwork creature who wakes in an abandoned clock tower with a pendulum-heart and the ability to nudge, catch and synchronise the great swings. With guide **Tock** (a pocket-watch hummingbird), Keeper **Wren** (an echo from the Frozen Village) and the lonely traveller **Morrow**, Pendo restores 32 handcrafted rooms, frees six trapped creatures, and makes the First Clock's new measure — a rhythm that includes what was forgotten instead of erasing it.

- **Core action:** Explore a compact side-view diorama; at a pendulum's **Tempo Post**, press **Nudge Left/Right** to wake, pump, brake, reverse or catch the swing; press **Time Lock** on Chronal pendulums to hold Past/Future; use the resulting drives, gates, lifts, bridges, chains and time windows to reach the exit and rescue creatures.
- **Core rule:** Pendulums swing isochronously at fixed periods 2/3/4 s; amplitude band k=1–3 sets reach 1/2/3 tiles. With motion = pump k+1 (cap 3); against motion = brake k−1, and at k=1 reverse; inward nudge in the outer 20 % turn window = catch/release from that same extreme, setting next centre crossing 0.25·T later. Linked pendulums crossing centre within 0.20 s emit harmony pulses; 1–3 pulses latch/step mechanisms. A Chronal pendulum's bob side sets Past (left, amber circle) or Future (right, aqua diamond) after a 0.30 s seam. Full rules in `mechanics.md`, executable model in `simulation.md`.
- **The one thing that must be fun:** **the nudge-and-listen loop** — reading arc/beat, judging one push or catch, and watching a mechanism, bridge or frozen creature fall into rhythm.
- **Largest design risk:** timing controls feel arbitrary/twitchy or Past/Future states confuse (`RSK-001/002/013`); mitigated by deterministic rules, generous windows 0.20 s/±0.10 phase, Sync Lanes + catch previews, 0.75× speed, no fail, free hints and prototype test.
- **Largest technical risk:** deterministic sync/time-state safety across devices and save/resume (`RSK-003/004`); mitigated by a pure fixed-step 60 Hz analytic domain, no Rigidbody physics for outcomes, safe-position push-out/rewind, snapshot serialization and 100-run digest tests.
- **Smallest prototype:** 4-room greybox Windows PC slice (`LVL-01-01`, `LVL-01-03`, `LVL-01-05`, `LVL-02-01`) + kicker and safe-position fixtures, 5-player Gate 4 pass test (`test-notes.md` §5).
- **Platform / business model (assumption pending confirmation):** premium one-time purchase, Windows 10/11 PC via Steam, keyboard+mouse and gamepad, English launch, Steam Deck Verified target, offline single-player — **no ads, IAP, subscriptions, accounts, live ops, notifications, telemetry or personal data collection** (`ASM-002/003/007`, `DEC-004/014`).
- **Scope:** 4 chapters × 8 rooms = **32 rooms**, **8 fully specified sample rooms** (with JSON), 12 optional Echo Blossoms, 5 Memory Vignettes + Echo epilogue, 7 restoration milestones, 32 story beats + one ending, 18 screens, 155 base visual assets → 303 visual outputs, 171 animations (42 generated sheets + 129 procedural), 68 SFX bases → 145 variants, 13 music cues → 35 stems, 6 haptic patterns, 2 SIL OFL fonts, **525 generated prompts + 143 non-generated rows**, and a 97-case QA suite.

---

## 2. Game Profile (owner: `profile.md`)

| Field | Value |
|---|---|
| Player fantasy | You are **Pendo**, a tiny clockwork creature who can hear the rhythm of time itself; at each great pendulum you give the one push, catch or held moment that sets a region swinging again. |
| Player promise | *"Every swing has a beat, and every beat can bring something back."* Read the swing, control its direction and reach, layer its beat with others, and watch a frozen world visibly return. |
| Core action | Explore a side-view diorama; at Tempo Posts Nudge Left/Right (wake/pump/brake/reverse/catch), Time Lock Chronal pendulums, align Harmony links, use Drive Drums and Kicker chains, rescue trapped creatures and reach the exit Chronolamp. |
| Core rule | Deterministic analytic pendulums + discrete amplitude reach + inward-catch phase anchor + harmony pulse matching + Chronal field polarity/Time Lock + momentum drive + Kicker Nudge parity (see `mechanics.md` §3, `simulation.md`). |
| Core loop | Read rhythm → act at post → bob/arc/lanes/mechanisms respond → reach, activate or rescue → next decision or clean stop after afterglow. |
| Win condition | All `goal.required` prerequisites satisfied **and** Pendo overlaps the exit Chronolamp while READY; Complete latches once, autosaves and plays payoff. |
| Fail condition | **No hard fail state.** Rifts, falling out of bounds, or no safe position after a state/mechanism change trigger **Rewind** to the last Anchor Lantern, under 1 s target, no resource loss; Undo/Reset always available. |
| Session target | 15–25 min sitting (4–6 rooms); room 2–5 min; first playthrough 2.5–3.5 h (`ASM-006`). |
| Natural stopping point | Every room Afterglow (3–6 s, summary, "Progress saved") and chapter closing beat/restoration; no timer, streak or open-loop pressure. |
| Audience | Target **10+ / E10+ / PEGI 7**, core 16–35 puzzle-adventure and cozy-game players; non-violent family-friendly (`ASM-004`). |
| Needs served | Competence, curiosity, calm/relatedness; not targeted: competition, social comparison, status spending, FOMO (`profile.md` §2). |
| Experience Hypothesis | "For players aged 16–35 who enjoy story-rich tactile puzzle adventures (mastery seeker + explorer), this game delivers the fantasy of being a tiny clockwork conductor who wakes a world frozen between past and future, through directional pendulum nudges, rhythmic synchronisation, momentum transfer, oscillation chains and Past/Future time fields, and succeeds if at least 4 of 5 target playtesters, after the tutorial, can explain without help how pumping and catching change a pendulum, solve the sample rhythm-synchronisation room unaided within 8 minutes, rate enjoyment and fairness at least 4/5 (median), and answer yes to wanting to wake the next region." |

**Classification axes:** puzzle (primary) + narrative adventure; level-session rooms; 4 chapters/32 handcrafted rooms; **2.5D** (3D-rendered sprites on a 2D plane); orthographic side camera with gentle parallax; storybook clockpunk diorama; move + contextual Nudge + Time Lock; character-led linear narrative with environmental restoration and Echo Shelf gallery; layered complexity; Windows PC keyboard+mouse/gamepad; premium one-time purchase; small team 4–6, 10–12 months (`ASM-005`).

---

## 3. Module Activation Report summary (owner: `module-activation.md`)

**Counts: 19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED** (23 catalog modules; multiplayer/network not requested and no module exists).

- **ACTIVE (19):** Game understanding/profile; Mechanics and interaction; UI and screens; Player experience; Prototype and validation; Reuse audit; Technical architecture; Art and asset pipeline; QA and playtesting; Accessibility and localization; Ethics; Game feel and reward; Level and content design; Narrative and world; Progression and economy (**progression-only**); Simulation and systems; Animation and audio; Release and legal; Asset prompts.
- **NOT APPLICABLE (4):** AI and procedural systems (all rooms handcrafted; no runtime AI/procedural generation); Monetization and live ops (premium, no ads/IAP/live ops); Retention (no daily loop/streaks/notifications/events); Analytics and privacy (no runtime analytics/telemetry/accounts/data collection; privacy notice in release/legal).
- No module is silently omitted; every N/A reason is copied to `deliverable-manifest.md` and below.

---

## 4. Reuse Audit summary (owner: `reuse-register.csv`)

- **Inspection (2026-12-24):** workspace has **0 C#/Unity files/scenes/prefabs/asmdefs**; game folders are design packages/tooling only; org game repos contain Python tooling/design docs only; shared org repos are `unity-publishing-pipeline` (Python build/release tooling) and `game-dev-unity-skills` (reference docs). No reusable runtime game code, art, audio or data exists.
- **23 candidates:** 14 `GAME-*` runtime/authoring components all **`NEW`** with reuse-failure reasons (deterministic pendulum core, harmony evaluator, Chronal field/safe-position resolver, mechanisms, session/undo, content loader, hint service, save/snapshot, audio manager, UI/Sync Lanes, tutorial coach, 2.5D presentation adapter, generator/validator tools, kinematic Pendo controller); 7 `ENG-*` Unity packages **`CONFIGURE`/`REUSE`** (URP 2D, Input System, Localization, UGUI/TMP, Addressables, Cinemachine, Test Framework; pinned/verified at bootstrap); 2 `ORG-*` **`CONFIGURE`/`REUSE`** as tooling/reference only (pipeline trial `OQ-010`).
- **Consequence:** art, audio and core systems are specified new with prompts/contracts; no invented reuse.

---

## 5. Mechanics and Simulation summary (owners: `mechanics.md`, `simulation.md`)

- **Controls (`CTRL-01..14`):** Move (A/D, ←/→, stick); Jump (Space/W/↑, A; apex 2.6 tiles, coyote 0.10 s, buffer 0.12 s); Nudge Left (Q/LB); Nudge Right (E/RB); Time Lock (F/X); Rhythm Lanes toggle (Tab/R3); Undo (Z/Y); Reset room (hold R/View 0.60 s); Hint (H/D-pad Up); Pause/back (Esc/Menu); Story advance/skip (Space/Enter/A; hold 0.50 s); UI navigate/confirm/back; Game Speed 0.75×/1.0× (Settings); Echo Shelf replay. Inputs map to intents, not device events; ≥100 ms feedback rule satisfied by immediate visual/audio labels.
- **Nudge rules:** STOPPED wakes k=1 toward direction; inside RIGHT_TURN (φ∈[0.15,0.35]) a LEFT nudge catches and sets φ=0.25; inside LEFT_TURN (φ∈[0.65,0.85]) a RIGHT nudge catches and sets φ=0.75 (same extreme, no teleport; next centre crossing exactly 0.25·T later); outward nudge uses velocity sign; with motion pumps k+1 (cap 3, "MAX" at cap); against motion at k>1 brakes k−1; against motion at k=1 reverses φ←(0.5−φ) mod 1; cooldown 0.25 s; pinned ignores nudges; every accepted nudge shows a word (`WAKE/PUMP +1/BRAKE −1/REVERSE/CATCH/MAX`).
- **Amplitude/reach:** k=1/2/3 → horizontal reach 1/2/3 tiles; period independent of k (2/3/4 s). Drive Drum counts 3 rising-edge contacts at configured reach (standard 2.5 tiles; tutorial drum 1.5) → one mechanism step and resets teeth; hysteresis 0.10 tiles prevents double contacts.
- **Harmony links:** 2–4 pendulums; centre crossings matched when max(t)−min(t) ≤ 0.20 s (12 ticks); pending expires silently after W; matched pulse fills phrase (1–3); LATCH latches; STEP advances one tier then resets phrase; pin clears pending without clearing phrase; no overflow beyond max steps. Sync Lanes show upcoming markers and a ghost catch preview with `SYNC` against currently beating linked pendulums (stopped/pinned lanes show "—").
- **Kicker chains:** source bob at reach on side fires once per half-swing (rising edge, armed hysteresis); sends Nudge in rail direction using exact Nudge rules to target pendulum (or LATCH step); resolved ascending UID; max 4 hops; lower source UID wins two-kicker tie.
- **Chronal fields/Time Lock:** one Chronal controller per field; bob left → PAST, right → FUTURE; 0.30 s seam (18 ticks) holds old state then switches if side still demands; cancels if returning; state objects ghost (35 %, dashed, no collision) in inactive state and solid amber-circle/aqua-diamond badged in active; Time Lock at Chronal Tempo Post only, rejected in seam/guard (|dx|<0.15 tiles), freezes bob/field indefinitely, unpin resumes same phase.
- **Safe position & rewind:** last safe grounded position is solid-free in the **union** of Past/Future active solids, outside rifts, in bounds; after any field/mechanism change if Pendo overlaps a solid he blinks to last safe position, or Rewinds if none. Rift/fall/no-safe triggers Rewind to last activated Anchor checkpoint (or room start) in ≤1.0 s target; no fail/lives/score; Undo (≤256 command snapshots) and Reset (hold 0.60 s) unlimited and free; Complete latches once after all goals + exit overlap; rewind wins same-tick goal unless Complete pre-existed.
- **Rescue Moments:** 6 required creatures (`CRT-01..06`), hold 0.50 s within 1.25 tiles in required field state; leaving resets; rescued flag/Afterglow/world detail update.
- **Simulation:** fixed 60 Hz, `DT=1/60 s`, analytic φ advance `φ←(φ+DT/T) mod 1`, integer/analytic state, **no domain randomness**, no Rigidbody forces; update order: phase advance → player move → player commands (undo snapshot before accepted) → kickers (UID, 4 hops) → drums (UID) → harmony links (UID) → mechanisms/fields/overlap → anchors/rescue/blossoms → last_safe_pos → goal/exit → save requests/events. Tuning parameters `PARAM-001..018`; validation scenarios `VAL-SIM-01..07`; 100-run repeatability on 2 device classes and snapshot-resume digest identity. All runtime execution is `HOLD`.

---

## 6. Levels and Content summary (owner: `levels.md`, `data/rooms/`)

- **Structure:** 4 chapters × 8 = **32 rooms**: Ch1 The First Swing (Clocktower), Ch2 The Lost Moments (Forgotten Forest → Frozen Village), Ch3 The Endless Swing (Broken Bridge → Resonance Railworks), Ch4 The Final Moment (Sleeping Giant → The First Clock). Types: tutorial 4, standard 24, relax 3 (`LVL-02-04`, `LVL-03-04`, `LVL-04-04`), story_spectacle 1 (`LVL-04-08`). Tiers: Tutorial 3, Easy 4, Medium 12, Hard 5, Expert 5, Relax 3.
- **Relief/cadence:** Relax rooms after hard ramps; new mechanics after onboarding at rooms 9, 13, 17, 19, 21, 27, 32; every region has its own look and restoration.
- **Launch map:** all 32 rooms have ID, title, region, tier/type, new element, puzzle summary, canonical solution brief, target time, story beat, music and optional Blossom/rescue mapping (`levels.md` §2).
- **Samples (8, full detail):** `LVL-01-01` A Small Push (Tutorial/tutorial), `LVL-01-03` Higher, Little Clock (Easy/tutorial), `LVL-02-01` The Sleeping Sap (Medium/standard, Chronal+Time Lock), `LVL-02-04` The Listening Glade (Relax/relax), `LVL-02-05` The Kettle That Waited (Medium, rescue CRT-01 Frost Finch), `LVL-03-03` The Long Span (Hard, Kicker+Harmony+Drum), `LVL-04-03` Three Heartbeats (Expert, 3-pendulum Grand Harmony+Past pin), `LVL-04-08` The First Swing (Expert/story_spectacle, 4-pendulum Four-Beat Dawn finale+ending). Each has layout, entities, goal, canonical solution steps, 3 hint tiers, expected time, teaching/psych rationale, accessibility and JSON `data/rooms/<id>.json`.
- **Data format `pendulum-room/1`:** stable IDs, bounds, spawn, goal/exit, anchors, rifts, posts, pendulums, fields, state objects, harmony links, kickers, drums, mechanisms, creatures, blossoms, solution, hints, story_beat, music, expected_time_s, accessibility; entity limits; required-bridge gaps ≥ 6 tiles (max jump ≈ 4.4 tiles); Relax rooms zero rifts/no rewind.
- **Content pipeline:** editor templates → JSON/ScriptableObjects → schema/ID/bounds/reference validation → solver/replay → hint consistency → human play check at 1.0×/0.75×/sound-off/reduced motion → QA acceptance; rejection criteria; rate 2–3 rooms/designer-week (`ASM`); versioning per chapter package, rollback via git/previous build. Post-launch live content `N/A — no live-ops in v1.0`.
- **Status:** 8 JSON files structurally validated by `tools/validate_package.py`; scripted Unity replay/solver (`VAL-SIM-07`, `TC-CONT-003`) is `HOLD`.

---

## 7. Narrative summary (owner: `narrative.md`)

- **Premise/world rules:** Chronora's time is kept by ancient pendulums; Past = amber/round/warm/younger or intact; Future = aqua/diamond/cool/older or mechanical; stopping time did not kill — people/creatures wait "between moments"; Tempo Posts are Keeper service hatches; Time Lock is a "hold" tool; the Keepers stopped the First Clock last to stop **Morrow**, a lonely traveller using the network to move between eras; the ending restarts time with an added "rest" beat and Morrow becomes **Keeper of the Pause** — nobody is destroyed.
- **Cast (`CH-01..04`):** Pendo (wants to fix the stopped world; flaw: rushes before listening; change: learns to read and conduct), Tock (wants to keep Pendo safe; flaw: assumes nothing can change; change: learns hope), Keeper Wren (wants to keep her perfect morning; flaw: held it so tightly the morning froze; change: lets it move), Morrow (wants a home; flaw: borrows moments without asking; change: asks to stay and tends pauses).
- **Beats (`STB-001..032`):** exactly one exit beat per room, all skippable, exactly 2 quoted lines ≤72 English characters, replayable from Echo Shelf; chapter arc `ARC-01..05`; 4 mystery boxes planted/recalled/answered; 7 restoration milestones `REST-01..07`; one authored warm ending (no branches) + 5 Memory Vignettes `VIG-01..05` (chapter 3/3 Blossoms; epilogue requires 12/12 + ending).
- **Tone/safety:** 10+ family-friendly, no guilt/shame/horror/violence; Morrow is gentle, Rifts are soft torn-paper anomalies; all text in localization keys; 32 beats validated by package checker.

---

## 8. Progression and Economy summary (owner: `economy.md`)

- **Progression-only module; no economy:** no currency, shop, upgrade, resource, consumable, ad, IAP or paid gate (`DEC-014`). Currencies table `N/A`; balance table is a progression pacing table (Ch1 30–35 min; Ch2 35–40; Ch3 40–45; Ch4 40–50; total 145–170 min `ASM-006`); simulator `N/A — no currency`.
- **Unlocks `UNL-01..11`:** linear chapter/room completion; Echo Shelf after LVL-01-01; chapter vignettes at 3/3 Blossoms; epilogue at 12/12 + ending; Room Replay on completed rooms. Free-player path: all 32 rooms, ending, 12 Blossoms, 5 vignettes, replay included in base purchase; no extra spend exists.
- **Day 1/7/30 timeline (ASM, no artificial gating):** Day 1 likely mid/late Ch2; Day 7 finish Ch3–Ch4 & ending; Day 30 optional Echo/Blossom cleanup/replay by choice.
- **Anti-exploit:** no wall-clock-dependent logic; idempotent boolean flags; completion commits flags atomically; Undo/Rewind can roll back mid-room only, no duplication; save checksum/backup; all rooms replayable; no missable-gating.

---

## 9. Reward Map and Game Feel summary (owner: `reward-map.md`)

- **6-step colour combo:** 1 Tick (`#D9A441`/`#F2C96B`, C5, 100 ms), 2 Pop (`#F5A65B`/`#FFD28A`, D5, 160 ms), 3 Burst (`#55D6C2`/`#9FF3E6`, E5, 260 ms), 4 Chain (`#8BE9FF`/`#D6FAFF`, G5/A5, 380 ms), 5 Payoff (`#FFE27A`/`#FFF6C9`, A5 chord, 1800 ms, slow-mo 0.35× 600 ms), 6 Milestone (`#FFB86B`→`#8BE9FF`, C6 chord, 4500 ms chapters / 10 s ending). Shapes/labels/sound backups; reduced-motion static variants for every row.
- **22 reward rows `DM-001..022`:** nudge outcomes, max reach, drum tooth/release, harmony pulse/phrase, kicker first hop/chain, seam, Time Lock, safe push-out, rewind comfort, rescue, blossom, anchor, hint, room complete, chapter restoration, story beat, ending dawn, Echo epilogue, vignette. Quiet dip 200 ms before payoffs/milestones; no back-to-back Level 4–6; reward values skill/discovery only, never payment or chance.
- **Payoff timeline:** quiet dip −200–0 ms → slow-mo/payoff 0–800 ms → confetti/ribbons/summary 800–2000 ms → buttons at 2000 ms → afterglow 3–6 s waits indefinitely; Rewind: swirl 0–500 ms → settle → input ≤0.8–1.0 s.

---

## 10. Screens and UI summary (owner: `screens-and-ui.md`)

- **18 screens/overlays:** `SCR-BOOT-01`, `SCR-LOAD-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-GOAL-01`, `SCR-PLAY-01`, `SCR-PAUSE-01`, `SCR-SETTINGS-01`, `SCR-CONTROLS-01`, `SCR-HINT-01`, `SCR-STORY-01`, `SCR-COMPLETE-01`, `SCR-CHAPTER-01`, `SCR-ECHO-01`, `SCR-CREDITS-01`, `SCR-CONFIRM-01`, `SCR-ERROR-01`, `SCR-NOTICE-01`. N/A screens (shop/ad/daily/rate/consent/parent gate/purchase/restore/notification/language-separate) are documented with reasons; no empty screens.
- **Flow/back:** Mermaid flow; Back closes top popup then parent; gameplay Esc opens Pause; focus loss auto-pauses/ducks audio; 300 ms navigation debounce; modal focus trap; Pause/Quit/Return to Atlas save suspend snapshot; Story/Chapter skippable; Complete waits for player.
- **Tokens:** `bg_deep #071C24`, `bg_mid #0D2B34`, `panel #123B45`, `raised #1B4C57`, `primary #D9A441`, `primary_hi #F2C96B`, `secondary #55D6C2`, `accent #F5A65B`, `violet #B58CFF`, `text_primary #F7EEDB`, `text_secondary #B9D3D4`, `ink #05151C`, `success #6FE0A8`, `warning #FFC266`, `error #FF8A8A`, `disabled_fill #6B858A`, `disabled_text #8AA4A8`, `focus #8BE9FF`. Measured WCAG pairs: normal text lowest 4.58:1 (disabled text on panel) / 4.70:1 violet on panel; essential UI lowest 5.37:1 brass on panel; focus 6.85–12.66:1; ink on brass/amber/aqua 8.26–10.42:1.
- **Typography:** Fraunces (display, OFL) 76/52/36/28 px; Atkinson Hyperlegible (body, OFL) 26/22/20 px, buttons 24 px bold, tabular counters 26 px; min body 20 px at 1080p; 150 % scale = 33/30/36 px; fallbacks Georgia/Arial; no baked text.
- **Layout:** 1920×1080 reference; 16:9–21:9, 16:10, 3:2, Deck 1280×800; RES-01..06 matrix at 100 % and 150 %; pointer targets ≥48×48 logical; 8 px spacing.
- **Components:** primary/secondary/icon buttons, toggle, slider, tab, card, popup E1–E3, toast, progress/pips, badge, tooltip, list row, room node, spinner, scroll view, confirmation dialog, story overlay, Sync Lanes; all states/dimensions/depth/timings/sounds + Unity scenes/prefabs/canvas/sorting/addressables plan in `screens-and-ui.md` §8–§10.

---

## 11. Art and Asset Pipeline summary (owner: `art-assets.md`, `data/asset-register.csv`)

- **Direction:** 5 adjectives **whimsical, tactile, brass-lit, storybook, hopeful**; 6 word-references (clock tower orrery, tiny hero on workbench, village between seasons, brass moon pendulum in young forest, mended/dissolving bridge, sleeping stone-and-brass giant under aurora); deep-teal calm + warm brass/cream + Past amber `#F5A65B`/Future aqua `#55D6C2`/violet `#B58CFF`; family-friendly 10+, no horror/gambling/IP/text-in-art.
- **2.5D representation:** 3D-rendered sprites on 2D gameplay plane; orthographic side camera; far/mid/near/foreground layers with parallax 0.10/0.30/0.60/1.25 and depth scales 0.75/0.88/0.96/1.08; fixed top-left 45° light, 3-layer object construction, bevels 6–14 px, soft shadows E0–E3, 4 px ink outline `#05151C`, consistent 9-slice depth build, flat high-contrast fallback.
- **7 region looks** (Clocktower, Forgotten Forest, Frozen Village, Broken Bridge, Resonance Railworks, Sleeping Giant, First Clock) each with `AST-ENV-101..128` far/mid/near/foreground × STOPPED/RESTORED (56 outputs) + landmarks `AST-ENV-201` (asleep/awake) and `AST-ENV-202` (stopped/dawn).
- **Inventory:** 155 base assets → **303 visual outputs**: UI 54 base → 109 outputs; MAP 10 → 11; CHAR 11 → 25 (portraits, six rescued creatures, Echo Wisp); ENV 30 → 60; OBJ 24 → 68; VFX 18 → 22; STORE 8 → 8. Base asset register CSV = 157 rows incl. 2 fonts (Fraunces, Atkinson Hyperlegible, OFL 1.1). Naming, atlas (UI ≤2048², 4 px padding, BC7, no mipmaps), compression, budgets (build ≤3.5 GB, texture ≤1.2 GB, audio ≤180 MB), placeholder policy and production workflow specified.

---

## 12. Animation and Audio summary (owner: `animation-audio.md`)

- **171 animations:** 70 UI/map, 27 character sheets (Pendo 11, Tock 4, Wren 3, Morrow 2, six creatures 6, Sleeping Giant 1), 15 object sheets, 19 gameplay timelines, 12 VFX timelines, 28 ambient loops (7 regions × 4 layers). 42 generated sprite sheets with prompts; 129 engine procedures with implementation rows. Full button state set (idle/hover/focus/press ≤80 ms travel by bevel height/release spring/disabled/locked/success/error); reduced-motion alternative for every row; flash limit ≤3/s.
- **Audio:** clockwork chamber-folk palette; 68 SFX bases → **145 variant outputs** (17 character, 28 gameplay, 23 UI), each with variants ±2–4 % and sound-off visual substitute; 13 music cues → **35 stems** (main menu, 7 regions with adaptive stems, restoration, room stinger, dawn ending, Echo Shelf calm, 4-layer finale); 6 haptics patterns optional with toggle. Mixer groups/levels, −16 LUFS integrated, true peak < −1 dBTP, SFX peaks ≤ −3 dBFS, 24-voice limit, ducking −6 dB, 200 ms quiet dips, loop points, focus-loss pause, full sound-off map.
- **Status:** files generated/validated structurally; runtime/timing/loudness/seam checks `HOLD`.

---

## 13. Technical Plan summary (owner: `technical-plan.md`)

- **Baseline:** Unity 6 LTS (`6000.3 LTS` baseline; exact patch/package versions pinned at bootstrap, `OQ-008`); URP 2D Renderer; IL2CPP Win64; Windows 11 primary / Win10 22H2 best-effort; Input System, UGUI+TextMeshPro, Localization, Cinemachine 3, Addressables 2, Test Framework; ScriptableObjects + `pendulum-room/1` JSON; Git+LFS for future assets; no third-party runtime SDKs.
- **Architecture:** `Domain` (pure C#, no UnityEngine) ← `Application` ← `Presentation`; `Content` and `Infrastructure` at edges; manual composition root; `SYS-001..018` each with responsibilities/interfaces/failure/test hooks; no network/accounts/analytics/ads/IAP/notifications.
- **Save:** local JSON envelope with SHA-256 checksum + monotonic sequence; atomic temp+replace + backup; fields for rooms/blossoms/rescues/beats/settings/bindings/suspend+checkpoint; save on Complete/Anchor/Pause/Quit/focus-loss/settings; migration chain with fixtures; corrupt/missing/disk-full friendly UI; no wall-clock-dependent logic; tests `TC-SAVE-001..007`.
- **Determinism:** 60 Hz fixed-step analytic domain, no domain randomness/Rigidbody forces, input quantised to ticks, fixed rounding, 100 repeats × 2 device classes, snapshot digest equality; `VAL-SIM-01..07`.
- **Performance budgets (`ASM-018`):** min-spec GTX 1050/RX 560 8 GB; 60 FPS target/30 floor at 1080p; draw calls ≤180; working memory ≤2.5 GB; build ≤3.5 GB; cold start ≤8 s; room load ≤2.0 s; Rewind/restart <1.0 s; 0 B/frame GC steady; texture ≤1.2 GB; audio ≤180 MB; 30-min soak; Deck 1280×800 60 FPS target; mobile/web N/A.
- **Build/release:** semantic version + build number, Dev/Release profiles, reproducible batchmode steps, CI validators/EditMode/PlayMode/soak, archive artifacts/checksums, rollback via Steam depot default branch; debug/cheat menu under `#if DEVELOPMENT_BUILD` with strip proof (`TC-REL-004`), cheat list documented.

---

## 14. Accessibility and Localization summary (owner: `accessibility-localization.md`)

- **Measured/default rules:** text ≥4.5:1 / large & essential UI ≥3:1 (pairs in `screens-and-ui.md` §5); shape+word backups (Past amber circle/`PAST`, Future aqua diamond/`FUTURE`, amplitude k chip); optional Colourblind Palette `#E69F00`/`#56B4E9`; sound-off full playthrough with complete critical-cue substitute map; reduced-motion map removes shake/zoom/slow-mo/parallax/ambient/bounce/particles/type-on while keeping true bob/lane/seam/rescue timing; ≤3 flashes/s no full-screen white flash; high contrast flat theme; text size 100/150 % (body 22→33 px, caption 20→30 px); keyboard+gamepad full flow with visible focus/remap; pointer targets ≥48×48 logical (touch N/A PC); captions On default (story text always shown); screen-reader labels/announcements with M2 bridge feasibility check; optional 0.75× game speed; independent persisted settings including haptics.
- **Localization:** English (`en`) launch only (`ASM-007`, `DEC-013`); all strings keyed (`ui.*`, `hud.*`, `tutorial.*`, `hint.*`, `stb.*`, `rest.*`, `vig.*`, `error.*`, `captions.*`, etc.), no baked text; fonts Fraunces + Atkinson Hyperlegible OFL; allow ≥40 % expansion; pseudo-localization test; plurals/counters; RTL plan for future languages; workflow extraction→pseudo→translation→in-context QA. Runtime verification `HOLD`.

---

## 15. QA and Playtesting summary (owner: `test-notes.md`)

- **97 actual test cases:** CORE 17, SIM 6, CONT 8, DAT 1, NAR 5, UI 10, A11Y 12, ANM 9, SAVE 7, PERF 8, ASSET 4, ETH 3, REL 5, PT 2; each with linked REQs, entities, preconditions, steps, expected result, type, priority, platform. Every `REQ-001..034` is referenced by ≥1 test; every traceability test ID resolves.
- **Coverage:** UI/navigation/layout, gameplay/model/content/tutorial, save/clock, animation/audio/haptics, accessibility/localization/captions/photosensitivity, privacy/ethics, performance/platform/interruption/regression, assets/prompts, release/legal, playtests. Simulators: economy/ad `N/A`; repeatability harness 100 runs × 2 devices, fuzz 2,000 cases, save kill at 10 points, 50 rapid saves.
- **Playtests:** Round 1 Gate 4 = 5 target players, 4-room greybox + fixtures, 45 min, thresholds (≥4/5 understand & want more, median enjoyment/fairness ≥4/5, zero P0, ≥4/5 explain pump/catch); Round 2 = 5–8 players incl. ≥2 accessibility/low-skill testers on 8-room vertical slice, difficulty/time/UX/a11y/Thank You Test; consent/no personal data; any failed threshold → fix + re-test with ≥3 testers.
- **Prototype scope/placeholders:** 4 rooms + fixtures specified; 13 `TEMP-ASSET-*` stand-ins mapped to final IDs.
- **Gate outcomes:** Gate 4 **HOLD — awaiting prototype test results** (`OQ-004`); Gate 6 **HOLD — verification pending** (`OQ-005`); 12-case P0 RC smoke list (`TC-REL-005`) specified; no test claimed executed.

---

## 16. Release, Legal and Production summary (owner: `release-legal.md`)

- **Policy:** `POL-001..011` for Steam store assets/review/onboarding/Deck/subscriber/refunds/privacy, ESRB, PEGI, EU GDPR principles, Windows lifecycle — sources checked 2026-12-24, conservative values, review dates; re-verify at submission/launch.
- **Scope/cut list/backlog:** MVP 32 rooms + all systems/screens/accessibility/English/asset pack; out: extra rooms, modes, online, mobile/web/console/macOS, branching endings, VO, DLC/merch. Post-launch proposals only (quality/a11y polish, Echo extras, optional extra chambers) with go/no-go gates; no promised dates.
- **Definition of done** for feature/system, room, screen, asset, RC; **RACI roles** (producer/design, designer, tech lead, art, audio, QA/a11y, legal, support); **milestones M0–M7** ≈ 43 weeks + 4-week buffer (~11 months, `ASM-005`); **budget assumptions** (30–46 person-months; art $12–30k; audio $8–18k; Unity $0–6k; hardware $1–2.5k; Steam $100; legal $1–3k; 15 % contingency — all `ASM`); build-start gate; 18 risks referenced.
- **Store/launch:** Steam checklist, asset list (capsules 1232×706, 462×174, 920×430, 600×900, hero 3840×1240, logo 1280×720; 6 real 1920×1080 screenshots `SHOT-01..06`; 30 s preview `AST-STORE-007` + thumbnail; app icon 1024×1024), short/long description, bullets, What's New template, keywords/category, differentiation, trademark summary; **30 s preview storyboard**; **screenshot plan**; closed-beta/soft-launch 2–4 weeks with gates Proceed/Tune/Fix/Stop; **90-day post-launch plan** with rollback.
- **Legal/privacy:** ESRB E10+/PEGI 7 target + questionnaire prep; privacy policy outline; **data inventory = game collects no personal data** (local save/settings only; dev diagnostics sanitized; platform handles purchase data); consent flow `N/A`; no ads/IAP disclosures; children's rules; licence register `LIC-001..016` (fonts, Unity packages, original audio/art, AI disclosure/provenance `LIC-013`, Python, org tools, Steam terms); IP/trademark search pending (`OQ-006`); support/incident process; sign-off table (pending owners/date; legal sign-off `HOLD`).

---

## 17. Ethics Audit summary (owner: `ethics-audit.md`)

- **56 `ETH-*` rows** cover `EQ-01..EQ-21`: core mechanics, rewards, collectibles, story, screens, settings/accessibility, save/error, and explicit rows confirming no paid randomness, no gambling look-alikes, no fake urgency/scarcity, no pay-to-win/paywall, no guilt/shame, no ads/purchase prompts, no rewarded continue, no paid hints, no notifications/retention pressure, no data collection/consent need, child-safe.
- **Result: all rows PASS at design stage; 0 open FIX; Thank You Test answered honestly for each feature family.** Measured confirmation, RC copy/build re-audit and playtest Thank You Test remain `HOLD` (`TC-ETH-001..003`, `TC-PT-001/002`). Release rule: every row must be PASS again on the RC or a FIX closed with owner/date/re-audit; no open FIX may launch.

---

## 18. Asset Engine summary (owner: `asset-engine.md`)

- **Final deliverable, produced after all other section IDs were stable.**
- **Coverage:** **525 generated outputs** = 303 visual (UI 109, MAP 11, CHAR 25, ENV 60, OBJ 68, VFX 22, STORE 8) + 42 animation sheets + 145 SFX variants + 35 music stems; plus **143 source-only/non-generated rows** = 2 fonts + 6 captured screenshots + 129 procedural ANM implementation rows + 6 haptic patterns. **Missing = 0; Prompt check failures = 0; Coverage PASS.**
- Every visual prompt repeats style adjectives, full 2.5D look, palette, composition, exact dimensions/format, slicing/pivot, negatives, acceptance; every audio prompt states moment/emotion/timbre/duration/pitch/variants/envelope/mix/loudness/avoid/sound-off substitute; music stems include tempo/key/length/loop/avoid. No `TEMP-ASSET` prompt rows; fonts/screenshots/procedural/haptics handled as source-only/non-generated implementation rows.

---

## 19. Registers snapshot

### Requirements (`registers/requirements.md`) — 34

| Area | REQs | Summary |
|---|---|---|
| Platform/input/UI | REQ-001, 017, 018, 033, 034 | Windows PC keyboard/mouse+gamepad offline; 18 screens/back/debounce/lifecycle; tokens/measured contrast/typography/components; persisted settings; local-only/no PII. |
| Core mechanics | REQ-002–012 | Movement feel; nudge/catch; amplitude/drum; harmony; kicker; Chronal/seam/safe position; Time Lock; rescue; no-fail/rewind/undo/reset/complete; free tiered hints+3-rewind chip; tutorial. |
| Content/story/progression | REQ-013–015 | 32 rooms + 8 samples/schema/validation; 12 Blossoms/vignettes/replay/no currency; cast/32 beats/mysteries/restorations/one warm ending. |
| Presentation | REQ-016, 019, 020, 021 | 6-step reward combo/timings/reduced motion; 2.5D art direction/register/restoration looks; full animation/audio/haptic coverage; mixing/loudness/toggle. |
| Technical/quality | REQ-023–028, 031 | English keyed localization; architecture/content separation; determinism 100×2 devices; atomic save/backup/migration/suspend; PC budgets/soak; 2-round QA/playtest; reuse audit. |
| Ethics/release/assets | REQ-029, 030, 032 | All EQ pass/0 FIX/Thank You Test; 525 prompts zero missing/no TEMP in release; policy/store/privacy/rating/licences/IP/production/90-day plan. |

### Assumptions (`ASM-001..025`, all Open)

`ASM-001` Standard preset; `ASM-002` Windows PC/Steam, kb+mouse+gamepad, Deck target; `ASM-003` premium $14.99, no ads/IAP; `ASM-004` audience 10+/E10+/PEGI 7; `ASM-005` team 4–6, 10–12 months; `ASM-006` session 15–25 min, total 2.5–3.5 h; `ASM-007` English only; `ASM-008` 3D-rendered sprites on 2D plane/URP 2D; `ASM-009` periods 2/3/4 s, reach 1/2/3 tiles; `ASM-010` turn window ±0.10 phase, cooldown 0.25 s, reverse formula; `ASM-011` W=0.20 s, pulses 1–3; `ASM-012` seam 0.30 s, post 1.25 tiles; `ASM-013` walk 5.5, jump 2.6, coyote 0.10, buffer 0.12; `ASM-014` rewind/restart <1 s, hint after 3 rewinds; `ASM-015` 4×8 rooms, 12 Blossoms; `ASM-016` asset counts (actual 155 base/303 outputs etc.); `ASM-017` Unity 6000.3 LTS baseline; `ASM-018` performance budgets; `ASM-019` WCAG 2.2 AA-equivalent target; `ASM-020` −16 LUFS/<−1 dBTP; `ASM-021` Gate 4 thresholds; `ASM-022` ScriptableObjects+JSON+solver pipeline; `ASM-023` 0.75× speed; `ASM-024` org pipeline trial; `ASM-025` Deck Verified target.

### Decisions (`DEC-001..019`)

`DEC-001` Standard + one-go; `DEC-002` nested repo/package to avoid overwriting Laser Escape; `DEC-003` `WaterWheelSite/pendulum-rescue` (created private; public per `DEC-019`); `DEC-004` Windows PC/Steam/premium/English defaults flagged ASM; `DEC-005` deterministic analytic pendulum model (no Rigidbody outcomes); `DEC-006` nudge/pump/brake/reverse/inward-catch/cooldown semantics; `DEC-007` Chronal side polarity/0.30 s seam/Time Lock/safe push-out; `DEC-008` no fail/lives/score/stars/timers; soft rewind; `DEC-009` free unlimited tiered hints + 3-rewind non-modal chip; `DEC-010` 32 rooms/12 Blossoms/8 samples/1 ending; `DEC-011` 2.5D 3D-rendered sprites on 2D plane, 7 region looks; `DEC-012` cast/warm ending/Morrow Keeper of the Pause/no villain destroyed; `DEC-013` English keyed launch, Fraunces + Atkinson OFL; `DEC-014` progression-only economy active; monetization/retention/analytics N/A; `DEC-015` structured Python specs + validator; `DEC-016` gates honest HOLD without runtime evidence; `DEC-017` main branch/package-only commits (initial private visibility superseded by `DEC-019`); `DEC-018` live-checked policy URLs/conservative values; `DEC-019` repository made public at user request.

### Open questions (`OQ-001..014`, all Open)

`OQ-001` confirm platform/storefront/premium/price; `OQ-002` audience/rating; `OQ-003` team/budget/timeline; `OQ-004` Gate 4 prototype results; `OQ-005` build/test/perf/a11y/legal verification schedule; `OQ-006` trademark/IP search; `OQ-007` current Steam store/submission requirements; `OQ-008` exact Unity LTS patch/packages; `OQ-009` extra languages; `OQ-010` org publishing pipeline trial; `OQ-011` Steam Deck Verified commitment; `OQ-012` post-launch paid extras; `OQ-013` voice-over vs text+chirps; `OQ-014` confirm working names Pendo/Tock/title.

### Risks (`RSK-001..018`, all Active)

`RSK-001` nudge model not understood; `002` timing feels twitchy/unfair; `003` time-state crush/soft-lock; `004` cross-device/snapshot determinism drift; `005` 32-room scope exceeds team; `006` asset volume/quality; `007` inconsistent 2.5D look; `008` story interrupts flow; `009` hints wrong/spoiling; `010` save/snapshot corruption; `011` audio-dependent play; `012` accessibility defects late; `013` Past/Future confusion; `014` finale difficulty spike; `015` policy/IP/rating delay; `016` low-end/Deck performance; `017` audio repetition/fatigue; `018` docs/ID drift. Each has likelihood/impact, early warning, mitigation, owner in `registers/risk-register.md`.

### Policy (`POL-001..011`, checked 2026-12-24)

`POL-001` Steam store assets; `POL-002` Steam store review; `POL-003` onboarding/content survey/AI disclosure; `POL-004` Steam Deck compatibility; `POL-005` Steam Subscriber Agreement; `POL-006` Steam refunds; `POL-007` Steam privacy (game collects no data); `POL-008` ESRB ratings guide; `POL-009` PEGI; `POL-010` EU GDPR principles; `POL-011` Windows 10/11 lifecycle. All reviewed 2027-03-24 and at submission/launch; conservative values with "verify current platform policy".

---

## 20. Traceability summary (owner: `registers/traceability.csv`, `registers/id-registry.md`)

- **170 traceability rows** link requirement → design section → system (`SYS-*`) → component (`GAME-*`/`ENG-*`/`ORG-*`) → asset/data → test; **34/34 requirements covered**, every requirement referenced by ≥1 test case; core entity rows cover 12 mechanics, 18 screens, 32 story beats, 8 sample levels, 7 restorations, 12 Blossoms, 5 vignettes, 6 creatures, 22 rewards and 14 controls.
- **ID registry:** 1,033 entity IDs with owning file and status (no `Tested` status yet); global ID scan across all docs finds **0 unresolved IDs** (asset variant/SFX/MUS suffix normalization verified against specs).
- **Key traceability examples:** `REQ-003` → `mechanics.md §3.2` → `SYS-003` → `GAME-PEND-01` → `data/rooms/LVL-01-01.json` → `TC-CORE-002`; `REQ-013` → `levels.md §1–4` → `SYS-002` → `GAME-CONTENT-01` → `data/rooms/LVL-01-01.json` → `TC-CONT-001`; `REQ-030` → `asset-engine.md §1` → `SYS-016` → `GAME-TOOLS-01` → `asset-engine.md` → `TC-ASSET-001`; `REQ-026` → `technical-plan.md §4` → `SYS-007` → `GAME-SAVE-01` → `data/rooms/LVL-02-01.json` → `TC-SAVE-001`.

---

## 21. Deliverable Manifest and folder tree

All manifest items are `Written` or `N/A — reason` (`deliverable-manifest.md`, `DEL-001..031`):

```text
pendulum-rescue/
├── README.md
├── .gitignore
├── tools/
│   ├── spec_assets.py        spec_anim.py        spec_audio.py       spec_levels.py
│   ├── build_assets.py       build_animation_audio.py  build_levels_doc.py
│   ├── build_tests.py        build_traceability.py     build_id_registry.py
│   └── validate_package.py
└── .docs/gameplan/
    ├── GAME-DESIGN.md            PROGRESS.md            deliverable-manifest.md
    ├── profile.md                module-activation.md   reuse-register.csv
    ├── mechanics.md              simulation.md          reward-map.md
    ├── levels.md                 narrative.md           economy.md
    ├── screens-and-ui.md         art-assets.md          animation-audio.md
    ├── technical-plan.md         accessibility-localization.md
    ├── test-notes.md             ethics-audit.md        release-legal.md
    ├── asset-engine.md
    ├── data/
    │   ├── asset-register.csv
    │   └── rooms/
    │       ├── README.md
    │       ├── LVL-01-01.json  LVL-01-03.json  LVL-02-01.json  LVL-02-04.json
    │       ├── LVL-02-05.json  LVL-03-03.json  LVL-04-03.json  LVL-04-08.json
    └── registers/
        ├── requirements.md  assumptions.md  decision-log.md  open-questions.md
        ├── risk-register.md policy-register.md id-registry.md traceability.csv
```

Intentionally absent (N/A): `ai-procedural.md`, `monetization.md`, `retention.md`, `analytics-privacy.md`; no empty placeholders exist.

---

## 22. Final self-check

| Check | Status | Evidence / remaining hold |
|---|---|---|
| Output root defaulted/nested safely and recorded in `PROGRESS.md`; no overwrite of another game | PASS | `pendulum-rescue/.docs/gameplan/`; outer Laser Escape package untouched (`DEC-002`). |
| Gates completed in ≤3 checkpoints (one-go) with honest HOLDs | PASS | Gates 1/2/3/5 PASS design; Gate 4 HOLD (`OQ-004`); Gate 6 HOLD (`OQ-005`); checkpoints 1–3 recorded in `PROGRESS.md`. |
| Every Deliverable Manifest item is Written or N/A — reason | PASS | `deliverable-manifest.md` DEL-001..031; validator checks statuses. |
| Every linked skill file exists; every active module has its file; no rule/number duplicated | PASS | 19 active modules mapped; rules owned by one file; other files reference; validator checks required files. |
| All registers current; traceability meets Standard; Ethics Audit has no open FIX | PASS (design) | 34 REQ, 25 ASM, 19 DEC, 14 OQ, 18 RSK, 11 POL, 56 ETH; 170 traceability links; 0 FIX; RC re-audit HOLD. |
| `GAME-DESIGN.md` complete master; `asset-engine.md` zero missing prompts | PASS | This document; 525 generated prompts + 143 source-only rows; Missing 0; prompt failures 0. |
| No unresolved placeholder markers or raw IDs | PASS | Validator: 0 unresolved IDs; no unfinished marker text; TEMP-ASSET tracked as prototype-only mapping. |
| Prototype Gate 4 pass evidence | **HOLD** | No prototype build/playtest yet; protocol/thresholds ready (`test-notes.md` §5, `TC-PT-001`). |
| Runtime tests, performance/soak, Deck, accessibility execution | **HOLD** | No Unity project/build; 97 tests specified; budgets/actions/AX rules specified; `OQ-005`, `OQ-008`, `OQ-011`. |
| Legal/privacy/trademark/rating sign-off | **HOLD** | Policy rows checked; privacy/licence/rating prep complete; trademark search, privacy URL, legal sign-off pending (`OQ-006`, `OQ-007`). |
| Repo created and package pushed | PASS | `https://github.com/WaterWheelSite/pendulum-rescue` (public; made public at user request, `DEC-019`); commit/push performed at handoff (see `PROGRESS.md` / git log). |

**Self-check conclusion:** Design and implementation-plan package is complete and consistent under Standard preset. Prototype and release gates are **not** claimed; they remain `HOLD` until real build, test, playtest, hardware, accessibility and legal evidence exists. The master document, registers, prompts and validator are ready for the M0 review and M1 Unity bootstrap.

**Handoff state:** Design package complete at design level. No build or runtime evidence exists. Prototype and release gates remain `HOLD` until real evidence is produced.
