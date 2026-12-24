# Level and Content Design — Pendulum Rescue: The Clock That Forgot Time

Owner module: Level and content design. This file owns chapter/room structure, difficulty curve, content unit format (`pendulum-room/1`), the 32-room launch map, the 8 fully specified sample rooms, and the content pipeline. Mechanics and numbers referenced here are owned by `mechanics.md` and `simulation.md`; story beats/music IDs are owned by `narrative.md` and `animation-audio.md`. All times and difficulty targets are `ASM` until measured in playtest.

## 1. Structure

**Launch content: 4 chapters × 8 handcrafted rooms = 32 rooms.** Every room is a self-contained side-view diorama with a goal card, optional Echo Blossom in 12 designated rooms, a short exit story beat (`STB-001..032`), and region music. No procedural levels, endless mode, daily puzzle or post-launch live content exists in v1.0 (`DEC-010`, `DEC-014`).

| Chapter | Title | Regions | Rooms | New mechanics introduced | Milestone played after chapter |
|---|---|---|---|---|---|
| `CH-01` | The First Swing | Clocktower of Chronora | 8 (`LVL-01-01..08`) | Move/Jump, Nudge, pump/brake, Drive Drum, Catch & Harmony, Kicker, Lift, Rift/Rewind | `REST-01` (Clocktower, after `LVL-01-08`) |
| `CH-02` | The Lost Moments | Forgotten Forest -> Frozen Village | 8 (`LVL-02-01..08`) | Chronal pendulum, Past/Future, Time Lock, time windows, Rescue Moments | `REST-02` (Forest, after `LVL-02-04`) + `REST-03` (Village, after `LVL-02-08`) |
| `CH-03` | The Endless Swing | Broken Bridge -> Resonance Railworks | 8 (`LVL-03-01..08`) | Dual-state spans, pin-and-switch, Kicker+Harmony chains, 3-pendulum mixed-period sync | `REST-04` (Bridge, after `LVL-03-04`) + `REST-05` (Railworks, after `LVL-03-08`) |
| `CH-04` | The Final Moment | Sleeping Giant -> The First Clock | 8 (`LVL-04-01..08`) | Grand Harmony, multi-field/pin routing, 4-pendulum Four-Beat Dawn finale | `REST-06` (Giant, after `LVL-04-04`) + `REST-07` (First Clock/ending, after `LVL-04-08`) |

### Content types and counts

| Type | Count | Levels | Definition |
|---|---|---|---|
| `tutorial` | 4 | `LVL-01-01`, `LVL-01-02`, `LVL-01-03`, `LVL-01-04` | Guided first lessons; coach prompts, safe practice, no timer/fail; skippable/replayable. |
| `standard` | 24 | All rooms not listed as tutorial, relax or story spectacle (24 rooms) | Normal handcrafted puzzle room; optional blossom in 12 of them. |
| `relax` | 3 | `LVL-02-04`, `LVL-03-04`, `LVL-04-04` | No Rifts, no out-of-bounds drop, no possible Rewind; continuous safe ground and generous windows. |
| `story_spectacle` | 1 | `LVL-04-08` | Finale with authored dawn sequence, four-pendulum phrase and ending; still one room, no combat. |
| **Total** | **32** | — | — |

**Relief cadence:** Relax rooms are placed after each hard ramp: `LVL-02-04` after the first Chronal/rescue ramp, `LVL-03-04` between the Broken Bridge and Railworks ramps, and `LVL-04-04` between the Giant Grand Harmony and First Clock ramps. Each hard room is followed by a shorter room or a story beat.

**New-element cadence:** Chapter 1 front-loads the facets of one control system (one idea per room in `mechanics.md` §6). After onboarding, genuinely new mechanics/objects appear at `LVL-02-01` (Chronal/Time Lock, room 9), `LVL-02-05` (Rescue + unpinned windows, room 13), `LVL-03-01` (dual-state spans, room 17), `LVL-03-03` (Kicker+Harmony chain, room 19), `LVL-03-05` (clock lift + Future post, room 21), `LVL-04-03` (3-pendulum Grand Harmony, room 27) and `LVL-04-08` (4-pendulum finale, room 32). Visual twists occur at every region change (7 region looks; see `art-assets.md`).

### Difficulty tiers

| Tier | Rooms | Levels | Target first-try success (`ASM`) | Avg. target time (`ASM`) | Moves / time limit | Psych target |
|---|---|---|---|---|---|---|
| Tutorial | 3 | `LVL-01-01`, `LVL-01-02`, `LVL-01-04` | 90-95% | 1.2 min | None — no fail, timer or move limit | Safety, clarity, first competence |
| Easy | 4 | `LVL-01-03`, `LVL-01-05`, `LVL-01-06`, `LVL-01-07` | 75-85% | 2.6 min | None — no fail, timer or move limit | Confidence through one-variable change |
| Medium | 12 | `LVL-01-08`, `LVL-02-01`, `LVL-02-02`, `LVL-02-03`, `LVL-02-05`, `LVL-02-06`, `LVL-02-07`, `LVL-03-01` ... | 55-70% | 3.3 min | None — no fail, timer or move limit | Insight and composition of two rules |
| Hard | 5 | `LVL-02-08`, `LVL-03-03`, `LVL-03-06`, `LVL-03-07`, `LVL-04-05` | 40-55% | 4.5 min | None — no fail, timer or move limit | Planning, sequencing, reading relationships |
| Expert | 5 | `LVL-03-08`, `LVL-04-03`, `LVL-04-06`, `LVL-04-07`, `LVL-04-08` | 30-45% | 6.3 min | None — no fail, timer or move limit | Mastery, synthesis, pride; quiet story beat follows |
| Relax | 3 | `LVL-02-04`, `LVL-03-04`, `LVL-04-04` | 95% (no fail state exists) | 2.8 min | None — no fail, timer or move limit | Calm, exploration, zero pressure |

**Sawtooth curve:** Ramps combine at most two familiar rules plus one new twist; a relief level/room with lower cognitive load follows. Every room follows the emotional arc (Setup 0–10 s → Struggle → Insight → Payoff 2–5 s → Afterglow 3–6 s → Teaser 1–2 s) owned by `references/game-feel-and-reward.md`. First 10 rooms aim for ~90 % first-try success; mid-game aims for 50–70 % with hints available; Expert rooms aim 30–45 %. These are starting targets to validate in Gate 4 and Round 2 playtests, never promises.

## 2. Launch map — all 32 rooms

| ID | Title | Chapter / region | Tier | Type | New element | Puzzle summary | Canonical solution (brief) | Est. min | Story beat | Music | Optional |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | A Small Push | `CH-01` / Clocktower of Chronora | Tutorial | Tutorial | Move, Jump, Nudge Right, bell latch | One stopped pendulum rings a right-side bell that opens the exit gate. | Stand at the Tempo Post, wake the pendulum right, wait for the bell, walk to the Chronolamp. | 1.0 | `STB-001` | `MUS-002` | — |
| `LVL-01-02` | The Left Bell | `CH-01` / Clocktower of Chronora | Tutorial | Tutorial | Nudge Left from rest | A stopped pendulum must be pushed left to ring the left bell. | At the post press Q/LB, wait for the left bell, pass the open gate to the exit. | 1.0 | `STB-002` | `MUS-002` | — |
| `LVL-01-03` | Higher, Little Clock | `CH-01` / Clocktower of Chronora | Easy | Tutorial | Pump, amplitude band 2, Drive Drum, bridge | Pump a moving swing once so it reaches a drum; three drum contacts extend a bridge. | At the post press E/RB while the bob moves right to reach k=2; let the drum count 3 contacts; cross the bridge. | 1.5 | `STB-003` | `MUS-002` | — |
| `LVL-01-04` | Softer, Please | `CH-01` / Clocktower of Chronora | Tutorial | Tutorial | Brake, amplitude band 1, soft chime | A fast swing is too strong for the soft chime; brake from k=3 to k=1. | At the post press Q/LB while the bob moves right twice (k=3 to k=2 to k=1); when k=1, wait for the soft chime and exit. | 1.5 | `STB-004` | `MUS-002` | — |
| `LVL-01-05` | Two Clocks, One Breath | `CH-01` / Clocktower of Chronora | Easy | Standard | Catch, Harmony link, Sync Lanes Catch Preview | Two same-period pendulums start out of phase; two matched centre crossings latch the gate. | Catch P2 at a turn when the ghost preview shows SYNC with P1; wait for 2 pulses; pass the gate, optionally collect the high blossom. | 3.0 | `STB-005` | `MUS-002` | `BLOSSOM-001` |
| `LVL-01-06` | The Whisper Rail | `CH-01` / Clocktower of Chronora | Easy | Standard | Kicker bell and rail pulse | A full-reach swing rings a Kicker that wakes a second pendulum; the second rings a Kicker latch that opens the gate. | Pump P1 to k=3 at its post; wait for the right-extreme Kicker to wake P2; wait for P2's left Kicker to open the gate; exit. | 2.5 | `STB-006` | `MUS-002` | — |
| `LVL-01-07` | One Breath, One Step | `CH-01` / Clocktower of Chronora | Easy | Standard | Harmony STEP mode, Clock Lift, optional blossom | A two-pendulum phrase raises a clock lift one tier; two phrases reach the exit ledge. | Align P1 and P2 with a catch; wait for two phrases; ride the lift to tier 2; jump to the exit ledge and optionally collect the blossom. | 3.5 | `STB-007` | `MUS-002` | `BLOSSOM-002` |
| `LVL-01-08` | The Clocktower Rift | `CH-01` / Clocktower of Chronora | Medium | Standard | Combination: Drive Drum + Harmony latch + Static Rift and Rewind, optional blossom | A bridge over a rift needs a max-reach drum; a harmony gate blocks the exit path. | Pump P1 to k=3 for the 3-tooth bridge; catch P3 to match P2 for 2 pulses to open the gate; cross the rift bridge, take the optional safe-ledge blossom, exit. | 4.0 | `STB-008` | `MUS-002` | `BLOSSOM-003` |
| `LVL-02-01` | The Sleeping Sap | `CH-02` / The Forgotten Forest | Medium | Standard | Chronal pendulum, Past/Future field, 0.30 s seam, Time Lock | A bridge exists only in the Past; pin the Past at the Chronal post to cross. | Wait at the Chronal post for the amber PAST badge, press F/X to pin, walk across the Past bridge, exit. | 2.0 | `STB-009` | `MUS-003` | — |
| `LVL-02-02` | Window Walk | `CH-02` / The Forgotten Forest | Medium | Standard | Unpinned time windows | The Chronal controller's post is unreachable; cross Past stones and Future stairs by riding the windows. | When PAST appears cross the amber stones to the middle platform; wait for FUTURE, climb the aqua stairs, exit. | 2.5 | `STB-010` | `MUS-003` | — |
| `LVL-02-03` | Young Branches | `CH-02` / The Forgotten Forest | Medium | Standard | State-swapped branch ladder, optional blossom | Young Past branches climb an ancient tree; a Chronal post midway pins the Past for the upper branches. | Ride/wait for PAST to the mid trunk, pin PAST at the mid Chronal post, climb the branch ladder, exit; optional blossom on a side branch. | 3.0 | `STB-011` | `MUS-003` | `BLOSSOM-004` |
| `LVL-02-04` | The Listening Glade | `CH-02` / The Forgotten Forest | Relax | Relax | No-hazard Past/Future exploration | A safe glade with continuous ground, no rifts and no rewind: cross Past stones, rest, climb Future stairs to the upper glade. | Wait for PAST, walk the amber stones to the middle ledge; wait for FUTURE, climb the aqua steps, walk to the Chronolamp. | 2.5 | `STB-012` | `MUS-012` | — |
| `LVL-02-05` | The Kettle That Waited | `CH-02` / The Frozen Village | Medium | Standard | Time windows + first Rescue Moment (CRT-01 Frost Finch, Past) | Cross Past stones, climb Future stairs and free the Frost Finch in the Past before the exit. | Cross the amber stones in PAST, wait on the middle platform for FUTURE, climb the aqua stairs, wait for PAST, hold 0.5 s by the finch, exit. | 3.0 | `STB-013` | `MUS-004` | `CRT-01` |
| `LVL-02-06` | The Bell and the Beetle | `CH-02` / The Frozen Village | Medium | Standard | Pin Future + Drive Drum, optional blossom | A Future bridge over a 6-tile gap is extended by a Drive Drum; the Chronal post is near the start. | Wait for FUTURE at the Chronal post and pin; pump P1 to k=3; let the drum count 3 contacts to extend the bridge; cross, optionally collect the blossom. | 3.0 | `STB-014` | `MUS-004` | `BLOSSOM-005` |
| `LVL-02-07` | The Unfinished Step | `CH-02` / The Frozen Village | Medium | Standard | Rescue in Future (CRT-02 Bell Beetle), optional blossom | Past stones reach a central tower; Future stairs and a Future bridge lead to the Bell Beetle and exit. | Cross Past stones to the tower, wait for FUTURE, climb the stairs, hold 0.5 s by the beetle, cross the Future bridge, exit; optional blossom on a Past side step. | 3.5 | `STB-015` | `MUS-004` | `BLOSSOM-006` + `CRT-02` |
| `LVL-02-08` | A Warm Morning | `CH-02` / The Frozen Village | Hard | Standard | Two Chronal controllers in sequence | CP1's bridge leads to CP2's post; CP2's Future stairs lead to the exit. Pin both in the right states. | Wait for PAST on CP1 and pin; cross the Past bridge to CP2's platform; wait for FUTURE on CP2 and pin; climb the Future stairs and exit. | 4.0 | `STB-016` | `MUS-004` | — |
| `LVL-03-01` | Both Sides of the Gap | `CH-03` / The Broken Bridge | Medium | Standard | Alternating dual-state spans | A Past span and a Future span cross the same canyon at different heights, with a shared safe pillar between. | When PAST appears cross the first span to the pillar; wait for FUTURE, cross the second span, exit. | 3.0 | `STB-017` | `MUS-005` | — |
| `LVL-03-02` | Hold the Stone | `CH-03` / The Broken Bridge | Medium | Standard | Pin Past to rescue CRT-03 Moss Snail, then switch pin to Future, optional blossom | The snail sits on the Past side; the exit is across a Future span; one Chronal post controls both. | Pin PAST at CP1; rescue the Moss Snail on the Past side (and optional blossom); return to CP1, unpin, wait for FUTURE, pin; cross the Future span, exit. | 4.0 | `STB-018` | `MUS-005` | `BLOSSOM-007` + `CRT-03` |
| `LVL-03-03` | The Long Span | `CH-03` / The Broken Bridge | Hard | Standard | Kicker wakes P2 + Harmony latch + Drive Drum bridge | P1's max-reach Kicker wakes P2; P1 and P2 sync to open the inner gate; P2 at max reach turns a drum to extend the long bridge. | Pump P1 to k=3 during its first right-moving half so K1 wakes P2; wait for 2 harmony pulses to open the gate; pump P2 to k=3; wait for 3 drum contacts to extend the bridge; cross and exit. | 4.5 | `STB-019` | `MUS-005` | — |
| `LVL-03-04` | The Quiet Crossing | `CH-03` / The Broken Bridge | Relax | Relax | No-hazard dual-state crossing | A calm canyon with continuous safe ground, wide Past/Future planks and no rifts or rewind. | Ride the amber Past planks, rest on the shared pillar, ride the aqua Future planks, walk to the Chronolamp. | 3.0 | `STB-020` | `MUS-012` | — |
| `LVL-03-05` | The Gear-Lift Gallery | `CH-03` / The Resonance Railworks | Medium | Standard | Future-only P2 post, Clock Lift, rescue CRT-04 Lantern Moth (Future), optional blossom | Pin Future to reach P2's post; two harmony phrases raise an aqua gear-lift to the moth and exit. | Pin FUTURE at CP1; reach P2's post; catch P2 to match P1; wait for 2 phrases; ride the lift; rescue the Lantern Moth in Future; exit; optional blossom. | 4.0 | `STB-021` | `MUS-006` | `BLOSSOM-008` + `CRT-04` |
| `LVL-03-06` | The Borrowed Sunrise | `CH-03` / The Resonance Railworks | Hard | Standard | Three-pendulum Harmony with mixed periods (2/2/4 s) | P3's post is up Past stairs; align P1 (2 s), P2 (2 s) and P3 (4 s) for 2 pulses to open the gate. | Pin PAST at CP1; climb to P3's post; wake P3; align P1, P2 and P3 using catch previews (common pulse every 2 s); wait for 2 pulses; descend, unpin if needed, exit. | 4.5 | `STB-022` | `MUS-006` | — |
| `LVL-03-07` | The Missing Measure | `CH-03` / The Resonance Railworks | Hard | Standard | Kicker chain + Time pin route, optional blossom | P1 wakes P2 by Kicker; P1+P2 harmony opens the Chronal post; the Chronal pin opens Future exit stairs. | Pump P1 to k=3; wait for the Kicker to wake P2; align P2 to P1 if needed; wait for 2 pulses to open the inner gate; pin FUTURE at CP1; climb Future stairs; exit; optional blossom. | 5.0 | `STB-023` | `MUS-006` | `BLOSSOM-009` |
| `LVL-03-08` | The Railworks Heart | `CH-03` / The Resonance Railworks | Expert | Standard | Chained Kicker + two Harmony links + Chronal route | P1 wakes P2; P1+P2 latch opens the inner gate; pin Future for P3's post; P2+P3 drive the final bridge. | Pump P1 to k=3; let the Kicker wake P2; align P2 with P1 for 2 pulses to open the gate; pin FUTURE at CP1; climb to P3's post, wake and align P3 with P2 for 2 pulses; cross the final bridge and exit. | 5.5 | `STB-024` | `MUS-006` | — |
| `LVL-04-01` | The Giant's Breath | `CH-04` / The Sleeping Giant | Medium | Standard | Giant region combination (drum bridge + harmony gate) | A max-reach drum extends a bridge over a misty cleft; a two-pendulum harmony gate guards the heart-chamber exit. | Pump P1 to k=3 for the bridge; catch P3 to align with P2 for 2 pulses; cross the bridge through the gate to the exit. | 4.0 | `STB-025` | `MUS-007` | — |
| `LVL-04-02` | The Snow Hare's Valley | `CH-04` / The Sleeping Giant | Medium | Standard | Past rescue CRT-05 Snow Hare + Future stairs, optional blossom | A Past branch ladder reaches the Snow Hare; a Future bridge continues to the exit. | Wait for PAST, climb the branch ladder, hold 0.5 s to free the Snow Hare; wait for FUTURE, cross the bridge, exit; optional blossom on a Past branch. | 4.0 | `STB-026` | `MUS-007` | `BLOSSOM-010` + `CRT-05` |
| `LVL-04-03` | Three Heartbeats | `CH-04` / The Sleeping Giant | Expert | Standard | Three-pendulum Grand Harmony + Past ledge Time Lock | P1 and P2 are out of step; P3 sleeps on a Past-only ledge. Align all three for 3 pulses to wake the Giant's heart. | Catch P2 when its preview matches P1; pin PAST at the Chronal post; climb to P3's post, wake P3 and catch it when its preview matches P1/P2; wait for 3 pulses; exit. | 5.5 | `STB-027` | `MUS-007` | — |
| `LVL-04-04` | The Giant Wakes | `CH-04` / The Sleeping Giant | Relax | Relax | No-hazard Grand Harmony | A calm chamber with no rifts: align two pendulums for 2 pulses to wake the Giant's heart and open the exit. | Catch P2 at a turn when its preview matches P1; wait for 2 pulses; walk to the Chronolamp. | 3.0 | `STB-028` | `MUS-012` | — |
| `LVL-04-05` | The First Stair | `CH-04` / The First Clock | Hard | Standard | Kicker wake + Future stair pin, optional blossom | P1 wakes P2 via Kicker; pin Future at CP1 to make the stairs to the First Clock door solid. | Pump P1 to k=3; let K1 wake P2; wait for FUTURE on CP1 and pin; climb Future stairs; exit; optional blossom on a safe side ledge. | 4.5 | `STB-029` | `MUS-008` | `BLOSSOM-011` |
| `LVL-04-06` | The Borrowed Minute | `CH-04` / The First Clock | Expert | Standard | Future rescue CRT-06 Dawn Tortoise + mixed-period three-pendulum link | Three pendulums (2/4/2 s) must align for 2 pulses; the Dawn Tortoise waits on a Future ledge; pins open the two posts. | Align P1 and P2 for the first gate; pin PAST to reach P3's post and align P3 with P1/P2; switch to FUTURE to rescue the Dawn Tortoise; complete 2 pulses; exit. | 6.0 | `STB-030` | `MUS-008` | `CRT-06` |
| `LVL-04-07` | The Last Quiet | `CH-04` / The First Clock | Expert | Standard | Four-post staged alignment checkpoint, optional blossom | Four pendulums in two pairs: first pair opens the inner stair, second pair opens the exit bridge; Past/Future pins reach P3/P4 posts. | Align P1/P2 for 2 pulses to open the inner stair; pin PAST to align P3, then FUTURE to align P4 using catch previews; wait for 2 pulses on P3/P4 to open the exit; exit; optional blossom. | 6.5 | `STB-031` | `MUS-008` | `BLOSSOM-012` |
| `LVL-04-08` | The First Swing | `CH-04` / The First Clock | Expert | Story spectacle | Four-pendulum Four-Beat Dawn finale, two-stage gate/pins, ending | Align P1 and P2 for 2 pulses to open the inner stair; pin Past to align P3 and Future to align P4; 4 common pulses sweep the First Clock hand to dawn and open the exit. | Stage 1: catch P2 to P1 and wait for 2 pulses to open the gate. Stage 2: pin PAST at CP1, climb to P3, wake and align it with P1/P2; return, unpin, wait for FUTURE, pin; climb to P4, wake and align it with all three; wait for 4 pulses to advance the clock hand to DAWN; drop to the exit and touch the Chronolamp. | 8.0 | `STB-032` | `MUS-008` | — |

**Optional Echo Blossoms (12):** `BLOSSOM-001` `LVL-01-05`; `BLOSSOM-002` `LVL-01-07`; `BLOSSOM-003` `LVL-01-08`; `BLOSSOM-004` `LVL-02-03`; `BLOSSOM-005` `LVL-02-06`; `BLOSSOM-006` `LVL-02-07`; `BLOSSOM-007` `LVL-03-02`; `BLOSSOM-008` `LVL-03-05`; `BLOSSOM-009` `LVL-03-07`; `BLOSSOM-010` `LVL-04-02`; `BLOSSOM-011` `LVL-04-05`; `BLOSSOM-012` `LVL-04-07`. Each is placed on an optional but reachable route, never on the only path, never behind a hazard that forces a rewind, and never required for exit, chapter unlock or ending.

**Required rescues (6):** `CRT-01` Frost Finch `LVL-02-05` (Past); `CRT-02` Bell Beetle `LVL-02-07` (Future); `CRT-03` Moss Snail `LVL-03-02` (Past); `CRT-04` Lantern Moth `LVL-03-05` (Future); `CRT-05` Snow Hare `LVL-04-02` (Past); `CRT-06` Dawn Tortoise `LVL-04-06` (Future). All six use the exact rescue rule in `mechanics.md` §3.6 (hold 0.50 s within 1.25 tiles in the required state).

## 3. Content unit specification — `pendulum-room/1`

Every room is authored as a ScriptableObject for the Unity editor and exported/imported as JSON with `schema: "pendulum-room/1"`. Machine-readable samples live in `data/rooms/` (8 files). The loader validates before a room can be entered; the build validator rejects invalid rooms in CI.

| Field | Rule |
|---|---|
| `schema` | Exactly `"pendulum-room/1"`; bump version for breaking changes; migration required. |
| `id` | `LVL-<WW>-<NN>` unique; chapter/region/index must match the launch map. |
| `chapter`, `region`, `index`, `title` | Existing `CH-*`/`REG-*`; index 1–8; unique title within chapter. |
| `tier`, `type` | Enum from §1 (`Tutorial/Easy/Medium/Hard/Expert/Relax`; `tutorial/standard/relax/story_spectacle`). |
| `teaching` | One sentence naming the single idea or combination taught. |
| `bounds` | `width` 12–24, `height` 8–12, `x_min`/`y_min`; all entities inside bounds. |
| `spawn` | On solid ground at room start, no overlap, inside bounds. |
| `goal.required` | Array of prerequisite IDs (mechanism UIDs, creature UIDs); empty means exit is ready when reached. Every required ID must exist in the room; no required field-only condition without a reachable pin. |
| `exit` | Exactly one; pos in bounds; `requires` equals `goal.required`; trigger default 1.5×1.5. |
| `anchors` | 1–2; entrance anchor at/near spawn; solid ground, no overlap. |
| `rifts` | 0+; rects inside bounds or just below a gap; Relax rooms must have zero rifts and no drop below `y_min−2`. |
| `posts` | One per pendulum at its accessible floor; post horizontal/vertical within room; no two posts closer than 3 tiles unless nearest-post tie-break tested. |
| `pendulums` | `uid`, `kind` normal/chronal, `pivot`, `post`, `period ∈ {2,3,4}`, `mode ∈ {STOPPED,SWINGING}`, `phase ∈ [0,1)`, `k ∈ {1,2,3}`, optional `field_uid` for chronal; ≤ 4 normal + 2 chronal. At most one chronal per field. |
| `fields` | `uid`, `controller_uid` (a chronal pendulum), `initial_state ∈ {PAST,FUTURE}`; unique per room; controller's initial bob side consistent with initial state. |
| `state_objects` | `uid`, `field_uid`, `active_state ∈ {PAST,FUTURE,BOTH}`, `kind`, `rects`; solid only when active; must not overlap spawn/anchors/posts in a way that traps them. |
| `harmony_links` | 2–4 distinct pendulum UIDs, `required_pulses ∈ {1,2,3}`, `mode ∈ {LATCH,STEP}`, `target_mech_uid`, `max_steps`; all links have at least one authored solution reaching required pulses. |
| `kickers` | `source_uid`, `side`, `reach_required 0.5–3.0`, `effect ∈ {NUDGE,LATCH}`, target pendulum or mechanism, `pulse_dir`; source and target distinct; chains ≤ 3 hops in authored rooms. |
| `drive_drums` | `source_uid`, `side`, `reach_required 0.5–3.0`, `teeth` starts 0, `target_mech_uid`; max 3 per room. |
| `mechanisms` | `uid`, `type ∈ {GATE,LIFT,BRIDGE,CLOCK_HAND,GIANT_HEART}`, `max_steps ≥ 1`, rects/segments; no mechanism may create a required unreachable state when reset. |
| `creatures` | `uid` (`CRT-01..06`), `field_uid` required, `rescue_state`, `pos`, `required_for_goal`; exactly 6 required across launch content. |
| `blossoms` | Optional `BLOSSOM-001..012`, at most one per designated room, pos reachable; triggers active in all states unless a `field_uid` is given. |
| `solution` | Ordered canonical steps using only legal actions; every step references an existing UID or action; must reach `Complete` from the initial snapshot. |
| `hints` | `tier1` insight, `tier2` next action, `tier3` exact step; no hint reveals a step beyond the requested tier; must match `solution`. |
| `story_beat`, `music` | Existing `STB-001..032` matching the room index; existing `MUS-*`. |
| `expected_time_s`, `accessibility_variant` | Positive int; accessibility variant key/reference or `standard`. |
| **Traversal rule** | Every gap requiring a bridge/stone path is ≥ 6 tiles wide (max jump ≈ 4.4 tiles); no required gap is in the ambiguous 3.5–5.5-tile band. Relax rooms have continuous safe ground beneath every jump. |
| **Entity limits** | ≤ 40 dynamic domain entities; ≤ 4 normal + 2 Chronal pendulums; ≤ 3 kickers; ≤ 3 drums; ≤ 2 harmony gates; ≤ 2 lifts; ≤ 1 bridge; ≤ 6 state objects; ≤ 3 creatures; ≤ 3 blossoms; ≤ 2 anchors; ≤ 2 rifts; 1 exit. |

**JSON excerpt (`data/rooms/LVL-02-01.json`, top-level keys):**

```json
{
  "schema": "pendulum-room/1",
  "id": "LVL-02-01",
  "chapter": "CH-02",
  "region": "REG-FOREST",
  "index": 9,
  "title": "The Sleeping Sap",
  "tier": "Medium",
  "type": "standard",
  "teaching": "Chronal pendulum, Past/Future field, 0.30 s seam, Time Lock",
  "bounds": {
    "width": 16,
    "height": 9,
    "x_min": 0,
    "y_min": 0
  },
  "spawn": {
    "x": 2.0,
    "y": 0.0,
    "facing": "right"
  },
  "goal": {
    "required": [],
    "description": "Wait until the Chronal field shows PAST, pin PAST at the Chronal Tempo Post, cross the Past bridge and reach the Chronolamp."
  },
  "story_beat": "STB-009",
  "music": "MUS-003",
  "expected_time_s": 100,
  "accessibility_variant": "standard"
}
```

The full sample files (including entities, solution and hints) are in `data/rooms/`: `LVL-01-01.json`, `LVL-01-03.json`, `LVL-02-01.json`, `LVL-02-04.json`, `LVL-02-05.json`, `LVL-03-03.json`, `LVL-04-03.json`, `LVL-04-08.json`. `tools/validate_package.py` checks that all 8 parse, carry `pendulum-room/1`, reference existing UIDs, and match `spec_levels.py`.

## 4. Sample content — 8 rooms in full

The Standard preset requires 5–10 sample rooms in full; **8** are specified below, covering every tier (Tutorial, Easy, Medium ×2, Relax, Hard, Expert ×2) and every existing type (tutorial, standard, relax, story_spectacle). Each sample includes layout, objects, goal, intended solution, hints, expected difficulty/time, teaching purpose, psych rationale and accessibility notes; machine-readable versions are in `data/rooms/`.

### LVL-01-01 — A Small Push (Tutorial / Tutorial)

- **Chapter / region:** `CH-01` The First Swing / `REG-CLOCKTOWER` Clocktower of Chronora
- **Goal:** Ring the right-side bell to open the gate, then reach the Chronolamp at the far right.
- **Required goals (data):** `MECH-GATE` · **Exit:** `EXIT-01` at [14.5, 0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-001` / `MUS-002` · **Optional:** — 
- **Expected difficulty:** Tutorial · **Target first-try success:** 90-95% (ASM) · **Expected time:** 60 s (1.0 min; ASM)
- **Teaching purpose / new element:** Move, Jump, Nudge Right, bell latch. Teaches Move, Jump (optional step), Nudge Right, Nudge Wake, and the cause-and-effect of a bell driven by a swing, with zero hazards and no timing failure.
- **Psych rationale:** Competence and safety (clear cause and effect, zero hazards; self-efficacy **Research**); gentle onboarding reduces threat (**Heuristic**).
- **Layout:**
  - Floor y=0 across x=0..15 (one continuous wooden/brass walkway).
  - Static step at x=7..8, y=0..1 (optional jump practice, not blocking).
  - Tempo Post POST-01 at x=8, y=0 under pendulum pivot (8, 7).
  - Gate MECH-GATE occupies x=11..12, y=0..2.5 (closed until latched).
  - Exit Chronolamp EXIT-01 at (14.5, 0); entrance Anchor ANC-01 at (2, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [2, 0]; Exit: EXIT-01 [14.5, 0] (requires ['MECH-GATE'])
  - Posts: POST-01 (8, 0)
  - Pendulums: PEND-01 normal T=3.0s mode=STOPPED k=1 phase=0.0
  - Kickers: KICK-01 PEND-01 RIGHT reach≥0.5 -> RIGHT MECH-GATE (LATCH)
  - Mechanisms: MECH-GATE GATE max_steps=1 rect=[11, 0, 2, 2.5]
- **Intended solution:**
  1. **move POST-01** — Walk right from the entrance to the glowing Tempo Post at x=8.
  2. **nudge PEND-01 RIGHT** — Press E / RB to wake PEND-01 to the right at k=1.
  3. **wait** — Wait 0.75 s (0.25 x T=3 s) for the right-extreme bell KICK-01 to latch MECH-GATE open.
  4. **move_to EXIT-01** — Walk right through the open gate and touch the Chronolamp at (14.5, 0).
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "The gate is waiting for the bell. Wake the pendulum at the brass post."
  - Tier 2 (next action): "Stand on the Tempo Post under the pendulum and push the swing to the right."
  - Tier 3 (exact step): "Press E / RB at the post, wait for the bell at the pendulum's right edge, then walk right to the Chronolamp."
- **Accessibility variants:** Hand prompt and key/gamepad chip; sound-off label 'BELL -> GATE OPEN'; reduced-motion static post outline; 0.75x speed available.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-01-01.json`; `story_beat` = `STB-001`, `music` = `MUS-002`.

### LVL-01-03 — Higher, Little Clock (Easy / Tutorial)

- **Chapter / region:** `CH-01` The First Swing / `REG-CLOCKTOWER` Clocktower of Chronora
- **Goal:** Pump the pendulum to reach 2 so its right extremes hit the Drive Drum; three contacts extend the 6-tile bridge. Cross the bridge and reach the Chronolamp.
- **Required goals (data):** `MECH-BRIDGE` · **Exit:** `EXIT-01` at [16, 0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-003` / `MUS-002` · **Optional:** — 
- **Expected difficulty:** Easy · **Target first-try success:** 75-85% (ASM) · **Expected time:** 75 s (1.2 min; ASM)
- **Teaching purpose / new element:** Pump, amplitude band 2, Drive Drum, bridge. Teaches pump, amplitude band k=2, the reach ring, and visible accumulation with a Drive Drum. The bridge only extends and never retracts, so mistakes cost nothing.
- **Psych rationale:** Competence through visible accumulation (goal-gradient **Limited**) and clear reach feedback; pump is the core skill being celebrated (**Heuristic**).
- **Layout:**
  - Left floor y=0 across x=0..5; 6-tile gap x=6..11 (too wide to jump: max jump distance is about 4.4 tiles); right floor y=0 across x=12..17.
  - Tempo Post POST-01 at x=4, y=0 under pivot (4, 7).
  - Drive Drum DRUM-01 at the right edge x=6.0, y=1.5..2.5, contact threshold reach_required=1.5 tiles (k=2 reaches 2 tiles; k=1 reaches only 1).
  - Bridge MECH-BRIDGE is one 6-tile segment at x=6..11, y=0..0.4; it extends fully when the drum releases (teeth 3 -> 0, steps_done 0 -> 1).
  - Exit Chronolamp EXIT-01 at (16, 0); entrance Anchor ANC-01 at (2, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [2, 0]; Exit: EXIT-01 [16, 0] (requires ['MECH-BRIDGE'])
  - Posts: POST-01 (4, 0)
  - Pendulums: PEND-01 normal T=2.0s mode=SWINGING k=1 phase=0.0
  - Drive drums: DRUM-01 PEND-01 RIGHT reach≥1.5 teeth=0 -> MECH-BRIDGE
  - Mechanisms: MECH-BRIDGE BRIDGE max_steps=1 segments=[[6, 0, 6, 0.4]]
- **Intended solution:**
  1. **move POST-01** — Stand at the Tempo Post at x=4.
  2. **nudge PEND-01 RIGHT** — Press E / RB during the right-moving half to pump k=1 -> k=2. If you press late and brake/reverse, wait for the next right-moving half and pump again; no penalty.
  3. **wait** — With k=2, the right extremes at 0.5 s, 2.5 s and 4.5 s each reach 2 tiles >= 1.5 threshold: 3 teeth, then the drum releases and the bridge extends (about 4.5 s after the pump).
  4. **move_to EXIT-01** — Walk across the extended bridge x=6..11 and touch the Chronolamp at (16, 0).
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "The drum needs a stronger swing: reach 2. Three drum clicks will build the bridge."
  - Tier 2 (next action): "When the bob is moving right, push right once to pump it, then let it hit the drum three times."
  - Tier 3 (exact step): "At the post, press E / RB while the bob moves right (k=1 to 2). Wait for the three drum pips to fill (about 4.5 s), then cross the bridge to the Chronolamp."
- **Accessibility variants:** Reach ring shows k=1 solid and k=2 dotted target; drum pips 0/3 text; outcome labels 'PUMP +1' / 'BRAKE -1'; no hazards; 0.75x speed.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-01-03.json`; `story_beat` = `STB-003`, `music` = `MUS-002`.

### LVL-02-01 — The Sleeping Sap (Medium / Standard)

- **Chapter / region:** `CH-02` The Lost Moments / `REG-FOREST` The Forgotten Forest
- **Goal:** Wait until the Chronal field shows PAST, pin PAST at the Chronal Tempo Post, cross the Past bridge and reach the Chronolamp.
- **Required goals (data):** none — reach exit (or see data) · **Exit:** `EXIT-01` at [14.5, 0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-009` / `MUS-003` · **Optional:** — 
- **Expected difficulty:** Medium · **Target first-try success:** 55-70% (ASM) · **Expected time:** 100 s (1.7 min; ASM)
- **Teaching purpose / new element:** Chronal pendulum, Past/Future field, 0.30 s seam, Time Lock. Isolates Chronal polarity, the seam, and Time Lock in a safe room with a single 6-tile bridge. The player sees Future (no bridge) first, then Past (bridge), then chooses to hold it.
- **Psych rationale:** Curiosity and autonomy: the player chooses to hold a moment; multimodal Past/Future signals support state clarity (**Research** for redundancy, **Heuristic** for design).
- **Layout:**
  - Left floor y=0 across x=0..5; 6-tile gap x=6..11 (max jump about 4.4 tiles, cannot cross without the bridge); right floor y=0 across x=12..15.
  - Tempo Post POST-01 at x=4, y=0 under Chronal pivot (4, 7).
  - Field FIELD-01 is controlled by PEND-01. Initial bob phase 0.25 (right extreme, dx=+1) -> initial state FUTURE.
  - State object ST-BRIDGE active only in PAST, spanning x=6..11 at y=0..0.4. It is a 35% dashed ghost in FUTURE, solid amber-badged in PAST.
  - Exit Chronolamp EXIT-01 at (14.5, 0); entrance Anchor ANC-01 at (2, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [2, 0]; Exit: EXIT-01 [14.5, 0] (requires none)
  - Posts: POST-01 (4, 0)
  - Pendulums: PEND-01 chronal T=3.0s mode=SWINGING k=1 phase=0.25 field=FIELD-01
  - Fields: FIELD-01 controlled by PEND-01 initial FUTURE
  - State objects: ST-BRIDGE active=PAST kind=bridge rects=[[6, 0, 6, 0.4]]
- **Intended solution:**
  1. **move POST-01** — Stand at the Chronal Tempo Post at x=4 while the field shows aqua FUTURE.
  2. **wait_state -> PAST** — The bob starts at the right extreme (phase 0.25, T=3 s). It crosses centre moving left at 0.75 s; the 0.30 s seam ends at 1.05 s and the badge turns amber PAST (guide band to 2.25 s; seam to FUTURE ends 2.55 s).
  3. **time_lock PEND-01 -> PAST** — Press F / X while the badge reads PAST and the seam is closed. The bob freezes, the lock badge appears and ST-BRIDGE becomes solid.
  4. **move_to EXIT-01** — Walk right across ST-BRIDGE (x=6..11) to the Chronolamp at (14.5, 0).
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "The bridge only exists in the Past. Find a way to hold the Past still."
  - Tier 2 (next action): "Wait at the Chronal post for the amber PAST badge, then press Time Lock."
  - Tier 3 (exact step): "At the post, wait until the badge reads PAST, press F / X to pin it, then walk right across the solid bridge to the Chronolamp."
- **Accessibility variants:** Amber circle + 'PAST' and aqua diamond + 'FUTURE' badges; seam timer bar 0.30 s; captions mirror every state change; static ghost dashed outline; reduced-motion fade instead of seam ribbon.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-02-01.json`; `story_beat` = `STB-009`, `music` = `MUS-003`.

### LVL-02-04 — The Listening Glade (Relax / Relax)

- **Chapter / region:** `CH-02` The Lost Moments / `REG-FOREST` The Forgotten Forest
- **Goal:** Cross the Past stepping stones to the middle ledge, then climb the Future steps to the upper glade and reach the Chronolamp. No hazards exist.
- **Required goals (data):** none — reach exit (or see data) · **Exit:** `EXIT-01` at [15, 2.0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-012` / `MUS-012` · **Optional:** — 
- **Expected difficulty:** Relax · **Target first-try success:** 95% (no fail state exists) (ASM) · **Expected time:** 140 s (2.3 min; ASM)
- **Teaching purpose / new element:** No-hazard Past/Future exploration. Relax room: teaches unpinned time windows and resting on shared ground with zero hazards, zero rifts and no possible rewind. Builds calm familiarity with Past/Future badges before the rescue room.
- **Psych rationale:** Calm and exploration: no fail state, no rifts; familiar time badges let the player rest and observe (**Heuristic**).
- **Layout:**
  - Continuous safe ground y=0 across x=0..17 (falling from any stone lands back on ground, never a rift or out-of-bounds).
  - Tempo Post POST-01 at x=3, y=0 under Chronal pivot (3, 8), T=4.0 s, initial phase 0.25 (FUTURE), unpinned.
  - Middle ledge x=9..10 at top y=1.0 (shared safe; always solid).
  - PAST stepping stones ST-STONES at x=5..8, top y=0.8 (low hop), leading to the middle ledge.
  - FUTURE steps ST-STEPS: two 1-tile steps (x=10..11 top y=1.4, x=11..12 top y=2.0) up to the upper ledge x=12..17 top y=2.0; exit EXIT-01 at (15, 2.0).
  - No Rifts, no out-of-bounds drop, no rewind trigger, no fail state anywhere in this room.
- **Objects and entities:**
  - Anchors: ANC-01 [2, 0]; Exit: EXIT-01 [15, 2.0] (requires none)
  - Posts: POST-01 (3, 0)
  - Pendulums: PEND-01 chronal T=4.0s mode=SWINGING k=1 phase=0.25 field=FIELD-01
  - Fields: FIELD-01 controlled by PEND-01 initial FUTURE
  - State objects: ST-STONES active=PAST kind=stepping_stones rects=[[5, 0.5, 1, 0.3], [6, 0.5, 1, 0.3], [7, 0.5, 1, 0.3], [8, 0.5, 1, 0.3], [9, 0.7, 2, 0.3]]; ST-STEPS active=FUTURE kind=stairs rects=[[10, 1.3, 1.5, 0.4], [11, 2.0, 1.5, 0.4], [12, 2.0, 5.5, 0.4]]; ST-MIDDLE active=BOTH kind=platform rects=[[9, 0.65, 2.2, 0.35]]
- **Intended solution:**
  1. **wait_state -> PAST** — Wait for the amber PAST badge (the stones appear).
  2. **move_to ST-MIDDLE** — Walk/hop across the low amber stones x=5..9 to the middle ledge x=9..10. If the state changes early, you land safely on ground and can try again next PAST.
  3. **wait_state -> FUTURE** — Rest on the middle ledge and wait for the aqua FUTURE badge (the steps appear).
  4. **move_to EXIT-01** — Climb the two aqua steps to the upper glade and walk to the Chronolamp at (15, 2.0).
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "This glade has no danger. Cross the amber stones when they appear, then the aqua steps when they appear."
  - Tier 2 (next action): "Go to the middle ledge during Past; wait there for Future, then climb to the top."
  - Tier 3 (exact step): "Wait for PAST, walk the amber stones to the middle ledge; wait for FUTURE; climb the aqua steps and walk to the Chronolamp."
- **Accessibility variants:** Large state badge and window bar; no hazard motion; ground always safe; 0.75x speed; sound-off identical (lanes not needed).
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-02-04.json`; `story_beat` = `STB-012`, `music` = `MUS-012`.

### LVL-02-05 — The Kettle That Waited (Medium / Standard)

- **Chapter / region:** `CH-02` The Lost Moments / `REG-VILLAGE` The Frozen Village
- **Goal:** Cross the Past stepping stones, wait on the middle platform for Future, climb the Future steps, then wait for Past and free the Frost Finch (hold 0.5 s within 1.25 tiles). Reach the Chronolamp.
- **Required goals (data):** `CRT-01` · **Exit:** `EXIT-01` at [16, 2.0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-013` / `MUS-004` · **Optional:** —  / CRT-01
- **Expected difficulty:** Medium · **Target first-try success:** 55-70% (ASM) · **Expected time:** 150 s (2.5 min; ASM)
- **Teaching purpose / new element:** Time windows + first Rescue Moment (CRT-01 Frost Finch, Past). First required Rescue Moment combined with unpinned time windows. The three needs (Past -> Future -> Past) teach reading the badge before moving; the safe middle/upper platforms prevent chaining rewinds.
- **Psych rationale:** Relatedness/empathy (freeing the finch) and competence (sequencing three state needs); prosocial reward (**Limited**).
- **Layout:**
  - Start floor x=0..4, y=0; 4-tile gap x=5..8 over a misty brook (Rift RIFT-01 below at y=-3..-2; falling triggers Rewind to ANC-01).
  - PAST stepping stones ST-STONES at x=5..8, top y=0 (four 1-tile stones bridging the gap).
  - Shared middle platform x=9..10, y=0 (always solid, safe in both worlds).
  - FUTURE steps ST-STEPS: step 1 x=9..10 top y=1.0, step 2 x=10..11 top y=2.0, leading to upper ledge x=11..17 top y=2.0 (always solid).
  - Trapped creature CRT-01 Frost Finch at (12, 2.0) on the upper ledge; rescue_state=PAST; required_for_goal=true; rescue hold 0.5 s.
  - Tempo Post POST-01 at x=3, y=0 under Chronal pivot (3, 9), T=4.0 s, phase 0.25 (FUTURE), unpinned (no time lock needed; pinning is allowed but optional).
  - Exit Chronolamp EXIT-01 at (16, 2.0) on the upper ledge; Anchor ANC-01 at (2, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [2, 0]; Exit: EXIT-01 [16, 2.0] (requires ['CRT-01'])
  - Posts: POST-01 (3, 0)
  - Pendulums: PEND-01 chronal T=4.0s mode=SWINGING k=1 phase=0.25 field=FIELD-01
  - Fields: FIELD-01 controlled by PEND-01 initial FUTURE
  - State objects: ST-STONES active=PAST kind=stepping_stones rects=[[5, -0.2, 1, 0.4], [6, -0.2, 1, 0.4], [7, -0.2, 1, 0.4], [8, -0.2, 1, 0.4]]; ST-STEPS active=FUTURE kind=stairs rects=[[9, 0.6, 2, 0.4], [10, 1.6, 2, 0.4]]
  - Creatures: CRT-01 Frost Finch at [12, 2.0] rescue_state=PAST required=True
  - Rifts: RIFT-01 rect=[5, -3.0, 4, 1.0] (Misty brook below the stepping stones; falling into it rewinds to ANC-01.)
- **Intended solution:**
  1. **wait_state -> PAST** — Wait for the amber PAST badge (t=1.05 s after start; PAST lasts about 2.0 s to 3.0 s).
  2. **move_to PLATFORM-MID** — Run across the four amber stones x=5..8 to the middle platform x=9..10 and stop there (about 1.3 s of running).
  3. **wait_state -> FUTURE** — Stay on the safe middle platform until the aqua FUTURE badge appears (about 1.0 s later).
  4. **move_to LEDGE-TOP** — Climb the two aqua steps to the upper ledge x=11..17 while FUTURE is active.
  5. **wait_state -> PAST** — Wait on the upper ledge (no hazard) for the amber PAST badge to return.
  6. **rescue CRT-01** — Walk within 1.25 tiles of the Frost Finch at (12, 2.0) and stay until the rescue ring fills (0.5 s). The finch flutters free.
  7. **move_to EXIT-01** — Walk right to the Chronolamp at (16, 2.0) and touch it; EXIT becomes READY once CRT-01 is rescued.
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "The stones exist in the Past, the stairs in the Future, and the finch needs the Past."
  - Tier 2 (next action): "Cross the amber stones during Past, wait on the middle platform for Future, climb the aqua stairs, then wait for Past to free the finch."
  - Tier 3 (exact step): "Wait for PAST; cross stones x=5..8 to platform x=9..10; wait for FUTURE; climb steps to the upper ledge; wait for PAST; hold still by the finch for 0.5 s; walk to the Chronolamp."
- **Accessibility variants:** State badge + window bar; rescue ring with text 'Hold 0.5 s'; captions for state changes and rescue; reduced-motion state swap as 0 ms dissolve; 0.75x speed gives ~2.7 s per side.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-02-05.json`; `story_beat` = `STB-013`, `music` = `MUS-004`.

### LVL-03-03 — The Long Span (Hard / Standard)

- **Chapter / region:** `CH-03` The Endless Swing / `REG-BRIDGE` The Broken Bridge
- **Goal:** Pump P1 to max reach so its Kicker wakes P2; let the P1+P2 harmony latch open the inner gate; pump P2 to max reach so its Drive Drum extends the 6-tile bridge; cross and reach the Chronolamp.
- **Required goals (data):** `MECH-GATE`, `MECH-BRIDGE` · **Exit:** `EXIT-01` at [20, 0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-019` / `MUS-005` · **Optional:** — 
- **Expected difficulty:** Hard · **Target first-try success:** 40-55% (ASM) · **Expected time:** 240 s (4.0 min; ASM)
- **Teaching purpose / new element:** Kicker wakes P2 + Harmony latch + Drive Drum bridge. First Hard chain room: combines Kicker wake, automatic harmonic alignment of a 4 s source with a 2 s target, gate access, then Drive Drum momentum transfer. P1's pulses continue to help P2, so timing mistakes are recoverable; the room rewards understanding the relationship between 4 s and 2 s periods without requiring frame-perfect play.
- **Psych rationale:** Competence and curiosity: understanding how a 4 s source wakes and aligns a 2 s target, then transferring momentum via the drum (systems insight **Limited**).
- **Layout:**
  - Left floor x=0..7.5, y=0; inner gate MECH-GATE blocks x=8..9, y=0..2.5.
  - Right inner floor x=9.5..12.5, y=0; 6-tile gap x=13..18; right floor x=19..21, y=0; exit EXIT-01 at (20, 0).
  - P1 post POST-01 at x=2, y=0 under pivot (2, 8), T=4.0 s, STOPPED, k=1.
  - P2 post POST-02 at x=11, y=0 under pivot (11, 8), T=2.0 s, STOPPED, k=1 (behind the inner gate until it opens).
  - Kicker KICK-01 on P1's RIGHT side, reach_required=2.5 (only k=3 reaches), effect NUDGE RIGHT to PEND-02.
  - Harmony link HARM-01 on [PEND-01, PEND-02], required_pulses=2, LATCH, target MECH-GATE.
  - Drive drum DRUM-01 on P2's RIGHT side, reach_required=2.5 (only k=3 reaches), teeth->3 release MECH-BRIDGE (one 6-tile segment x=13..18, y=0..0.4).
  - Anchor ANC-01 at (2, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [2, 0]; Exit: EXIT-01 [20, 0] (requires ['MECH-GATE', 'MECH-BRIDGE'])
  - Posts: POST-01 (2, 0), POST-02 (11, 0)
  - Pendulums: PEND-01 normal T=4.0s mode=STOPPED k=1 phase=0.0; PEND-02 normal T=2.0s mode=STOPPED k=1 phase=0.0
  - Kickers: KICK-01 PEND-01 RIGHT reach≥2.5 -> RIGHT PEND-02 (NUDGE)
  - Drive drums: DRUM-01 PEND-02 RIGHT reach≥2.5 teeth=0 -> MECH-BRIDGE
  - Harmony links: HARM-01 ['PEND-01', 'PEND-02'] required=2 LATCH -> MECH-GATE
  - Mechanisms: MECH-GATE GATE max_steps=1 rect=[8, 0, 1, 2.5]; MECH-BRIDGE BRIDGE max_steps=1 segments=[[13, 0, 6, 0.4]]
- **Intended solution:**
  1. **move POST-01** — Stand at P1's post x=2.
  2. **nudge PEND-01 RIGHT** — Press E / RB to wake P1 right (k=1, phase 0, T=4 s). During the first right-moving half (0 to 1.0 s), press E / RB two more times at least 0.25 s apart to pump k=1 -> 2 -> 3 before the right extreme at t=1.0 s. (If you press too late, wait for the next right-moving half, phase 0.75-1.0, and pump again; no penalty.)
  3. **wait** — At t=1.0 s P1 at k=3 reaches the right Kicker KICK-01 (2.5 tiles), which sends Nudge RIGHT to P2. P2 wakes from rest at k=1, phase 0, T=2 s.
  4. **wait** — P1 crosses centre at t=2.0 s and P2 crosses at t=2.0 s (pulse 1); both cross again at t=4.0 s (pulse 2). HARM-01 latches and the inner gate opens at t=4.0 s.
  5. **move POST-02** — Walk through the open inner gate to P2's post x=11 (P1's periodic Kicker pulses at t=5, 9, ... may also pump P2).
  6. **nudge PEND-02 RIGHT** — Pump P2 to k=3 by pressing E / RB while the bob moves right (use the reach ring; Kicker pulses from P1 help). If a catch happens at a left turn, that only resets phase and keeps k; continue pumping on the next right-moving half.
  7. **wait** — With P2 at k=3, three right-extreme contacts (each 2 s apart) fill DRUM-01 and release the bridge at the third contact.
  8. **move_to EXIT-01** — Cross the extended bridge x=13..18 and touch the Chronolamp at (20, 0).
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "One swing wakes the other. Reach 3 on P1 to send the first push down the rail."
  - Tier 2 (next action): "Pump P1 to max before its first right extreme so the Kicker wakes P2. Then open the gate with two harmony pulses and pump P2 to max for the drum."
  - Tier 3 (exact step): "At P1's post: wake right, then press E / RB twice quickly while it moves right (k=3). Wait for the gate to open (about 4 s). Go to P2's post, pump P2 to k=3, wait for 3 drum contacts, cross the bridge to the Chronolamp."
- **Accessibility variants:** Sync Lanes auto-show for HARM-01; Kicker rail arrow and 'PUSH ->' label; drum pips; reach ring; captions for Kicker/Harmony; 0.75x speed makes both pump windows generous.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-03-03.json`; `story_beat` = `STB-019`, `music` = `MUS-005`.

### LVL-04-03 — Three Heartbeats (Expert / Standard)

- **Chapter / region:** `CH-04` The Final Moment / `REG-GIANT` The Sleeping Giant
- **Goal:** Align P1, P2 and P3 so their centre crossings match for 3 pulses; the Sleeping Giant's heart wakes and the exit Chronolamp on the upper ledge becomes ready.
- **Required goals (data):** `MECH-GIANT` · **Exit:** `EXIT-01` at [17, 2.0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-027` / `MUS-007` · **Optional:** — 
- **Expected difficulty:** Expert · **Target first-try success:** 30-45% (ASM) · **Expected time:** 330 s (5.5 min; ASM)
- **Teaching purpose / new element:** Three-pendulum Grand Harmony + Past ledge Time Lock. Expert synthesis of catch-phase alignment, Catch Preview, Time Lock access and a three-pendulum latch. The room is deterministic and readable because all three link pendulums share T=2 s; the challenge is sequencing access (pin), wake and alignment, not reflexes.
- **Psych rationale:** Mastery and relatedness: three swings breathing together wake the Giant's heart; quiet reflective beat after a hard chain (flow **Heuristic**, narrative warmth **Heuristic**).
- **Layout:**
  - Main floor x=0..19, y=0 (continuous).
  - P1 post POST-01 x=3, y=0 under pivot (3, 8), T=2.0 s, SWINGING k=1, initial phase 0.0.
  - P2 post POST-02 x=6, y=0 under pivot (6, 8), T=2.0 s, SWINGING k=1, initial phase 0.25 (out of step with P1 by 0.5 s).
  - Chronal CP1 post POST-03 x=8, y=0 under pivot (8, 8), T=4.0 s, SWINGING k=1, initial phase 0.10, field FIELD-01, initial state FUTURE.
  - Past-only stairs ST-PAST (two 1-tile steps x=9..10) up to the upper ledge x=10..19 at top y=2.0 (always solid).
  - P3 post POST-04 x=13, y=2.0 on the upper ledge under pivot (13, 9), T=2.0 s, STOPPED, k=1.
  - Harmony link HARM-GRAND on [PEND-01, PEND-02, PEND-03], required_pulses=3, LATCH, target MECH-GIANT (GIANT_HEART).
  - Exit Chronolamp EXIT-01 at (17, 2.0) on the upper ledge; Anchor ANC-01 at (1, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [1, 0]; Exit: EXIT-01 [17, 2.0] (requires ['MECH-GIANT'])
  - Posts: POST-01 (3, 0), POST-02 (6, 0), POST-03 (8, 0), POST-04 (13, 2.0)
  - Pendulums: PEND-01 normal T=2.0s mode=SWINGING k=1 phase=0.0; PEND-02 normal T=2.0s mode=SWINGING k=1 phase=0.25; PEND-03 normal T=2.0s mode=STOPPED k=1 phase=0.0; CP-01 chronal T=4.0s mode=SWINGING k=1 phase=0.1 field=FIELD-01
  - Fields: FIELD-01 controlled by CP-01 initial FUTURE
  - State objects: ST-PAST active=PAST kind=stairs rects=[[9, 0.6, 1, 0.4], [10, 1.6, 1, 0.4]]; LEDGE-TOP active=BOTH kind=platform rects=[[10, 1.6, 9.5, 0.4]]
  - Harmony links: HARM-GRAND ['PEND-01', 'PEND-02', 'PEND-03'] required=3 LATCH -> MECH-GIANT
  - Mechanisms: MECH-GIANT GIANT_HEART max_steps=3
- **Intended solution:**
  1. **align PEND-01, PEND-02** — Go to P2's post x=6 (P1's post x=3 also works). Wait for P2's right-turn window; when the ghost Catch Preview shows SYNC against P1's lane, press Q / LB (inward catch). P2 is set to phase 0.25 and now crosses every 1.0 s in step with P1.
  2. **time_lock CP-01 -> PAST** — Walk to CP1's post x=8. Wait for the amber PAST badge (not during the 0.30 s seam), then press F / X to pin PAST. The Past stairs ST-PAST become solid.
  3. **move POST-04** — Climb the Past stairs x=9..10 to the upper ledge and walk to P3's post x=13, y=2.0.
  4. **nudge PEND-03 RIGHT** — Press E / RB to wake P3 to the right (k=1, T=2 s). It begins its first half-swing.
  5. **align PEND-03, PEND-01, PEND-02** — At P3's post, wait for P3's turnaround window to show a ghost Catch Preview with SYNC against the currently beating P1/P2 lanes (all three link pendulums are now beating after the wake). Press the inward nudge (Q / LB at the right turn, E / RB at the left turn) on SYNC. P3 is now aligned on the same 1.0 s beat grid.
  6. **wait** — All three pendulums cross centre together every 1.0 s; each matched crossing is one pulse. Wait for 3 pulses (about 3 s). HARM-GRAND latches and the Sleeping Giant's heart wakes.
  7. **move_to EXIT-01** — Walk to the Chronolamp at (17, 2.0) and touch it; EXIT is READY because MECH-GIANT is latched.
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "Three swings must breathe as one. P1 and P2 are out of step, and P3 is asleep up the Past stairs."
  - Tier 2 (next action): "Catch P2 at a turn when its ghost beat lines up with P1. Then pin Past at the Chronal post, wake P3, and catch it when its preview lines up with the others."
  - Tier 3 (exact step): "At P2's post, wait for the right turn and SYNC preview, then press Q / LB. At the Chronal post x=8, wait for PAST and press F / X. Climb to P3's post x=13, press E / RB to wake P3, then wait for a turn window with SYNC preview and press the inward nudge. Wait 3 pulses, then walk to the Chronolamp at (17, 2.0)."
- **Accessibility variants:** Sync Lanes always on when the link is active and Pendo is at a linked post; ghost preview + SYNC text; 'P1/P2/P3' lane labels; 0.75x speed doubles real-time catch windows; captions announce alignment and pulses; no hazards, no rewind risk on the upper ledge.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-04-03.json`; `story_beat` = `STB-027`, `music` = `MUS-007`.

### LVL-04-08 — The First Swing (Expert / Story spectacle)

- **Chapter / region:** `CH-04` The Final Moment / `REG-FIRSTCLOCK` The First Clock
- **Goal:** Stage 1: align P1 and P2 for 2 pulses to open the inner stair gate. Stage 2: align all four pendulums so the First Clock completes 4 pulses (four dawn quarters), then touch the Chronolamp to begin the ending.
- **Required goals (data):** `MECH-GATE`, `MECH-CLOCK` · **Exit:** `EXIT-01` at [21, 0]
- **Limits:** none (no fail, no timer, no moves, no score/stars; see `mechanics.md` §3.1)
- **Story beat / music:** `STB-032` / `MUS-008` · **Optional:** — 
- **Expected difficulty:** Expert · **Target first-try success:** 30-45% (ASM) · **Expected time:** 480 s (8.0 min; ASM)
- **Teaching purpose / new element:** Four-pendulum Four-Beat Dawn finale, two-stage gate/pins, ending. Finale synthesizes every core verb short of drums/kickers: catch alignment, time-state reading, Time Lock switching, multi-stage planning and a four-pendulum phrase. All pendulums keep T=2 or T=4 so the common grid is readable; catches are guided by SYNC previews; no hazards exist on the main floor or ledges, and any mistake is solved by re-aligning.
- **Psych rationale:** Climax: synthesis of catch, pin and four-pendulum rhythm into an authored dawn; closure and awe (**Limited** closure, **Heuristic** peak-end).
- **Layout:**
  - Main floor x=0..21, y=0 (continuous).
  - P1 post POST-01 x=3, y=0 under pivot (3, 9), T=2.0 s, SWINGING k=1, phase 0.0.
  - P2 post POST-02 x=6, y=0 under pivot (6, 9), T=2.0 s, SWINGING k=1, phase 0.25 (out of step with P1).
  - Inner stair gate MECH-GATE at x=10..11, y=0..2.5 (closed until HARM-GATE latches). Left floor x=0..9.5; right floor x=11.5..21.
  - Chronal CP1 post POST-03 x=13, y=0 under pivot (13, 9), T=4.0 s, SWINGING k=1, initial phase 0.10, field FIELD-01, initial state FUTURE.
  - PAST structure ST-PAST: step x=14 top y=0.8, ledge x=15..17 top y=2.0 (two 1-tile rises), leading to P3 post POST-04 x=16, y=2.0 under pivot (16, 9), T=2.0 s, STOPPED, k=1.
  - FUTURE structure ST-FUTURE: step x=18 top y=0.8, ledge x=19..21 top y=2.0 (two 1-tile rises), leading to P4 post POST-05 x=20, y=2.0 under pivot (20, 10), T=4.0 s, STOPPED, k=1.
  - Exit Chronolamp EXIT-01 at (21, 0) on the main floor; Anchor ANC-01 at (1, 0).
- **Objects and entities:**
  - Anchors: ANC-01 [1, 0]; Exit: EXIT-01 [21, 0] (requires ['MECH-GATE', 'MECH-CLOCK'])
  - Posts: POST-01 (3, 0), POST-02 (6, 0), POST-03 (13, 0), POST-04 (16, 2.0), POST-05 (20, 2.0)
  - Pendulums: PEND-01 normal T=2.0s mode=SWINGING k=1 phase=0.0; PEND-02 normal T=2.0s mode=SWINGING k=1 phase=0.25; PEND-03 normal T=2.0s mode=STOPPED k=1 phase=0.0; PEND-04 normal T=4.0s mode=STOPPED k=1 phase=0.0; CP-01 chronal T=4.0s mode=SWINGING k=1 phase=0.1 field=FIELD-01
  - Fields: FIELD-01 controlled by CP-01 initial FUTURE
  - State objects: ST-PAST active=PAST kind=stairs rects=[[14, 0.4, 1, 0.4], [15, 1.6, 2.5, 0.4]]; ST-FUTURE active=FUTURE kind=stairs rects=[[18, 0.4, 1, 0.4], [19, 1.6, 2.5, 0.4]]
  - Harmony links: HARM-GATE ['PEND-01', 'PEND-02'] required=2 LATCH -> MECH-GATE; HARM-DAWN ['PEND-01', 'PEND-02', 'PEND-03', 'PEND-04'] required=4 STEP -> MECH-CLOCK
  - Mechanisms: MECH-GATE GATE max_steps=1 rect=[10, 0, 1, 2.5]; MECH-CLOCK CLOCK_HAND max_steps=4
- **Intended solution:**
  1. **align PEND-01, PEND-02** — Stage 1: go to P2's post x=6. In P2's right-turn window, when the ghost Catch Preview shows SYNC against P1's lane (T=2 vs T=4, common centre crossing every 2 s), press Q / LB (inward catch). P2 is set to phase 0.25.
  2. **wait** — P1 and P2 now cross centre together every 2 s. Wait for 2 matched crossings (2 pulses, about 4 s). HARM-GATE latches, the inner gate opens, and the first two clock-face pips light.
  3. **move POST-03** — Walk right through the open gate to CP1's post x=13.
  4. **time_lock CP-01 -> PAST** — Wait for the amber PAST badge outside the seam and press F / X to pin PAST. ST-PAST becomes solid; ST-FUTURE vanishes.
  5. **move POST-04** — Climb ST-PAST (step x=14, ledge x=15..17) to P3's post x=16, y=2.0.
  6. **nudge PEND-03 RIGHT** — Press E / RB to wake P3 (T=2 s, k=1) to the right.
  7. **align PEND-03, PEND-01, PEND-02** — In P3's turn window, wait for the ghost Catch Preview to show SYNC against the currently beating P1/P2 lanes (P4 is still stopped and shows an empty lane), then press the inward nudge. P3 joins the 1.0 s beat grid.
  8. **move POST-03** — Return down ST-PAST to CP1's post x=13, then press F / X to unpin CP-01. It resumes swinging from the same phase.
  9. **time_lock CP-01 -> FUTURE** — Wait for the aqua FUTURE badge outside the seam and press F / X to pin FUTURE. ST-FUTURE becomes solid.
  10. **move POST-05** — Walk right on the main floor to x=18 and climb ST-FUTURE (step x=18, ledge x=19..21) to P4's post x=20, y=2.0.
  11. **nudge PEND-04 RIGHT** — Press E / RB to wake P4 (T=4 s, k=1) to the right.
  12. **align PEND-04, PEND-01, PEND-02, PEND-03** — In P4's turn window, wait for the ghost Catch Preview to show SYNC against the currently beating P1/P2/P3 lanes. Press the inward nudge (Q at P4's right turn, E at its left turn) to set P4 into the common grid. Now all four are beating and P2/P4 cross centre every 2 s while P1/P3 also cross at those ticks; HARM-DAWN matches every 2 s.
  13. **wait** — Wait for 4 matched pulses (about 8 s). Each pulse advances the First Clock hand one quarter (MUS-013 layer 1 -> 4, ANM-OBJ-009). At 4/4 the sky dawns, the exit becomes READY and the ending sequence begins when touched.
  14. **move_to EXIT-01** — Jump down from the Future ledge to the main floor, walk to the Chronolamp at (21, 0) and touch it. Complete -> ending sequence -> STB-032 -> REST-07.
- **Hints (free, unlimited, tiered):**
  - Tier 1 (insight): "The First Clock wakes in two stages: first P1 and P2 open the inner stair; then all four turn the clock hand through four dawn quarters."
  - Tier 2 (next action): "Catch P2 at a turn when its preview matches P1; two pulses open the gate. Then pin Past to wake and align P3, pin Future to wake and align P4, and wait for four pulses."
  - Tier 3 (exact step): "At x=6 wait for P2 right-turn SYNC and press Q / LB; wait 2 pulses. At x=13 wait for PAST and press F / X; climb to x=16, wake P3 with E / RB, catch it at a SYNC turn. Return to x=13, press F / X to unpin, wait for FUTURE and press F / X; climb to x=20, wake P4 with E / RB, catch it at a SYNC turn. Wait for 4 pulses, jump down, touch the Chronolamp at (21, 0)."
- **Accessibility variants:** All lanes labelled P1-P4 with empty-lane dashes for stopped P4; SYNC preview; state badge and seam timer; 0.75x speed; captions for pulse count ('Clock pulse 1/4'); no fail hazards; phrase pips on the clock face. Ending sequence is skippable text; slow-mo disabled under reduced motion.
- **Data format:** matches `pendulum-room/1`; full JSON at `data/rooms/LVL-04-08.json`; `story_beat` = `STB-032`, `music` = `MUS-008`.

## 5. Content pipeline

1. **Authoring:** rooms are built in a Unity editor tool from prefabs/templates for the standard room shapes (bridge gap, two-post sync, Chronal bridge, rescue ledge, dual-state span, chain bay, finale dais). Designers fill the same fields as `pendulum-room/1`; the editor exports JSON. Designers do not hand-edit JSON in production.

2. **Template grammar before volume:** 7 reusable room templates (wake-and-tell, pump-and-drum, catch-and-sync, Chronal-pin, time-window/rescue, kicker-chain, dual-state/finale stage) are built and validated in M2 on the 8 sample rooms before authoring the remaining 24.

3. **Automated validation:** schema/ID/bounds/overlap/traversal-gap checks; reference checks; determinism replay of `solution` from initial snapshot (`VAL-SIM-07`); a solver/hint checker confirms that the canonical solution is legal and that hints match the solution; Echo Blossom reachability check; Relax-room no-Rift/no-drop check. Runs in editor and CI.

4. **Human play check:** designer plays at 0.75× and 1.0× with sound off and reduced motion; QA runs the room 5 times; game designer signs off the 'one idea' statement and reads copy aloud. Every room must be solvable from scratch without hints by at least one tester before Round 2 sign-off.

5. **Rejection criteria (any one rejects a room):** unsolvable or soft-lockable from initial snapshot; solution needs a mechanic not yet taught; hint contradicts solution; an unjumpable gap is in the 3.5–5.5-tile band; required rescue/blossom unreachable; Relax room can trigger Rewind; puzzle depends on sound only or on one colour only; target time out of tier tolerance by > 50 % in Round 2; duplicate idea with no new twist; goal card or copy confuses testers in ≥ 2/5 sessions.

6. **Production rate (`ASM`):** 2–3 finished rooms per designer-week once templates and validator exist (8 sample rooms in M2; remaining 24 rooms in 10–14 weeks including playtests and art/audio integration). Re-estimate at M2.

7. **Versioning and rollback:** room schema `1.0`; content packaged per chapter (`content-ch01`..`content-ch04`) with semantic build numbers; every change goes through git and the validator. A bad room in a patch is rolled back by reverting that chapter package to the previous build (no live service; update via store patch). Save data stores room IDs/flags, not scene indices, so rollback never corrupts progress. Hotfix policy in `release-legal.md` §4.

8. **Quality bar for release:** all 32 rooms pass automated validation; 100 % of sample solutions replay; all 32 rooms signed off in Round 2 playtest; zero open P0/P1 room defects; all hints reviewed; all 8 regions' audio/art integrated; save/suspend tested in each chapter.

## 6. Post-launch content

**N/A — no live-ops plan in v1.0 (`DEC-014`).** Pendulum Rescue is a complete premium single-player game at launch. No daily puzzle, seasonal event, paid level pack or timed content is promised. Optional post-launch backlog (soundtrack/art book, extra rooms, languages) is listed as proposals only in `release-legal.md` §2; any future content would follow the same schema, validator, ethics audit and free-completion rule. `OQ-012` owns that decision.

## 7. Level acceptance criteria

- [x] Every level has an ID, tier, type, intended solution and (where applicable) optional Blossom/rescue IDs (`§2`). Stars are N/A — no score system (`DEC-008`).
- [ ] Every launch level passes automated solver/replay or documented manual check — **HOLD**: specified in `§5`; execution awaits build/validator (`OQ-005`). Design-level canonical solutions are written for all 32 rooms and fully specified for 8 samples.
- [x] Required sample count (Standard 5–10) met with 8 fully specified samples (`§4`), covering Tutorial, Easy, Medium, Relax, Hard, Expert and story_spectacle.
- [x] Hint tiers are defined for all 8 samples and required for all 32 rooms in data; each matches its canonical solution at design level.
- [x] Difficulty curve shows sawtooth ramps, relief levels after hard ramps, and a new-element cadence (`§1`, `§2`).
- [x] No level requires a paid hint or purchase; hints are free and unlimited (`mechanics.md` §7).
- [x] Relax rooms have no Rift, no out-of-bounds drop and no possible Rewind (`LVL-02-04`, `LVL-03-04`, `LVL-04-04`).
- [ ] Every level's target duration is validated in playtest within tolerance — **HOLD** (`TC-CONT-006`, Round 2).
- [ ] All content units checked for solvability, soft locks and broken data — spec checks pass at package validation; runtime solver/replay **HOLD** (`TC-CONT-002/003`, `VAL-SIM-07`).

**Compliance note:** All 32 rooms are handcrafted; no procedural generation or AI opponent exists. Room data is deterministic, ID-stable and validator-driven. Every room's solution works without payment, chance, sound-only cues or colour-only cues. Canonical solutions and timing values are design specifications pending prototype and build verification, not claimed test results.

