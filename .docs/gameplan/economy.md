# Progression Plan — Pendulum Rescue: The Clock That Forgot Time

Owner module: Progression and economy (active in **progression-only** mode; filename `economy.md` is fixed by the skill layout). This game has **no economy**: no currency, shop, upgrades, resource decisions, consumable items, ads, IAP or paid gates (`DEC-010`, `DEC-014`). This file specifies the full progression, unlock, collection and anti-exploit rules; `levels.md` owns room content and `narrative.md` owns story beats, mystery boxes and restoration text.

## 1. Progression goals and player choices

- **Primary progression:** complete the 4 chapters in order (8 rooms each = 32 rooms) by solving each room and touching its exit Chronolamp. Rooms inside a chapter unlock sequentially after the previous room is completed; a completed room is always replayable from the Atlas.
- **Choices that matter to the player:**
  1. **How to solve** each room (pump/brake/catch, pin/unpin, which pendulum to align first) — multiple valid action orders are allowed whenever they reach the same goal; the canonical solution is only the hint line.
  2. **When to use hints/Undo/Reset/speed** — all free and unlimited; no reward difference, no score (and therefore no "perfect run" pressure). Players choose their own assistance level.
  3. **Whether to collect optional Echo Blossoms** (12 total, 3 per chapter) for Memory Vignettes and the Echo Shelf epilogue. Blossoms never gate rooms, the ending or chapter progression.
  4. **When to stop** — after every room afterglow and chapter milestone, with autosave. No daily lock, streak, timer or limited offer exists.
- **No upgrades or power growth:** Pendo's abilities (Move, Jump, Nudge Left/Right, Time Lock, Undo, Reset, Hint, Rhythm Lanes) are all available from the first room and never upgrade. Mastery is player skill, not a stat.

## 2. Currency and resources

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `N/A` | No currency, resource or consumable exists in v1.0. | — | — | — | — | — | Adding a currency would create grind and pressure without serving the calm mastery promise. |

There are **no** sources, sinks, costs, exchange rates or balances. Therefore the whole-game balance and economy-simulator requirements are `N/A — no currency or resource flows`. The 10,000-run economy simulator required for games with an economy is **not applicable**; no economy/shop-ad simulator exists. The progression time table in §3 is the complete balance check.

## 3. Whole-game progression and pacing table

Times are `ASM-006` estimates from room target durations; validate in Round 2 playtest. No costs exist, so ending "balance" is always zero and no player can reach a negative balance or dead-end.

| Chapter | Rooms | New mechanics in chapter | Est. minutes (range) | Cumulative minutes | Unlocks on completing chapter | Echo Blossoms in chapter | Free-player path |
|---|---|---|---|---|---|---|---|
| Ch1 — The First Swing (Clocktower) | `LVL-01-01..01-08` (8) | Move/Jump, Nudge, pump/brake, Drive Drum, Catch & Harmony, Kicker, Sync Lift, Rift/Rewind | 30–35 | 30–35 | Ch2, `REST-01`, `VIG-01` available if 3/3 blossoms | `BLOSSOM-001..003` | Included in base game |
| Ch2 — The Lost Moments (Forest + Frozen Village) | `LVL-02-01..02-08` (8) | Chronal pendulum, Past/Future, Time Lock, time windows, Rescue Moments, optional Echo Blossom route | 35–40 | 65–75 | Ch3, `REST-02`, `REST-03`, `VIG-02` if 3/3 blossoms | `BLOSSOM-004..006` | Included in base game |
| Ch3 — The Endless Swing (Broken Bridge + Railworks) | `LVL-03-01..03-08` (8) | Time-window bridge, pin-and-cross, Kicker + Harmony chain, 3-hop chain, moving gear lift, state-swapped exit | 40–45 | 105–120 | Ch4, `REST-04`, `REST-05`, `VIG-03` if 3/3 blossoms | `BLOSSOM-007..009` | Included in base game |
| Ch4 — The Final Moment (Sleeping Giant + First Clock) | `LVL-04-01..04-08` (8) | 3-pendulum Grand Harmony, multi-field routing, 4-pendulum Four-Beat Dawn finale | 40–50 | 145–170 | Ending `REST-06`, `REST-07`, `VIG-04` if 3/3 blossoms; `VIG-05` + Echo epilogue if 12/12 blossoms + ending; all rooms replayable | `BLOSSOM-010..012` | Included in base game |

**Pacing checks:** no forced grind (linear rooms, each 2–5 min); no soft lock (Reset/Rewind/Undo always available); no negative balance (no balance); no dead-end (every required goal reset-safe); no paywall (base purchase includes all 32 rooms, ending, 12 blossoms, 5 vignettes); no daily gating; no time-based unlocks. A player can finish the entire game and epilogue with **zero purchases beyond the base game** (there are no purchases at all). Optional-spender path: `N/A — no IAP or paid extras in v1.0` (`OQ-012` may revisit post-launch).

**Expected player timeline (no artificial gating):**

| Day | What the player likely does (median pace, ASM) | What they feel | What they see | Need served | KPI to watch (qualitative/playtest, no telemetry) |
|---|---|---|---|---|---|
| Day 1 | 2–3 sittings of 15–25 min; reaches mid/late Ch2 (~12–16 rooms) | Curiosity, growing competence, warmth at first restorations | Ch1 restoration, first Chronal room, first rescues, Echo Shelf 1–6/12 | Competence, curiosity, calm | Session-end satisfaction ≥ 4/5; Gate 4/Round 2 tester recall of rules |
| Day 7 | Likely finishes Ch3–Ch4 and the ending at 2.5–3.5 h total | Pride, emotional closure, fondness for cast | Giant awake, First Clock dawn, `REST-01..07`, Echo epilogue if 12/12 | Completion, relatedness | Ending completion rate; Thank You Test ≥ 4/5; review sentiment |
| Day 30 | Optional return for missed Echo Blossoms, Memory Vignettes, replaying favourite rooms; no pressure if finished | Ownership, gentle nostalgia, no guilt | Echo Shelf progress, chapter/room replay, restored Atlas | Ownership, autonomy | Optional return by choice; no "streak broken" or "come back" pressure |

## 4. Unlock schedule

Unlocks are deterministic flags derived from completed rooms/collectibles; no unlock is purchase-based, ad-based, random or clock-based. `UNL-*` IDs are registered in `registers/id-registry.md`.

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact level or currency cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | Chapter 1 — Clocktower (`LVL-01-01..08`) | New game | No cost; start of game | Main menu shows Continue → `LVL-01-01` | Immediate, clear goal; zero friction. |
| `UNL-02` | Chapter 2 — Lost Moments (`LVL-02-01..08`) | Complete `LVL-01-08` | No cost | Atlas shows Ch2 gate with "Complete the Clocktower" and 7/8-style progress dots | Visible next step; goal gradient (`Limited`). |
| `UNL-03` | Chapter 3 — Endless Swing (`LVL-03-01..08`) | Complete `LVL-02-08` | No cost | Atlas shows Ch3 locked region with preview silhouette + "Complete the Lost Moments" | Anticipation of new region and mechanics. |
| `UNL-04` | Chapter 4 — Final Moment (`LVL-04-01..08`) | Complete `LVL-03-08` | No cost | Atlas shows giant/First Clock silhouette + "Complete the Endless Swing" | Climax build-up; clear next step. |
| `UNL-05` | Echo Shelf (gallery) | Complete `LVL-01-01` | No cost | Menu/Atlas shows Echo Shelf icon with badge "0/12" from the first session; locked cards show hint text ("Find 3 blossoms in this chapter") | Partial progress visible from the start; collection curiosity (`Limited`). |
| `UNL-06` | Memory Vignette `VIG-01` "The Kettle's Morning" | Collect `BLOSSOM-001..003` (Ch1) | No cost | Echo Shelf Ch1 card back shows 0/3, 1/3, 2/3 pips; Vignette text preview is "?" until unlocked | Ownership, completion; readable progress. |
| `UNL-07` | Memory Vignette `VIG-02` "The Finch's First Flight" | Collect `BLOSSOM-004..006` (Ch2) | No cost | Same as above for Ch2 | Collection progress. |
| `UNL-08` | Memory Vignette `VIG-03` "The Traveller's Satchel" | Collect `BLOSSOM-007..009` (Ch3) | No cost | Same as above for Ch3 | Collection progress. |
| `UNL-09` | Memory Vignette `VIG-04` "A Giant's Lullaby" | Collect `BLOSSOM-010..012` (Ch4) | No cost | Same as above for Ch4 | Collection progress. |
| `UNL-10` | Epilogue `VIG-05` "Keeper of the Pause" | Collect all 12 Echo Blossoms **and** complete `LVL-04-08` (ending) | No cost | Echo Shelf epilogue slot shows "12/12 blossoms + finish the story"; never gates the ending | Long-term completion; no pressure (optional). |
| `UNL-11` | Room Replay (completed rooms) | Complete any room | No cost | Completed Atlas nodes show a replay glyph; select to replay at any time | Autonomy; revisit favourite puzzles, chase missed blossoms. |

**Day 1 / Day 7 / Day 30 mapping:** Day 1 = `UNL-01`–`UNL-05` plus normal room unlocks and likely `VIG-01`; Day 7 = `UNL-06`–`UNL-10` as the story is completed; Day 30 = `UNL-11` replay and optional epilogue cleanup. No unlock requires returning on a particular day.

## 5. Upgrades, collection and restoration tree

| Item / feature | Type | Tier / count | Cost | Effect | Prerequisite | Time to earn (free player) | Visible world change |
|---|---|---|---|---|---|---|---|
| Pendo verbs | Abilities | All from start | None | Move, Jump, Nudge L/R, Time Lock, Undo, Reset, Hint, Lanes | None | 0 min | None — mastery is skill-based; no power upgrades (`N/A — no upgrade tree`). |
| Echo Blossoms | Optional collectible | 12 (`BLOSSOM-001..012`) | None | Fill Echo Shelf; 3/chapter unlock that chapter's vignette; 12 + ending unlock epilogue | Reach their rooms; each requires a room-appropriate optional action | 3 per chapter; all 12 by end of Ch4 (145–170 min) | Blossom blooms in room and Echo Shelf card fills; no gameplay power. |
| Memory Vignettes | Lore cards | 5 (`VIG-01..05`) | None | Readable/replayable story card + illustration | 3 chapter blossoms (VIG-01..04); 12 + ending (VIG-05) | End of each chapter; epilogue after ending | Echo Shelf fills; no ending change. |
| Region restorations | World state | 7 (`REST-01..07`) | None | Switch region art STOPPED→RESTORED and update Atlas/menu diorama | Complete listed chapter room | 30–50 min per chapter | Gears turn, forest grows, village wakes, bridge mends, rails sing, giant wakes, dawn. |
| Room Replay | Mode | 32 rooms | None | Replay any completed room; blossoms remain collected | Complete the room | On completion | Atlas node replay glyph. |

There is no upgrade tree, no stat growth, no paid cosmetic shop and no restoration currency; the "restoration tree" is the linear `REST-01..07` progression already listed.

## 6. Anti-exploit and integrity

| Case | Handling |
|---|---|
| Device clock changed forward/backward | No progression, unlock, energy, streak, daily reward or offline accrual depends on wall-clock time. Unlocks are derived only from saved boolean flags. Changing the system clock has **zero effect** (test `TC-SAVE-006`). |
| Replaying / Undo / Rewind | Collected blossoms and rescued creatures are saved permanently only when a room **completes**. Mid-room Undo/Rewind can roll back in-room flags, which cannot duplicate anything; completion commits each flag once idempotently. |
| Double reward / double unlock | No currencies or rewards to double. Unlock flags are set to true with idempotent boolean assignment; Echo Shelf counts are computed from stored blossom flags; clamping 0..12 prevents overflow/tamper. |
| Save tampering / negative balance | No balance exists. Tampered flags can only unlock optional gallery cards (no economic gain); checksum and schema validation reject malformed saves and fall back to backup. |
| Interrupted claim / app kill during commit | Room completion save is written atomically (temp + replace) with backup; either the whole completion (including that room's blossom/rescue flags) commits or none does. On restart the room can be replayed. |
| Offline state | Entire game is offline; no server validation, no sync conflict. |
| Dominant strategy / inflation / grind | No economy to inflate; hints are unlimited so no hint scarcity; no "best" character build. Rooms allow multiple solutions but only completion matters. |
| Collectible missability | No room becomes permanently unreachable; every room is replayable after completion; Echo Blossoms are optional and never gate ending/chapters. If a blossom is missed before leaving, the room's completion card marks "Blossom 0/1" and Atlas shows replay; replay is always available. |

## 7. Psych rationale and evidence strength

| Progression element | Need served | Principle | Evidence strength | Rationale |
|---|---|---|---|---|
| Linear room/chapter unlock with visible next step | Competence, completion | Goal gradient, clear next action | Limited / Heuristic | Small, legible steps ("one more room") reduce overwhelm; no external pressure. |
| No currency, no upgrades | Autonomy, calm | Self-determination (autonomy), intrinsic motivation | Research (autonomy); Heuristic (design choice) | The player's growing skill is the progression; avoids grind, pay-to-win and material pressure. |
| Echo Shelf partial progress visible from start (0/12) | Curiosity, ownership | Endowed/visible progress, collection | Limited / Heuristic | Seeing slots and progress pips invites gentle exploration without FOMO; optional by design. |
| Chapter Memory Vignettes | Relatedness, completion | Narrative transportation, ownership | Heuristic | Small story rewards deepen the world without changing the ending or gating play. |
| Region restoration (`REST-01..07`) | Competence, ownership | Visible world change, narrative transportation | Heuristic | The world visibly remembers the player's actions; this is the main "reward" for progress. |
| Replay completed rooms | Autonomy | Self-determination (autonomy) | Research | Lets players revisit favourite puzzles or collect missed blossoms without punishment. |

## 8. Acceptance criteria

- [x] Every currency/source/sink has an ID and a test — **N/A, no currency/sources/sinks exist**; progression/unlock tests are `TC-CONT-005`, `TC-NAR-005`, `TC-SAVE-006`, `TC-ETH-002`.
- [x] Whole-game balance table (progression pacing) is complete through launch end (`§3`).
- [x] Free-player completion is verified in design: all 32 rooms, ending and Echo Shelf are in the base game with no purchase/ad path (`§3`; runtime test `TC-ETH-002` is `HOLD`).
- [x] Negative balances, double claims, clock cheating and interrupted claims are handled (`§6`).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 (`§4`).
- [x] Simulator run counts and pass criteria: **N/A — no economy or ads exist**; no simulator required.
- [x] Every progression mechanic has a Psych Rationale and evidence strength (`§7`).
- [x] No progression rule violates `references/ethics.md` hard rules 1–5 (`§3`, `§6`; audit `ethics-audit.md`).

**Compliance note:** `economy.md` is intentionally progression-only. No currency, shop, upgrade, loot, purchase, ad, timer or social pressure exists. All unlock flags are local, deterministic, idempotent and replay-safe; the full game and epilogue are completable with the base purchase alone.
