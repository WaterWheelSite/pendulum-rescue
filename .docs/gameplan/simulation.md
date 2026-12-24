# Simulation and Systems — Pendulum Rescue: The Clock That Forgot Time

Owner module: Simulation and systems. This file owns the deterministic entity/state model, units, update order, invariants, tuning parameters, save continuation and validation scenarios. Player-facing meanings of the actions are owned by `mechanics.md`; this file is the exact executable specification. Where prose in `mechanics.md` and this file could be read differently, this file's formulas/order are authoritative for implementation and `mechanics.md` must be corrected.

All constants are `ASM` starting values unless measured; IDs `PARAM-001..018` are registered in `registers/id-registry.md`.

## 1. System boundary and fidelity

- **Player-facing question the system answers:** *"When I push, catch or pin a pendulum now, what happens to every connected swing, mechanism and time layer over the next few seconds?"*
- **Fidelity chosen:** exact deterministic **isochronous** pendulum kinematics on a 2D gameplay plane, with discrete amplitude bands (`k=1..3`) and integer mechanism counters. Not a physical rigid-body simulation; air drag, pivot friction, arm elasticity, collision impulses and energy conservation are deliberately **not** modelled.
- **Boundary:** `RoomSimulation` owns pendulums, Tempo Posts, Kickers, Drive Drums, Harmony Links, mechanisms (gates, lifts, bridges), Chronal fields, state objects, creatures/rescue flags, Echo Blossoms, Pendo kinematic state, Anchor Lanterns, rifts, exit and goal state. It does **not** own rendering, input device polling, audio, UI layout, save files (it produces/consumes snapshots), story flags outside the room or platform services.
- **Scale:** at most 4 normal + 2 Chronal pendulums, 3 Kickers, 3 Drive Drums, 2 Harmony gates, 2 lifts, 1 bridge, 6 state objects, 3 creatures, 3 Echo Blossoms, 2 Anchors, 2 rifts and 1 exit per room; ≤ 40 dynamic domain entities (room validator rejects more).

## 2. Entities, state variables and units

Units: positions and distances in **tiles** (1 tile = 1 Unity unit); time in **game-seconds**; `φ` dimensionless in `[0,1)`; `T` in seconds; `dx` in tiles. Angles are never needed by logic (presentation derives arc drawing from `φ` and `k`).

| Entity | Fields | Domain / invariants |
|---|---|---|
| `Pendulum` | `uid`, `kind ∈ {NORMAL, CHRONAL}`, `post=(x,y)`, `T ∈ {2.0,3.0,4.0}`, `φ ∈ [0,1)`, `k ∈ {1,2,3}`, `mode ∈ {STOPPED,SWINGING,PINNED}`, `cooldown ∈ [0,0.25]`, `field_uid?` (Chronal only) | `φ` strictly in `[0,1)`; `dx = k·sin(2πφ)`; `vx_sign = cos(2πφ)` (with zero tie-break below); STOPPED/PINNED emit no crossings and do not trigger Kickers/Drums; CHRONAL always has `field_uid`. |
| `HarmonyLink` | `uid`, `pend_uids[2..4]`, `required_pulses ∈ {1,2,3}`, `mode ∈ {LATCH,STEP}`, `target_mech_uid`, `max_steps`, `phrase_pulses`, `latched`, `pending{t_uid}` | All `pend_uids` exist and are distinct; pending list holds at most one unexpired crossing per pendulum; `phrase_pulses ∈ [0,required_pulses]`. |
| `Kicker` | `uid`, `source_uid`, `side ∈ {LEFT,RIGHT}`, `reach_required`, `target_uid?`, `target_mech_uid?`, `pulse_dir ∈ {LEFT,RIGHT}`, `effect ∈ {NUDGE,LATCH}`, `armed` | Source/target exist and differ; `reach_required ∈ [0.5,3.0]`; `armed` resets with hysteresis; at most one fire per tick per kicker. |
| `DriveDrum` | `uid`, `source_uid`, `side ∈ {LEFT,RIGHT}`, `reach_required`, `teeth ∈ {0,1,2,3}`, `target_mech_uid`, `armed` | Same contact rules as Kicker; at 3 teeth emits exactly one mechanism step and sets `teeth=0`. |
| `Mechanism` | `uid`, `type ∈ {GATE,LIFT,BRIDGE,CLOCK_HAND,GIANT_HEART}`, `steps_done`, `max_steps`, `latched`, `solid_segments[]`/`tier` | `steps_done` non-decreasing until reset/undo; `steps_done ∈ [0,max_steps]`; gate `latched` stays true; bridge segments stay extended; lift tier held on phrase interruption. |
| `Field` | `uid`, `controller_uid`, `state ∈ {PAST,FUTURE}`, `desired ∈ {PAST,FUTURE,NONE}`, `seam_active`, `seam_remaining ∈ [0,0.30]`, `pinned` | Exactly one Chronal controller; polarity derives from bob side; state changes only when seam expires; `pinned=true` implies `seam_active=false`. |
| `StateObject` | `uid`, `field_uid`, `active_state ∈ {PAST,FUTURE,BOTH}`, `shape` (AABB list), `kind` (platform/stair/ladder/plank/gear) | Solid iff `active_state==BOTH` or `state==active_state`; ghost objects have no collision/triggers. |
| `Creature` | `uid`, `field_uid`, `rescue_state ∈ {PAST,FUTURE}`, `pos`, `rescued`, `hold_t ∈ [0,0.50]`, `required_for_goal` | Once rescued, stays rescued until Reset/Rewind/Undo; hold resets to 0 when Pendo leaves 1.25 tiles or state differs. |
| `Blossom` | `uid`, `pos`, `collected`, `field_uid?` | Collected once; no collision; can be rolled back by Undo/Rewind. |
| `Anchor` | `uid`, `pos`, `active`, `checkpoint_snapshot?` | Last activated anchor wins; entrance anchor always exists. |
| `Rift` | `uid`, `rect` | Overlap triggers Rewind; no solid collision. |
| `Exit` | `uid`, `pos`, `trigger_rect`, `ready`, `complete` | `ready = all required goals satisfied` recomputed each tick before goal check; `complete` latches once. |
| `Player` | `pos (x,y)`, `vel (vx,vy)`, `grounded`, `facing ∈ {-1,+1}`, `box (0.8×1.1 tiles)`, `last_safe_pos?`, `rescue_hold{uid,t}` | Kinematic; never ends a tick overlapping a solid; `last_safe_pos` is grounded, solid-free in **both** field states and outside rifts. |
| `RoomState` | `tick`, `room_mode ∈ {LOADING,PLAYING,HINT,STORY,PAUSED,REWINDING,COMPLETE,UNLOADING}`, `anchors` | Domain mode only; presentation state mirrors it. `tick` is integer game ticks since room start; deterministic. |

## 3. Inputs, outputs, constraints and invariants

**Inputs per tick:** ordered `PlayerCommand` list (at most one per tick in normal play): `{seq, type: NUDGE_LEFT|NUDGE_RIGHT|TIME_LOCK|MOVE_AXIS|JUMP, ...}` for player verbs, plus move/jump intents. UI/menu commands never enter the domain. `MoveAxis` is `-1/0/+1`; `Jump` is a pressed flag (edge-resolved by input layer with 0.12 s buffer and 0.10 s coyote).

**Outputs per tick:** new immutable `RoomState` plus ordered `DomainEvent` list: `NudgeOutcome{pend_uid, outcome, k, dir}`, `Wake`, `Catch`, `Pump`, `Brake`, `Reverse`, `Maxed`, `Pinned`, `Unpinned`, `CenterCross{pend_uid, dir, tick}`, `HarmonyPulse{link_uid, pulse_index}`, `PhraseComplete{link_uid, mech_uid, step}`, `DrumTooth{drum_uid, teeth}`, `DrumRelease{drum_uid}`, `KickerFire{kicker_uid}`, `MechanismStep{mech_uid, steps_done}`, `FieldSeamStarted{field_uid, to}`, `FieldSwitched{field_uid, state}`, `SafePushOut{from,to}`, `RescueProgress{creature_uid, t}`, `Rescued{creature_uid}`, `BlossomCollected{blossom_uid}`, `AnchorActivated{anchor_uid}`, `RewindReason{kind}`, `GoalProgress{goal_id, satisfied}`, `RoomCompleted`.

**Constraints / invariants (checked in tests after every tick):**
1. `0 ≤ φ < 1`; `k ∈ {1,2,3}`; `cooldown ∈ [0,0.25]`; `teeth ∈ {0,1,2,3}`; `steps_done ∈ [0,max_steps]`.
2. A STOPPED/PINNED pendulum has no Kicker/DriveDrum contact and emits no `CenterCross`.
3. Player AABB never overlaps a solid at tick end; if an overlap would occur, exactly one of SafePushOut or Rewind is emitted.
4. `Field.state` changes only when `seam_remaining` reaches 0 (or room reset/restore).
5. `Mechanism.steps_done`, `Field.state` and `Player` snapshots are fully restored by Undo/Rewind to the exact pre-command/checkpoint digest.
6. `Complete` latches at most once; after `Complete`, ticks produce no gameplay state changes.
7. No random calls and no wall-clock reads occur inside the domain.
8. For a fixed room data + initial snapshot + ordered command stream, the tick-by-tick event list and state digest are identical on every run and device.

**Resource flows / bottlenecks / feedback loops:** there is no economy or resource conversion. The only "flow" is abstract swing reach (`k`): pumping raises reach, which enables drum/kicker contacts, which step mechanisms, which may expose posts or exits. Caps (`k ≤ 3`, 3 teeth reset, phrase reset, mechanism `max_steps`) bound every loop, so no runaway growth, negative balance or dead state exists. Bottlenecks are authored (one timed catch, one pin, one phrase), not simulated scarcity.

**Agent decision rules:** `N/A — no autonomous agents or AI; all behaviours are authored rules.`

## 4. Exact formulas and sub-models

### 4.1 Phase and horizontal offset

- Advance for `SWINGING` and not pinned: `φ ← (φ + DT / T) mod 1`, `DT = 1/60`.
- `dx(φ,k) = k · sin(2πφ)`; `vsign(φ) = +1` if `cos(2πφ) > 0`, `−1` if `< 0`. If `|cos(2πφ)| ≤ 1e-9`: at `φ≈0.25` use `−1` (next motion after right extreme is left); at `φ≈0.75` use `+1` (next motion after left extreme is right); otherwise `+1`.
- Centre crossing happens in a phase advance when the interval `(φ_prev, φ_new]` contains `0.0` (wrap) or `0.5`: crossing at `φ=0.0` has `dir=+1` (left→right); at `φ=0.5` has `dir=−1` (right→left). Since `DT/T ≤ 1/120 < 0.5`, at most one crossing per tick. Crossing timestamp is the tick index `t = tick·DT` (integer-tick precision; all matching uses tick indices).
- Turnaround membership uses pre-advance/post-advance `φ` at command time: `RIGHT_TURN` iff `0.15 ≤ φ ≤ 0.35`; `LEFT_TURN` iff `0.65 ≤ φ ≤ 0.85`. Catch inward direction: in `RIGHT_TURN` inward=`LEFT`; in `LEFT_TURN` inward=`RIGHT`.
- **Catch implementation:** set `φ` to `0.25` (right extreme) for a LEFT catch in `RIGHT_TURN`, or `0.75` (left extreme) for a RIGHT catch in `LEFT_TURN`; `k` unchanged; `cooldown=0.25`. The bob is at the same extreme and moves inward as phase advances next tick; no crossing is emitted by the catch itself. Next centre crossing is 0.25·T later (15, 30 or 45 ticks at 60 Hz for T=2/3/4 s).

### 4.2 Nudge resolver (`ResolveNudge(state, pend_uid, dir, source)` )

Inputs: `dir ∈ {-1,+1}`, `source ∈ {PLAYER, KICKER}`. Returns outcome enum and mutates pendulum. Order:

1. If `mode == PINNED`: return `IGNORED_PINNED` (no change, no cooldown).
2. If `source == PLAYER` and `cooldown > 0`: return `IGNORED_COOLDOWN` (no change).
3. If `mode == STOPPED`: set `mode=SWINGING`, `k=1`, `φ = 0.0` if `dir=+1` else `0.5`, `cooldown=0.25`; emit `CenterCross(dir)` at current tick because the bob starts at centre; return `WAKE`.
4. If (`RIGHT_TURN` and `dir == -1`) or (`LEFT_TURN` and `dir == +1`): set `φ=0.25` or `0.75` respectively; `cooldown=0.25`; return `CATCH`.
5. Let `s = vsign(φ)`. If `s == dir`: if `k < 3` then `k ← k+1`, set `cooldown=0.25`, return `PUMP`; else set `cooldown=0.25`, return `MAXED` (no state change except cooldown).
6. Else (`s != dir`): if `k > 1` then `k ← k−1`, set `cooldown=0.25`, return `BRAKE`; else set `φ ← (0.5 − φ) mod 1`, set `cooldown=0.25`, return `REVERSE`.

Notes: Kicker pulses do **not** check player cooldown at step 2 (`cooldown` still applies to player presses after either source because step 5/6 sets it); a Kicker targeting a pendulum that just received a player nudge is resolved against the updated state. `MAXED` still consumes the player press and sets cooldown to avoid confusion. Unknown/invalid `pend_uid` is a data-validation error, not a runtime no-op.

### 4.3 Harmony link evaluation

State per link: `pending[pend_uid] = (t_tick, dir)` or empty; `phrase_pulses=0`; `latched=false`.

For each tick, collect crossing events emitted by steps 4.1/4.2 (phase advance and WAKE in the same tick, in deterministic order: phase-advance crossings by pendulum UID, then wake crossings by execution order). For links in ascending `uid`:
1. For each collected crossing whose `pend_uid ∈ pend_uids`, keep only the **latest** crossing per pendulum in `pending` (a pendulum cannot cross twice within W=12 ticks at T≥2 s; W in ticks = `round(0.20·60)=12`).
2. Drop any pending entry whose `tick < current_tick − 12` (older than W); expired entries are discarded silently.
3. If every linked pendulum has a pending entry and `max(t) − min(t) ≤ 12` ticks: emit `HarmonyPulse`, clear all `pending` entries, `phrase_pulses += 1`.
   - If `phrase_pulses == required_pulses`: in `LATCH` mode set `latched=true` and emit `MechanismStep(steps_done=max)`; in `STEP` mode if `steps_done < max_steps` increment `steps_done` by 1; then `phrase_pulses=0`. If already at `max_steps`, just reset `phrase_pulses=0` (no overflow).
4. Pinning a pendulum clears its `pending` entry; it does not clear `phrase_pulses`. Unpinning adds nothing by itself; its next crossing is picked up normally.
5. **Lane preview (derived, pure function, no state):** for a pendulum in a turnaround window, compute `preview_cross_tick = current_tick + 0.25·T/D T` (integer `15/30/45` for T=2/3/4) and simulate matching against the other **currently beating** linked pendulums (mode `SWINGING`, not pinned). Stopped or pinned linked pendulums show an empty lane ("—") and are excluded from the preview check. The UI shows a ghost marker at that tick and `SYNC=true` iff at least one other linked pendulum is currently beating and adding this preview crossing would satisfy the matching condition in step 3 against those beating pendulums' next crossings at or after `current_tick` (computed arithmetically without stepping). When all linked pendulums are already beating, this is exactly the full-link match condition. Preview never mutates state.

### 4.4 Kickers, Drive Drums, mechanisms

- **Contact zones:** for side `LEFT`, signed offset `sdx = −dx`; for `RIGHT`, `sdx = dx`. A contact is inside when `sdx ≥ reach_required − HYST/2`? Use clean hysteresis: fire/advance on rising edge when `sdx ≥ reach_required` and `armed=true`; set `armed=false`; re-arm when `sdx < reach_required − 0.10` (`HYST=0.10`). Since `dx` is continuous, each half-swing has exactly one rising edge, so at most one fire/contact per half-swing. Pinned/STOPPED pendulums are skipped and cannot re-arm/fire; if a pendulum is pinned mid-zone and later unpinned, `armed` stays false until it leaves the zone, preventing duplicate contact.
- **Kicker order:** process Kickers in ascending `uid` within a tick, up to **4 hops** total chain depth. For `effect=NUDGE`, call `ResolveNudge(target, pulse_dir, KICKER)` and record `chain_depth = source_depth+1`; if a target would receive two Kicker pulses in one tick, only the lowest-source-uid pulse is applied; other Kickers targeting the same pendulum are skipped this tick (armed stays true only if they did not reach the rising edge? They did reach; to avoid retry loops, mark them fired/skipped with `armed=false`). If `effect=LATCH`, emit one mechanism step to `target_mech_uid` (once per rising edge). Wake crossings generated by Kicker-induced WAKE join the tick's crossing list for step 4.3 (processed later in step (f), links ascending uid).
- **Drive Drum order:** after Kickers, process drums in ascending `uid` using post-Kicker `dx`. On a rising edge: increment `teeth` by 1 and emit `DrumTooth(teeth)`; if `teeth` reaches **3**, immediately emit `DrumRelease`, apply one `MechanismStep` to the target and reset `teeth=0`; set `armed=false`. Thus three valid contacts release exactly one step. Drum steps are applied immediately in drum uid order. If the target mechanism is already at `max_steps`/latched, the step is a no-op with `DrumRelease` visual still shown (no overflow).
- **Mechanism effects:**
  - `GATE`: `steps_done=max_steps` and `latched=true`; collision removed at the tick the final step lands; animation plays over `ANM-GP-012` (visual only).
  - `BRIDGE`: each step extends the next segment in data order; segment collider exists from the tick the step lands.
  - `LIFT`: `tier = steps_done`; presentation moves over `ANM-GP-011` (visual duration 0.6 s). **Logical carry:** if Pendo is grounded on a lift when a step lands, Pendo's y is moved by the tier delta immediately (kinematic carry) so he is never left inside the lift; if the move would put him inside another solid, resolve with last_safe_pos or Rewind.
  - `CLOCK_HAND` / `GIANT_HEART`: step counters drive hand quarter/awake state and exit/goal readiness; no collider movement.

### 4.5 Chronal fields, seams, Time Lock and safe position

For each field in ascending `uid` (exactly one controller pendulum):
1. If controller `mode == PINNED`: `pinned=true`, `seam_active=false`, `seam_remaining=0`, `desired=NONE`, state unchanged. Pin toggle (player command) is allowed only if `controller.mode==SWINGING`, `seam_active==false`, and `|dx| ≥ 0.15` tiles (phase guard `SEAM_PHASE_GUARD=0.15` tiles). Toggle sets `mode=PINNED` or back to `SWINGING` with same `φ`, `k`; sets cooldown=0.25.
2. Compute `side_desired`: if `dx < −0.15` → `PAST`; if `dx > +0.15` → `FUTURE`; else `NONE` (guard band). If `pinned`: skip.
3. If `side_desired == NONE` or `side_desired == field.state`: cancel seam (`seam_active=false`, `seam_remaining=0`, `desired=NONE`), state unchanged.
4. Else (`side_desired != state`): if `!seam_active`: start seam (`seam_active=true`, `desired=side_desired`, `seam_remaining=0.30`), emit `FieldSeamStarted`. Decrement `seam_remaining` by `DT` at the **end** of the same tick (so total duration is 18 ticks); when `seam_remaining ≤ 0`: set `state=desired`, `seam_active=false`, `seam_remaining=0`, emit `FieldSwitched`. If during the seam the bob returns to the old side (`side_desired == state` or `NONE`), cancel the seam per step 3 (hysteresis/guard prevents flicker at centre).
5. **last_safe_pos:** after player movement each tick, if Pendo is grounded, not overlapping any solid in the **union** of solids from all field states (PAST ∪ FUTURE ∪ BOTH, including mechanism solids), not overlapping any Rift, and inside room bounds → `last_safe_pos = Pendo.position`. (This is a "safe in both worlds" position; it can lag behind when Pendo stands on a Past-only bridge, so a switch while on a Past-only bridge intentionally returns him to the last safe ground.)
6. **Overlap resolution:** after all mechanism/field changes in a tick, if Pendo's AABB overlaps any currently active solid: if `last_safe_pos` exists, set Pendo position to it, zero velocity, emit `SafePushOut`; else trigger Rewind (emit `RewindReason{NO_SAFE_POS}`). If Pendo is grounded on a moving lift, lift carry applies first; then overlap resolution.
7. **State objects:** active collision set after fields update = solids whose `active_state==BOTH` or equals their field's current `state`; gates open if latched; extended bridge segments; all other solids from room data.

### 4.6 Pendo kinematic controller

- Inputs: `move_axis ∈ {-1,0,+1}` and `jump_pressed` (edge, buffered 0.12 s). Constants: walk speed 5.5 tiles/s, ground accel to speed in ≤ 0.12 s (use instant target velocity for simplicity), gravity 32 tiles/s², jump apex 2.6 tiles → initial jump velocity `v0 = sqrt(2·g·h) = sqrt(2·32·2.6) ≈ 12.90 tiles/s`, coyote 0.10 s (6 ticks), buffer 0.12 s (7 ticks). No variable jump height; release does not cut the jump.
- Integration per tick: horizontal move `dx_p = move_axis · 5.5 · DT`; vertical `vy ← vy − 32·DT`; `y ← y + vy·DT`; resolve against axis-aligned solids in X then Y order (move X, clamp on hit; move Y, clamp on hit and set `grounded` when landing). Grounded resets coyote and clears vertical velocity. This is a simple deterministic kinematic sweep at 60 Hz; no Rigidbody2D forces or contacts are used for the player.
- **Safe push-out** (§4.5.6) runs after solids update; Rewind triggers if Pendo falls below `bounds.y_min − 2` or overlaps a Rift trigger. Rewind restores checkpoint snapshot and Pendo to that snapshot's anchor position; Pendo is not placed at `last_safe_pos` for rewinds.

### 4.7 Rewind

On a rewind trigger: set `room_mode=REWINDING`, record reason, restore the full checkpoint snapshot (the one captured at last activated Anchor, or initial snapshot), set Pendo at that snapshot position, zero velocity, emit `RewindStarted`; presentation plays 0.5 s swirl then 0.3 s settle; after 0.8 s game-time (`48` ticks? presentation-driven pause), set `room_mode=PLAYING`, emit `RewindFinished`. Domain keeps ticking the rewind timer independently of player input; input during REWINDING is ignored. Goal check does not run on the rewind tick; a room already `Complete` can never be rewound.

## 5. Update order per fixed tick (authoritative)

Called only when `room_mode == PLAYING`. `DT = 1/60 s`, `tick` increments by 1 at the start of the domain step (the tick index used for event timestamps is the new tick count).

1. **Advance pendulums (ascending uid):** for every pendulum, decrement `cooldown` toward 0 by `DT` (for all modes, including PINNED and STOPPED, so a pause in pin never leaves a stale cooldown); for each `SWINGING` and unpinned pendulum, record `φ_prev`, advance `φ`, detect centre crossings and append `CenterCross` events to `tick_crossings` (phase-advance crossings in UID order). Seam timers are handled with fields in step 7, after player commands and mechanism updates.
2. **Apply queued move/jump intents** to Pendo kinematic controller against the **previous tick's** active solids (player motion for this tick; field/mechanism changes later will apply overlap resolution).
3. **Apply player commands in sequence order:**
   - For `NUDGE_LEFT/RIGHT`: find nearest Tempo Post in range (if none → ignored); take a pre-command undo snapshot **only if** the command is accepted (wake/pump/brake/reverse/catch/maxed; not if ignored due to cooldown/pinned/out-of-range). Apply `ResolveNudge`; append wake crossings to `tick_crossings` after phase-advance crossings.
   - For `TIME_LOCK`: validate post/Chronal/seam/guard; if accepted take pre-command undo snapshot, toggle pin/unpin, emit outcome.
   - If the queue contains both movement and nudge in the same tick (possible only via scripted tests), process movement first as step 2 and commands here.
4. **Resolve Kickers (ascending uid, max 4 hops):** evaluate contact rising edges on current states; apply Nudge/LATCH effects; WAKE crossings append to `tick_crossings`; mark fired/skipped armed states. Because effects mutate target pendulums, a later-uid Kicker can see the new state in the same tick; a lower-uid Kicker already fired cannot re-fire until re-armed.
5. **Resolve Drive Drums (ascending uid):** evaluate rising edges; advance teeth/release; apply mechanism steps in uid order. Collect `MechanismStep` events.
6. **Resolve Harmony Links (ascending uid):** feed `tick_crossings` (from steps 1, 3, 4) into link matching (§4.3); emit pulses, apply LATCH/STEP mechanism steps in link uid order. (Kicker/Drum steps were already applied; links use current mechanism state for max-step caps.)
7. **Apply mechanisms:** commit gate/bridge/lift/clock/giant outputs gathered in steps 4–6 (already applied logically in order; this step finalizes collision sets, lift carry and completion flags), then **resolve chronal fields/seams** (§4.5) in field uid order, then **resolve player overlap** (§4.5.6) against the new active solids. If a Rewind is triggered here, jump to step 12 with rewind handling (skip steps 8–11 except event flush).
8. **Anchors / rescue / blossoms:** check anchor overlap (activate + capture checkpoint snapshot and suspend-save request); update creature hold timers and rescues (in uid order); collect Echo Blossoms on overlap (uid order). These can change goal flags.
9. **Update `last_safe_pos`** if Pendo is safe in both-state union (after step 7 resolves overlaps and step 8 doesn't move Pendo).
10. **Recompute `Exit.ready`** from required goals. If `Exit.ready` and Pendo overlaps the exit trigger → set `Complete` (latch, emit `RoomCompleted`) unless a rewind trigger occurred this tick (then Rewind wins). If `Complete`, skip further domain changes and flush events.
11. **Save requests:** emit save request on Anchor activation or `RoomCompleted`; presentation/save layer debounces file writes to ≤ 1 per 500 ms, except Complete writes immediately.
12. **Flush ordered events** to presentation/audio/analytics-none; if rewind triggered, start `REWINDING` and ignore input until finished.

**Why this order:** player intent beats autonomous sources in the same tick; Kickers/Drums/Links use ascending stable IDs so outcomes never depend on hash-map iteration; links see all crossing events from the tick; collisions and fields resolve before goal checks, so the player can never complete a room while crushed or rewound. Ties in any same-tick list resolve by ascending `uid` (strings compared ordinal), never by scene hierarchy or dictionary order.

## 6. Tuning parameters and calibration

| Param ID | Value (ASM unless measured) | Owner file | Calibration method |
|---|---|---|---|
| `PARAM-001` | Simulation tick `60 Hz`, `DT = 1/60 s` | this file | Verify with EditMode step counts and replay digests (`TC-SIM-003`). |
| `PARAM-002` | Pendulum periods `T = 2.0 / 3.0 / 4.0 s` | this file, room data | Beat-lane readability in Gate 4; adjust data values only with `DEC`. |
| `PARAM-003` | Amplitude bands `k=1..3`, reach `1/2/3` tiles | this file | Reach trigger tests `TC-CORE-003`; level playtest. |
| `PARAM-004` | Turnaround window `±0.10` phase around 0.25/0.75 | this file | Gate 4 catch success rate; widen if comprehension is high but execution low. |
| `PARAM-005` | Nudge cooldown `0.25 s` (15 ticks) | this file | Rapid-press test `TC-CORE-015`; feel review. |
| `PARAM-006` | Tempo Post range `1.25` tiles horizontal, `1.0` vertical | this file | Range-edge tests; level layouts. |
| `PARAM-007` | Harmony tolerance `W = 0.20 s` (12 ticks) | this file | Prototype sync success; adjust only with `DEC`; lanes show W visually. |
| `PARAM-008` | Seam `0.30 s` (18 ticks); phase guard `0.15` tiles | this file | State-edge tests; player readability of state badges. |
| `PARAM-009` | Drive Drum teeth `3`; contact hysteresis `0.10` tiles | this file | Drum edge tests; playtest pacing. |
| `PARAM-010` | Kicker max chain hops `4`; one pulse per source half-swing | this file | Chain fixture `VAL-SIM-05`. |
| `PARAM-011` | Rescue hold `0.50 s` (30 ticks); radius `1.25` tiles | this file | Rescue replay tests; feel. |
| `PARAM-012` | Walk `5.5` tiles/s, jump apex `2.6` tiles, gravity `32` tiles/s², coyote `0.10 s`, buffer `0.12 s` | this file | Movement feel test `TC-CORE-001`; tune before content freeze. |
| `PARAM-013` | Undo snapshot cap `256` per room | this file | Memory test; no player-facing limit. |
| `PARAM-014` | Rewind duration `0.5 s` swirl + `0.3 s` settle (target control < 1.0 s) | this file | `TC-PERF-003` and `TC-CORE-011`. |
| `PARAM-015` | Exit trigger `1.5×1.5` tiles; Anchor radius `1.25` tiles; Blossom radius `1.0` tile | this file | Room replay/QA. |
| `PARAM-016` | Sync Lanes marker travel speed `120 px/s` at 1080p; next 2 markers shown per lane | `screens-and-ui.md` | Readability test; preview lead time ≥ 1 full beat. |
| `PARAM-017` | Room load budget `2.0 s`; rewrite-to-playable budget `1.0 s` | `technical-plan.md` | Hardware tests `TC-PERF-002/003`. |
| `PARAM-018` | Game speed options `0.75×`, `1.0×` (domain still steps at 60 Hz game-time; caller accumulates real time × speed) | this file | Timing accessibility test; replay determinism unaffected. |

## 7. Save/load and simulation continuation

- **Snapshots:** a `RoomSnapshot` contains `schema_version`, `room_id`, `tick`, `rng=null`, all pendulum fields (`uid, mode, φ as fixed-point 1e-9, k, cooldown_ticks, field_uid`), all field fields (`state, desired, seam_active, seam_remaining_ticks, pinned`), all mechanism states, all creature rescue/hold flags, collected blossoms, anchors (`active` list), player (`pos, vel, grounded, facing, last_safe_pos, anchor_uid`), `goal_flags`, `exit_ready`, `complete`. Presentation/VFX/audio state is **not** saved; it is rebuilt from snapshot (transient audio stops on resume, room ambience restarts).
- **Checkpoint snapshot** captured at room start and on every Anchor activation. **Undo snapshots** are captured before accepted player commands (in memory, not saved to disk except as part of suspend). **Suspend snapshot:** on pause, quit or app background, the save layer writes both (a) the current pre-quit state at the paused tick (for exact resume) and (b) the latest checkpoint snapshot (so Rewind after resume still returns to the Anchor). On Continue, resume from (a) at the same tick; if no valid suspend snapshot exists, start the room at its entrance. A completed room never resumes mid-room; its progress is committed.
- **Resume determinism:** loading a suspend snapshot and replaying the same subsequent command stream must yield the same state digest at every checkpoint tick as an uninterrupted run (`TC-SIM-005`). Pending harmony crossings are included in the snapshot (absolute tick timestamps), so a split match after resume behaves identically.
- **Interruption:** app kill mid-room → last checkpoint snapshot + completed-room progress are on disk; Continue resumes at last activated Anchor (not mid-air). Pausing/Hint/Story freeze domain ticks; focus loss auto-pauses. No offline progress, timers, daily resets or clock-dependent logic exists, so wall-clock changes have zero effect (§8).
- **Migration:** snapshot `schema_version` integer (v1 at launch); migration functions transform older snapshots to current; unknown/invalid snapshot → discard mid-room snapshot, keep completed-room progress, show friendly notice; no data loss of completed rooms.

## 8. Validation scenarios

| Scenario ID | Setup | Expected result / range | Failure signal |
|---|---|---|---|
| `VAL-SIM-01` Nudge matrix | Parameterise all modes, `k=1..3`, `φ` at 0.00, 0.10, 0.15, 0.25, 0.35, 0.50, 0.65, 0.75, 0.85, 0.90, dirs L/R, cooldown 0 vs 0.1 vs 0.25, pinned/stopped. | Outcome matches §4.2 table for 100 % cases; `k` stays in 1–3; reverse maps φ correctly; catch sets exact 0.25/0.75; next crossing tick is exactly 15/30/45 ticks later. | Any mismatch, out-of-range k, wrong crossing tick, or accepted press during cooldown/pin. |
| `VAL-SIM-02` Harmony matching | Fixtures: 2 and 3 pendulums, same period with phase offsets 0, 0.10, 0.20, 0.21; T=2 & T=4 aligned/offset; pin mid-phrase; expire pending. | Pulses emitted iff `max(t)−min(t) ≤ 12` ticks; offset 0.20 s (12 ticks) passes, 0.21 s (13 ticks) fails; latch/step counts exact; pin does not reset phrase; unpin resumes cleanly. | Pulse at 13 ticks, missed pulse at 12 ticks, phrase overflow, pending leak. |
| `VAL-SIM-03` Catch phase anchor | Catch at each turnaround window boundary at T=2/3/4 s; verify next crossing and preview `SYNC` equals actual match. | Next crossing at +15/+30/+45 ticks (or first tick after), preview SYNC equals actual match in 100 % cases; bob stays at same extreme (no teleport). | Mismatch between preview and actual; wrong next crossing time. |
| `VAL-SIM-04` Seam/safe-position fuzz | 2,000 deterministic pseudo-random (fixed test seed only, outside runtime) cases: Pendo positions on Past-only/Future-only/both/shared solids near a switching field; mechanisms moving lifts/bridges; rifts. | No tick ends with Pendo overlapping a solid; every unsafe switch emits exactly one SafePushOut or Rewind; no crash, NaN, infinite loop or state with no reachable reset. | Overlap at tick end, zero or double resolution, NaN, crash, soft-lock. |
| `VAL-SIM-05` Kicker/drum chains | 1–4 hop fixtures, two Kickers targeting one pendulum same tick, source pinned mid-zone/unpinned, drum threshold edges with hysteresis, max-steps caps. | At most one fire per source per half-swing; lower-uid pulse wins tie; hops > 4 dropped; drum teeth 0→1→2→3→release 0; no step beyond max; same result every run. | Double fire, wrong tie-break, overflow, order-dependent result. |
| `VAL-SIM-06` Repeatability & resume | 100 runs of a 10-room scripted command stream on ≥ 2 device classes; one run with pause/resume at 10 random ticks via suspend snapshot. | Identical state digest at every 1 s checkpoint and at room end across all 100 runs and both devices; resumed run digest identical to uninterrupted run. | Any digest mismatch or divergence after resume. |
| `VAL-SIM-07` Sample-room replay | Replay the 8 fully specified sample rooms (and later all 32) from initial snapshot with canonical solutions. | Each reaches `Complete` with expected mechanism/rescue states, no rewind, no overlap, within ±1 tick of predicted crossing times where specified. | Room not completable, unexpected rewind, hint mismatch or stuck state. |

**Validation evidence status:** all scenarios are **specified**; execution is `HOLD` until the Unity project and test harness exist (`OQ-005`). The package validator checks structural/spec consistency only and does not claim runtime validation.

## 9. Acceptance criteria

- [x] System boundary, entities, state and units are defined (§1, §2).
- [x] Time model and update order are explicit; determinism needs are stated (§5, §3 invariants).
- [x] Every input, output, constraint and invariant is recorded (§3, §4).
- [x] Failure behaviour (no safe position, invalid data, rewind, pause/resume) is specified (§4.5–§4.7, §7).
- [x] Tuning parameters have starting values and calibration plans (§6).
- [x] Save/load and continuation work across interruption are specified (§7).
- [x] Validation scenarios exist with expected ranges and failure signals (§8); simulator run counts follow the preset — no economy/ad simulator is required because neither exists (`N/A — no economy or ads`).
- [ ] Runtime verification of scenarios: **HOLD** until build and tests run.

**Compliance note:** this file defines a bounded, deterministic, integer/analytic model with no hidden agents, no randomness, no resource economy and no external services. All constants are labelled `ASM` with validation plans; no runtime result is claimed.
