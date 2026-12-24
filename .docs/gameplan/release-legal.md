# Release, Legal and Production — Pendulum Rescue: The Clock That Forgot Time

Owner module: Release, legal and production. This file owns the Standard-preset release checklist: policy summary, MVP scope/cut list, post-launch backlog, definitions of done, roles (RACI), milestones, work breakdown, budget assumptions, build-start gate, store/launch assets, copy, preview video storyboard, screenshot plan, closed-beta/soft-launch gates, 90-day plan, age rating, privacy/data inventory, licence register, IP clearance, support/incident handling and sign-off table. Policy sources are owned by `registers/policy-register.md`; risks by `registers/risk-register.md`; decisions by `registers/decision-log.md`; open questions by `registers/open-questions.md`. All durations, costs, thresholds and dates are `ASM` planning values until confirmed; legal items require qualified review (`HOLD`).

## 1. Policy summary

- **Platform:** Windows PC via Steam (`ASM-002`); Steam Deck Verified as a target (`ASM-025`); premium one-time purchase, English launch, no ads/IAP/accounts/network/telemetry (`ASM-003`, `DEC-014`).
- **Policy rows:** `POL-001..011` in `registers/policy-register.md` — Steam store assets, review, onboarding/content survey, Steam Deck, subscriber agreement, refunds, Steam privacy; ESRB, PEGI; EU GDPR principles (no data collected); Windows 10/11 lifecycle. Sources checked 2026-12-24; each row has a conservative value, owner and next review date. **Re-verify current platform policy at store-page submission and launch**; update affected requirements/tests via a `DEC` entry if rules change.
- **Not applicable policy areas:** ads, IAP, subscriptions, loot boxes, UGC/chat, accounts, analytics/consent, notifications — none exist in v1.0; no rows needed now. If `OQ-012` later adds paid extras or online features, add rows and a parent gate/consent design before implementation.
- **Age ratings:** target ESRB **E10+** and PEGI **7** (`ASM-004`) based on non-violent clockwork fantasy, gentle peril (static rifts/rewind), no ads/IAP/UGC/data sharing; final outcome depends on platform questionnaires (`POL-008/009`, `OQ-002`).

## 2. Production plan and scope

### MVP scope and cut list

| Included in v1.0 (MVP) | Out of v1.0 (cut list / not promised) |
|---|---|
| 4 chapters × 8 handcrafted rooms = **32 rooms** (tutorial 4, standard 24, relax 3, story_spectacle 1), 8 fully specified samples | Extra chapters/rooms beyond 32; endless mode; user-generated or procedural chambers |
| Core verbs: Move/Jump, Nudge L/R (wake/pump/brake/reverse/catch), Time Lock, Undo, Reset, Hint, lanes toggle, Game Speed 0.75× | New verbs/upgrade tree/combat; online co-op or leaderboards |
| Mechanisms: Drive Drum, Kicker chains, Harmony links (LATCH/STEP), Clock Lift, Swing Bridge, Chronal fields/Time Lock, Rescue Moments | Daily puzzle, events, season passes, live-ops cadence |
| 12 Echo Blossoms, 5 Memory Vignettes (incl. Echo epilogue), 7 restoration milestones, 32 story beats + ending | Multiple endings/branching narrative; voice-over (`OQ-013`); animated cinematics beyond authored overlays |
| 18 screens/overlays, full accessibility/settings suite, captions, reduced motion, high contrast, 150 % text, remapping | Mobile/touch, web, console, macOS/Linux; online accounts/cloud save |
| English launch with keyed localization pipeline; fonts Fraunces + Atkinson Hyperlegible | Additional launch languages (post-launch per `OQ-009`) |
| Generated-asset pack (`asset-engine.md`: 525 generated outputs + source-only fonts/screenshots/procedural rows) | Store DLC, art book, soundtrack product, merch (not planned; `OQ-012`) |

**MVP definition of done:** the 32 launch rooms are completable offline on Windows PC with keyboard+mouse and gamepad, all P0/P1 tests pass, the Ethics Audit is all PASS on the RC, accessibility checks pass, save/load/suspend and rollback work, all assets are final (zero `TEMP-ASSET`), store page and legal sign-off are complete.

### Post-launch backlog (proposals only; not committed, no dates promised)

| Proposal | Content | Why / guardrail | Go/no-go rule |
|---|---|---|---|
| Update 1 — Quality & accessibility polish | Bug fixes, remap/caption polish, performance tuning, optional additional language pack if `OQ-009` funds it | Protects baseline experience; no new monetization; free patch | Only if P0/P1 defects or review themes require; regression tests + Ethics re-audit for any new accessibility feature |
| Update 2 — Echo Shelf extras | Additional Memory Vignette illustrations/cards (free), optional soundtrack/art book sold separately only as cosmetic extra (if `OQ-012` approves) | Deepens story/ownership without gating rooms or ending | Only if base game meets satisfaction/quality gates and paid extra has no gameplay power or paywall; store/legal/rating review |
| Update 3 — Optional extra chambers | 2–4 side-story rooms using existing mechanics (not required for ending) | Extra puzzles for engaged players; priced only as optional content, never required for 100 % of base story | Only if content pipeline is proven and no open P0/P1 defects; separate content validation + playtest + ethics audit |

### Definition of done

| Item | Definition of done |
|---|---|
| Feature/system | Requirement linked in traceability; domain/state/edge cases covered; EditMode/PlayMode tests pass; accessibility/reduced-motion/sound-off behaviour verified; performance within budget; debug hooks stripped; code reviewed; docs/registers updated. |
| Room | `pendulum-room/1` schema valid; canonical solution + all hint tiers replay to Complete; Echo Blossom/rescue reachable; Relax room has zero rewind possibility; visual/audio/copy integrated; passes at 0.75×/1.0×, sound-off, reduced motion; 5/5 QA playthroughs without P0/P1; target time within ±50 % in Round 2. |
| Screen/overlay | All fields in `screens-and-ui.md` §2 implemented; mouse/keyboard/gamepad reachable/back; focus order; 150 % text and RES-01..06 pass; reduced motion/sound-off; 300 ms debounce; local data/save behaviour; copy reviewed; screenshot captured. |
| Asset | Contract + prompt present; generated/illustrated and reviewed in target camera at 1080p/800p; palette/light/bevel/outline checks pass; naming/atlas/import per `art-assets.md` §6; licence/provenance recorded; no `TEMP-ASSET`; audio loudness/loop checks pass. |
| Build/release candidate | Version/commit tagged; package validator + content validator + all tests pass; 30-min soak on min-spec + Deck; zero open P0/P1 defects; policy rows re-verified; store assets/metadata/privacy/ratings/legal sign-off recorded; Ethics Audit all PASS; rollback build archived. |

### Roles and responsibilities (RACI-style; adjust to actual team per `OQ-003`)

| Role | Accountable / responsible for | Approval authority | Assumed staffing (`ASM-005`) |
|---|---|---|---|
| Producer / design lead | Scope, schedule, decisions/OQ/risk logs, milestone gates, store submission, marketing copy truthfulness | Scope changes, milestone exit, launch go/no-go | 1 (may combine with designer) |
| Game designer / content designer | Rules, room content, hints, tutorial, playtests, balance | Design baseline, room acceptance | 1–2 |
| Unity developer / tech lead | Architecture, deterministic domain, save, UI integration, build/CI, performance, debug strip | Technical baseline, release build, rollback | 1–2 |
| Art director / 2D artist | Art direction, asset production/review, 2.5D look consistency, UI art, store art | Asset acceptance, visual consistency | 1–2 (freelance allowed) |
| Audio designer / composer | SFX, music stems, mixing, loudness, sound-off substitutes | Audio acceptance | 1 (contract) |
| QA lead / accessibility reviewer | Test suite execution, device/perf/save tests, playtests, accessibility audit, release checklist | QA sign-off, defect severity | 1 (shared/contract) + optional accessibility consultant |
| Legal / privacy reviewer | Privacy notice, licence register, IP/trademark clearance, age rating, policy re-check | Legal/privacy sign-off | External counsel as needed |
| Community / support (shared) | Store/community responses, FAQ, incident communication | Public responses within producer approval | Shared with producer |

### Milestones (all durations `ASM`; calendar start dependent on `OQ-003`)

| Milestone | Duration | Deliverables | Exit criteria / dependencies |
|---|---|---|---|
| M0 — Design baseline | complete in this package | This Standard design package; validator passes | User/producer review; `ASM` confirmed or revised; build-start gate met |
| M1 — Bootstrap + prototype | 2 weeks + 1 week buffer | Pinned Unity project, package baseline, 4-room greybox (LVL-01-01, 01-03, 01-05, 02-01) + kicker/safe-position fixtures, placeholder list | Gate 4 5-player prototype test complete (`TC-PT-001`, `OQ-004`); `ASM-009/010/011/012/013` reviewed; **PASS or REVISE before content scale** |
| M2 — Vertical slice + content templates | 4 weeks | 8 sample rooms final-art/audio slice, 7 room templates, solver/validator, UI shell, save v1, accessibility shell | Round 2 playtest (5–8 players incl. ≥2 accessibility/low-skill, `TC-PT-002`); perf/load early check; templates signed off; content rate re-estimated |
| M3 — Content production | 14 weeks | Remaining 24 rooms, all character/object/environment art, SFX/music, story beats, Echo Shelf/vignettes, full screen set | 32/32 rooms schema/solution/hint validated; art/audio acceptance; weekly burn-down within 10 % |
| M4 — Beta hardening | 4 weeks | Full test suite, save migration/corruption, accessibility audit, 30-min soak, Deck/min-spec perf, ethics re-audit | Zero open P0/P1; accessibility and perf gates; copy edit complete; known issues list |
| M5 — Closed beta / soft-launch window + store page | 4 weeks | 2–4 week limited-key beta (20–40 players), store page/assets in review, ratings questionnaire, privacy/licence/IP sign-off | Soft-launch gates met; store page approved/coming soon; legal sign-off; launch build frozen |
| M6 — Launch | 1 week | Public Windows release on Steam; launch announcement; support rota | Release checklist complete; depot default verified; rollback build archived |
| M7 — Post-launch 90 days | 12 weeks | Hotfixes, tuning, optional updates 1–3 per §7 | Review cadence met; no open P0/P1; update go/no-go gates |

Total estimate ≈ 43 weeks (~10 months) + 4-week contingency ≈ 11 months, within `ASM-005` 10–12 months.

### Work breakdown, pipelines and change control

- **Pipelines:** content (design in editor → JSON/ScriptableObject → validator/solver/replay → human review → integration → QA → done); art (prompt/commission → batch review → import/acceptance → atlas/Addressables); audio (prompt/commission → mix/loudness/loop check → event map → QA); localization (key extraction → pseudo-localization → translation later → in-context QA); builds (package validator → EditMode/PlayMode → Addressables → IL2CPP Win64 → size/contamination/strip check → artifact); QA (test suite → device matrix → playtest → defect log → regression smoke).
- **Communication cadence:** weekly producer/design/dev/art sync; bi-weekly playtest or QA review; milestone gate review with written evidence; bug triage twice weekly in M3–M4; all decisions affecting scope/rules recorded in `registers/decision-log.md`.
- **Document change control:** this package is versioned 1.0.0; any rule, number, ID or scope change updates its owning file, registers (assumption/decision/OQ/risk/traceability/tests), then rebuilds `GAME-DESIGN.md` and runs `tools/validate_package.py`. ID changes require a global search and validator pass.
- **Build-start gate:** design baseline reviewed; all P0/P1 design gaps closed (none open by construction; runtime verification tracked as OQ-005); prototype acceptance criteria and 5-player Gate 4 protocol agreed; `ASM-001..025` acknowledged or revised. Any post-sign-off scope change goes to the Decision Log and triggers re-review of affected requirements/tests/assets.
- **Risk register summary:** 18 active risks in `registers/risk-register.md` (`RSK-001..018`): fun/legibility, timing fairness, time-state crush/soft-lock, determinism, scope, asset volume, 2.5D consistency, pacing, hints, save corruption, sound-off dependence, accessibility, Past/Future confusion, finale spike, policy/IP, performance, audio repetition, documentation drift. Each has owner, early warning and mitigation; re-score at every milestone.
- **Open questions / decisions:** `OQ-001..014` and `DEC-001..018` are maintained in their registers; none blocks completion of the design package. Platform/model/audience/team/title are the highest-priority confirmations at M0/M1.

### Budget and cost assumptions (`ASM`; verify with vendors and actual team — `OQ-003`)

| Cost category | Planning assumption | Notes |
|---|---|---|
| People time | 30–46 person-months across 4–6 people over ~11 months | In-house or contractor; largest cost; re-estimate after M2 |
| Art/audio outsourcing (if not in-house) | Art $12k–$30k; audio $8k–$18k | For overflow batches/prompts or commission; lowers in-house people time but adds cash cost |
| Unity seats/tools | $0–$6k/year depending on funding tier | Verify current Unity plans/eligibility; no paid runtime SDKs |
| Fonts/software | $0 licence for fonts (SIL OFL); small tool budget $0.5k–$2k | Python, Git, LFS dev-only |
| QA hardware/devices | $1k–$2.5k (Steam Deck, test PC components/SSD) | Use existing PCs where possible |
| Store fee | Steam Direct $100 per title (recoupable; verify current policy) | `POL-001..007` |
| Legal/trademark search | $1k–$3k | Attorney search/review for title/characters; privacy/rating review |
| Contingency | 15 % of schedule and cash items | Schedule buffer 4 weeks included in milestone plan |

No revenue, wishlist, retention, review-score or ROI target is guaranteed or promised. Funding/price tier ($14.99 USD base, `ASM-003`) is to be confirmed (`OQ-001`).

## 3. Store and launch assets

### Platform checklist (Steam PC launch)

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Windows PC — Steam | 1024×1024 `AST-UI-001` | Capsules `AST-STORE-001` (1232×706), `-002` (462×174), `-003` (920×430), `-004` (600×900), hero `-005` (3840×1240), logo `-006` (1280×720) | 6 real gameplay shots `SHOT-01..06` at 1920×1080 (minimum; verify current count/size rules) | 30 s preview `AST-STORE-007` + thumbnail `AST-STORE-008`; verify current requirements | Provided below; verify current character limits | Adventure, Indie, Puzzle; casual-cozy/clockwork/time keywords | ESRB E10+ target / PEGI 7 target; IARC/platform questionnaire at submission | Store page review ≥4 weeks before launch (`POL-002`); content survey/AI disclosure (`POL-003`); Steam Deck target (`POL-004`); re-verify sizes/limits on submission day |

Other platforms: `N/A — not in v1.0 launch scope`.

### Store asset list

| File / asset ID | Dimensions / format | Size limit rule | Locale variants | Owner |
|---|---|---|---|---|
| `AST-UI-001` app icon | 1024×1024 PNG opaque | Verify current Steam client/OS icon requirements | 1 (no text) | Art director |
| `AST-STORE-001` main capsule | 1232×706 PNG opaque | Verify current limit (`POL-001`) | 1 (no text baked; title typeset live by store page/Valve template as required) | Art director |
| `AST-STORE-002` small capsule | 462×174 PNG opaque | Verify current limit | 1 | Art director |
| `AST-STORE-003` header capsule | 920×430 PNG opaque | Verify current limit | 1 | Art director |
| `AST-STORE-004` library capsule | 600×900 PNG opaque | Verify current limit | 1 | Art director |
| `AST-STORE-005` library hero | 3840×1240 PNG opaque | Verify current limit | 1 | Art director |
| `AST-STORE-006` library logo | 1280×720 PNG transparent (text-free emblem) | Verify current limit | 1 | Art director |
| `AST-STORE-007` preview video | 30 s, 1920×1080, 60 fps MP4 H.264, stereo AAC | Verify current duration/size/bitrate rules (`POL-001`) | 1 (English captions burned/edited in video edit, text added in edit not by generator) | Producer/editor |
| `AST-STORE-008` preview thumbnail | 1920×1080 PNG opaque (no text) | Verify current limit | 1 | Art director |
| `SHOT-01..SHOT-06` screenshots | 1920×1080 PNG, captured from release build (no mockups/misleading edits) | Verify current count/aspect/size rules; 6 planned (minimum ≥5) | 1 (English build; captions in captions field or edited per store rules) | QA lead + producer |
| `Strings_en.csv` store metadata | UTF-8 CSV/text | Within current store character limits | English only at launch; future languages per `OQ-009` | Producer |

All generated store art prompts are in `asset-engine.md` Batch 7. Screenshots are **source-only** captured from real gameplay with HUD/state truthfully shown; no fake rewards, no pre-rendered scenes presented as gameplay, no misleading HUD or post-launch-only features.

### Store copy (draft — truthful, no guaranteed-outcome claims)

- **Title:** Pendulum Rescue: The Clock That Forgot Time
- **Short description (English):** *"A tiny clockwork hero wakes a frozen world by nudging, catching and synchronising ancient pendulums. A calm 2.5D story-puzzle adventure about rhythm, time and bringing moments back."*
- **Long description:**
  > Chronora's time never flowed on its own. It was kept by enormous ancient pendulums — until every one of them stopped. Villages froze mid-step, forests held their breath, and the old Keepers' secret waited in the quiet between moments.
  >
  > You are **Pendo**, a palm-sized clockwork creature who wakes inside an abandoned clock tower. Stand at a Tempo Post, push with a swing to make it reach farther, brake it gently, or catch it at the turn so its beat lines up with another. A bell on a full swing can wake the next pendulum; a drum can carry momentum into a bridge; a Chronal pendulum can hold the warm **Past** or the cool **Future** long enough to cross.
  >
  > Explore four chapters and 32 handcrafted rooms across a clock tower, a forgotten forest, a frozen village, a broken bridge, singing railworks, a sleeping giant and the First Clock itself. Free creatures caught between moments, collect optional Echo Blossoms for the Echo Shelf, and bring the colour back to a world that was only waiting for someone to make the first swing.
  >
  > No timers. No fail screens. No purchases after the game. Free hints, unlimited Undo, and a 0.75× speed option are there whenever you want them. Play at your own pace with keyboard/mouse or gamepad.
- **Feature bullets:**
  - Read the beat: wake, pump, brake, catch and synchronise pendulums in 2.5D clockwork dioramas.
  - Shift between Past and Future: hold a moment, cross solid ground, and free creatures caught between eras.
  - Chain one swing into the next with Kicker bells, Drive Drums and Harmony gates.
  - 32 handcrafted rooms across 4 chapters, 12 optional Echo Blossoms, Memory Vignettes and an Echo epilogue.
  - A warm, non-violent story about time, belonging and making room for what was forgotten.
  - Calm-by-design: free unlimited hints, unlimited Undo, instant checkpoint Rewind, 0.75× speed, full remapping, reduced motion, high contrast, captions and 150 % text.
  - Single-player, offline, premium one-time purchase — no ads, no in-app purchases, no account, no data collection.
- **What's New template:** *"Update 1.0.x — [one-sentence player-facing change]. Fixes: [short bullet list]. No progress reset; existing saves continue."* (Never claim unverified fixes; list only shipped changes.)
- **Keywords / tags:** cozy puzzle, story adventure, clockwork, time travel, pendulum, rhythm puzzle, 2.5D, handcrafted, relaxing, no fail, single-player, keyboard, gamepad. (Select from current store tag list at submission; no trademarked/competitor tags.)
- **Category:** Adventure / Indie / Puzzle / Casual-cozy (choose closest current store categories).
- **Competitor differentiation (truthful, no naming/putting down others):** distinguishes on **oscillation-as-control** (pump/brake/catch/phase alignment instead of waiting for a swing), **Past/Future state language** driven by a single visible source, **no-fail calm design**, and **visible world restoration**; does not claim superiority or unique invention of pendulum puzzles.
- **Trademark/similarity summary:** "Pendulum Rescue", "The Clock That Forgot Time", "Chronora", "Pendo", "Tock", "Keeper Wren", "Morrow" require trademark and similarity search before store page (`OQ-006`); no existing game, art, character, music or UI copied; pendulum/time-shift mechanics are genre-general, expression is original.
- **Localized metadata:** English only at launch; future translations follow `localization` workflow (`OQ-009`).

### Preview video storyboard (30 s, `AST-STORE-007`)

| Time | Visual (real gameplay capture/B-roll from build, edited to music) | On-screen text (added live in edit, not misleading) | Audio / music | Purpose |
|---|---|---|---|---|
| 0.0–3.0 s | Dead grey forest; Pendo at a Tempo Post nudges the huge pendulum; a pulse of amber-aqua light sweeps out and leaves/branches unfurl in colour | "Make the first swing" | Soft quiet dip → `SFX-GP-001/005`, `MUS-003` strings enter | Hook in first 3 s; show core verb and visible world response |
| 3.0–8.0 s | Quick cuts: wake → pump (+1) → catch at turn; Sync Lanes show markers meeting; gate opens | "Push with the swing. Catch the beat." | `SFX-GP-002/004`, `SFX-GP-010/012`, `MUS-002/006` beds | Teach the unique verbs succinctly; real UI labels shown |
| 8.0–14.0 s | Frozen Village: Past stepping stones appear, Future stairs, Pendo holds by the Frost Finch as the rescue ring fills; finch flutters free, kettle steams | "Hold the Past. Free the moment." | `MUS-004` warmth, `SFX-CHAR-016` | Show time-state twist and emotional rescue |
| 14.0–20.0 s | Railworks/Broken Bridge: Kicker bell wakes second pendulum, harmony pulses, Drive Drum fills 3 pips, long bridge extends; Pendo crosses | "One swing wakes the next." | `MUS-005/006`, `SFX-GP-008/010/007/014` | Show momentum transfer and chain depth |
| 20.0–26.0 s | Sleeping Giant opens eyes, heart lantern blooms; four-pendulum First Clock dawn, clock hand sweeps quarters, world restored in panorama | "32 rooms. A world to bring back." | `MUS-007` → `MUS-013` layers → `MUS-011` swell | Scale, payoff, restoration |
| 26.0–30.0 s | Emblem `AST-UI-002` over restored landscape, store availability card | "Pendulum Rescue: The Clock That Forgot Time — Wishlist / Out now" (per release timing) + platform/rating bug where required | `MUS-011` resolve, soft final bell | Clear call to action; no fake countdown or guarantee |

Compliance: first 3 s hook; real gameplay only; no misleading claims, no "addictive", no guaranteed outcomes, no fake awards/quotes, no unearned scarcity; captions/text added in editing are accurate; audio loudness −16 LUFS, true peak < −1 dBTP; no third-party copyrighted music.

### Screenshot plan (6 real gameplay captures, 1920×1080 PNG)

| Order | Shot ID | Caption (store field / text overlay) | Feature proved | Composition / crop | Source room |
|---|---|---|---|---|---|
| 1 | `SHOT-01` | A tiny Keeper, a very big swing | Nudge/catch pendulum control, HUD, 2.5D look | Pendo at Tempo Post, giant bob mid-arc, Sync Lanes visible, no spoilers | `LVL-01-05` |
| 2 | `SHOT-02` | Hold the Past. Cross the bridge. | Chronal pendulum, state badge, Time Lock, solid Past bridge | CP1 post pinned PAST, bridge solidified over gap, badge large | `LVL-02-01` |
| 3 | `SHOT-03` | Free a moment between times | Rescue Moment, Frost Village look | Future/Past cue visible, rescue ring filling at Frost Finch, warm village detail | `LVL-02-05` |
| 4 | `SHOT-04` | One swing wakes the next | Kicker chain, Kicker rail, Drive Drum, big bridge | Rail pulse bead traveling to P2, gate open, drum pips visible | `LVL-03-03` |
| 5 | `SHOT-05` | Three heartbeats, one breath | Three-pendulum Grand Harmony, Upper ledge, Sleeping Giant region | Three lanes with SYNC/match, P3 post on Past ledge, giant heart lamp visible | `LVL-04-03` |
| 6 | `SHOT-06` | Make the first swing | Finale, four-pendulum Dawn, restoration/ending look | First Clock hand at quarter 3/4 or dawn, aurora/restored layers, HUD minimal | `LVL-04-08` |

Screenshots must show shipped UI and truthfully represent gameplay; no HUD elements hidden to mislead about mechanics, no unsupported features, no pre-rendered concept art presented as gameplay.

## 4. Closed beta / soft launch and launch checklist

**Soft-launch plan (Standard checklist; Steam is a global storefront, so the 2–4-week window is a limited-key closed beta rather than a regional public launch):**
- **Window:** 2–4 weeks after M4 beta hardening, before public launch (all durations `ASM`).
- **Participants:** 20–40 target players (puzzle/adventure 16–35, family-friendly, include ≥3 accessibility/low-skill testers, Steam Deck tester(s)); recruitment through community/playtest lists; adult consent/guardian consent for minors; no personal data collected in-game; feedback via moderated sessions and anonymous post-play survey stored without personal data.
- **Metrics / gates (`ASM`; no telemetry in build — measured via surveys, moderated sessions and store-page wishlist trends, not in-game tracking):**

| Gate | Proceed | Tune (fix then proceed) | Fix (block launch) | Stop (revisit design) |
|---|---|---|---|---|
| Crash-free beta sessions | 100 % | < 100 % but no repeatable crash; hotfix ready | Any repeatable crash/P0 data loss | — |
| Gate 4 pass criteria in prototype/vertical slice | All met (≥4/5 understand/want more, median enjoyment/fairness ≥4, zero P0) | One soft miss with clear fix | Any hard miss or fairness median < 3 | Core loop fails after two revision rounds |
| Tutorial completion (first 4 rooms) | ≥ 90 % of beta players | 75–89 % with clarity fix | < 75 % | — |
| Save/suspend/recovery | 0 failures in beta | — | Any corruption/data loss | — |
| Accessibility checks in beta (≥3 a11y testers) | 0 blocking issues; ≥4/5 can complete sound-off/reduced-motion sample | Non-blocking issues listed with fix dates | Blocking accessibility issue | — |
| Deck/min-spec performance | 60 FPS target, never < 30 FPS in sampled rooms | Dips 30–60 with optimization plan | < 30 FPS repeatable / unplayable | — |
| Perceived fairness/enjoyment (post-survey) | Median ≥ 4/5 each; Thank You Test yes ≥ 80 % | One metric 3.5–3.9 with fix | Median < 3.5 or Thank You yes < 60 % | Thank You yes < 50 % after fix |
| Store-page interest | Stable wishlist growth and review-page feedback without misleading claims (no hard target promised) | Copy/capsule iteration within truthful claims | Negative sentiment on misleading claims/false promises | — |

- **Decision record:** each gate outcome (Proceed/Tune/Fix/Stop) recorded in Decision Log with evidence; exit requires all Fix items closed and re-tested with ≥3 new/returning testers.
- **Launch/update checklist:** all store assets in every chosen language/platform format; privacy notice/terms/rating/data-safety complete; store copy accurate and ethics-compliant; closed-beta gates met; launch build tagged and archived; rollback previous depot build ready; support/FAQ and review response process ready; price confirmed (`OQ-001`); no unverified claims in What's New/patch notes.
- **90-day post-launch plan (`ASM`):**
  - **Weeks 1–2:** monitor store reviews, refunds, community reports, crashes; hotfix P0/P1 within 48 h; publish honest patch notes; no new features.
  - **Weeks 3–4:** review difficulty/hint feedback (reviews/surveys), tune hints/clarity or speed if evidence shows friction; update any copy/tutorial; regression tests; re-run Ethics Audit for changed copy/features.
  - **Weeks 5–8:** optional Update 1/2 only if backlog gates met (per §2); every change has tests, rollback via previous depot build, and post-change review; no manipulative events/urgency.
  - **Weeks 9–12:** satisfaction/quality review, accessibility feedback, decide optional Update 3; publish support/roadmap only for committed items; archive learnings in Decision Log.
  - **Rollback / kill switch:** any patch with a P0 defect → revert Steam default branch to previous archived build, notify players with honest note, fix and re-submit; no server flags required. Review response within **3 business days** (`ASM`). No seasonal events, streaks, daily rewards or paid-only progression exist.

## 5. Legal, privacy and compliance

### 5.1 Ethics and policy summary

- Ethics Audit: `ethics-audit.md` — all `EQ-01..EQ-21` PASS at design stage, 0 open FIX; release-candidate re-audit required before launch (`TC-ETH-001`, `HOLD`).
- No ads, IAP, subscriptions, loot boxes, paid randomness, accounts, chat, UGC, telemetry or external links in v1.0. No purchase prompts anywhere.
- Store copy and in-game copy must not guarantee retention, revenue, addiction, awards or outcomes (`references/ethics.md` rule 15); no "addictive", "best ever", fake quotes or unverified statistics.

### 5.2 Age rating and content descriptors

- **Target audience:** 10+; ESRB **E10+** / PEGI **7** (`ASM-004`, `OQ-002`).
- **Content questionnaire prep:** fantasy clockwork world; mild non-realistic peril (static rifts that softly rewind Pendo, no death/injury); no violence, blood, weapons, horror, gambling, alcohol, drugs, profanity, nudity, romance, social features, ads, purchases or data sharing. Morrow and the Unraveler are gentle, non-threatening; "mild fear" answer should reflect the soft rift/unknown-time mystery honestly.
- **Descriptors expected:** "Mild Fantasy Violence"? There is no violence against characters; better "Mild Fantasy Themes / Mild Peril" as questionnaire allows; final descriptors determined by ESRB/PEGI questionnaires (`POL-008/009`), not self-assigned.
- **Children's protections:** no spending, sharing, chat, social pressure, manipulative characters or unnecessary data; parent/age gate is N/A because there are no purchases/external links/online features; rating and store page provide age guidance. Reassess if any future update adds online/paid features.

### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Room completion, blossoms, story/rest settings flags, tutorial flags | Local game progress | Yes (for play) | Not personal data / local storage; contract performance for service (local) | Player's own device actions | Nobody — never leaves device | Until player overwrites/resets save or uninstalls | In-game New Journey (overwrites) or delete local save folder/uninstall | None (no analytics/ads) | No collection from children |
| Settings and key bindings | Local preferences | No (optional) | Local storage | Player configuration | Nobody | Until changed/reset | Change in Settings or delete local save | None | Same |
| Local diagnostic error category/time (dev builds only; release default none or minimal local category) | Debug/recovery | No | Local legitimate interest (diagnostics on own device) | Game runtime | Nobody (never uploaded) | Ring buffer max 50 entries per session, not persisted beyond local log if enabled | Delete log file | None | No PII, no paths |
| Store purchase/account data (price, payment, refunds, reviews) | Storefront transaction | By platform | Platform terms/privacy notice | Steam platform, not the game | Platform only | Per platform policy | Per platform account/store | Platform-level | Platform handles age rules |
| Support correspondence (if player contacts support) | Help/refunds | Optional | Consent/legitimate interest | Player email/message | Support team only | ≤ 90 days after resolution (`ASM`; verify with legal) | Email deletion on request | Separate support channel | Minors via guardian; no in-game collection |

**In-game data collection: NONE.** The game sends no network packets, creates no account, embeds no analytics/ads/crash-upload SDK and reads no contacts/location/microphone/camera/photos. Verify with network capture and log scan (`TC-ETH-002`, `TC-PERF-008`). **Privacy policy outline:** what the game stores locally and why; what is not collected (no personal data, no telemetry, no ads, no tracking); how to delete local data (Start Fresh/local folder/uninstall); platform purchase data handled under Steam's privacy policy; children's privacy (no data collected; age rating guidance); changes to policy; support contact via store page. Publish a hosted privacy URL required by the store page before launch (producer/legal task; plain-language, mirrors this inventory). Regional requirements (GDPR/EEA, CCPA/CPRA, COPPA, other territories) to be verified by legal counsel before launch (`POL-010`, `OQ-005`); since no personal data is collected by the game, risk is minimal, but legal review is still required. **Consent flow:** N/A — no analytics/ads/personal data; no consent toggle needed; privacy notice is informational (`SCR-NOTICE-01`).

**Ad and IAP disclosure:** None — the game contains no ads and no in-app purchases; one-time purchase price is set by the store; all content is in the base game. Store page discloses "single-player, offline, no in-game purchases, no data collection" truthfully. AI-generated content disclosure: `LIC-013`, `POL-003`.

### 5.4 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces typeface (`AST-FONT-001`) | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes (OFL) | Not required in UI; credit in Credits/Notices | Yes under OFL (reserved font name rules if modified) | Store OFL licence file with project; google/fonts repo | Pending download/verification at bootstrap |
| `LIC-002` | Atkinson Hyperlegible (`AST-FONT-002`) | Braille Institute of America / Google Fonts | Font | SIL Open Font License 1.1 | Yes (OFL) | Not required; credit in Credits/Notices | Yes under OFL | Store OFL licence file with project | Pending download/verification at bootstrap |
| `LIC-003` | Unity Editor 6 LTS | Unity Technologies | Tool/engine | Unity Companion License + subscription terms | Yes per Unity terms | Per Unity brand rules (Made with Unity splash optional/required per plan) | Per Unity terms | Verify current licence at bootstrap | Pending (`OQ-008`) |
| `LIC-004` | Universal Render Pipeline (2D Renderer) | Unity Technologies (package) | Code/renderer | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest/lock | Pending at bootstrap |
| `LIC-005` | Input System package | Unity Technologies | Code | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest | Pending at bootstrap |
| `LIC-006` | Localization package | Unity Technologies | Code | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest | Pending at bootstrap |
| `LIC-007` | Addressables package | Unity Technologies | Code | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest | Pending at bootstrap |
| `LIC-008` | Cinemachine package | Unity Technologies | Code | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest | Pending at bootstrap |
| `LIC-009` | TextMeshPro / UGUI | Unity Technologies | Code | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest | Pending at bootstrap |
| `LIC-010` | Unity Test Framework | Unity Technologies | Code (test) | Unity Companion License | Yes with Unity | No | Yes per terms | Package manifest | Pending at bootstrap |
| `LIC-011` | Original SFX and music (`SFX-*`, `MUS-*`) | Project-owned; produced to `asset-engine.md` prompts or commissioned under written work-for-hire | Audio | Project-owned / work-for-hire assignment | Yes | No | Yes | Prompt/production log + signed contractor agreements (kept) | At production |
| `LIC-012` | Original visual art, animation, UI, store art (`AST-*`, `ANM-*` sheets) | Project-owned; generated/illustrated to prompts or commissioned work-for-hire | Art/code-like assets | Project-owned / assignment | Yes | No | Yes | Prompt/provenance log + contractor agreements | At production |
| `LIC-013` | AI-content disclosure and generation provenance log | Project producer | Process record | Internal disclosure record; Steam content survey (`POL-003`) | N/A | No | N/A | Per-batch generator/version/prompt log; store questionnaire answers | At production/submission |
| `LIC-014` | Python 3.10+ | Python Software Foundation | Tool (dev only) | PSF Licence | Yes | No (not shipped) | N/A | Local dev tool; not distributed | 2026-12-24 (not shipped) |
| `LIC-015` | `unity-publishing-pipeline`, `game-dev-unity-skills` | WaterWheel org | Tool/reference (not shipped) | Org-owned private | Internal | No | Internal | Org repos | 2026-12-24 |
| `LIC-016` | Steam distribution / storefront terms | Valve Corporation | Platform terms | Steamworks/Steam Subscriber Agreement | Yes per platform | Per store rules | N/A | `POL-001..007` | 2026-12-24; re-verify at submission |

No third-party sound libraries, stock art, plugins or paid runtime SDKs are planned. All non-original content must be added to this register with proof before use; no asset enters the build without a row.

### 5.5 IP clearance

- **Name/trademark/similarity search:** "Pendulum Rescue", "The Clock That Forgot Time", "Chronora", "Pendo", "Tock", "Keeper Wren", "Morrow" — search USPTO/EUIPO/UKIPO + storefronts + general web; record results and any renames before art/copy lock (`OQ-006`, M2).
- **Originality:** mechanics (pendulum nudging/time states) are general puzzle ideas; all characters, story, art, UI, music, SFX and code are original creations for this project; no copied assets/music/characters; no fan-fiction or existing-IP references; no AI prompt asks for living artists' styles or existing characters.
- **Ownership:** contractor agreements assign all work-for-hire to the project owner; font licences (OFL) allow commercial embedding; engine/package licences per Unity terms; generated content provenance logged (`LIC-013`).
- **Status:** IP clearance is **pending** (`OQ-006`), required before store-page submission and launch; record findings/changes in Decision Log.

### 5.6 Terms, support and incident handling

- **Terms/EULA:** if store/legal requires, provide a short plain-language EULA/terms via store page/notice; no mandatory account; governed by applicable consumer law and store refund policy (`POL-006`). Privacy URL published before launch.
- **Support:** support/FAQ through store page community/support channel; FAQ covers controls, accessibility settings, save location/deletion, not launching, refunds via store; no email address invented here; publish official support channel before launch. Respond to reviews within 3 business days (`ASM`) during launch window; never argue or blame players.
- **Security/privacy note:** no secrets in client, no personal data in logs, no unnecessary OS permissions/telemetry; local save files contain no personal data. Generated/production keys (if any for signing) stored outside repo.
- **Incident process:** detect (review/test/community) → contain (disable affected feature via patch/rollback; store default branch to previous build; no remote kill switch needed) → notify producer/legal owner → fix and test → publish honest patch note → document root cause/decision in Decision Log. For privacy incident (unlikely: no data collected): confirm no data involved; if any accidental collection exists, stop distribution, notify legal, disclose per law. For age-rating/ad-policy issue: re-check questionnaire/copy, patch, re-submit.
- **Store page content survey:** answer data/privacy/content questions truthfully; disclose AI-generated content and any mature/mild-peril elements; no misleading tags or screenshots.

### 5.7 Handoff and sign-off

| Role | Name | Decision | Date | Exceptions / owner |
|---|---|---|---|---|
| Product owner / user | — | Pending review of design package and `ASM-001..025` | — | `OQ-001`, `OQ-002`, `OQ-003`, `OQ-006`, `OQ-009`, `OQ-011`, `OQ-012`, `OQ-013`, `OQ-014` |
| Design lead | Design package prepared by Claude (AI) in this session | Design baseline complete; pending owner approval | 2026-12-24 | Runtime verification `OQ-005`; prototype `OQ-004` |
| Technical lead | To be assigned (`OQ-003`) | Pending | — | Unity patch/packages `OQ-008`; Windows pipeline `OQ-010` |
| Legal / privacy reviewer | To be assigned | Pending | — | Privacy URL, regional law review, trademark search, rating |
| Producer / QA lead | To be assigned | Pending | — | Closed-beta gates, release checklist, rollback archive |

## 6. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`registers/policy-register.md`, `POL-001..011`).
- [x] Store assets, copy, feature bullets, preview video storyboard and screenshot plan are specified per launch platform (`§3`); exact sizes/limits flagged verify-current.
- [x] Closed-beta/soft-launch plan has a 2–4-week window, metrics and go/no-go decision gates (`§4`, ASM).
- [x] MVP scope, cut list, definitions of done, roles (RACI), milestones, budget assumptions and ≥10 risk references exist (`§2`; `RSK-001..018`).
- [x] Age rating, privacy policy outline, data inventory, consent (N/A), children's rules and ad/IAP disclosures (none) specified (`§5.2–§5.3`).
- [x] Every third-party asset/package is in the licence register (`§5.4`, `LIC-001..016`), with production-time items flagged pending.
- [x] Trademark and similarity check is specified; completion pending (`§5.5`, `OQ-006`).
- [x] 90-day post-launch plan has rollback/kill switch and review cadence (`§4`).
- [ ] Legal/privacy sign-off owner and date recorded — **HOLD**: roles/names to be assigned; sign-off pending (`§5.7`, `OQ-005`, `OQ-006`).
- [x] No store copy violates `references/ethics.md` rule 15 (no guaranteed retention, revenue or addiction); draft copy reviewed against that rule.

**Compliance note:** This file is a standard-preset release/legal checklist, not legal advice. Policy URLs were checked reachable on 2026-12-24; platform rules can change and must be re-verified at submission/launch. No launch approval, rating outcome, trademark clearance or measured performance is claimed; those remain explicit `HOLD` items with owners. No ads, IAP, data collection or dark patterns are planned, so many monetization/privacy mechanisms are intentionally `N/A`.
