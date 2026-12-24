#!/usr/bin/env python3
"""Build test-notes.md (97 actual test cases + playtest/gate protocol) for Pendulum Rescue."""
from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
PC = "Windows PC"
TESTS = []

def T(tc, reqs, entities, area, pre, steps, expected, typ="manual", prio="P1", plat=PC):
    TESTS.append({"tc": tc, "reqs": reqs, "entities": entities, "area": area, "pre": pre, "steps": steps,
                  "expected": expected, "type": typ, "prio": prio, "plat": plat})

# ---------------- CORE (17) ----------------
T("TC-CORE-001", ["REQ-002"], ["MECH-001", "CTRL-01", "CTRL-02", "ANM-CHAR-002", "ANM-CHAR-003", "ANM-CHAR-004", "ANM-CHAR-005"], "Movement & jump feel",
  "Greybox test room with flat ground, 1-tile and 2-tile ledges, 6-tile gap, debug telemetry overlay.",
  ["Measure steady walk across a 10-tile strip (10 runs).", "Measure jump apex at standstill and running (10 runs each).", "Run off a ledge and press Jump within 0.10 s (coyote) and buffered Jump 0.12 s before landing.", "Record frame timing from Jump/Nudge input to first visual/sound response (20 inputs)."],
  "Walk 5.5 tiles/s ±10%; jump apex 2.6 tiles ±0.1; coyote and buffer succeed as specified; no 1-tile jump requires pixel precision; feedback begins ≤100 ms in 20/20; no double jump; jump into 6-tile gap fails as intended.", "both", "P0")
T("TC-CORE-002", ["REQ-003"], ["MECH-002", "CTRL-03", "CTRL-04", "ANM-GP-003", "ANM-GP-004", "ANM-GP-005", "ANM-GP-006", "SFX-GP-001", "SFX-GP-002", "SFX-GP-003", "SFX-GP-004", "SFX-GP-005"], "Nudge rules",
  "Test pendulum at a Tempo Post with debug phase/k readout; fixtures for each phase boundary.",
  ["From STOPPED press Nudge Right then reload and press Nudge Left: verify wake direction/phase.", "At k=1/2/3 press with motion until cap: verify pump/max labels and k.", "At k=3/2 press against motion: verify brake k-1; at k=1 press against motion: verify reverse and direction.", "In RIGHT_TURN press Left and in LEFT_TURN press Right: verify catch, φ=0.25/0.75, no teleport, next crossing 0.25T later.", "In RIGHT_TURN press Right (outward): verify it follows pump/brake/reverse by velocity sign, not catch.", "Press twice within 0.25 s and press while pinned: verify ignored feedback and no queued second nudge."],
  "All outcomes match mechanics.md §3.2 exactly; latency ≤100 ms; labels WAKE/PUMP +1/BRAKE -1/REVERSE/CATCH/MAX shown; k stays 1–3; cooldown/pin presses are ignored with SFX-GP-025/appropriate cue; none queue.", "both", "P0")
T("TC-CORE-003", ["REQ-004"], ["MECH-003", "OBJ-001", "OBJ-005", "OBJ-009", "ANM-OBJ-001"], "Amplitude & Drive Drum",
  "Fixture room with a Drive Drum threshold 1.5 and a bridge mechanism max_steps=1.",
  ["Set k=1, 2, 3 and measure max horizontal offset on monitored ticks.", "With k=1 let bob pass drum side 4 times; then pump to k=2 and let it pass 3 times.", "Verify tooth pips, release, bridge extension and tooth reset.", "Drop below threshold mid-count; verify no added teeth; verify pinned bob adds no teeth."],
  "Max offset equals k tiles ±0.02; k=1 passes do not add teeth; k=2 adds one tooth per rising edge; third tooth releases exactly one step and resets teeth 0; bridge extends; no overflow beyond max_steps.", "both", "P0")
T("TC-CORE-004", ["REQ-005"], ["MECH-004", "OBJ-007", "OBJ-008", "ANM-UI-025", "ANM-UI-026", "ANM-UI-027", "ANM-UI-028", "SFX-GP-010", "SFX-GP-011"], "Harmony links & Sync Lanes",
  "Fixtures: two T=2.0 s pendulums with phase offsets 0.00, 0.05, 0.10, 0.105; three-pendulum T=2/2/4; LATCH link required 2; STEP link required 2 max_steps 2.",
  ["Run each phase-offset fixture for 30 s; count pulses and check pending expiry.", "Check 0.20 s offset passes and 0.21 s fails.", "Pin a linked pendulum mid-phrase then unpin after 2 s; verify phrase count, pending clear, no overflow.", "At a linked post enter turnaround window; verify ghost preview marker and SYNC equals actual match after inward catch.", "Verify lanes show labels, markers spaced T/2, and toggle/auto-show behavior."],
  "Pulses emitted iff max(t)-min(t) ≤ 12 ticks; 12-tick offset passes, 13-tick fails; LATCH latches once; STEP advances one tier per complete phrase and resets; no overflow beyond max_steps; pin clears pending, preserves phrase count; preview SYNC equals actual match in 100% cases; lanes legible and toggle works.", "both", "P0")
T("TC-CORE-005", ["REQ-006"], ["MECH-005", "OBJ-006", "ANM-OBJ-002", "ANM-GP-009", "SFX-GP-008", "SFX-GP-009"], "Kicker chains",
  "Fixtures: P1(max reach)->K1->P2; two kickers targeting one pendulum same tick; 4-hop chain fixture.",
  ["Run P1 to k=3 and verify K1 fires once per right half-swing and P2 receives Nudge Right with same rules as player.", "Freeze P1 pinned in contact or at low reach; verify no fire; verify re-arm hysteresis.", "Fire two kickers at the same target same tick; verify lower source UID wins.", "Build a 4-hop chain and attempt a 5th hop."],
  "Kicker fires exactly once per rising-edge half-swing; target outcome matches direct Nudge for WAKE/PUMP/BRAKE/REVERSE/CATCH; lower UID wins tie; chains up to 4 hops work; 5th hop dropped without crash; deterministic by UID order.", "both", "P0")
T("TC-CORE-006", ["REQ-007"], ["MECH-007", "OBJ-003", "OBJ-004", "OBJ-015", "ANM-OBJ-013", "ANM-GP-013", "ANM-UI-040", "SFX-GP-015", "SFX-GP-016"], "Chronal field & seam",
  "LVL-02-01 fixture with Chronal CP1 T=3.0 s, ST-BRIDGE active PAST, CP1 starting phase 0.25 FUTURE.",
  ["Observe initial state/badge at t=0.", "Let bob cross centre moving left; observe seam for 0.30 s and final state at seam end.", "Verify ST-BRIDGE is ghost/no collision in FUTURE and solid in PAST.", "Cross bob back and forth across centre including near boundary; verify cancellation/guard has no flicker.", "Verify live PAST/FUTURE caption and shape+colour badge."],
  "State is FUTURE initially; seam lasts 0.30 s (18 ticks); state switches to PAST only at seam end; ST-BRIDGE collision toggles exactly at switch tick; no flicker at centre; badge uses amber circle+PAST or aqua diamond+FUTURE and captions announce switch.", "both", "P0")
T("TC-CORE-007", ["REQ-008"], ["MECH-007", "CTRL-05", "OBJ-003", "ANM-GP-015", "ANM-GP-016", "SFX-GP-017", "SFX-GP-018"], "Time Lock pin/unpin",
  "LVL-02-01 fixture; Chronal CP1 at post; test at normal half, seam, near-centre guard, non-Chronal pendulum, out of range.",
  ["At Chronal post during clean PAST half press Time Lock: verify pin lock, state frozen, nudges ignored.", "Press again: verify unpin resumes same φ/k and cooldown behavior.", "Attempt pin during seam or within guard, at a normal pendulum, or while outside 1.25 tiles: verify rejection + explanation cue.", "Press twice within 0.30 s."],
  "Pin accepted only at post, Chronal pendulum, not in seam/guard; bob freezes, field state holds indefinitely, nudges show pinned-ignore; unpin resumes same state; debounce prevents double toggle; no crash/softlock.", "both", "P0")
T("TC-CORE-008", ["REQ-007"], ["OBJ-013", "OBJ-004", "ANM-GP-014", "ANM-UI-053", "ANM-UI-054"], "Safe position & overlap resolution",
  "Fixture with Pendo standing on a PAST-only bridge, on shared ground, on a Future-only lift, near a closing-to-reopen state, and a case with no safe position.",
  ["Switch field while Pendo stands on a Past-only bridge: verify push-out to last safe grounded position and SAFE feedback.", "Stand on shared ground while switching: verify no push-out.", "Move a lift carrying Pendo: verify he moves with it and does not overlap a solid.", "Construct a no-safe-position switch: verify Rewind to latest Anchor.", "Check tick-end invariants in debug overlay for 20 switches."],
  "No tick ends with Pendo overlapping a solid; each unsafe switch emits exactly one SafePushOut or Rewind; SAFE blink/caption shown; no crash/NaN; player can always recover with Reset/Undo.", "both", "P0")
T("TC-CORE-009", ["REQ-009"], ["MECH-008", "OBJ-014", "CRT-01", "CRT-02", "CRT-03", "CRT-04", "CRT-05", "CRT-06", "ANM-CHAR-021", "ANM-CHAR-022", "ANM-CHAR-023", "ANM-CHAR-024", "ANM-CHAR-025", "ANM-CHAR-026", "SFX-CHAR-016"], "Rescue Moments",
  "LVL-02-05 fixture (CRT-01 Frost Finch needs PAST) and a Future-rescue fixture.",
  ["In wrong field state stand within 1.25 tiles for 1 s: verify no progress and hint cue only.", "In correct state stay 0.30 s then step away: verify hold resets.", "Stay 0.50 s continuously: verify ring completes, rescue animation/sound, rescued flag, goal update.", "Verify no double rescue and Afterglow lists creature."],
  "Rescue fires exactly at ≥0.50 s continuous hold in required state/radius; leaving resets; wrong state never rescues; creature animates FROZEN→FREED; goal flag and summary updated once.", "both", "P1")
T("TC-CORE-010", ["REQ-010"], ["MECH-009", "OBJ-011", "STATE-PLAYING", "STATE-COMPLETE"], "Goal, exit & completion order",
  "Fixture with required mechanism GATE-FIX-A and exit; fixture where Pendo can touch exit and a Rift in the same tick (scripted).",
  ["Touch exit before GATE-FIX-A satisfied: verify DIM cue and no completion.", "Satisfy GATE-FIX-A then touch exit: verify READY then Complete latches once, save commits, input locks.", "Script a tick that triggers rewind and goal simultaneously when not complete: verify Rewind wins.", "Script goal+exit already valid at tick start with rewind condition: verify Complete wins."],
  "Exit DIM until all required goals; Complete fires once only when goals valid + exit overlap; rewind wins on same-tick goal unless Complete pre-existed; summary/goal flags accurate; no duplicate save/Complete events.", "both", "P0")
T("TC-CORE-011", ["REQ-010"], ["MECH-009", "DM-012", "ANM-UI-053", "ANM-UI-054", "ANM-UI-055", "SFX-GP-022"], "Rewind speed & comfort",
  "LVL-01-08 fixture with a Rift near an Anchor; frame timing harness; 10 trials.",
  ["Trigger Rewind via Rift and via fall below bounds.", "Measure time from trigger frame to first accepting input/Pendo control.", "Verify checkpoint state restored (pendulums, mechanisms, blossoms, rescues) and copy shown.", "Verify no lives/score/resource loss and no fail screen."],
  "Rewind-to-control <1.0 s in 10/10 (target ≤0.8 s logic, ≤1.0 with presentation); checkpoint restored exactly; friendly copy 'The moment slipped — back to the lantern.'; no purchase/interstitial; Undo/Reset available after.", "both", "P1")
T("TC-CORE-012", ["REQ-011"], ["MECH-010", "SCR-HINT-01", "SFX-GP-026"], "Hints, tiers & freeze",
  "Rooms LVL-01-01, LVL-01-03, LVL-02-01, LVL-03-03 at initial and mid-solution states; Hint button.",
  ["Open hint from HUD: verify simulation freezes, Tier 1 goal text shown first.", "Press Show next hint: verify Tier 1→2→3, text matches solution, Tier 3 hides Next.", "Vary player state (partial solve/wrong pendulum) and open hint: verify it selects correct next step or Reset suggestion, never wrong claim.", "Close and verify exact state/time resumes; repeat 20 times; verify no cost/shop/ad."],
  "Tier order and text match room solution data; hint stays truthful to current state; simulation frozen while open and resumes exactly; free/unlimited, no purchase/ads; Close/Back works; no soft-lock.", "both", "P1")
T("TC-CORE-013", ["REQ-010"], ["MECH-009", "CTRL-07", "CTRL-08", "ANM-UI-056", "ANM-UI-057"], "Undo & Reset",
  "LVL-02-01 fixture with accepted nudge, pin, rescue/blossom, complete state.",
  ["After an accepted nudge, Undo: verify domain + Pendo position revert to pre-command snapshot.", "Undo after pin/unpin and after automatic mechanism/rescue/blossom events: verify rollback together.", "Press and release Reset before 0.60 s: verify cancel; hold 0.60 s: verify room resets from entrance and history clears.", "After Complete, try Undo/Reset: verify disabled; use Pause→Reset with Confirm.", "Push history to cap 256."],
  "Undo restores exact pre-command state (digest match) and is unlimited up to 256 snapshots; Reset hold works and cancels on early release; after Complete both disabled; Pause reset confirms; no rewards/score penalties.", "both", "P1")
T("TC-CORE-014", ["REQ-012"], ["MECH-010", "SCR-GOAL-01", "SCR-HINT-01", "ANM-UI-035..039"], "Tutorial & onboarding flow",
  "Fresh save; run LVL-01-01..LVL-02-02; test standard, sound-off, reduced motion, 150% text modes.",
  ["Play first 10 rooms following only on-screen guidance; verify each prompt matches mechanics.md §6 and one idea is taught.", "Skip guidance from first prompt: verify all coach prompts hidden for session/room and can be re-enabled from Goal Card or Pause.", "Trigger wrong/ignored input: verify gentle nudge, no penalty.", "Complete LVL-01-01, restart app: verify tutorial complete persists; replay guidance from Pause."],
  "All 10 onboarding lessons appear in order with exact prompts; skip and replay work; persistence correct; no timer/fail/ad in tutorial; wrong input gives gentle non-punishing cue; accessible in sound-off/reduced/150% modes.", "both", "P1")
T("TC-CORE-015", ["REQ-003"], ["CTRL-03", "CTRL-04", "CTRL-05", "CTRL-07", "CTRL-08", "CTRL-10", "CTRL-11", "CTRL-12"], "Edge inputs & lifecycle",
  "Any gameplay room; focus-loss harness; scripted input sequences.",
  ["Mash Nudge 10 times in 1 s: verify cooldown ignores extras, no queue.", "Pause during a catch window and during seam; wait 30 s; resume: verify exact phase/state.", "Alt-tab/focus loss during play, then return: verify auto-Pause and audio ducking; Resume returns exact state.", "Queue nudge then try to leave post before next tick: verify no nudge from out of range.", "Hold key across room load/complete: verify no stuck action."],
  "Rapid presses never bypass cooldown; pause/focus freeze exact ticking state and resume cleanly; input during popups ignored; no stuck held keys; no soft-lock or lost progress.", "both", "P1")
T("TC-CORE-016", ["REQ-022"], ["CTRL-13", "SCR-SETTINGS-01", "ASM-023"], "Game speed accessibility",
  "LVL-01-05 and LVL-02-01 fixtures; Settings Game Speed 0.75× and 1.0×.",
  ["Set Game Speed 0.75×; measure real duration of a catch window (T=2 s, ±0.10 phase) and seam 0.30 s; verify real-time windows ~33% longer.", "Complete LVL-01-05 at 0.75× with identical command ticks as 1.0× replay; verify digest same relative to game ticks.", "Verify default 1.0×, no option >1.0×, setting persists."],
  "0.75× widens real-time windows without changing game-time logic; deterministic digest identical per game tick; lanes remain accurate; default 1.0×; no faster-than-normal option.", "both", "P2")
T("TC-CORE-017", ["REQ-011"], ["MECH-010", "DM-016", "SCR-PLAY-01", "ANM-UI-042"], "3-rewind hint offer",
  "Room LVL-01-03 with a Rift fixture or scripted rewinds to reach 3 rewinds.",
  ["Rewind 2 times: verify no offer.", "Rewind 3rd time in same room: verify non-modal chip appears once, simulation not blocked, auto-fades 6 s.", "Dismiss or open Hint: verify chip not shown again that room; Reset room and rewinds reset count.", "Verify copy has no purchase/ads/shame."],
  "Chip appears once after third rewind, non-modal, dismissible/auto-fade; no purchase mention; open Hint works; no repeat nagging; Reset room resets condition.", "both", "P2")

# ---------------- SIM (6) ----------------
T("TC-SIM-001", ["REQ-003", "REQ-025"], ["SYS-003", "GAME-PEND-01", "VAL-SIM-01", "PARAM-001", "PARAM-004", "PARAM-005"], "Deterministic nudge property tests",
  "EditMode test assembly; no scene required; fixtures for modes, k, phase boundaries, cooldown, pinned.",
  ["Run parameterised matrix across mode STOPPED/SWINGING/PINNED, k=1..3, φ values including 0, 0.15, 0.25, 0.35, 0.5, 0.65, 0.75, 0.85, dirs L/R, cooldown values.", "Run 10,000 seeded fuzz sequences of nudges/pins and assert invariants."],
  "100% matrix outcomes match simulation.md §4.2; catch sets exact φ and next crossing tick 15/30/45 later; reverse formula exact; invariants φ∈[0,1), k∈{1..3}, cooldown range hold; no exceptions.", "automated", "P0")
T("TC-SIM-002", ["REQ-005", "REQ-025"], ["SYS-003", "GAME-HARMONY-01", "VAL-SIM-02", "PARAM-007"], "Harmony link evaluator tests",
  "EditMode fixtures: 2- and 3-pendulum links, phase offsets 0.00/0.05/0.10/0.105, mixed 2 s/4 s, pin/unpin, pending expiry; LATCH/STEP.",
  ["Step fixtures and assert pulse ticks against expected sets.", "Test 12-tick match passes, 13-tick fails, stale pending expires without resetting phrase.", "Test pin clears pending and preserves phrase; step resets phrase; no overflow beyond max_steps.", "Compare preview SYNC result to actual outcome after catch for 500 cases."],
  "Pulse emitted iff all linked crossings within 12 ticks; exact counts/ticks; stale expiry correct; pin/resume correct; preview equals actual in 100%; deterministic ordering.", "automated", "P0")
T("TC-SIM-003", ["REQ-006", "REQ-024", "REQ-025"], ["SYS-003", "GAME-MECH-01", "VAL-SIM-03", "VAL-SIM-05"], "Update order, kicker UID ordering & catch anchor",
  "EditMode fixture reproducing player nudge + kicker + drum + harmony on same tick; catch boundary tests.",
  ["Run scripted same-tick scenario and assert event order: phase advance → player commands → kickers UID → drums UID → links UID → mechanisms/fields → player/anchor/rescue → goal.", "Tie two kickers on one target: verify lower UID applies.", "Test catch at window boundaries for T=2/3/4 s; verify next crossing relative to catch.", "Shuffle scene/prefab order mentally or via different object construction order; verify same digest."],
  "Update order matches simulation.md §5 exactly; lower UID tie-break; catch next crossing at 15/30/45 ticks after catch; digest independent of scene/object construction order.", "automated", "P0")
T("TC-SIM-004", ["REQ-025"], ["SYS-003", "GAME-PEND-01", "VAL-SIM-06"], "Repeatability 100 runs × 2 device classes",
  "Release/Dev build on two device classes (e.g., desktop min-spec and second PC/Deck); scripted 10-room command stream with no random domain input.",
  ["Run the scripted command stream 100 times on device A and 100 times on device B.", "Record state digest at every 1 s checkpoint and at room end; compare all runs/devices."],
  "All 100 runs on both device classes produce identical state digests at every checkpoint and room end; zero mismatches; any mismatch is P0 and blocks release.", "automated", "P0")
T("TC-SIM-005", ["REQ-025", "REQ-026"], ["SYS-003", "SYS-007", "GAME-SAVE-01", "VAL-SIM-06"], "Snapshot resume determinism",
  "Mid-room state with pending harmony crossing, pinned pendulum, partial drum teeth, Pendo on shared ground.",
  ["Capture suspend snapshot, exit to Atlas/Menu, reload Continue.", "Compare restored digest and pending crossing ticks with uninterrupted run; continue same command stream.", "Repeat with pause/resume at 10 different ticks."],
  "Restored snapshot digest equals uninterrupted digest at that tick; subsequent replay digests match every checkpoint; pending match across resume behaves identically; no phase reset or double pulse.", "automated", "P1")
T("TC-SIM-006", ["REQ-010"], ["SYS-003", "SYS-004", "GAME-TIME-01", "VAL-SIM-04"], "Overlap fuzz & no soft-lock",
  "EditMode/PlayMode deterministic fuzz with fixed test seed (outside runtime) over 2,000 state-switch/Pendo positions/lifts/bridges/rifts.",
  ["Generate 2,000 cases with Pendo on Past-only, Future-only, shared, lift, bridge, anchor, post positions near switching fields and moving mechanisms.", "Step each case; assert invariants; verify overlap resolution; verify Reset restores initial snapshot and solver replay still reaches goal."],
  "0 tick-end overlaps; each unsafe transition yields exactly one SafePushOut or Rewind; 0 crashes/NaN/infinite loops; Reset always available; no case loses required-goal reachability.", "automated", "P1")

# ---------------- CONTENT/DATA (9) ----------------
T("TC-CONT-001", ["REQ-013"], ["LVL-01-01..LVL-04-08", "STB-001..032", "BLOSSOM-001..012", "CRT-01..06"], "32-room structure & counts",
  "Repository package and generated content spec; no build required.",
  ["Run content manifest check over spec_levels.LEVELS and data/rooms.", "Verify 4 chapters × 8 rooms, IDs contiguous, all types/tiers allowed, 8 samples, 12 blossoms, 6 creatures, 32 beats/music mappings."],
  "Exactly 32 unique room IDs LVL-01-01..LVL-04-08; types tutorial 4/standard 24/relax 3/story_spectacle 1; 12 Blossoms in designated rooms; 6 creatures; every room has solution/hints/story_beat/music/expected time; 8 sample JSON files exist.", "automated", "P0")
T("TC-CONT-002", ["REQ-013", "REQ-024"], ["SYS-002", "GAME-CONTENT-01", "VAL-SIM-07"], "Room schema validation",
  "Content validator + fixtures: 8 valid JSON samples and corrupted fixtures (missing UID, out-of-bounds, overlap, no exit, invalid type, gap 4.5 tiles).",
  ["Validate all 8 JSON samples against pendulum-room/1 rules.", "Validate all 32 room definitions via editor validator when Unity project exists.", "Run corrupted fixtures through validator."],
  "All valid rooms pass; each corrupted fixture is rejected with a specific error (no crash); loader refuses invalid room and shows friendly error; entity limits/traversal-gap rules enforced.", "automated", "P0")
T("TC-CONT-003", ["REQ-004", "REQ-013"], ["VAL-SIM-07", "SYS-002", "GAME-CONTENT-01"], "Canonical solution replay (samples)",
  "PlayMode/replay harness loading the 8 sample rooms and their `solution` arrays.",
  ["Replay each sample's canonical solution from initial snapshot.", "Assert Complete reached, mechanism/rescue/blossom states match, no unwanted rewind, crossing timings within ±1 tick."],
  "8/8 sample rooms reach Complete under canonical solution; expected goal/rescue/blossom states; no overlap/crash; no rewind where not intended; replay deterministic.", "automated", "P0")
T("TC-CONT-004", ["REQ-011", "REQ-013"], ["SYS-005", "GAME-HINT-01", "SCR-HINT-01"], "Hint-solution consistency",
  "All 32 room hint definitions and solution/hint validator.",
  ["For each room, simulate canonical solution step by step and query Tier 1/2/3 at each step.", "Verify hint text refers to the intended next step/object and never contradicts stored solution; verify Tier 3 exact action matches solution within current state.", "Check every room has non-empty Tier 1–3 or fallback."],
  "32/32 rooms have valid, non-contradictory three-tier hints; Tier 3 matches canonical action with correct post/key/window; no hint reveals an action beyond the requested tier; fallback only when no solution exists (none in launch).", "automated", "P1")
T("TC-CONT-005", ["REQ-014", "REQ-013"], ["BLOSSOM-001..012", "VIG-01..05", "UNL-05..10", "SCR-ECHO-01"], "Echo Blossom reachability & vignettes",
  "Save fixtures at various blossom counts; replay/solver harness for 12 Blossom rooms.",
  ["Verify each designated Blossom position is reachable via an optional route in its room without forcing a rewind; no Blossom gates an exit.", "Collect 3 blossoms in a chapter: verify matching VIG unlocked; collect fewer: verify locked.", "Collect 12 and finish ending: verify VIG-05 and Echo Shelf 12/12; finish ending with <12: verify epilogue locked with remaining count."],
  "12/12 Blossoms reachable and optional; chapter vignettes unlock at 3/3 only; VIG-05 requires 12/12 + ending; ending and chapter progression unaffected by Blossoms; counts/pips accurate and persisted.", "both", "P1")
T("TC-CONT-006", ["REQ-013"], ["LVL-01-01..LVL-04-08", "TC-PT-002"], "Difficulty curve & target times (playtest)",
  "Round 2 vertical-slice/content playtest with 5–8 target players; timing logs/observation sheets.",
  ["Measure first-try success, room completion time and hint usage per measured room.", "Compare to tier targets in levels.md §1 (Tutorial 90–95%, Easy 75–85%, Medium 55–70%, Hard 40–55%, Expert 30–45%, Relax no fail).", "Flag rooms outside target time by >50% or with repeated confusion."],
  "Measured ranges inform `ASM` tuning; rooms outside tolerance are fixed/re-tested before content freeze; no level requires paid help; report limitations of small sample honestly.", "manual", "P2")
T("TC-CONT-007", ["REQ-013"], ["LVL-02-04", "LVL-03-04", "LVL-04-04"], "Relax rooms have no hazards",
  "Data validator + PlayMode playthroughs of 3 Relax rooms in every time state/position.",
  ["Validate Relax room data: zero rifts, continuous safe ground beneath every jump, no out-of-bounds drop.", "Attempt falls, state switches on stones, waiting anywhere, and random movement: verify Rewind can never trigger.", "Complete each room."],
  "Relax rooms contain 0 rifts and no possible Rewind/out-of-bounds; all progress possible at relaxed pace; all three complete cleanly.", "both", "P1")
T("TC-CONT-008", ["REQ-013"], ["LVL-04-08", "HARM-GATE", "HARM-DAWN", "CP-01", "PEND-01..04"], "Finale solvability & staging",
  "LVL-04-08 JSON/room in replay harness; PlayMode.",
  ["Replay canonical stage 1 (P1/P2 2 pulses → gate) and stage 2 (pin PAST align P3 → pin FUTURE align P4 → 4 pulses → exit).", "Verify catch previews work when P4 is stopped (empty lane does not block SYNC) and when all four beat.", "Attempt common mistakes (wake P4 before P3, unpin wrong time, skip P3): verify recoverable with re-align/Reset, no soft-lock."],
  "Canonical solution reaches Complete/ending trigger with expected clock steps 4/4; previews behave per §4.3; wrong orders remain recoverable (no hazard, Reset works); no soft-lock.", "both", "P0")
T("TC-DAT-001", ["REQ-013"], ["data/rooms/LVL-01-01.json", "data/rooms/LVL-02-01.json", "data/rooms/LVL-04-08.json"], "JSON sample parse/ID integrity",
  "Repository files data/rooms/*.json; Python validator.",
  ["Parse all 8 JSON files; verify schema string, required fields, unique IDs, every UID referenced by solution/links/kickers/drums exists in room entities.", "Cross-check JSON fields match spec_levels.py and levels.md (title, tier, type, beat, music, expected_time, solution step count)."],
  "8/8 files valid JSON with pendulum-room/1; required fields present; no dangling UID; spec and JSON agree; no placeholder or empty field.", "automated", "P0")

# ---------------- NARRATIVE (5) ----------------
T("TC-NAR-001", ["REQ-015"], ["STB-001..STB-032", "SCR-STORY-01"], "Story beats structure & line limits",
  "narrative.md delivery table; package validator.",
  ["Parse the 32 beat rows; verify IDs STB-001..032 unique, each mapped to its corresponding room, exactly 2 quoted lines, each ≤72 English chars.", "Verify skippable column Yes for all; verify UI max two short lines."],
  "32/32 beats valid, mapped 1:1 to rooms 1..32, exactly 2 quoted lines ≤72 chars, skippable Yes; no missing/duplicate ID.", "automated", "P1")
T("TC-NAR-002", ["REQ-015"], ["CH-01", "CH-02", "CH-03", "CH-04", "STB-001..032"], "Cast, arc, mystery continuity",
  "narrative.md; narrative state data.",
  ["Check cast table has want, flaw, change for Pendo, Tock, Wren, Morrow.", "Check each mystery box plant/recall/answer references existing beats with plant < recall < answer (or same-beat answer where stated).", "Check every beat speaker exists in cast or Narration; check restoration triggers exist in levels."],
  "4/4 cast rows complete; 4/4 mystery rows valid order; no dangling beat/character/restoration references; continuity validator passes.", "automated", "P2")
T("TC-NAR-003", ["REQ-015"], ["SCR-STORY-01", "SCR-ECHO-01", "SYS-006"], "Story beat skip & replay",
  "Save with some beats seen/skipped; Story overlay and Echo Shelf.",
  ["Trigger beat at room exit: type-on, Advance completes line, hold 0.45–0.50 s or Skip closes beat; verify beat_seen/skipped saved.", "Open Echo Shelf, replay beat: verify same overlay over Echo backdrop and return to Echo.", "Restart app: verify beat seen persists and Echo replay available."],
  "Advance/Skip/hold work as specified; skipped beats remain seen/unlock replay; no reward/progress lost; Echo replay returns to Echo; text/portraits correct.", "both", "P2")
T("TC-NAR-004", ["REQ-015"], ["STB-001..032", "REST-01..07", "VIG-01..05"], "Narrative tone & safety review",
  "Full story script, restoration lines and vignette text in English.",
  ["Editorial read-through against narrative.md §1/§2/§7 and ethics rule 6/12.", "Check no guilt/shame/panic/scary content, no character begging/scolding, no death/erasure in ending, no scary imagery in words.", "Check every beat max 2 lines and warm tone."],
  "Editorial sign-off: warm, family-friendly 10+, no shame/guilt/horror, compassionate ending; issues logged and fixed before content freeze.", "manual", "P1")
T("TC-NAR-005", ["REQ-014", "REQ-015"], ["VIG-01..05", "REST-01..07", "ending_seen", "SCR-CHAPTER-01", "SCR-ECHO-01"], "Ending, restoration & gallery flags",
  "Save fixtures: before ending, ending with <12 blossoms, all 12 + ending, replayed finale.",
  ["Complete each region trigger: verify matching REST overlay/flags, skippable, not repeated on replay.", "Complete ending: verify ending sequence, STB-032, REST-07, Credits, `ending_seen`; replay finale skips first-time ending sequence appropriately.", "Check VIG/epilogue states for each fixture."],
  "All 7 REST flags set at correct triggers; ending plays once; replay behaves per spec; VIG-01..04 at 3/3 chapters; VIG-05 only at 12/12 + ending; ending content independent of Blossoms; flags persist.", "both", "P1")

# ---------------- UI (10) ----------------
T("TC-UI-001", ["REQ-017"], ["SCR-BOOT-01", "SCR-LOAD-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-GOAL-01", "SCR-PLAY-01", "SCR-PAUSE-01", "SCR-SETTINGS-01", "SCR-CONTROLS-01", "SCR-HINT-01", "SCR-STORY-01", "SCR-COMPLETE-01", "SCR-CHAPTER-01", "SCR-ECHO-01", "SCR-CREDITS-01", "SCR-CONFIRM-01", "SCR-ERROR-01", "SCR-NOTICE-01"], "Screen map reachability & return paths",
  "Release build with save fixtures in new-game, mid-game, chapter-complete, all-complete states.",
  ["Visit every one of the 18 screens via every documented navigation path; return to parent each time.", "Verify Back closes top popup first and restores parent focus.", "Confirm N/A screens (shop/ad/daily/rate/consent/parent-gate/purchase/notify) do not exist in menus or build."],
  "All 18 screens reachable and returnable; flows match mermaid diagram; focus returns to invoking control; no dead end except explicit Quit; none of the N/A screens exist.", "manual", "P0")
T("TC-UI-002", ["REQ-017"], ["SCR-PLAY-01", "SCR-PAUSE-01", "SCR-STORY-01", "SCR-HINT-01", "SCR-CONFIRM-01", "SCR-SETTINGS-01"], "Back, pause, focus loss & lifecycle",
  "Any gameplay room and popup screens; window focus harness.",
  ["Press Esc/B in gameplay → Pause; Esc again → resume; open Hint/Story/Confirm then Esc → closes top only.", "Alt-tab/window focus loss during seam/catch, then return → verify auto-Pause, audio duck/mute, no time/beat skipped.", "Alt-F4 or Pause→Quit during mid-room: verify suspend/checkpoint saved; Continue resumes.", "Resize window/toggle fullscreen mid card flip."],
  "Back/pause rules exact; focus loss freezes domain and audio and shows Pause on return; Alt+F4 saves suspend safely; resize reflows instantly; in-flight animations complete; no lost progress.", "both", "P0")
T("TC-UI-003", ["REQ-017"], ["SCR-MENU-01", "SCR-MAP-01", "SCR-PAUSE-01", "SCR-CONFIRM-01", "SCR-COMPLETE-01"], "Rapid taps & debounce",
  "Menu/Atlas/Pause/Confirm/Complete; input macro for 10 clicks in 500 ms.",
  ["Rapid-click each navigation/confirm/quit/reset action 10 times.", "Double-click Play on Atlas, Continue on Complete, Confirm on destructive dialog.", "Observe destinations and save/reset actions."],
  "Navigation and actions trigger once per 300 ms debounce; no double room load, double reset, double quit or duplicate save; pressed feedback still immediate; no crash.", "manual", "P1")
T("TC-UI-004", ["REQ-017", "REQ-018"], ["RES-01", "RES-02", "RES-03", "RES-04", "RES-05", "RES-06", "SCR-MENU-01", "SCR-MAP-01", "SCR-PLAY-01", "SCR-COMPLETE-01", "SCR-ECHO-01"], "Resolution/layout matrix (100%)",
  "Build with resolution override and screenshot harness at RES-01..06.",
  ["Open every screen at each of RES-01..06 (1280×720, 1920×1080, 1280×800, 2560×1080, 2560×1440, 1920×1200).", "Check overlap, clipping, safe area, HUD/lane overlap, button visibility, live text wrapping.", "Test windowed/borderless/fullscreen and 32:9 clamping."],
  "All screens usable without overlap/clipping/offscreen actions at RES-01..06; primary actions always visible; lanes/captions/HUD bands do not collide; pointer targets ≥48×48 px logical; 32:9 clamps cleanly; screenshots pass visual review.", "both", "P1")
T("TC-UI-005", ["REQ-017", "REQ-018", "REQ-023"], ["SCR-MENU-01", "SCR-MAP-01", "SCR-PLAY-01", "SCR-SETTINGS-01", "SCR-HINT-01", "SCR-STORY-01", "SCR-COMPLETE-01", "SCR-ECHO-01", "SCR-CONFIRM-01", "SCR-ERROR-01"], "150% text scaling & long strings",
  "Build with Text Size Large and pseudo-localized strings (+40%).",
  ["Capture every screen at 100% and 150% text on RES-01, RES-02, RES-03, RES-05.", "Use longest authored/pseudo strings in buttons, chips, hints, story, error and settings.", "Navigate and activate all actions at 150%."],
  "No clipping or overlapping text; scroll views appear where needed; all actions reachable/readable; button labels wrap to ≤2 lines; HUD collapses secondary labels with tooltips; no lost focus target.", "both", "P1")
T("TC-UI-006", ["REQ-001", "REQ-018"], ["SCR-BOOT-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-PLAY-01", "SCR-SETTINGS-01"], "Keyboard-only & gamepad-only navigation",
  "Disconnected mouse (keyboard run) then disconnected keyboard (gamepad run); full flow script.",
  ["Complete Boot→Menu→Atlas→LVL-01-01→Pause→Settings→Controls→Echo→Credits and a gameplay room using only keyboard.", "Repeat using only gamepad.", "Check focus visible, order logical, no focus trap, controls remappable, focus restored after popups."],
  "Both runs complete all flows including gameplay actions; focus ring always visible; order logical; no traps; HUD buttons reachable; all actions have keyboard+gamepad binding; remapping works.", "manual", "P1")
T("TC-UI-007", ["REQ-017"], ["SCR-CONFIRM-01", "SCR-PAUSE-01", "SCR-MENU-01", "SCR-ERROR-01"], "Popup stacking & confirmation dialogs",
  "Pause/Menu/Settings; Confirm dialog cases (Start Fresh, Reset, Return to Atlas, Quit).",
  ["Open Confirm from each caller; verify modal input block, focus trap, Cancel default focus, action-specific Confirm label, exact body copy.", "Test Cancel/Back/Esc and rapid Confirm; verify caller action once.", "Test Confirm over Error/Pause stacking and focus return."],
  "Only top modal receives input; background not clickable; Cancel default for destructive; confirm text states exact consequence; action executes once; focus returns to invoking element; max one Confirm stack.", "manual", "P1")
T("TC-UI-008", ["REQ-005"], ["ANM-UI-025", "ANM-UI-026", "ANM-UI-027", "ANM-UI-028", "ANM-UI-029", "ANM-UI-030", "SCR-PLAY-01", "PARAM-016"], "Sync Lanes legibility & toggle",
  "LVL-01-05, LVL-03-03, LVL-04-08 at 100% and 150% text, 1280×800 and 1080p.",
  ["Enter a linked post: verify lanes auto-show with correct P1..P4 labels, 2 upcoming markers, spacing T/2 in game time.", "Observe match glow and ghost preview SYNC at catch; verify markers correspond to actual crossings.", "Toggle lanes with Tab/R3; verify hidden/shown; verify hidden in Hint/Story/Pause/Complete and restored on resume.", "Check marker travel speed 120 px/s at 1080p and no HUD/lane overlap."],
  "Lanes appear only for active links; markers accurate; match/SYNC states align with real logic; toggle and auto-hide work; labels/shapes readable at all tested sizes; no overlap with captions/HUD; pause freezes markers exactly.", "manual", "P1")
T("TC-UI-009", ["REQ-012", "REQ-017"], ["SCR-STORY-01", "SCR-ECHO-01", "SCR-GOAL-01"], "Story skip/replay & Echo Shelf",
  "Save with partial beats seen; Echo Shelf unlocked.",
  ["Play a room exit beat: verify type-on, advance, hold-to-skip, Skip button; verify Echo entry marked seen.", "Open Echo Shelf: Moments/Vignettes/Epilogue tabs; replay beat returns to Echo; locked cards show real conditions.", "Replay tutorial guidance from Pause/Goal Card; verify prompts restart."],
  "Skip/replay work; Echo Shelf tabs/cards/counts correct; locked conditions static and truthful; replay returns to opener; tutorial replay works; no lost/unlocked-by-error cards.", "manual", "P2")
T("TC-UI-010", ["REQ-017", "REQ-033"], ["SCR-SETTINGS-01", "SCR-PAUSE-01", "SCR-MENU-01"], "Settings persistence & failure handling",
  "Settings screen from Menu and Pause; simulated save failure.",
  ["Change every setting, close, restart app: verify all persisted and applied.", "Change display mode/resolution/VSync and brightness; verify apply/revert behaviour for unsupported mode.", "Simulate settings save failure: verify friendly notice and in-memory values still applied.", "Verify gamepad haptics row disabled when no gamepad connected, saved value preserved."],
  "All settings persist immediately and restore on next launch; unsupported modes revert with inline note; save failure gives friendly toast/error, no crash; haptics row state correct; sub-navigation state preserved on Back.", "both", "P1")

# ---------------- ACCESSIBILITY (12) ----------------
T("TC-A11Y-001", ["REQ-018", "REQ-022"], ["screens-and-ui.md §5", "AST-UI-010", "AST-UI-011", "AST-UI-016", "SCR-SETTINGS-01"], "Contrast measurement",
  "Token table and runtime theme assets; contrast checker script.",
  ["Compute contrast for every text/background pair and essential UI boundary in default, hover, focused, pressed, disabled, high-contrast and colourblind themes.", "Sample actual rendered screenshots to confirm tokens applied."],
  "Normal text ≥4.5:1, large text/essential UI ≥3:1 in all used pairs; measured values in screens-and-ui.md §5 match; border decorative-only; disabled text meets ≥4.5:1 on panel/bg; focus ring ≥3:1; zero failing pairs.", "automated", "P1")
T("TC-A11Y-002", ["REQ-022"], ["AST-OBJ-003", "AST-OBJ-016", "AST-UI-020", "AST-UI-021", "AST-VFX-001..006"], "Colourblind simulation & backups",
  "Screenshots of Past, Future, seam, pinned, amplitude k, reward steps, Echo cards, icons; colourblind simulation tool.",
  ["Simulate protanopia, deuteranopia, tritanopia on default and Colourblind Palette screenshots.", "Verify each state distinguishable by shape/pattern/word/icon without hue.", "Usability check with colourblind mode on in LVL-02-01 and LVL-04-08."],
  "No state relies on colour alone; all states explainable via shapes/labels/icons in all simulations; colourblind palette applies correctly (#E69F00/#56B4E9) and persists.", "both", "P1")
T("TC-A11Y-003", ["REQ-022"], ["SCR-PLAY-01", "SYS-008", "accessibility-localization.md §2"], "Sound-off full playthrough",
  "Full game build; all audio disabled/output muted; save freshly reset; playtest observer.",
  ["Play all 32 rooms to ending with audio muted (and again with OS output disconnected).", "Rely only on visual/lane/caption/label substitutes for state, beats, mechanisms, rescue and hints.", "Record any point where sound appears required or cue missing."],
  "Full playthrough completes to ending with no audio; every critical cue has a visible/text substitute; no puzzle requires sound; no crashes/blockers; notes on clarity recorded.", "manual", "P1")
T("TC-A11Y-004", ["REQ-022", "REQ-033"], ["SCR-SETTINGS-01", "ANM-GP-001", "ANM-UI-025", "ANM-ENV-001..028"], "Reduced-motion mode",
  "Build with Reduced Motion On; compare every ANM row with mode off; full playthrough.",
  ["Enable Reduced Motion; inspect each animation/VFX/overlay against animation-audio.md alternative column.", "Verify shake, zoom, slow-mo, parallax, ambient loops, bounce, particles, type-on removed/replaced; essential bob/lane/seam/rescue timing kept.", "Complete all 32 rooms and ending in reduced motion; verify persists."],
  "No disallowed motion remains; all alternatives match spec; gameplay information preserved and completable; no regression in timing/readability; setting persists and applies immediately.", "both", "P1")
T("TC-A11Y-005", ["REQ-022"], ["ANM-VFX-001..012", "ANM-UI-048..053", "ANM-GP-018", "reward-map.md §1"], "Photosensitivity & flash review",
  "Capture every animation, VFX, payoff, chapter overlay, ending and transition at 60 fps; frame luminance analysis.",
  ["Record each sequence at 60 fps with Reduced Motion off (worst case).", "Count luminance flashes per second and check full-screen white flashes / rapid full-field contrast alternation.", "Review reward steps 1–6 and ending dawn frames."],
  "No more than 3 flashes in any 1 s window; no full-screen white flash; full-screen luminance changes ≤20% except deliberate fades ≤1/s; no rapid alternating fields; any failure fixed and re-reviewed.", "both", "P1")
T("TC-A11Y-006", ["REQ-018", "REQ-022"], ["SCR-SETTINGS-01", "AST-UI-010..029", "SCR-MAP-01", "SCR-PLAY-01"], "High-contrast mode",
  "Build; High Contrast toggle on; all 18 screens + gameplay HUD/lanes/state badges.",
  ["Toggle High Contrast; verify flat theme with bold outlines, no gradients/glow/particles, white/yellow/cyan/black scheme.", "Measure contrast pairs in HC theme; verify shapes/labels preserved.", "Complete a sample room and navigate all screens; verify persistence."],
  "HC applies immediately across UI/world overlays; text ≥4.5:1, UI ≥3:1; all state cues still readable by shape+word; no content loss; persists; no performance issue.", "both", "P1")
T("TC-A11Y-007", ["REQ-022"], ["SCR-CONTROLS-01", "SCR-PLAY-01", "SCR-MENU-01"], "Keyboard/gamepad-only full accessibility flow",
  "PC with keyboard only, then gamepad only; remap every gameplay action and run sample rooms.",
  ["Traverse all 18 screens and complete the 8 sample rooms using keyboard only; repeat gamepad only.", "Remap every action to an alternate valid binding; reset defaults; test conflict swaps.", "Verify focus order/visible focus and no trap."],
  "Both input-only flows complete all screens/sample rooms; remap/reset/conflict handling works; all actions reachable; visible focus; no traps; prompts reflect current bindings.", "manual", "P1")
T("TC-A11Y-008", ["REQ-022", "REQ-023"], ["SCR-SETTINGS-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-PLAY-01", "SCR-ECHO-01"], "Text scaling 100/150%",
  "Build; RES-01..06; Text Size Standard and Large; longest English/pseudo strings.",
  ["Capture/navigate every screen at 100% and 150% at RES-01..06.", "Verify body/caption/buttons scale to 150% (33/30/36 px targets), text not clipped, actions not lost.", "Check scrolling, focus visibility and lane/HUD layout."],
  "All layouts pass at both scales across matrix; no clipping/lost actions; scroll appears where needed; scaling persists; minimum body 20 px at 1080p.", "both", "P1")
T("TC-A11Y-009", ["REQ-022"], ["SYS-011", "SCR-MENU-01", "SCR-PLAY-01", "SCR-SETTINGS-01", "SCR-HINT-01", "SCR-STORY-01", "SCR-COMPLETE-01", "SCR-ECHO-01", "SCR-ERROR-01"], "Screen-reader semantics pass",
  "Windows screen reader (or accessibility tree inspector) + build with announcement toggle on.",
  ["Inspect accessible labels/roles/states for every interactive element on representative screens.", "Navigate menu→atlas→gameplay→hint→story→complete→echo→error; verify focus announcements and state change announcements (goal, PAST/FUTURE, pulses, rescue, hint offer, save).", "Toggle announcements off and verify optional; verify keyboard remains."],
  "Every interactive element has name/role/state/hint; announcements are accurate, non-duplicated (coalesced 500 ms), and optional; flow usable; if OS bridge unavailable, gap logged P1 with owner and captions/keyboard fallback verified.", "manual", "P2")
T("TC-A11Y-010", ["REQ-022"], ["SYS-011", "SFX-GP-015", "SFX-GP-016", "SFX-GP-008", "SFX-GP-012", "SFX-CHAR-016", "SFX-GP-020"], "Captions coverage & layout",
  "Build with Captions On and Off; rooms with state switches, Kicker, gate, rescue, save, restoration.",
  ["Trigger each caption category; verify caption text, duration ≥2 s, queue order, no drops.", "Check caption band above Sync Lanes, not overlapping HUD/story; contrast/readability.", "Turn captions Off; verify story text still visible and critical visual cues unchanged."],
  "All catalogue cues captioned correctly; captions readable/legible, timed and non-overlapping; toggle works; story text unaffected; captions not the sole carrier of any info.", "both", "P1")
T("TC-A11Y-011", ["REQ-022", "REQ-023"], ["Strings_en.csv", "SYS-012", "AST-FONT-001", "AST-FONT-002"], "Localization keys & pseudo-localization",
  "Build with pseudo-locale +40% expansion; static scan of scenes/prefabs.",
  ["Run key scan: no missing keys, no duplicate keys, no hard-coded UI strings, no unused keys (except explicitly future-language keys).", "Run pseudo-localization +40% across all screens at 100%/150% and RES-01..06.", "Verify fonts cover English punctuation/glyphs; fallback fonts load; plural examples (1 vs 2 blossoms/pulses) correct."],
  "Zero hard-coded user-facing strings; zero missing keys; +40% pseudo strings fit/wrap with no lost actions; fonts cover glyphs and fallback works; plurals correct; no text baked into art (asset scan).", "both", "P2")
T("TC-A11Y-012", ["REQ-021", "REQ-022"], ["HAP-001..006", "SCR-SETTINGS-01"], "Haptics toggle & fallback",
  "Gamepad connected, then keyboard-only; Haptics On/Off.",
  ["Trigger nudge, pin, drum release, rescue, complete, rewind with haptics on: verify patterns/strength.", "Toggle Haptics off: verify no rumble on any event.", "Play keyboard-only: verify no haptic path and all feedback available visually/audibly."],
  "Each HAP pattern matches map when on; toggle off disables all immediately and persists; haptics never sole feedback; no controller/keyboard case loses information.", "both", "P2")

# ---------------- ANIMATION/AUDIO (9) ----------------
T("TC-ANM-001", ["REQ-016", "REQ-020"], ["ANM-UI-001..070", "ANM-CHAR-001..027", "ANM-OBJ-001..015", "ANM-GP-001..019", "ANM-VFX-001..012", "ANM-ENV-001..028"], "All animations trigger, timing, end state",
  "Build with debug animation event logger; animation spec.",
  ["Trigger every ANM-* in its stated context.", "Verify duration within ±10%, correct grid/frames/fps for sheets, interrupt behaviour, deterministic end state, no stuck loops.", "Verify each row's reduced-motion alternative and sound pairing."],
  "171/171 animations trigger in proper context; sheets have exact frame counts/grids/anchors; loops seamless; no stuck states; reduced-motion variants work; IDs match animation-audio.md.", "both", "P1")
T("TC-ANM-002", ["REQ-020"], ["ANM-UI-007..016", "AST-UI-010", "AST-UI-011", "AST-UI-012", "AST-UI-015"], "Button state animations",
  "All button types in default/hover/focus/pressed/disabled/locked/success/error states.",
  ["Inspect each interactive button state and capture timing.", "Verify press-down moves by bevel height (10/8/6 px) in ≤80 ms, release spring in 180 ms, idle loop, focus ring pulse, locked wiggle, success flash, error shake; reduced-motion alternatives; sounds."],
  "Every button class has all applicable states; press travel/timing matches; no colour-change-only buttons; loops pause offscreen; reduced-motion variants static; sounds paired correctly.", "both", "P1")
T("TC-ANM-003", ["REQ-020"], ["ANM-ENV-001..028", "ANM-UI-068", "ANM-UI-069"], "Ambient loops & pause rules",
  "All 7 regions; gameplay, Pause/Hint/Story/Complete, focus loss, reduced motion.",
  ["Observe all 4 layers per region in STOPPED and RESTORED; verify parallax factors and loop lengths.", "Open Pause/Hint/Story/Complete and unfocus window: verify ambient/menu loops freeze; resume continues cleanly.", "Enable reduced motion: verify static layers and no particles."],
  "28/28 ambient loops active correctly with stated factors/durations; pause/focus rules hold; RESTORED switch updates art/loop; reduced motion static; no readability obstruction or leak in 30-min soak.", "both", "P2")
T("TC-ANM-004", ["REQ-016", "REQ-020"], ["DM-001..022", "ANM-VFX-001..007", "reward-map.md §1"], "Colour-combo & escalation",
  "Debug event log; sample chain, phrase, rescue, room complete, chapter restoration, ending.",
  ["Trigger reward steps 1–6; verify exact colours, pitch notes C5/D5/E5/G5/A5/C6, shapes, durations and haptic.", "Verify quiet dips 200 ms before payoffs/milestones; no back-to-back Level 4–6 events; caps respected.", "Verify reduced-motion version for each row."],
  "Step colours/pitches/shapes/timings match reward-map.md; quiet dips exist; no stacked 4–6; caps obeyed; reduced-motion alternatives implemented; rewards never tied to payment/chance.", "both", "P2")
T("TC-ANM-005", ["REQ-020", "REQ-021"], ["SFX-CHAR-001..017", "SFX-GP-001..028", "SFX-UI-001..023", "SYS-008"], "SFX variants, repetition & voice limit",
  "All SFX triggers; audio profiler.",
  ["Trigger repeated actions 20 times: verify variants rotate without immediate repeat and ±2–4% pitch variation.", "Trigger many sounds at once (payoff + ambience + UI): verify 24-voice limit and priority/P0 preservation, no clipping.", "Verify per-sound instance limits and pooling."],
  "Variants differ subtly, no immediate repeats; pitch variation in range; voice cap/steal rules hold; P0 cues never stolen; no clipping/dropouts; pools reset cleanly.", "both", "P2")
T("TC-ANM-006", ["REQ-016", "REQ-020", "REQ-021"], ["MUS-001..013", "SYS-008"], "Music stems, transitions, ducking & quiet dips",
  "All regions, finale, complete, chapter restoration, ending, pause; music transport clock debug.",
  ["Enter each region; verify correct cue/stems and triggers (wake/state/harmony/progress).", "Complete a room: verify 200 ms quiet dip/duck, `MUS-010`/`SFX-GP-023`, afterglow, crossfade to next region.", "Run finale layers 1→4 and MUS-011 crossfade; chapter MUS-009; pause low-pass/duck; check loop seams."],
  "Stems align and fade as specified; triggers match animation-audio.md §6; quiet dip/duck present; finale layers stack on each pulse; ending crossfade smooth; loop seams click-free; pause/resume clean.", "both", "P1")
T("TC-ANM-007", ["REQ-020", "REQ-021"], ["MUS-001..013", "SFX-GP-023", "SFX-UI-018", "MUS-009", "MUS-011"], "Loudness & peak verification",
  "Final mastered audio files and in-engine mix capture across Windows output modes.",
  ["Measure integrated loudness and true peak for each music cue/stinger and full-mix capture.", "Check SFX individual peaks and full mix; verify -16 LUFS ±1 and true peak < -1 dBTP; SFX peak ≤ -3 dBFS.", "Repeat on headphones/speakers output modes."],
  "All cues meet -16 LUFS ±1 LU integrated; true peaks below -1 dBTP; SFX peaks ≤ -3 dBFS; full mix never clips; values recorded in test log with tool/date.", "both", "P2")
T("TC-ANM-008", ["REQ-020", "REQ-033"], ["SYS-008", "SCR-PLAY-01"], "Audio focus loss & recovery",
  "Gameplay, Pause, menu, story; alt-tab and audio device switch.",
  ["Alt-tab during gameplay/music: verify audio ducks/mutes within 150 ms and pauses; return → Pause shown, audio resumes only after Resume.", "Play story/stingers then alt-tab and return: verify no overlapping audio glitch.", "Change/disconnect audio device mid-room; verify graceful fallback/no crash."],
  "Audio mutes/ducks and pauses on focus loss, restores cleanly after Resume, no double-play/restart glitch; device change falls back safely; optional silent mode leaves game playable.", "manual", "P1")
T("TC-ANM-009", ["REQ-020", "REQ-022"], ["SYS-008", "SYS-011", "SFX-GP-001..028", "SFX-CHAR-016/017"], "Sound-off substitutes completeness",
  "Build with all audio muted; automated mapping audit + manual sample.",
  ["For every critical SFX/G music event, verify documented visual/text/caption substitute fires at the same time.", "Play sample rooms with audio off and verify no decision requires sound.", "Check captions toggle off still leaves essential visual cues."],
  "Every critical cue maps to a working visual/text substitute; no sound-only information; captions optional but visual cues always present; sound-off sample completes.", "both", "P1")

# ---------------- SAVE (7) ----------------
T("TC-SAVE-001", ["REQ-026"], ["SYS-007", "SYS-014", "GAME-SAVE-01"], "Atomic save & kill mid-write",
  "Save harness with fault injection at temp write, fsync, replace, checksum steps.",
  ["Kill process at 10 scripted points during save (including mid-temp and before/after replace).", "Relaunch and verify primary/backup load; verify no progress lost beyond last committed state; verify no half-written file accepted."],
  "Every case yields a valid old or new save (or recoverable backup); no corruption/crash; completed rooms/checkpoint intact; checksum validated; temp cleaned safely.", "automated", "P0")
T("TC-SAVE-002", ["REQ-026"], ["SYS-007", "SCR-ERROR-01"], "Corruption recovery",
  "Fixtures: corrupt primary bytes, truncated file, corrupt checksum, corrupt backup, both corrupt.",
  ["Start game with corrupt primary + good backup: verify recovery dialog and backup restored.", "Start with both corrupt: verify start-fresh/quit dialog, no raw errors; verify backup kept.", "Start with truncated file: verify same safe path."],
  "Good backup recovery restores valid progress with friendly dialog; both-corrupt path offers start fresh/quit with no data overwrite before choice; no raw codes; no crash.", "automated", "P0")
T("TC-SAVE-003", ["REQ-026"], ["SYS-007", "GAME-SAVE-01"], "Version migration fixtures",
  "Save fixtures v1, v2, current, and a save with unknown higher schema_version.",
  ["Load each fixture through migrator; verify fields/defaults mapped and progress preserved.", "Load unknown-newer save: verify refusal message and no overwrite (backup kept).", "Re-save and reload migrated save."],
  "v1→v2→current migration chain transforms fixtures correctly with no data loss; unknown-newer save is not overwritten and shows clear message; migrated save round-trips.", "automated", "P1")
T("TC-SAVE-004", ["REQ-026", "REQ-034"], ["SYS-007", "SCR-ERROR-01", "SCR-PAUSE-01"], "Disk full / permission failure",
  "Simulated unwritable save folder / disk-full error via test hook; gameplay mid-room and Complete.",
  ["Trigger save failure on Anchor, Complete, Pause and Settings change.", "Verify friendly error dialog, Try Again/manual retry, Continue Without Saving; verify in-memory room still playable and no raw path/code shown.", "Free space and Try Again: verify write succeeds once."],
  "Friendly plain-language error; no raw codes/paths; in-memory session preserved; retry works after space restored; no partial/corrupt save; Complete not silently lost.", "both", "P1")
T("TC-SAVE-005", ["REQ-026"], ["SYS-007", "SYS-014", "GAME-SAVE-01", "VAL-SIM-06"], "Suspend snapshot & checkpoint resume",
  "Mid-room state at Anchor and non-Anchor (pause/quit), with pending crossing, pin, partial teeth, blossoms.",
  ["Pause/quit mid-room; relaunch → Continue: verify resume at suspend snapshot digest identical.", "After resume trigger Rewind: verify it returns to latest activated Anchor checkpoint, not suspend point.", "Complete room after resume: verify flags/save committed once."],
  "Suspend resume exact (digest match); Rewind uses checkpoint snapshot; completed flags/blossoms commit once; Continue label/next room correct; no duplicated rewards.", "both", "P1")
T("TC-SAVE-006", ["REQ-026"], ["SYS-007", "economy.md §6"], "Clock manipulation independence",
  "Set system clock forward 30 days, backward 30 days, timezone change; game has no daily/timer logic.",
  ["Launch and play across clock changes; verify no unlock/lock, blossom, ending, save validity, notification or offer changes.", "Compare save files before/after; verify no timestamp-dependent fields affect logic."],
  "Zero gameplay/progression effect from wall-clock changes; no time-based unlocks/penalties exist; saves remain valid; no notifications/events triggered.", "manual", "P2")
T("TC-SAVE-007", ["REQ-026"], ["SYS-007", "SCR-CONFIRM-01", "SCR-MENU-01"], "Rapid saves, reinstall & new journey",
  "Save harness; Start Fresh flow; uninstall simulation (delete local save).",
  ["Trigger 50 rapid saves: verify coalescing/atomic writes, no corruption, final state correct.", "Start Fresh from Menu with confirm: verify backup of old save created, progress reset to new game, no stray flags.", "Delete save/reinstall: verify clean first-run (no cloud/account expected) and explain local-only storage."],
  "Rapid saves safe/final state correct; Start Fresh warns and resets all progress with backup; clean first-run after deletion; no duplicate/leftover unlock flags; behaviour matches privacy copy.", "both", "P2")

# ---------------- PERFORMANCE/PLATFORM (8) ----------------
T("TC-PERF-001", ["REQ-027"], ["SYS-003", "SYS-013", "ASM-018", "TC-PT-001"], "1080p frame-rate performance",
  "Min-spec and recommended Windows PCs; all 7 regions and representative rooms (LVL-01-05, 02-05, 03-03, 04-03, 04-08).",
  ["Measure frame time/FPS for 5 minutes per room at 1920×1080 with VSync on; record p95/p99 and 1% lows.", "Test worst-case VFX (max particles, finale dawn, reward payoff).", "Repeat after cold start and 20-minute session."],
  "60 FPS target met on recommended; min-spec 60 target and never below 30 FPS at 1080p; p95 frame time within budget; no sustained hitches; results recorded with hardware/build/date.", "manual", "P0")
T("TC-PERF-002", ["REQ-027"], ["ASM-018", "SYS-016"], "Memory, build size & load budgets",
  "Min-spec, recommended, Deck builds; profiler and file-size checks.",
  ["Measure cold start to menu, room load time, private working set, texture/audio memory, installed build size.", "Test each chapter load/unload for leaks and Addressables unload."],
  "Cold start ≤8 s min/≤5 s rec/≤6 s Deck; room load ≤2.0/1.5/1.8 s; working memory ≤2.5/3.0/2.2 GB; build ≤3.5 GB; texture ≤1.2/1.4/0.9 GB; audio ≤180/180/120 MB; chapter unload frees memory.", "manual", "P1")
T("TC-PERF-003", ["REQ-027"], ["ANM-UI-053", "ANM-UI-054", "ANM-UI-055", "SYS-003"], "Restart/rewind time",
  "Min-spec PC and Deck; 10 trials each of Rewind, Undo, Reset, room load.",
  ["Trigger Rewind at rift, Reset via hold, Undo, and room reload; measure trigger→control/ready.", "Verify Rewind <1 s, room restart <1 s, Undo <100 ms visual/instant logic, room load budget."],
  "Rewind/Reset-to-control <1.0 s in 10/10 on min-spec and Deck; Undo restores immediately (<100 ms logic); room load within TC-PERF-002 budget; no stutter that drops beats.", "both", "P1")
T("TC-PERF-004", ["REQ-027"], ["SYS-003", "SYS-013", "SYS-008"], "GC allocation & hot-path hygiene",
  "Profiler in representative rooms at 1080p, after 30 s warm-up.",
  ["Record managed allocation per frame/over a 60 s steady gameplay segment with no pause/save.", "Check event subscriptions/particle pooling after 20 room loads."],
  "Steady-state GC allocation 0 B/frame (measurement tolerance ≤0.5 KB/frame); no per-frame LINQ/string concat; no growing event listeners; no periodic GC spikes >2 ms on min-spec.", "both", "P1")
T("TC-PERF-005", ["REQ-027"], ["SYS-002", "SYS-003", "SYS-008", "SYS-013"], "30-minute soak per region",
  "Min-spec PC and Deck; one 30-min session per region with repeated rooms, payoffs, pauses and chapter unload.",
  ["Run 30 minutes per region, cycling gameplay/pause/complete/replay; log memory, FPS, GC, handles, audio voices.", "Monitor for leaks, growing objects, stuck loops, performance degradation."],
  "No memory leak (end working set within 5% of post-warm-up baseline); stable FPS within budget; no growing GC/unhandled objects; no crashes; audio voices bounded.", "manual", "P1")
T("TC-PERF-006", ["REQ-001", "REQ-027"], ["SCR-MENU-01", "SCR-PLAY-01", "SCR-SETTINGS-01"], "Display modes, aspect & window lifecycle",
  "Windows build on 16:9, 16:10, 21:9, 32:9 displays/windows; windowed, borderless, fullscreen.",
  ["Switch display modes/resolution; alt-tab; minimize/restore; toggle fullscreen (Alt+Enter); resize window.", "Verify UI reflows, safe area, HUD/lanes/captions anchors, audio/focus pause and state.", "Test 16:9, 16:10, 21:9, 32:9 clamping."],
  "All modes work without crash; UI reflows correctly per layout matrix; focus loss auto-pauses and audio ducks; resume safe; 32:9 clamps; fullscreen exit resizes cleanly.", "manual", "P1")
T("TC-PERF-007", ["REQ-001"], ["SYS-016", "POL-004", "ASM-025"], "Steam Deck target verification",
  "Steam Deck (or equivalent 1280×800 handheld PC with controller); Steam build.",
  ["Run cold start, 7 regions, sample rooms and full session at 1280×800 with default settings, controller-only.", "Measure FPS, battery/heat, readability of text/HUD/lanes at 7-inch.", "Check sleep/resume auto-pause + snapshot and Steam Deck compatibility checklist."],
  "60 FPS target at 1280×800 with floor ≥30; UI/text/lanes readable; controller-only full flow; sleep/resume safe; suspend/resume snapshot works; if Verified criteria not met, record gap and target 'Playable' honestly.", "manual", "P2")
T("TC-PERF-008", ["REQ-034"], ["SYS-007", "SYS-015", "technical-plan.md §4/§10"], "Network, logs & PII audit",
  "Release build; network capture tool; local save/log inspection across a full session.",
  ["Capture all network traffic during launch, play, pause, quit, error paths.", "Inspect save files and any local logs for usernames, emails, IPs, machine IDs, full file paths or unexpected fields.", "Trigger error paths and inspect player-facing messages/diagnostics."],
  "Zero outbound game network packets (platform client excluded); save contains only documented progress/settings fields; logs/messages contain no PII, tokens, full paths or raw error codes to players; release diagnostics minimal/sanitized.", "both", "P2")

# ---------------- ASSETS (4) ----------------
T("TC-ASSET-001", ["REQ-019", "REQ-030"], ["data/asset-register.csv", "asset-engine.md", "ANM-CHAR-001..027", "ANM-OBJ-001..015", "SFX-CHAR-001..017", "SFX-GP-001..028", "SFX-UI-001..023", "MUS-001..013"], "Asset prompt coverage audit",
  "Repository package + generator scripts; no build required.",
  ["Run tools/build_assets.py and tools/validate_package.py.", "Verify every visual output ID, sheet ANM, SFX variant, MUS stem and store asset appears exactly once in a prompt row; counts match specs.", "Verify 2 fonts, 6 screenshots, 129 procedural ANM rows, 6 haptic rows in non-generated section; prompt check failures = 0."],
  "Coverage audit PASS: generated outputs 525 = 303 visual + 42 sheets + 145 SFX + 35 music; source-only 143; Missing 0; Prompt check failures 0; asset register 157 rows; no ID missing or duplicated.", "automated", "P0")
T("TC-ASSET-002", ["REQ-030"], ["TEMP-ASSET-*", "data/asset-register.csv", "asset-engine.md"], "Placeholder replacement audit",
  "Beta/release candidate build and source tree; placeholder mapping in test-notes.md §5.",
  ["Scan build assets, scenes/prefabs and string tables for TEMP-ASSET IDs or magenta placeholder material.", "Verify every prototype placeholder mapped to final AST/ANM ID is replaced and reviewed.", "Verify no placeholder in store screenshots/video."],
  "Zero TEMP-ASSET and zero placeholder material/strings in beta/release; every mapped final asset exists and passes acceptance; screenshots/video use final assets only.", "automated", "P1")
T("TC-ASSET-003", ["REQ-019", "REQ-031"], ["AST-UI-010", "AST-OBJ-003", "AST-CHAR-001", "AST-ENV-101..128", "AST-VFX-005", "MUS-001..013"], "Visual & audio acceptance sampling",
  "Candidate final assets; target camera; audio tools; art review checklist.",
  ["Sample every asset category for palette, top-left 45° light, 3-layer depth, bevel/outline, pivot/atlas, resolution, text-free art, negative-list compliance.", "Check all 7 regions × 4 layers STOPPED/RESTORED and character identity tokens.", "Audio sample checks loudness, loops, variants, no clipped/harsh cues, no copyrighted melody."],
  "100% sampled assets pass category acceptance; no text baked in art; no IP/trademark/gambling/visual violations; 2.5D look reads consistently; audio passes spec; rejected assets logged and regenerated.", "manual", "P2")
T("TC-ASSET-004", ["REQ-030", "REQ-031"], ["tools/validate_package.py", "registers/requirements.md", "registers/id-registry.md", "registers/traceability.csv", "levels.md"], "Package consistency validator",
  "Repository package, Python 3.10+.",
  ["Run python tools/validate_package.py.", "Verify required files, manifest statuses, register counts/IDs, 32 levels, 8 JSON samples, 32 story beats (2 lines ≤72 chars), 171 ANMs, 525 prompts, register CSV, traceability requirement coverage, ID resolution."],
  "Validator exits 0 with zero errors; all IDs resolve; all requirements linked in traceability; no forbidden placeholders; manifest complete.", "automated", "P0")

# ---------------- ETHICS (3) ----------------
T("TC-ETH-001", ["REQ-029"], ["ETH-001..ETH-056", "ethics-audit.md", "EQ-01..EQ-21"], "Release-candidate ethics re-audit",
  "Release candidate build, final copy and store assets.",
  ["Re-run every ETH row against the actual build/copy/config.", "Confirm every EQ-01..EQ-21 has PASS or closed FIX with owner/date/re-audit; record measured Thank You Test/fairness evidence.", "Check no purchase/ad/notification/random-reward code or screen appeared since design."],
  "All audit rows PASS on RC, 0 open FIX; all 21 questions covered; evidence updated with build/copy references/test IDs; sign-off owner/date recorded; any FIX blocks release until closed.", "manual", "P0")
T("TC-ETH-002", ["REQ-014", "REQ-029", "REQ-034"], ["SCR-MENU-01", "SCR-ECHO-01", "SCR-COMPLETE-01", "VIG-05"], "Free/offline full completion & Thank You Test",
  "Release build on offline PC; new save; participant group for Thank You Test survey.",
  ["Complete all 32 rooms, ending, Echo Shelf epilogue offline without any purchase/ad/account; network capture confirms zero traffic.", "Collect 12 Echo Blossoms and verify epilogue; complete once with <12 to verify ending independent.", "Ask Thank You Test yes/no and fairness/enjoyment items in Round 2."],
  "Entire game + optional epilogue completable offline with base game only; zero purchase/ad prompts; ending independent of Blossoms; Thank You Test yes ≥4/5 target and fairness/enjoyment medians recorded (or result honestly reported).", "manual", "P1")
T("TC-ETH-003", ["REQ-029"], ["STB-001..032", "REST-01..07", "SCR-ERROR-01", "SCR-ECHO-01", "release-legal.md §3"], "Copy & claims review",
  "All in-game copy/strings and store copy/capsules/trailer script.",
  ["Review every string and store copy against ethics rules 3, 6, 9, 15 and no-guilt/no-pressure requirements.", "Check no guaranteed retention/revenue/addiction claims, no fake countdowns/scarcity, no misleading screenshots/previews, no fake quotes/awards.", "Check Echo locked-card conditions and error/rewind copy."],
  "Editorial/ethics sign-off: no manipulative, deceptive or over-promising copy; previews match delivered content; all claims truthful; issues fixed before RC.", "manual", "P1")

# ---------------- RELEASE (5) ----------------
T("TC-REL-001", ["REQ-032"], ["SCR-MENU-01", "SCR-NOTICE-01", "AST-STORE-001..008", "AST-UI-001", "SHOT-01..06", "POL-001..007"], "Store, privacy & rating checklist",
  "Release candidate and store submission assets.",
  ["Verify all store assets exist at required sizes/formats, captions/ordering correct, screenshots from release build, trailer accurate.", "Verify store copy, What's New, keywords/category, privacy notice URL, data disclosure, age-rating questionnaire answers complete and truthful.", "Verify credits/Notices text, privacy summary and support channel published."],
  "Every checklist item present/approved; no missing or misleading asset; copy meets ethics rule 15; privacy/rating data complete; submission-ready package.", "manual", "P1")
T("TC-REL-002", ["REQ-032"], ["LIC-001..016", "CH-01..04", "OQ-006"], "Licence register & IP/trademark sign-off",
  "Repository package; search reports; contractor agreements; licence proofs.",
  ["Verify every font/package/audio/art/tool row has licence/proof/date; no unlisted third-party asset in build.", "Complete trademark/similarity search for title and names; record results/renames.", "Verify work-for-hire assignments for commissioned art/audio and AI disclosure record."],
  "Licence register complete with proofs; no unlicensed asset; IP search complete and cleared or renames made; AI disclosure ready; legal sign-off owner/date recorded.", "manual", "P1")
T("TC-REL-003", ["REQ-032"], ["POL-001..011"], "Policy register re-verification",
  "registers/policy-register.md; current platform policy pages; submission date.",
  ["Re-open every POL source URL; confirm rules/limits/values still current.", "Update conservative values, affected requirements/tests and Decision Log for any change.", "Check review dates have not expired."],
  "All 11 POL rows checked within review window and on submission day; any change reflected in package with DEC entry and re-tested; policy sources reachable; owners/dates recorded.", "manual", "P2")
T("TC-REL-004", ["REQ-001", "REQ-024", "REQ-031", "REQ-032"], ["SYS-016", "SYS-018", "tools/validate_package.py"], "Reproducible build, debug strip & rollback",
  "Clean machine or CI runner; tagged release candidate; archived previous build.",
  ["Run documented build steps from clean checkout: package validator → EditMode/PlayMode tests → Addressables → IL2CPP Win64 release build → artifact checks.", "Verify release build has no DevTools assembly/symbols, F1 no-op, zero cheat strings, DEVELOPMENT_BUILD false.", "Verify artifact checksums, version/build number, archived previous build and rollback default-branch procedure."],
  "Build reproduces from clean checkout with documented steps; all validators/tests pass; debug/cheat stripped with proof; artifact/checksum/version recorded; rollback build archived and procedure tested/documented.", "both", "P1")
T("TC-REL-005", ["REQ-028", "REQ-032"], ["TC-CORE-002", "TC-CORE-003", "TC-CORE-004", "TC-CORE-006", "TC-CORE-007", "TC-CORE-008", "TC-CORE-010", "TC-CORE-011", "TC-SAVE-001", "TC-SAVE-002", "TC-UI-001", "TC-UI-002"], "Release-candidate smoke list (12 P0)",
  "Release candidate build on min-spec PC and Deck.",
  ["Run the 12 smoke tests: core nudge, drum, harmony, Chronal seam, Time Lock, safe-position/rewind, completion order, rewind speed, save kill-mid-write, corruption recovery, screen map, back/pause/focus-loss.", "Record pass/fail, build, device, date; verify zero open P0/P1 defects."],
  "12/12 smoke cases pass on every release-candidate build; any failure blocks release; results stored with build/device/date; zero open P0/P1 defects.", "manual", "P0")

# ---------------- PLAYTEST (2) ----------------
T("TC-PT-001", ["REQ-028"], ["LVL-01-01", "LVL-01-03", "LVL-01-05", "LVL-02-01", "ASM-021"], "Gate 4 prototype playtest (5 target players)",
  "4-room greybox Windows prototype (LVL-01-01, 01-03, 01-05, 02-01) + kicker/safe-position fixtures; 45-min moderated sessions; 5 target players matching Player Needs Profile.",
  ["Consent/recording rules; conduct think-aloud session: first 30 s, tutorial, wake/pump/brake, catch/sync preview, Chronal pin, one Rewind and retry, reward moment, session ending.", "Observe task success, time to first meaningful action, hints, fails before win, confusion points, stopping behaviour.", "Measure understand-goal yes/no, want-more yes/no, enjoyment 1–5, fairness 1–5, Thank You Test yes/no, crashes/P0."],
  "PASS if ≥4/5 understand goal unaided, ≥4/5 want to play more, median enjoyment ≥4/5, median fairness ≥4/5, zero crashes/P0 blockers, and ≥4/5 can explain pump/catch after play; otherwise REVISE/HOLD/CANCEL with fix and re-test. Result not yet available: HOLD (OQ-004).", "manual", "P0")
T("TC-PT-002", ["REQ-028"], ["LVL-01-01..LVL-04-08"], "Round 2 vertical-slice/content playtest (5–8 players)",
  "Vertical slice with 8 sample rooms at final/slice art+audio, accessibility settings, save/suspend; 60–75 min sessions; 5–8 target players including ≥2 accessibility or low-skill testers.",
  ["Run tasks across prototype lessons, rescue, chain, Expert room, finale preview, one fail/Rewind and retry, Echo Shelf collect, one session ending, settings and sound-off check.", "Measure first-try success/duration per room, hints, failures, confusion, enjoyment/fairness/Thank You Test, ad-free/no-pressure check (N/A ads), stopping behaviour, accessibility task success.", "Hold a 20-min debrief; log issues; verify fixes and re-test with ≥3 new/returning testers for any missed threshold."],
  "Report honest results per measure vs targets; any failed threshold gets design fix + re-test before content freeze/launch; sample limitations stated; no telemetry; notes without personal data. Not yet run: HOLD (OQ-005).", "manual", "P1")


# ---------------------------------------------------------------------------
# Markdown generation
# ---------------------------------------------------------------------------
def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ").strip()


def build():
    L = []
    A = L.append
    from collections import Counter
    areas = Counter(t["tc"].split("-")[1] for t in TESTS)
    A("# Test Notes and QA Plan — Pendulum Rescue: The Clock That Forgot Time\n")
    A("Owner module: QA and playtesting. This file contains actual test cases, coverage map, automation, device matrix, playtest protocol, prototype scope/placeholders, and honest gate outcomes (Gate 4 and Gate 6). Gate definitions and pass thresholds are owned by `references/quality-gates-and-validation.md`; requirements are owned by `registers/requirements.md`; test design rules by `modules/qa-and-playtesting.md`. Use `templates/test-case-template.md` field order.\n")
    A(f"**Status:** design/test specification complete; execution **HOLD — no build or test run exists yet**. Gate 4 (prototype) is `HOLD — awaiting prototype test results` (`OQ-004`); Gate 6 (release) is `HOLD — verification pending` (`OQ-005`). No test here is claimed as passed at runtime.\n")
    A(f"**Test case count:** {len(TESTS)} (`TC-CORE` {areas.get('CORE',0)}, `TC-SIM` {areas.get('SIM',0)}, `TC-CONT` {areas.get('CONT',0)}, `TC-DAT` {areas.get('DAT',0)}, `TC-NAR` {areas.get('NAR',0)}, `TC-UI` {areas.get('UI',0)}, `TC-A11Y` {areas.get('A11Y',0)}, `TC-ANM` {areas.get('ANM',0)}, `TC-SAVE` {areas.get('SAVE',0)}, `TC-PERF` {areas.get('PERF',0)}, `TC-ASSET` {areas.get('ASSET',0)}, `TC-ETH` {areas.get('ETH',0)}, `TC-REL` {areas.get('REL',0)}, `TC-PT` {areas.get('PT',0)}). Every test has ID, linked requirements, entity IDs, area, preconditions, actual steps, expected result, type, priority and platform.\n")
    A("## 1. Test cases\n")
    A("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for t in TESTS:
        steps = " ".join(f"{i+1}) {s}" for i, s in enumerate(t["steps"]))
        A(f"| `{t['tc']}` | {', '.join('`'+r+'`' for r in t['reqs'])} | {md(', '.join(t['entities']))} | {md(t['area'])} | {md(t['pre'])} | {md(steps)} | {md(t['expected'])} | {t['type']} | {t['prio']} | {md(t['plat'])} |")
    A("")
    A("**Evidence format for every future run:** `TC ID | build version+commit | device/OS | input device | date | PASS/FAIL/BLOCKED | evidence file/log path | notes`. Failed cases get a defect ID, severity (P0–P3), owner and retest result. Tests are not deleted when they fail; they are retested after fix.\n")

    A("## 2. Coverage map\n")
    A("| Applicable area | Covered by | Notes / N/A |")
    A("|---|---|---|")
    A("| Menu, navigation, UI layouts | `TC-UI-001..010`, `TC-A11Y-001..012` | 18 screens; RES-01..06; 100/150% text; keyboard/gamepad; popup/back/focus loss; debounce; settings; lanes. |")
    A("| Gameplay, physics/model, levels, tutorial | `TC-CORE-001..017`, `TC-SIM-001..006`, `TC-CONT-001..008`, `TC-DAT-001` | Nudge/pump/brake/reverse/catch, drive drum, harmony, kicker, Chronal/seam/Time Lock, safe position, rescue, goal/complete, rewind/undo/reset, hints, tutorial, speed, 32 rooms, 8 JSON samples. |")
    A("| Economy, save, retention | `TC-SAVE-001..007`, `TC-CONT-005`, `TC-NAR-005` | Save/backup/migration/suspend/clock; economy simulator `N/A — no currency`; retention/daily/streak `N/A — no daily loop`. |")
    A("| Ads, purchases, monetization | `TC-ETH-001..003`, `TC-REL-001..005` | `N/A — no ads, IAP, shop, consent or purchase flow exists`; absence is audited, not tested as a feature. |")
    A("| Animation, audio, haptics | `TC-ANM-001..009` | 171 ANM, 145 SFX outputs, 35 music stems, 6 HAP patterns; button states, ambient loops, combo pairing, mix, focus, sound-off. |")
    A("| Accessibility, localization, photosensitivity, captions | `TC-A11Y-001..012` | Contrast, colourblind, sound-off, reduced motion, flash review, high contrast, 150%, keyboard/gamepad, screen reader, captions, pseudo-loc, haptics. |")
    A("| Analytics, privacy, security, ethics | `TC-ETH-001..003`, `TC-PERF-008`, `TC-SAVE-004` | `N/A analytics — none collected`; privacy/no-network/PII audit; ethics re-audit; Thank You Test; copy review. |")
    A("| Performance, platform, interruptions, regression | `TC-PERF-001..008`, `TC-SIM-004/005`, `TC-REL-004`, `TC-PT-001/002` | FPS/memory/load/GC/soak, Deck, resolutions, focus/lifecycle, 100-run repeatability, build strip, playtests. |")
    A("| Assets & prompt pack | `TC-ASSET-001..004` | 525 generated prompts + 143 non-generated rows; zero missing; placeholders; visual/audio acceptance. |")
    A("")
    A("**Requirement coverage:** every `REQ-001..REQ-034` appears in at least one test case above and in `registers/traceability.csv`; `tools/validate_package.py` verifies test IDs resolve and requirements are covered.\n")

    A("## 3. Test techniques and automation\n")
    A("- **Requirement-based testing** for every REQ; **boundary-value analysis** on phase/k boundaries (0.15/0.25/0.35, 0.20 s vs 0.21 s, 12 vs 13 ticks), **state-transition testing** across `STATE-*`, **decision tables** for nudge outcomes/goal-rewind order/save recovery, **negative/error-path testing** for invalid data, corrupt saves, disk full, input conflicts, and **equivalence partitioning** of devices/resolutions/input modes.\n- **Exploratory charters (manual, 30–45 min each, run during M2–M4):** (1) *Break the beat* — try to desync, pin, unpin, leave posts, spam inputs, and find any mislabeled outcome or stuck lane; (2) *Time-state stress* — switch fields while standing/jumping/on lifts/bridges/stairs and hunt for crush, rewind loops, or misleading ghosting; (3) *Save & recovery safari* — kill, corrupt, fill disk, alt-tab, Alt+F4, reinstall and verify recovery copy/screens; (4) *Accessibility switchboard* — combine 150% text, high contrast, reduced motion, colourblind palette, captions off, sound off, 0.75× speed and complete room+menu flows; (5) *Prompt-safety hunt* — attempt to trigger any purchase/ad/daily/rating/consent prompt or guilt copy (expect none).\n- **Automated:** EditMode pure-domain property tests (`TC-SIM-001..003`, `TC-SIM-006`), content validator/replay (`TC-CONT-001..005/007/008`, `TC-DAT-001`), package/prompt/traceability validator (`TC-ASSET-001/004`), save fault-injection (`TC-SAVE-001..003`), digest repeatability (`TC-SIM-004/005`), contrast token checker (`TC-A11Y-001`), static key/hard-coded string scan (`TC-A11Y-011`), layout screenshot comparison at RES-01..06 (`TC-UI-004/005`) once UI exists, release strip check (`TC-REL-004`).\n- **Manual:** feel/timing, tutorial clarity, audio mix, visual/2.5D consistency, accessibility reasoning, store assets, device compatibility, playtest sessions. Performance tests use the Unity Profiler + external frame-time capture; no telemetry is embedded in the game.\n- **Simulators:** economy simulator **N/A — no currency/economy**; ad simulator **N/A — no ads**. Content replay/solver, save fault injector and repeatability digest harness are the only simulators/harnesses required; run counts: 100 repeats × 2 device classes (`TC-SIM-004`), 2,000 fuzz cases (`TC-SIM-006`), 10 kill points (`TC-SAVE-001`), 50 rapid saves (`TC-SAVE-007`). No invented results are reported.\n")

    A("## 4. Device and environment matrix\n")
    A("| Class | Configuration | Purpose | Status |")
    A("|---|---|---|---|")
    A("| Min-spec PC | Windows 11 x64 (also Windows 10 22H2 best-effort), 4-core CPU, GTX 1050/RX 560-class GPU, 8 GB RAM, SSD, 1920×1080 | Minimum performance/soak/smoke | To be sourced/assigned (`OQ-005`) |")
    A("| Recommended PC | Windows 11 x64, 6-core CPU, GTX 1660/RX 5500 XT-class GPU, 16 GB RAM, SSD, 1920×1080/2560×1440 | Target experience/visual review | To be assigned |")
    A("| Steam Deck | Steam Deck (SteamOS/Proton) 1280×800, built-in controller | Verified target, text/UI readability, sleep/resume | To be sourced (`OQ-011`) |")
    A("| Display matrix | 1280×720, 1920×1080, 1280×800, 2560×1080 (21:9), 2560×1440, 1920×1200; 32:9 clamp | Layout/RES-01..06 | Automated captures + manual check |")
    A("| Inputs | Keyboard only, keyboard+mouse, Xbox-compatible gamepad, generic XInput/gamepad, hot-plug/unplug | Input parity/remap/focus | To be tested |")
    A("| Audio | Stereo speakers, headphones, muted output, device change | Mix/focus/sound-off | To be tested |")
    A("| OS builds | Windows 11 current, Windows 10 22H2 | Compatibility; verify lifecycle (`POL-011`) | To be tested |")
    A("")
    A("WebGL/mobile/console device matrices are `N/A — not targeted in v1.0`.\n")

    A("## 5. Prototype scope, protocol and placeholders (Gate 4)\n")
    A("### 5.1 Four-room greybox slice (`profile.md` §7)\n")
    A("| Room | Tests what | Required prototype fixtures | Pass signal |")
    A("|---|---|---|---|")
    A("| `LVL-01-01` A Small Push | Move/Jump, Tempo Post, wake, nudge-right bell, gate, exit, Complete | Placeholder art, basic HUD, goal card, one gate/bell | Player stands at post and presses the prompted direction unaided; bell/gate feedback clear |")
    A("| `LVL-01-03` Higher, Little Clock | Pump/amplitude k=2, Drive Drum, bridge, pump/brake labels | Drum pips, reach ring, bridge segment | Player can explain/perform pump-with-motion to extend bridge; failure has no penalty |")
    A("| `LVL-01-05` Two Clocks, One Breath | Catch inward, Sync Lanes, ghost preview/SYNC, Harmony pulses, latch gate | Two T=2 pendulums, lanes/preview UI, latch gate | ≥4/5 target testers understand lanes/preview and can produce 2 pulses (with hint if needed) |")
    A("| `LVL-02-01` The Sleeping Sap | Chronal pendulum, seam, Past/Future badge, Time Lock pin, Past bridge | Chronal bob/post, field layers, bridge, state badge | ≥4/5 can make Past bridge solid and cross; can explain amber circle vs aqua diamond |")
    A("| Fixtures (not full rooms) | Kicker pulse wake target; safe-position push-out/rewind; 3-rewind hint chip; pause/undo/reset | Scripted debug scenarios | Deterministic behavior observed; no soft-lock; recovery feels fair |")
    A("")
    A("**Explicitly out of prototype scope:** final art/audio, story cast/ending, Echo Shelf/vignettes, full 32 rooms, Echo Blossoms, settings polish beyond reduced-motion/speed checks, performance claims. The prototype is a **Windows PC greybox**; console/mobile N/A. **No prototype build exists yet; Gate 4 result = HOLD (`OQ-004`).**\n")
    A("### 5.2 Gate 4 protocol (`TC-PT-001`)\n")
    A("- **Participants:** 5 target players matching the Player Needs Profile (mastery seeker + explorer, ages 16–35, puzzle/adventure interest; include at least 1 low-skill/less-experienced puzzle player; guardian consent for any minor). **Consent:** written adult consent / guardian consent + age-appropriate assent for minors; no recording of minors without guardian consent; notes stored without personal data; participants may stop anytime.\n- **Session (45 min):** welcome/consent (5) → think-aloud play of 4 rooms + fixtures (30) → comprehension questions (5) → post-session items (5): understand goal (yes/no), want to play more (yes/no), enjoyment 1–5, perceived fairness 1–5, Thank You Test yes/no, 'explain how pumping and catching change a swing' (open response scored yes/no).\n- **Tasks:** reach first wake; pump to extend bridge; catch P2 to make 2 harmony pulses; pin Past and cross; trigger one Rewind and continue; reach one room Complete; find the hint; stop at a clean point.\n- **Observation sheet:** time to first meaningful action, task success, prompts/hints needed, fails before win, confusion points, verbatim quotes, whether testers can explain outcome labels, stopping behaviour. No personal data in notes; participant IDs P1–P5 only.\n- **Pass thresholds (`ASM-021`):** understand goal unaided ≥4/5; want more ≥4/5; median enjoyment ≥4/5; median fairness ≥4/5; zero crashes/P0 blockers; ≥4/5 explain pump/catch after play. **Outcome rule:** PASS → proceed to M2; REVISE → design fix + re-test with ≥3 new/returning testers before content scale; HOLD → unresolved blocker; CANCEL → after two revision rounds core loop still fails thresholds. **Current outcome: HOLD — awaiting prototype test results.**\n")
    A("### 5.3 `TEMP-ASSET-*` prototype placeholders and mapping\n")
    A("| Placeholder ID | Prototype stand-in | Final asset / IDs to replace before beta |")
    A("|---|---|---|")
    placeholders = [
        ("TEMP-ASSET-PENDO", "Grey capsule with key icon", "`ANM-CHAR-001..011`, `AST-CHAR-001`"),
        ("TEMP-ASSET-TOCK", "Small grey dot with label", "`ANM-CHAR-012..015`, `AST-CHAR-002`"),
        ("TEMP-ASSET-PENDULUM", "Grey rod + circle, debug phase text", "`AST-OBJ-001..003`, `ANM-GP-001..006`, `ANM-OBJ-008`"),
        ("TEMP-ASSET-POST", "Grey pedestal with ring", "`AST-OBJ-004`, `ANM-OBJ-014`, `ANM-GP-007`"),
        ("TEMP-ASSET-DRUM", "Grey box with 0–3 pips", "`AST-OBJ-005`, `ANM-OBJ-001`, `ANM-GP-008`"),
        ("TEMP-ASSET-KICKER", "Grey bell + arrow rail", "`AST-OBJ-006`, `ANM-OBJ-002`, `ANM-GP-009`"),
        ("TEMP-ASSET-GATE-BRIDGE", "Grey slabs with open/closed state", "`AST-OBJ-007/009`, `ANM-OBJ-003/004`, `ANM-GP-010/012`"),
        ("TEMP-ASSET-STATES", "Amber/aqua tinted whiteboxes with PAST/FUTURE text", "`AST-OBJ-003/004/015/016/018..021/024`, `ANM-OBJ-013/015`, `ANM-GP-013`"),
        ("TEMP-ASSET-ENV", "Flat teal backdrop + grid", "`AST-ENV-101..128`, `AST-ENV-201/202`, `ANM-ENV-001..028`"),
        ("TEMP-ASSET-UI", "Default Unity button/panel + TMP labels", "`AST-UI-001..060`, `AST-MAP-001..010`, `ANM-UI-*`"),
        ("TEMP-ASSET-VFX", "Simple scaled circle particles", "`AST-VFX-001..018`, `ANM-VFX-001..012`"),
        ("TEMP-ASSET-AUDIO", "Click/vibrato/backup tones only", "All `SFX-*`, `MUS-*` (placeholders must be silent or labeled TEMP in prototype)"),
        ("TEMP-ASSET-STORE", "N/A — no store art in prototype", "`AST-STORE-001..008` before store page, not prototype"),
    ]
    for a, b, c in placeholders:
        A(f"| `{a}` | {b} | {c} |")
    A("")
    A("Placeholders must be visibly labeled in dev builds and never appear in beta/release; `TC-ASSET-002` audits removal. The full final prompt pack already exists for every replacement (`asset-engine.md`), so placeholder removal does not depend on new design work.\n")

    A("## 6. Playtest protocol (two rounds)\n")
    A("| Element | Round 1 — Prototype (Gate 4) | Round 2 — Vertical slice / content |")
    A("|---|---|---|")
    A("| Purpose | Test core nudge/catch/pin fun, comprehension, fairness, recovery | Test full 8-sample vertical slice, difficulty curve, Echo/rescue/story flow, accessibility, session stop |")
    A("| Participants | 5 target players (`TC-PT-001`) | 5–8 target players incl. ≥2 accessibility or low-skill testers (`TC-PT-002`) |")
    A("| Build | 4-room greybox + fixtures, placeholder assets | Vertical slice: 8 sample rooms with slice/final art+audio, settings, save, Echo Shelf basics |")
    A("| Duration | 45 min individual | 60–75 min individual or paired observation |")
    A("| Tasks | First 30 s, tutorial, pump, catch/sync, pin, Rewind/retry, Complete, clean stop | All prototype tasks + rescue, chain, Expert, finale preview, Echo Blossom, hint tiers, sound-off/reduced-motion task, settings, session ending |")
    A("| Measures | Goal understanding, want-more, enjoyment/fairness 1–5, Thank You Test, pump/catch explanation, crashes/P0 | First-try success and time per room vs tier targets, hints, Rewinds, confusion, enjoyment/fairness, Thank You Test, accessibility task success, stopping behaviour |")
    A("| Privacy | Written consent/guardian consent; notes without personal data; no recording of minors without consent | Same; accessibility testers may request extra time/assistance without affecting results |")
    A("| Iteration rule | Any failed threshold → design fix → re-test with ≥3 new/returning testers before content scale | Any failed threshold → fix → re-test with ≥3 testers; record fixes in Decision Log; no scale-up of failing area |")
    A("")
    A("Results will be recorded here with participant counts (not names), build version, date, aggregate scores and limitations. A small convenience sample never proves statistical confidence; findings are directional. **No rounds have been run yet.**\n")

    A("## 7. Gate outcomes, release readiness and smoke list\n")
    A("| Gate / area | Status | Evidence / missing evidence |")
    A("|---|---|---|")
    A("| Gate 4 — Prototype | **HOLD — awaiting prototype test results** | Protocol and thresholds specified (`§5`, `TC-PT-001`); no build or playtest run; `OQ-004`. Never claimed PASS. |")
    A("| Gate 6 — Release readiness | **HOLD — verification pending** | Design package complete; build, automated tests, hardware/performance, accessibility, playtests, legal/trademark/rating and RC ethics re-audit pending (`OQ-005`, `OQ-006`, `OQ-007`, `OQ-011`); `TC-ETH-001`, `TC-REL-001..005`. |")
    A("| Automated test execution | **HOLD** | No Unity test run; package-level Python validator is the only automated check run at design time (`tools/validate_package.py`). |")
    A("| Simulator results | **N/A / HOLD** | Economy/ad simulators N/A (no economy/ads); content replay, digest repeatability, save fault injection, fuzz are specified, not run until build. |")
    A("")
    A("**Release-candidate smoke list — 12 P0 cases run on every RC build (`TC-REL-005`):** `TC-CORE-002` nudge rules; `TC-CORE-003` amplitude/drum; `TC-CORE-004` harmony/lanes; `TC-CORE-006` Chronal/seam; `TC-CORE-007` Time Lock; `TC-CORE-008` safe position; `TC-CORE-010` goal/complete order; `TC-CORE-011` rewind speed; `TC-SAVE-001` kill mid-write; `TC-SAVE-002` corruption recovery; `TC-UI-001` screen map; `TC-UI-002` back/pause/focus-loss. **Status: not yet run.**\n")
    A("**Release-readiness verification list (all `HOLD`):** (1) prototype Gate 4 evidence + fixes; (2) full automated suite green; (3) 30-min soak on min-spec and Deck; (4) save/migration/corruption tests on real hardware; (5) accessibility sound-off/reduced-motion/colourblind/150%/screen-reader passes; (6) flash/loudness scans; (7) ethics RC re-audit with copy/store assets; (8) legal/privacy/trademark/rating sign-off; (9) store assets/metadata/submission approval; (10) build reproducibility/debug strip/rollback archive.\n")

    A("## 8. QA acceptance criteria\n")
    A("- [x] Every requirement has priority, acceptance criterion and verification method (`registers/requirements.md`); every requirement links to test IDs here.")
    A("- [x] Coverage meets the Standard traceability level: actual test cases for every applicable area (`§1–§2`), 97 cases.")
    A("- [x] Simulators have explicit pass criteria and run counts or N/A with reason (`§3`: economy/ads N/A; 100-run digest, 2,000 fuzz, 10 kill points, 50 saves specified).")
    A("- [x] Playtest rounds, participants, tasks, measures, privacy and iteration rules are set (`§5–§6`).")
    A("- [x] Device matrix and evidence storage format are defined (`§1`, `§4`).")
    A("- [x] Regression smoke list exists and release gate criteria are referenced (`§7`).")
    A("- [ ] Tests actually executed, results recorded and defects retested — **HOLD** until build/testers/hardware exist (`OQ-004`, `OQ-005`).\n")
    A("**Compliance note:** This is a complete, executable test specification, not a report of passing tests. Gate 4 and Gate 6 remain honestly `HOLD`; nothing here claims runtime success, measured performance, or player endorsement. The 97 tests cover all applicable areas; absent features (ads, purchases, daily retention, economy, analytics) are explicitly audited as absent rather than silently omitted.\n")

    (DOCS / "test-notes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote test-notes.md: {len(TESTS)} tests; ids unique: {len(set(t['tc'] for t in TESTS)) == len(TESTS)}")


if __name__ == "__main__":
    build()
