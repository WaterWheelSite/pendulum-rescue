# Technical Plan — Pendulum Rescue: The Clock That Forgot Time

Owner module: Unity engineering. This file owns the Unity baseline, assemblies, system boundaries, save format/migration, determinism approach, performance budgets, platform adaptation, build/CI/release/rollback and debug/cheat stripping. General engineering standards live in `references/unity-production-standards.md`; the deterministic model is owned by `simulation.md`; content schema by `levels.md`; UI prefab plan by `screens-and-ui.md`; policy sources by `registers/policy-register.md`. Every version marked "verify at bootstrap" is pinned and recorded before M1 code is written (`OQ-008`).

Status: design specification. No Unity project, build, test run or hardware measurement exists yet; all budgets are `ASM` and runtime verification is **HOLD** (`OQ-005`).

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | **Unity 6 LTS** baseline `6000.3 LTS`; pin exact patch at bootstrap and record in `Packages/manifest.json` and `BUILD.md` | Verify latest 6000.x LTS patch at project start (`OQ-008`) | Stability, URP 2D/Input System support, prior org packages target Unity 6 (`ASM-017`) | Tech lead |
| Render pipeline | **URP 2D Renderer** | URP package matching editor (pin at bootstrap); 2D Renderer + Light2D, no HDRP/Built-in | Layered 2.5D art, 2D lights, shader graph for parallax/seam/high-contrast | Tech lead |
| Scripting backend / API | **IL2CPP**, Windows x64 Standalone, .NET Standard 2.1 | IL2CPP for both Debug (dev) and Release builds; Managed Stripping Level Medium (verify reflection use) | Performance, stripping safety, native platform support | Tech lead |
| Minimum OS | Windows 11 (primary) and Windows 10 22H2 (best-effort after its lifecycle end) | Verify current Microsoft lifecycle and Steam requirements at launch (`POL-011`) | Broad PC coverage; conservative support statement | Producer |
| Input | **Unity Input System** | 1.11+ (pin at bootstrap); Action Maps: `Gameplay`, `UI`, `Menus`; rebinding via `InputActionRebindingExtensions`; input-intent layer | Keyboard+mouse and gamepad parity, remapping | Tech lead |
| UI / text | **UGUI + TextMeshPro** (package versions matching editor) | TMP SDF fonts, CanvasScaler 1920×1080 match 0.5, 9-slice Sprites | Crisp scalable text, proven UI stack, screen-reader bridge on UGUI | UI dev |
| Camera | **Cinemachine 3.x** + custom `ParallaxLayer` driver | Pin at bootstrap; orthographic side view; camera confiner to room bounds | Room framing, soft follow, reduced-motion clamp | Tech lead |
| 2D physics | **No Physics2D forces for puzzle outcomes**; kinematic AABB custom controller; `Physics2D` only if needed for non-outcome trigger helpers | All gameplay colliders are AABB data checked in domain/controller; no Rigidbody2D joints/gravity | Determinism, readability, cross-device repeatability (`DEC-005`) | Tech lead |
| Data format | **ScriptableObjects** for authored room/chapter definitions (editor) + JSON interchange `pendulum-room/1`; save/settings JSON | Stable string IDs; schema validation in editor and CI | Designer workflow, diffable content, automation | Tech lead |
| Testing | **Unity Test Framework** EditMode + PlayMode | 1.4+ (pin at bootstrap); CLI `-runTests` in CI; fixtures under `Assets/_Project/Tests` | Domain property tests, flow tests, content replay | QA lead |
| Localization | **Unity Localization** package (pin at bootstrap) + `Strings_en.csv` | Keyed string tables; English launch; pseudo-localization test mode in dev builds | Future-language readiness, no baked text | Tech lead |
| Content loading | **Addressables 2.x** for per-chapter groups if memory/load tests require; scenes acceptable fallback | Pin at bootstrap; groups `core-ui`, `menu-atlas`, `audio-core`, `chapter-01..04` | Per-chapter load/unload, build size control | Tech lead |
| Version control | Git + Git LFS for PNG/PSD/WAV/OGG/binary art/audio; repo root `pendulum-rescue` | LFS patterns in `.gitattributes` once art production begins; docs in plain text | Avoid bloating repo; asset history | Producer |
| Package source | Only Unity packages + org-owned tools; no third-party runtime SDKs (no ads/IAP/analytics/network) | Package list + licences recorded in `release-legal.md` | No optional services in v1.0 (`DEC-014`) | Tech lead |

**Reproducible baseline steps (to run at M1):** install pinned Unity editor → create project with 2D URP template → set Color Space Linear, IL2CPP/Win64, .NET Standard 2.1 → add pinned packages → import `_Project` asmdefs/folders → run `python tools/validate_package.py` from repo root → import generated `Packages/manifest.json`/`packages-lock.json` into git → build Boot scene to `Builds/Win64/` via batchmode → record editor hash, package versions and build log in `BUILD.md`.

## 2. Architecture and assembly boundaries

```
Assets/_Project/Scripts/
  Domain/         (PendulumRescue.Domain.asmdef)      pure C#; no UnityEngine references
  Application/    (PendulumRescue.Application.asmdef) session state, undo, hints, tutorial orchestration
  Content/        (PendulumRescue.Content.asmdef)     ScriptableObjects, schemas, validators, converters
  Presentation/   (PendulumRescue.Presentation.asmdef) views, UI, audio, camera, VFX, input adapter
  Infrastructure/ (PendulumRescue.Infrastructure.asmdef) save files, settings, local diagnostics, platform
Tests/EditMode, Tests/PlayMode
```

- **Dependency rule:** `Presentation → Application → Domain`; `Content` references Domain types only; `Infrastructure` implements Application/Domain interfaces (`ISaveStore`, `ISettingsStore`, `IDiagnostics`, `IClock=none`); **Domain/Application never reference UnityEngine, scenes, sprites, TMP, audio or file I/O**. The Domain assembly is plain C# so EditMode tests run without a scene. Presentation subscribes to Application/Domain events and never mutates domain state; all inputs go through the input-intent queue.
- **Composition root:** `Boot` scene installs services (`SaveService`, `SettingsService`, `AudioManager`, `UIManager`, `InputRouter`, `LocalizationService`, `RoomLoader`) in a simple manual composition root (`GameContext`), avoiding global mutable singletons beyond the composition root. Services are interfaces for save/settings/loader so tests use fakes.
- **Scenes:** `Boot` (bootstrap, save load, settings, transition curtain), `MainMenu`, `Atlas`, `Gameplay_ChapterXX` (per chapter, additive with persistent `Core`), `UIOverlays` prefabs; exact scene/prefab layout in `screens-and-ui.md` §10. Loading thresholds: show `SCR-LOAD-01` immediately on room request; hard budget room load ≤ 2.0 s (`ASM-018`); unload previous chapter asset group when returning to Atlas/another chapter.
- **No optional external services:** v1.0 has no network, ads, IAP, analytics, accounts or crash-upload SDK. `PlatformServices` exposes only local file paths, display/audio device info and gamepad presence. Any future optional service must sit behind an interface with offline-safe fallback (not designed here).
- **Event cleanup:** every subscription to domain/application events is disposed in `OnDisable`/`OnDestroy`; pooled VFX/audio objects unsubscribe in `OnDespawn`. No per-frame LINQ, allocations or string concatenation in gameplay hot paths; string formatting uses cached keys/TMP set-text paths.
- **Seeded random:** domain uses **no randomness** (`rng = none`); presentation-only variation (SFX pitch ±2–4 %, particle jitter) uses a dedicated `PresentationRandom` seeded from room ID + session seed recorded in debug overlays; it never writes into domain state or save digests.

## 3. Key systems

| System ID | System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|---|
| `SYS-001` | Input & routing | Poll Input System, map actions to intents, rebinding, mode switch gameplay/UI, focus loss detection, debounce | `InputIntent{seq,type,dir}`, `MoveAxis`, `JumpPressed`; `OnFocusLost/Gained` | Missing device → keyboard/mouse defaults; rebinding conflicts handled in UI; gameplay continues with available device | Fake input source for PlayMode; intent trace in debug overlay |
| `SYS-002` | Room/content loader | Load room definition + assets, validate schema/IDs/bounds, build initial snapshot, unload, error reporting | `LoadRoom(id) → RoomSession`, `Validate(def) → report`; `RoomLoaded/RoomLoadFailed` | Invalid/missing room → friendly `SCR-ERROR-01`, return to Atlas; core UI unaffected; offline local only | Validator tests, corrupted-room fixtures |
| `SYS-003` | Deterministic simulation | Fixed 60 Hz phase advance, nudge resolver, harmony links, kickers, drums, mechanisms, fields, player kinematic controller, goals | `Step(dt, commands) → events`; pure functions; `RoomState` snapshot | Exceptions caught at session boundary → error card + safe return (no crash); invalid data rejected at load | EditMode property tests `VAL-SIM-01..07`; digest hashing |
| `SYS-004` | Session/undo/complete | State machine `STATE-*`, input queue application, undo stack (≤256), checkpoint/Rewind, complete latch, snapshot capture | `ApplyIntent`, `Undo`, `Reset`, `Rewind`, `Pause/Resume`; events `RoomCompleted`, `Rewound`, `HintOffered` | Save write failure does not lose in-memory room; user notified; update failure never corrupts session | PlayMode tests `TC-CORE-010..017` |
| `SYS-005` | Hint service | Select tiered hint from validated solution vs current state; highlight target; freeze sim while open | `GetHint(state,tier) → HintCard`; `HintOpened/Closed` | No hint available → safe fallback text; never wrong hint (derived from solution data) | Replay hint steps `TC-CONT-004` |
| `SYS-006` | Tutorial coach | Step triggers, prompt data, skip/replay, persistence, wrong-input nudge | `Begin(room)`, `Advance`, `Skip`, `Replay`; `TutorialStepChanged` | Tutorial flag corrupt/missing → treat as seen, allow replay; never blocks | PlayMode tutorial flow `TC-CORE-014` |
| `SYS-007` | Save & settings | Atomic save, backup, checksum, version/migration, suspend snapshot, checkpoint, settings persistence, recovery | `Load()`, `SaveAtomic()`, `SaveSuspend()`, `Migrate()`; `SaveFailed` | Write failure → `SaveFailed` event + `SCR-ERROR-01`; corrupt primary → backup; corrupt all → start-fresh path; offline only | `TC-SAVE-001..007` |
| `SYS-008` | Audio manager | Buses, stems, SFX variants, ducking/quiet dips, focus pause, captions bus, haptics gate, pooling/voice limits | `PlaySfx(id)`, `SetMusicState(region, layers)`, `Duck(ms)`, `PauseAll/ResumeAll` | Missing audio device → silent mode with all visual substitutes; no gameplay effect; never blocks input | `TC-ANM-005..009`, `TC-A11Y-003` |
| `SYS-009` | UI manager & screens | Screen stack, popup order, focus management, back/Esc routing, 300 ms debounce, safe area, layout scaling, toasts | `Push/Pop`, `OpenPopup/ClosePopup`, `HandleBack()`; focus/announce events | Missing sprite/font → fallback text/TMP default, never invisible input; layout reflows | `TC-UI-001..010` |
| `SYS-010` | Settings & accessibility | Own typed settings (audio, display, reduced motion, high contrast, text size, speed, colourblind palette, captions, haptics, SR toggle, bindings); apply immediately; save | `Settings` model + `SettingsChanged`; `IAccessibilityMode` | Unsupported display mode → revert + inline note; settings save failure → keep in-memory + notice | `TC-A11Y-001..012`, `TC-UI-010` |
| `SYS-011` | Screen-reader & captions | Accessible labels/roles/states on UGUI controls; announcement queue; caption bus UI; coalescing | `AccessibleLabel{name,role,state,hint}`, `Announce(text)`, `Caption(id)` | OS reader bridge unavailable → captions + keyboard remain; log gap as P1 | `TC-A11Y-009/010` |
| `SYS-012` | Localization | Locale lookup, string table load, fallback to English, plural formatting, TMP font switching | `Localize(key,args)`, `CurrentLocale`, `LocaleChanged` | Missing key → visible fallback English + validator error in build; never blank UI | `TC-A11Y-011`, key scan |
| `SYS-013` | Presentation adapter | Read domain state each frame, interpolate bob/Pendo between ticks, drive sprites/VFX/camera, apply 2.5D look and reduced-motion variants | `Bind(RoomSession)`, `OnDomainEvents`, `Render(state, alpha)` | Missing sprite → placeholder magenta in dev, fallback neutral in release + logged; presentation never feeds back | Frame capture, visual review, `ANM-*` tests |
| `SYS-014` | Checkpoint/suspend coordinator | Save at Anchor activation/Complete/Pause/Quit/focus loss; debounce repeated requests; restore on Continue | `RequestSuspend(reason)`, `RequestSave(reason)`, `RestoreRoom()` | Disk full/locked → friendly error, no data corruption, session stays playable | `TC-SAVE-001..007` |
| `SYS-015` | Local diagnostics | Sanitized error categories, local log ring buffer, debug overlay data (dev builds only) | `LogCategory(code, context)`; no PII, no full paths | Developer-build only UI; release writes nothing (or minimal local categories per privacy) | `TC-PERF-008` |
| `SYS-016` | Build/release pipeline | Validate package/content/assets, run EditMode/PlayMode tests, build Addressables + Win64 IL2CPP, strip debug, sign/artifact | CLI scripts + org pipeline profile (trial) | Failed validation blocks build; publish only tagged artifacts; rollback via depot default branch | `TC-REL-004`, `TC-ASSET-004` |
| `SYS-017` | Feature flags / kill switches | N/A — no remote services or live ops; local compile-time constants only | `BuildFlags` static (IsDemo=false, DebugMenuEnabled by develop build) | No network dependency; safe defaults static | Build strip check |
| `SYS-018` | Debug/cheat harness | Dev-only menu, state inspector, room jump, speed/time lock, unlock helpers | Dev overlay (`F1`) compiled only under development-build or editor symbols | Absent in release; compile symbol guard + IL scan proof | Release strip check `TC-REL-004` |

## 4. Save system

**Saved fields (v1):** `schema_version` (int), `save_id` (random UUID created locally, no personal data), `created_build`, `last_saved_sequence` (monotonic int), `rooms_complete[LVL-01-01..LVL-04-08]` (bool; implies chapter unlocks), `blossoms[BLOSSOM-001..012]` (bool), `creatures_rescued[CRT-01..06]` (bool optional record), `beat_seen[STB-001..032]`, `beat_skipped[STB-*]`, `rest_seen[REST-01..07]`, `vignettes_unlocked[VIG-01..05]`, `vignette_seen[VIG-01..05]`, `ending_seen`, `tutorial_complete`, `guidance_replay`, `tutorial_seen[LVL-01-01..02-02]`, `suspend` (nullable: `room_id`, full `RoomSnapshot`, `checkpoint_snapshot`), `last_room_id`, `settings` (audio, display, accessibility, key/gamepad bindings, `language="en"`), `input_mode_last`. **Not saved:** analytics (none), ads/IAP (none), personal data, OS usernames, full paths, email, hardware IDs, timestamps for gameplay logic.

**When saved:** atomically after every room Complete; on Anchor activation (checkpoint + suspend); on Pause/Quit/Return to Atlas/background/focus-loss (suspend snapshot + checkpoint); after settings changes (coalesced ≤ 1 write per 250 ms); room ID change in suspend. Autosave chip communicates save state; never a fake timer.

**Atomic write and backup:** write to `save_v1.tmp` → flush/fsync → validate by re-reading/checksum → replace `save.json` while keeping `save.bak.json` (previous valid); on load: validate checksum + schema; if primary invalid → load backup and show recovery dialog; if both invalid → `SCR-ERROR-01` start-fresh flow (never raw errors). Checksum: SHA-256 of canonical JSON bytes placed in a small envelope `{payload, sha256, sequence}`. Max save size budget 256 KB (suspend snapshot included); reject oversize/corrupt payloads safely. Save path: `%APPDATA%/../LocalLow/<Company>/<Product>/Save/` via `Application.persistentDataPath`; no cloud sync in v1.0.

**Versioning and migration:** `schema_version` integer; `SaveMigrator` chain `v1 → v2 → ... current` with pure, unit-tested functions. Example migration chain: v1→v2 adds `vignette_seen` default false; v2→v3 renames `tutorial_done` → `tutorial_complete`; unknown higher version → refuse to overwrite and show error ("This save was made by a newer version"), keeping a backup. Migration fixture JSON files retained under `Tests/Fixtures/Save/`.

**Clock manipulation:** no gameplay logic, unlock, streak, energy, daily reward or timer depends on wall-clock time. Changing the system clock forward/backward has zero effect on progress or save validity (`TC-SAVE-006`). Timestamps are not displayed; a local monotonic sequence counter guards duplicate writes.

**Interrupted write / storage full / reinstall:** kill during temp write leaves prior valid `save.json`; kill during replace recovers from backup; disk full/permission error triggers `SaveFailed` and friendly UI; reinstall restores nothing locally (no cloud/account) and is explained in store privacy copy ("progress is stored only on this PC"); user can start fresh or keep backup files.

**Save tests:** kill mid-write at 10 scripted points; corrupt primary bytes; corrupt backup; truncated file; disk-full fake; rapid 50 saves; migration fixtures from v1/v2; suspend resume digest identity; clock forward/back; reinstall/empty state (`TC-SAVE-001..007`).

## 5. Determinism and repeatability

- **Approach:** deterministic custom simulation, fixed **60 Hz**; `φ += DT/T` analytic; discrete integer bands/teeth/pulses; no Unity physics forces for puzzle or player movement; no domain randomness; no wall-clock reads in domain; input intents quantised to ticks (see `simulation.md` §4–§5).
- **Device differences:** only floating-point `sin/cos/phase` arithmetic and presentation timing differ at sub-ULP level; logic compares thresholds with margins ≥ 0.02 tiles / 1 tick and quantises timestamps to integer ticks. Domain values serialized with fixed rounding (phase 1e-9, positions 1e-6) for snapshots/digests. 100 repeated runs on at least two device classes must produce identical state digests at every 1 s checkpoint and room end (`TC-SIM-004`, `VAL-SIM-06`). Any mismatch is P0.
- **Seeded randomness:** none in domain (`rng=null`). Presentation-only variation never affects domain/captures; recorded per-session seed only for QA reproducibility of VFX jitter (not saved gameplay logic).
- **Settled/stuck/out-of-bounds:** no physics settle; out-of-bounds = `y < bounds.y_min − 2` → Rewind; overlap resolution → push-out or Rewind; no required-goal soft lock because Reset/Rewind/Undo are always available and goal reachability is validated by content replay + fuzz (`VAL-SIM-04`, `VAL-SIM-07`).
- **Low FPS / resume:** fixed-step accumulator with max 4 catch-up ticks per rendered frame; if further behind, game-time dilates (no dropped tick, no invisible beat skip); pause/hint/story/focus loss reset accumulator and freeze exact state; suspend snapshot restores exact state/digest.

## 6. Performance budgets

All values are `ASM-018` starting budgets; measure on representative hardware and adjust with recorded evidence (`DEC`).

| Metric | Min-spec Windows PC (GTX 1050 / RX 560 class, 4 GB VRAM, 8 GB RAM) | Recommended PC (GTX 1660 / RX 5500 XT, 6–8 GB VRAM, 16 GB RAM) | Steam Deck (target Verified) | Notes |
|---|---|---|---|---|
| Target FPS / floor | 60 FPS target, never below 30 FPS at 1920×1080 | 60 FPS at 1920×1080 / 2560×1440 high | 60 FPS at 1280×800, floor 30 | VSync on; frame time p95 ≤ 20 ms on min-spec, ≤ 16.7 ms recommended |
| Draw calls / batches | ≤ 180 | ≤ 220 | ≤ 120 | Sprite atlases + SRP batcher; background layers 4; VFX pooled |
| Working memory | ≤ 2.5 GB | ≤ 3.0 GB | ≤ 2.2 GB | Includes Unity runtime; monitor private working set |
| Build size (installed) | ≤ 3.5 GB | ≤ 3.5 GB | ≤ 3.5 GB | Per-chapter Addressables groups; no 4K textures |
| Cold start to menu | ≤ 8 s | ≤ 5 s | ≤ 6 s | On SSD; first-run shader warm-up measured separately |
| Room load | ≤ 2.0 s | ≤ 1.5 s | ≤ 1.8 s | From Atlas click to Goal Card ready |
| Restart / Rewind to control | < 1.0 s | < 1.0 s | < 1.0 s | `PARAM-014`, `TC-CORE-011`, `TC-PERF-003` |
| GC allocation in gameplay | 0 B/frame steady-state (≤ 0.5 KB/frame measurement tolerance) | 0 B/frame | 0 B/frame | After warm-up; no per-frame LINQ/string concat; pooled events/particles |
| Texture memory | ≤ 1.2 GB | ≤ 1.4 GB | ≤ 0.9 GB | UI 2048² atlases; chapter groups unloaded |
| Audio memory | ≤ 180 MB | ≤ 180 MB | ≤ 120 MB | Streaming music, decompressed SFX |
| 30-minute soak | No leaks, stable FPS/memory (±5 %), no growing GC | Same | Same | Required before release (`TC-PERF-005`) |
| Battery/heat | N/A desktop; Deck 30-min handheld check ≤ 12 W average target (`ASM`) | N/A | Verify in Deck test | Record temperature/fan/noise subjectively |
| WebGL / mobile | N/A — no web or mobile target in v1.0 | N/A | N/A | Not built; if later added, new budgets required |

**Memory-warning and lost-device handling:** if audio device is lost, audio manager falls back to silent mode and rebuilds on device change without crashing; if save path becomes unwritable, error dialog + in-memory continuation; if display resolution unsupported, revert; application focus loss pauses and ducks audio; app quit flushes suspend save. WebGL context-loss N/A (no web target).

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows PC — Steam (launch target) | 64-bit Windows IL2CPP build, `PendulumRescue.exe` + data in Steam depot; installed size ≤ 3.5 GB; verify Steam asset/depot rules (`POL-001..007`) | 15–25 min sittings, 2.5–3.5 h total | None | Keyboard+mouse and gamepad; full remapping | N/A — no ads/IAP | `Application.persistentDataPath`; atomic save + backup; focus loss auto-pause; Alt+F4 suspend save |
| Steam Deck (Verified target, ASM-025) | Same Windows depot via Proton compatibility; 1280×800 UI pass; controller-only flow | Same; handheld 15–25 min | None; UI scale verified at 1280×800 | Built-in controls mapped as gamepad; touch keyboard not required | N/A | Suspend/resume on Deck sleep: auto-pause + snapshot; verify Proton path (`OQ-011`) |
| macOS / Linux / console / mobile / web | N/A — not in v1.0 scope; any later port requires new baseline, budgets, policy rows and input design | — | — | — | — | — |

**Policy note:** Steam store assets/review/Deck/refund/privacy rules are recorded in `registers/policy-register.md` (`POL-001..007`) and must be re-verified at store-page submission and launch; Microsoft Windows lifecycle in `POL-011`; age ratings in `POL-008..009`.

## 8. Build, CI, release and rollback

- **Versioning:** semantic version `MAJOR.MINOR.PATCH` + build number (e.g., `1.0.0+20270301.1`); Unity `bundleVersion` matches; assembly/file versions set from build script; save `schema_version` independent of product version.
- **Build profiles:** `Dev-Win64` (development build, debug menu on, logs verbose), `Release-Win64` (non-development, IL2CPP, debug menu compiled out, tests included), optional `Demo-Win64` (not planned for v1.0). Editor version/package lock committed.
- **Reproducible steps (M1):** `python tools/validate_package.py` and content/asset validators → Unity batchmode `-executeMethod BuildPipeline.CompileAndRunEditModeTests` → PlayMode smoke → Addressables build → Player build to `Builds/Win64/PendulumRescue.exe` → size/contamination check (no debug symbols in depot, no `.pdb` needed for release, no dev files) → archive artifact + checksums + test report. Trial org `unity-publishing-pipeline` (if `OQ-010` accepts) or equivalent scripts; record commands in `BUILD.md`.
- **CI (local/agent-run or hosted runner once available):** every change runs package validator + Unity EditMode tests + content replay/validation + JSON schema tests + static asset reference check; nightly PlayMode smoke + performance benchmark + 30-min soak (release candidate); release tags build and archive artifacts, never auto-publish.
- **Release checklist:** all P0/P1 tests pass; zero open P0/P1 defects; 30-min soak passes on min-spec and Deck; save migration/corruption tests pass; accessibility passes; Ethics Audit all PASS; policy rows re-verified; store assets/metadata/rating/legal sign-off complete; backup of previous build and save fixtures retained.
- **Rollback:** no live services; Steam depot default branch set to the last known-good build; release notes/known-issues updated; if a patch causes P0, revert the depot default branch to previous build and publish hotfix; no server-side flags needed. Content rollback via git revert of chapter package + patch rebuild.
- **Feature flags / kill switches:** no remote flags; compile-time constants in `BuildFlags.cs` (`EnableDebugMenu` tied to `DEVELOPMENT_BUILD`, `EnableVerboseLogs`); if any future live service is added, it must ship with a local safe default and offline fallback (not in v1.0).

## 9. Debug / cheat menu (QA only, stripped from release)

- **Access gate:** whole file/menu under `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; an asmdef `PendulumRescue.DevTools` referenced only by Development builds; release build script excludes the folder/define and runs an IL/reference check for `DevTools` symbols.
- **Cheats:** `F1` toggle overlay: jump to any room; complete current room; unlock all rooms/chapters; grant all Echo Blossoms / reset blossoms; force Rewind; freeze/unfreeze simulation and set pendulum phase/`k`/mode; toggle pins; trigger each mechanism step; set Game Speed 0.25×–4× (dev only); show numeric state inspector (φ, k, mode, cooldown, teeth, pulses, seam, safe pos); show colliders/triggers/AABBs; input replay recorder/player (record command stream, export digest); toggle reduced motion/high contrast/captions; simulate save failure; show FPS/memory/GC counters; reveal all story beats/flags; reset tutorial flags. No cheats write to production save format unless "dev save slot" selected; dev saves tagged `dev=true`.
- **Release strip proof:** `TC-REL-004` checks (a) release build has no `DevTools` assembly, (b) F1/backtick opens nothing, (c) string scan finds no cheat labels, (d) `DEVELOPMENT_BUILD` is false and `ENABLE_CHEATS` undefined, (e) artifact manifest lists only release scripts. Any failure is P0 and blocks release.

## 10. Coding standards and hygiene

- **Style:** C# 10/Unity conventions; file-per-class; namespaces `PendulumRescue.<Layer>`; one public type per file matching filename; `sealed` by default; readonly fields; no `FindObjectOfType`/service locators in gameplay; explicit nullability enabled where feasible; no regions; no commented-out code. Public domain APIs documented with one-line XML summaries where non-obvious; no multi-paragraph docstrings.
- **Rules/data:** no magic numbers in gameplay code—constants in `SimParams` (Domain) matching `PARAM-001..018`; room/chapter tuning in data assets; stable string IDs; validate references before build.
- **Logging:** levels `Debug` (dev only), `Info` (release minimal: scene changes/save results? default warning), `Warning`, `Error` (sanitized category + context, never paths/PII/tokens); no `Debug.Log` in hot paths; release log level Warning; local diagnostics ring buffer max 50 entries.
- **Error handling:** validate at boundaries (save files, room data, settings, user bindings); internal failures use assert/guard in dev builds and fail-safe user message in release; no silent catch-all except documented UI recovery paths; never crash the player to desktop on bad data.
- **Git:** `main` protected conceptually; feature branches; commits small and descriptive with user identity only (no Claude/AI attribution per global user preference); no secrets/large unreviewed binaries; LFS for art/audio; docs changes update registers + validator.
- **Reviews:** every PR reviewed for domain purity, determinism, accessibility, no new runtime services, test coverage, ID consistency; architecture decisions recorded in `registers/decision-log.md`.

## 11. Third-party packages and licences (planned)

| Package/tool | Version rule | Licence | Use | Verify |
|---|---|---|---|---|
| Unity Editor 6 LTS | Pinned exact `6000.3.x` at bootstrap | Unity Companion License / subscription terms | Engine/editor | `OQ-008` |
| URP 2D, Input System, Localization, Addressables, Cinemachine, Test Framework, TextMeshPro/UGUI | Pinned versions in `Packages/manifest.json` | Unity Companion License | Rendering/input/localization/loading/camera/testing/UI | At bootstrap + licence register |
| Fraunces font (`AST-FONT-001`) | Static 600/700 instances | SIL OFL 1.1 | Display typography | Licence file stored; `LIC-001` |
| Atkinson Hyperlegible (`AST-FONT-002`) | Static 400/700 | SIL OFL 1.1 | Body/UI typography | Licence file stored; `LIC-002` |
| Python 3.10+ (tooling only) | Local dev tool | PSF Licence | Package generators/validators | Dev only; not shipped |
| Org `unity-publishing-pipeline` / `game-dev-unity-skills` | Trial at M1 | Org-owned private | Build/release tooling/reference | `OQ-010` |

No ads/analytics/IAP/crash SDKs are used. Full licence register lives in `release-legal.md` §5.4.

## 12. Technical acceptance criteria

- [x] Unity version, render pipeline, packages and reproducible build steps are recorded (`§1`, `§8`); exact patch/packages verified at bootstrap (`OQ-008`).
- [x] Every system has responsibility, interface, failure/offline behaviour and test hook (`§3`, `SYS-001..018`).
- [x] Ads, purchases, analytics, consent and notifications are behind interfaces that work offline — **N/A: none exist**; core gameplay has zero dependency on external services; local save/audio/input fail gracefully (`§3`).
- [x] Save is atomic with backup, version number and migration; clock manipulation handled (`§4`).
- [x] Physics determinism approach is honest and testable: custom fixed-step simulation, 100-run two-device-class digest test, snapshot resume (`§5`).
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size and 30-minute soak (`§6`).
- [x] Platform adaptation table covers every target platform (Windows PC, Steam Deck target; others N/A); policy entries exist (`POL-001..011`).
- [x] Debug/cheat menu is listed and has a release strip proof plan (`§9`).
- [x] Multiplayer/network is `BLOCKED` if requested — **not requested**, no networking designed here (`N/A`).
- [ ] Runtime verification of builds, tests, performance/soak, save corruption on device, Deck target and screen-reader bridge: **HOLD** until build/hardware exist (`OQ-005`, `OQ-008`, `OQ-011`).

**Compliance note:** The technical plan uses deterministic pure-C# domain logic, versioned atomic saves, no unsupported external services, no hidden telemetry and no networking. All versions/budgets are pinned or marked `ASM`; no build or performance result is claimed. The org's Windows build lane and exact Unity patch remain explicit open items for M1.
