# Game Profile — Pendulum Rescue: The Clock That Forgot Time

Version: 1.0.0 · Date: 2026-12-24 · Status: in design (package complete; prototype and release verification `HOLD`) · Preset: **Standard** (`ASM-001`)

Source: user brief "Pendulum Rescue — The Clock That Forgot Time" (`FACT-USER`, 2026-12-24). Evidence labels follow `SKILL.md`: `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK`; psychology claims carry a strength (**Research**, **Limited**, **Heuristic**).

## 1. Identity

| Field | Value |
|---|---|
| Working title | **Pendulum Rescue: The Clock That Forgot Time** (`FACT-USER`) |
| One-line concept | A tiny clockwork creature wakes in a stopped clock tower and restores a world frozen between past and future by nudging, catching and synchronising enormous ancient pendulums. |
| Source material | User game brief supplied in this session (`FACT-USER`); no other game, asset, story or code was supplied. |
| Profile version | 1.0.0 |
| Status | Idea → profile → **in design**. Design package complete; build/playtest evidence not yet produced. |
| Core identity | *"Time never truly stopped. It was simply waiting for someone to make the first swing."* (`FACT-USER`) |

## 2. Experience

| Field | Value |
|---|---|
| Player fantasy | You are **Pendo**, a palm-sized clockwork creature with a pendulum-heart, who can hear the rhythm of time itself. You walk up to the great pendulums, listen to their beat, and give the one push or catch that sets a whole region swinging again. |
| Player promise | *"Every swing has a beat, and every beat can bring something back."* You will read the arc of a pendulum, control its direction and reach, layer its beat with others, and watch a frozen world visibly return to motion. |
| Core action | Explore a compact side-view diorama; at a pendulum's **Tempo Post**, **Nudge Left** or **Nudge Right** to wake, pump, brake, reverse or catch the swing; use **Time Lock** on a Chronal pendulum to hold Past or Future; ride the resulting lifts, bridges, gates and time states to the exit and to trapped creatures. |
| Core rule | A pendulum swings isochronously at a fixed period `T`; its amplitude band `k ∈ {1,2,3}` sets a horizontal reach of `k` tiles. A nudge with the motion pumps (`k+1`, cap 3); a nudge against the motion brakes (`k−1`) and, at `k=1`, reverses the swing; a nudge inside the 20 % turnaround window catches and releases it toward the nudged side. Linked pendulums crossing the centre within `0.20 s` produce a harmony pulse. Full rules live in `mechanics.md` and `simulation.md`; this profile states no second copy. |
| Core loop | Read the room's rhythm (lanes + arc markers) → choose a pendulum and direction (or pin time) → watch the bob, arc, beat markers and mechanisms respond → reach, activate or rescue → next decision, or a clean stop after the room's afterglow. |
| Win condition | All `required` goals in the room are satisfied (exit lamp ready, required mechanisms latched, required creatures rescued) **and** Pendo touches the exit Chronolamp; the room then enters `Complete`, autosaves and plays the payoff. Exact predicate in `mechanics.md` §3. |
| Fail condition | No hard fail state. Touching a Static Rift, falling out of bounds, or losing a safe position after a time-state switch triggers a **Rewind** to the last Anchor Lantern. Rewind has no resource cost, no counter penalty and returns control in under 1 s (target, `ASM`). Undo and Reset are always available. |
| Session length | Target **15–25 min** (4–6 rooms) per sitting; room 2–5 min; total first playthrough **2.5–3.5 h** (`ASM-006`). |
| Intended emotional / cognitive experience | Calm concentration, curiosity, the "aha" of reading a beat, warm pride at watching a creature or place come back to life, and mastery of rhythm without twitch pressure. |
| Natural stopping point | After every room's **Afterglow** (3–6 s, tidy summary, "Progress saved") and after every chapter's closing story beat + restoration milestone. No open loop, timer or streak pressures the player to continue. |

### Player Needs Profile

- **Primary player types:** mastery seeker (puzzle solver) + explorer (story-rich world).
- **Secondary:** relaxer (gentle, non-violent, pause-friendly rhythm).
- **Top three needs served:** **competence** (reading and conducting a rhythm accurately), **curiosity** (what happened to Chronora and each frozen moment), **calm / relatedness** (soothing tactility, Pendo/Tock companionship, rescued creatures).
- **Needs intentionally not targeted:** competition, social comparison, status spending, FOMO, variable-reward compulsion, speed-running pressure.
- **Why this player chooses it:** compact 2–5 minute puzzles with a legible physical toy, a story that respects their time, and no failure shame — every session ends with something visibly restored.
- **Thank You Test sentence:** *"I'm glad I played: the swings felt good to read, I never felt tricked or pressured, and I remember the moment the forest or the village started moving again."* (Heuristic; test in Gate 4 and Round 2.)

## 3. Classification (axes kept separate)

| Axis | Value | Evidence |
|---|---|---|
| Experience / genre (primary) | **Puzzle** | `FACT-USER`; mechanics-led room puzzles. |
| Secondary genre influence | Narrative adventure | `FACT-USER`; story beats, cast, chapter restoration. |
| Session model | Level session (room-based) with chapter arcs | `ASM-006`; 2–5 min rooms, 15–25 min sittings. |
| Content structure | 4 chapters × 8 handcrafted rooms = 32 rooms | `ASM-015`, `DEC-010`; launch scope. |
| Dimension | **2.5D** | `FACT-USER`; defined as 3D-rendered sprites on a 2D gameplay plane (`ASM-008`, `DEC-011`). |
| Camera | Orthographic side-view, fixed room framing, gentle parallax, optional 5 % pull-back at room complete | `FACT-USER`; `DEC-011`. |
| Art style / representation | Storybook clockpunk diorama; 3D-rendered sprites with a soft 2.5D look on layered 2D sets; no real-time 3D meshes | `FACT-USER`; `ASM-008`. |
| Interaction model | Move, jump, contextual Nudge Left/Right, Time Lock, Undo, Hint; keyboard+mouse and gamepad | `FACT-USER`; `DEC-005`. |
| Narrative model | Character-led linear story with environmental restoration and an Echo Shelf gallery; one authored ending; no branching quests | `ASM-015`, `DEC-012`. |
| Complexity | Layered (3 verbs plus time-state composition) | `DEC-005`. |
| Platform and input | **Windows 10/11 PC via Steam** at launch; keyboard+mouse and gamepad; Steam Deck verified target (ASM) | `ASM-002`, `DEC-017`; user did not name a platform. |
| Business model | **Premium one-time purchase**; no ads, IAP, subscriptions or live-ops events | `ASM-003`, `DEC-014`; user did not name a model. |
| Production scale | Small team (4–6 people), 10–12 months | `ASM-005`; starting assumption. |
| Preset | **Standard** | `ASM-001`, `DEC-001`; user requested a complete design and implementing plan without naming a preset; Standard is the skill default. |

## 4. Audience and constraints

| Field | Value |
|---|---|
| Intended audience / age band | **10+ / ESRB E10+ / PEGI 7** target; core 16–35 puzzle-adventure and cozy-game players; family-friendly, non-violent (`ASM-004`). |
| Age / safety considerations | No combat, gore, jump scares, gambling, ads, purchases or chat. The Unraveler/Morrow is a gentle, lonely figure made of missing moments, never a horror antagonist. Rewind is framed as a soft clockwork rewind, not punishment. Parent/age guidance is handled by store ratings (`release-legal.md`). |
| Accessibility needs | Colourblind-safe Past/Future and amplitude signals (never colour alone); sound-off play (visual beat lanes, captions, icon flashes); reduced-motion mode; high-contrast mode; 150 % text; full keyboard/gamepad-only play; photosensitivity limit ≤ 3 flashes/s; optional 0.75× game speed; generous timing windows. Measured rules live in `accessibility-localization.md`. |
| Team / skills | Assumed 4–6 people: designer/producer, Unity developer, 2D/technical artist, audio designer/composer, QA (shared) (`ASM-005`). No team is confirmed (`OQ-003`). |
| Time / budget constraints | Assumed 10–12 months to launch with a 4-month content/production buffer; budget assumptions in `release-legal.md` (`ASM-005`). |
| Technical constraints | Premium offline single-player on Windows PC; no network dependency; deterministic analytic pendulum simulation at 60 Hz; no runtime telemetry; no SDK beyond engine packages (verify at bootstrap). |
| Reuse opportunities | No reusable game code or art exists in the workspace or org (`FACT-PROJECT`: local workspace holds design packages only; org has shared Unity skill/pipeline repos but no pendulum/time-shift runtime). Org release pipeline and skill handbook are reference/tooling reuse only. Every runtime component is `NEW` in `reuse-register.csv`. |

## 5. Experience Hypothesis

> **For** players aged 16–35 who enjoy story-rich, tactile puzzle adventures (mastery seeker + explorer), **this game delivers** the fantasy of being a tiny clockwork conductor who wakes a world frozen between past and future, **through** directional pendulum nudges (start, pump, brake, reverse, catch), rhythmic synchronisation, momentum transfer, oscillation chains and Past/Future time fields, **and succeeds if** at least **4 of 5** target playtesters, after the tutorial, can explain without help how pumping and catching change a pendulum, solve the sample rhythm-synchronisation room unaided within 8 minutes, rate enjoyment and fairness at least **4/5** (median), and answer **yes** to wanting to wake the next region.

- **Test context:** greybox Windows PC prototype, 4 representative rooms (LVL-01-01, LVL-01-03, LVL-01-05, LVL-02-01), 5 target players, moderated 45-minute sessions (`test-notes.md` §5).
- **Falsifiers:** fewer than 4 understand the goal unaided, fewer than 4 want to play more, median enjoyment or fairness below 4, or any crash/P0 blocker. Any falsifier triggers `REVISE` and a re-test before content scale.

## 6. Risks and unknowns

| Item | Statement |
|---|---|
| The one thing that must be fun | **The nudge-and-listen loop:** reading a pendulum's arc and beat, giving one well-timed push or catch, and watching a mechanism, a platform or a frozen creature fall into rhythm with it. If this is not satisfying, no amount of story or art saves the game. |
| Largest design risk | Timing controls feel arbitrary or twitchy, or players cannot predict what a nudge will do; the game becomes trial-and-error instead of rhythm reading (`RSK-001`, `RSK-002`). Mitigation: deterministic rules, visible arc/beat preview, generous windows, 0.75× speed, unlimited Undo/Hints, and prototype Gate 4 test. |
| Largest technical risk | Deterministic pendulum/beat outcomes and safe Past/Future transitions stay consistent across devices and saves (no crush, no soft-lock, no physics drift) (`RSK-003`, `RSK-004`). Mitigation: pure fixed-step analytic domain simulation, no Rigidbody forces for puzzle outcomes, safe-position algorithm, 100-run repeatability tests, snapshot resume. |
| Assumptions (`ASM`) | Preset Standard, Windows PC/Steam, premium, audience 10+, team 4–6/10–12 months, 32 rooms, English only, 3D-rendered sprites, all timing/amplitude constants, budgets. Full IDs in `registers/assumptions.md`. |
| Open questions (`OQ`) | Platform/store confirmation, price, audience/rating, team/budget, trademark/IP clearance, store policy re-check, Unity patch, future languages, post-launch scope, Steam Deck target. Full list in `registers/open-questions.md`. |

## 7. Smallest prototype

| Item | Decision |
|---|---|
| Smallest prototype that tests the fun and the two risks | **4-room greybox Windows PC slice** (keyboard+gamepad): (1) LVL-01-01 wake + nudge + gate, (2) LVL-01-03 pump to reach 2 + Drive Drum + bridge, (3) LVL-01-05 catch/release + Harmony Gate with Sync Lanes preview, (4) LVL-02-01 Chronal pendulum + Time Lock + Past bridge. Plus one scripted 2-pendulum kicker fixture and one safe-position/rewind fixture. Placeholder `TEMP-ASSET-*` art and click-only audio. |
| Success criteria (Gate 4) | 5 target players: ≥ 4/5 understand the goal unaided; ≥ 4/5 want to play more; median enjoyment ≥ 4/5; median perceived fairness ≥ 4/5; no crashes or P0 blockers; 5/5 can explain after play that pushing with the swing makes it reach further and pushing against it slows/reverses it (comprehension check, `ASM`). |
| Test method | Moderated individual sessions, 45 min, think-aloud, observation sheet, post-session 5-point enjoyment/fairness items and Thank You Test; notes stored without personal data; guardian consent for minors; protocol in `test-notes.md` §5. |
| Prototype gate outcome | **HOLD — awaiting prototype test results** (`OQ-004`). No prototype build or playtest has been run. |
