# Accessibility and Localization — Pendulum Rescue: The Clock That Forgot Time

Owner module: Accessibility and localization. This file owns the measurable accessibility requirements, settings, caption/text-alternative rules and localization plan. It implements `references/ethics.md` rule 13 and targets **WCAG 2.2 AA-equivalent** behaviour for the Windows PC UI. UI tokens live in `screens-and-ui.md`; animation/audio alternatives live in `animation-audio.md`; asset/text rules live in `art-assets.md` and `asset-engine.md`; test cases live in `test-notes.md` (`TC-A11Y-*`).

Status: all rules are design specifications; runtime verification is **HOLD** until a build and testers exist (`OQ-005`). No accessibility compliance claim is made without measurement.

## 1. Accessibility requirements and measurements

| Area | Requirement | Measurement / acceptance criterion | Test ID |
|---|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text (≥ 24 px regular or ≥ 18.66 px bold) and essential non-text UI boundaries ≥ **3:1**; colour is never the only signal. | Contrast formula applied to every text/background and essential UI pair used; measured palette pairs in `screens-and-ui.md` §5 all pass (lowest normal text: violet on panel **4.70:1**; disabled text on panel **4.58:1**; lowest essential UI: brass rim on panel **5.37:1**, focus ring on surfaces ≥ **6.85:1**). Any new pair fails review until re-measured. | `TC-A11Y-001` |
| Colourblind modes | Default game already uses shape + word + icon backups; optional **Colourblind Palette** replaces Past/Future amber/aqua with orange `#E69F00` / sky `#56B4E9`; all shapes/labels unchanged. | Protanopia, deuteranopia and tritanopia simulations of every gameplay state (Past, Future, seam, pinned, amplitude k, reward steps, icons) show no information loss; all states remain explainable from shape/label alone. | `TC-A11Y-002` |
| Sound-off play | Whole game completable with all audio muted/at 0. | Full 32-room playthrough with sound off (and with a muted output device) completes without audio; every critical cue has a visual/text/caption substitute (§2). | `TC-A11Y-003` |
| Reduced motion | Settings toggle removes screen shake, camera zoom/pull-back, slow-motion, flash, rapid motion, parallax/ambient drift, button bounce, particles and type-on; replaces with static outlines/cards/captions/fades ≤ 300 ms. | Compare every `ANM-*` row with mode on; no disallowed motion remains; gameplay markers and bob stay at true game-time positions (essential information); reduced-motion playthrough completes all 32 rooms. | `TC-A11Y-004` |
| Photosensitivity | No more than **3 flashes per second**; no full-screen white flash; no rapid high-contrast full-field alternation. | Frame-by-frame review of every animation/VFX sequence, payoff, chapter overlay, ending and transition; luminance flash count ≤ 3 in any 1 s window; full-screen luminance change ≤ 20 % except deliberate fades ≤ 1 per second. | `TC-A11Y-005` |
| High contrast | Optional **High Contrast** mode: flat surfaces, stronger outlines, no gradients/glow/particles; preserves shape/label cues. | Toggle applies immediately everywhere and persists; contrast pairs in high-contrast theme meet ≥ 4.5:1 text / ≥ 3:1 UI (black `#000000`, white `#FFFFFF`, primary `#FFD400`, Past `#FFB000` + circle, Future `#00E5FF` + diamond, focus `#00E5FF`); all 18 screens and gameplay pass visual check. | `TC-A11Y-006` |
| Text size | Settings **Text Size: Standard (100 %) / Large (150 %)**; body ≥ 150 % of 22 px = 33 px. | Layouts at RES-01..06 pass at 100 % and 150 % without clipping or losing actions; scroll views appear when needed; buttons wrap/grow; 150 % + 1280×800 still completes every flow. | `TC-A11Y-008` |
| Screen reader and semantics | Every interactive element has an accessible label, role, state and hint; state changes announced through the caption/announcement bus; optional **Screen-reader announcements** toggle (default on). | Accessibility bridge (OS UI Automation/Unity accessibility API; verify feasible bridge at M2, no vendor named) exposes all controls; manual screen-reader pass on Menu, Atlas, Gameplay HUD, Settings, Hint, Story, Complete, Echo Shelf, Error; if OS bridge cannot be verified, full keyboard + captions remain and the gap is logged P1 before beta. | `TC-A11Y-009` |
| Keyboard and gamepad navigation | Complete play and navigation with keyboard only and gamepad only; visible focus; logical order; no focus trap; gameplay actions remappable. | Full flow (Boot→Menu→Atlas→all 8 sample rooms→Settings→Echo→Credits) completed keyboard-only and gamepad-only; every interactive control focusable; focus never lost behind popups; modal focus trapped then restored to opener. | `TC-A11Y-007`, `TC-UI-006` |
| Touch targets / one-hand | N/A for touch on PC; pointer targets ≥ **48×48 px** logical at 1080p, icon buttons 72×72 px visual with ≥ 80×80 px hit area; primary actions reachable without pointer precision. | Every interactive bound measured ≥ 48×48 px logical; main menu actions in one vertical stack; no hover-only actions. | `TC-UI-004` |
| Haptics toggle | Independent **Haptics** on/off (when gamepad connected); haptics never the only feedback. | Toggle disables all rumble immediately; every `HAP-*` row has visual + sound equivalents; keyboard/mouse-only play loses no information. | `TC-A11Y-012` |
| Captions and text alternatives | All story text is on-screen text; meaningful non-speech audio cues have optional captions (default **On**); no meaning is carried by sound alone. | Caption catalogue covers music/ambient start, state switches, Kicker, drum, gate, lift, rescue, blossom, hint, rewind, save; captions appear bottom-centre (non-overlapping with lanes), readable contrast, stay ≥ 2 s. | `TC-A11Y-010` |
| Accessible tutorial | Tutorial follows `mechanics.md` §6; tested in standard, sound-off, reduced-motion, 150 % text and colourblind modes. | 5 testers (including ≥ 2 accessibility/low-skill testers) complete first 4 rooms; all prompts skippable/replayable; no timer/fail. | `TC-CORE-014`, `TC-PT-001` |
| Pause and exit | Pause or leave safely at any time without losing major progress; suspend snapshot saved. | Pause/quit/Return to Atlas/focus-loss at any gameplay moment resumes from last checkpoint (or exact suspend state); no progress loss. | `TC-UI-002`, `TC-SAVE-005` |
| Timing accessibility | No fail state; generous windows (catch ±0.10 phase, sync W = 0.20 s); optional **Game Speed 0.75×** (default 1.0×). | Timing actions can be completed at 0.75×; Sync Lane positions remain accurate; no timer in any room. | `TC-CORE-016`, `TC-CORE-004` |

## 2. Sound-off visual substitutes (complete critical-cue map)

Every critical sound has a same-time visual/caption equivalent (detail in `animation-audio.md` §7 and each `SFX-*` row):

| Critical information | Sound cue(s) | Visual / text substitute when sound is off |
|---|---|---|
| Pendulum outcome (wake/pump/brake/reverse/catch/max) | `SFX-GP-001..005`, `SFX-CHAR-005` | Floating outcome word (`WAKE`, `PUMP +1`, `BRAKE -1`, `REVERSE`, `CATCH`, `MAX`) in outcome colour + shape, bob rim flash, reach ring change, arc ripple |
| Upcoming beats / catch timing | `SFX-GP-024` (optional beat tick, off by default) | Sync Lanes with markers moving to strike line; catch ghost preview with `SYNC` text/icon; frame/pivot halos |
| Time state and seam switch | `SFX-GP-015/016` | State badge amber circle + `PAST` / aqua diamond + `FUTURE`, seam ribbon + seam timer bar, captions `Switching to PAST/FUTURE` |
| Time Lock toggle | `SFX-GP-017/018` | Lock ring/bob state, pin badge, `PAST HELD`/`FUTURE HELD` label, captions |
| Mechanism steps (drum, gate, lift, bridge, clock hand) | `SFX-GP-006/007/012/013/014/011` | Drum pips 0/3→3/3 and `STEP` label; gate/lift/bridge/clock-hand animations + captions ("Bridge extended", "Clock pulse 1/4") |
| Harmony pulse / phrase | `SFX-GP-010/011` | Lane markers merge, phrase pips fill, sync ribbon travels, `PHRASE COMPLETE` badge |
| Kicker / chain | `SFX-GP-008/009` | Bell ring animation, rail arrow lights with traveling bead, target post outline, `CHAIN ×N` label |
| Rescue moment | `SFX-CHAR-016` | Rescue ring fills with `Hold 0.5 s` text, creature freed animation, `RESCUED` caption |
| Hazard / Rewind | `SFX-GP-021/022` | Swirl/fade (reduced: fade), lantern arrival glow, caption "Back to the lantern." |
| Hint / ignore / locked | `SFX-GP-026`, `SFX-GP-025`, `SFX-UI-013` | Hint card + highlight; gentle prompt wobble + why-caption; locked wiggle + condition text |
| Save / completion | `SFX-UI-020`, `SFX-GP-023` | "Progress saved" toast and save chip; Complete seal + afterglow summary |
| Story dialogue | Character chirps only | Dialogue text always on screen; chirps are decorative and never carry words |

Silent play is first-class: no puzzle requires hearing a tick, bell, pitch or melody. Music is ambience and reward colour only.

## 3. Settings (independent, persisted)

| Setting | Options / default | Effect | Owner |
|---|---|---|---|
| Master volume | 0–100 %, default 80 % | Global audio; 0 = silent | Audio |
| Music / SFX / UI / Characters | 0–100 % each; defaults 70/80/65/75 | Per-bus levels except captions bus (follows Master; caption/visual substitutes always on) | Audio |
| Beat ticks | Off/On, default Off | Optional metronome tick on centre crossings (never required) | Audio |
| Display mode / resolution / VSync / brightness | Fullscreen (default) / Borderless / Windowed; supported list; VSync On default; Brightness 80–120 % | Display and gamma (no flash risk) | UI |
| Reduced Motion | Off/On, default Off | Removes shake, zoom, slow-mo, parallax/ambient drift, bounce, particles, type-on; static alternatives | Accessibility |
| High Contrast | Off/On, default Off | Flat high-contrast theme; stronger outlines; no glow/gradients/particles | Accessibility |
| Text Size | Standard 100 % / Large 150 %, default Standard | Scales all live text; layouts reflow/scroll | Accessibility |
| Game Speed | 1.0× (default) / 0.75× | Scales presentation/input real time; domain remains 60 Hz game-time; deterministic | Accessibility |
| Colourblind Palette | Default / Colourblind-safe, default Default | Swaps Past/Future colours to `#E69F00`/`#56B4E9`; shapes/labels unchanged | Accessibility |
| Captions | On (default) / Off | Meaningful non-speech audio captions; story text always visible regardless | Accessibility |
| Screen-reader announcements | On default (when bridge available) / Off | UIA/accessibility announcements for focus/state changes; gameplay unaffected | Accessibility |
| Haptics | On default (when gamepad connected) / Off | Gamepad rumble only; disabled row when no controller; never sole feedback | Accessibility |
| Language | English (launch only) | Sets locale; future languages appear here when shipped | Localization |
| Controls / Bindings | Remap gameplay actions; reset defaults | Keyboard + gamepad bindings saved immediately; reserved keys (Esc/Menu = Pause/Back) cannot be rebound | Input |

All settings persist in the atomic save file and apply immediately. Layout at 150 % text: body 33 px, caption 30 px, buttons 36 px, H1 78 px; panels grow/scroll; no option may disappear. High contrast and reduced motion can be combined; both apply independently.

## 4. Reduced-motion behaviour map

| Removed / reduced | Replacement | Reference rows |
|---|---|---|
| Screen shake / camera impulses | None (state colour/outline pulse + caption) | `ANM-VFX-001..004`, `ANM-VFX-005` |
| Slow-motion and camera pull-back | Instant 150 ms card fade; afterglow unchanged in time | `ANM-UI-050`, `ANM-GP-018` |
| Parallax, ambient gear drift, cloud/dust/firefly loops, menu ambient | Static STOPPED/RESTORED layer art; no particles | `ANM-ENV-001..028`, `ANM-UI-068..070` |
| Button idle breathing/bounce/spring, hover lift, card lift, tab lift | Static state sprite/card swap with 0 ms or ≤ 100 ms cross-fade | `ANM-UI-007..024`, `ANM-UI-032/033` |
| Rewind swirl, undo spin, reset wipe, chapter curtain/reveal | Teal fade ≤ 250 ms + lantern icon; 300 ms static restored card | `ANM-UI-053..057`, `ANM-UI-048/049` |
| Hand bounce, arrow bounce, highlight pulses | Static hand/arrow/outline for tutorial/hint | `ANM-UI-035..039`, `ANM-UI-058` |
| Type-on story text, slide-in overlays | Instant text, 120–150 ms fades | `ANM-UI-043..045` |
| Confetti, petals, halos, seam wash, swirls | Static colour card/outline + icon + caption; no particles | `ANM-VFX-005..012` |
| Essential timing motion (bob swing, Sync Lane markers, seam timer, rescue hold ring) | **Kept at true game-time positions**; glow trails/pulses removed only | `ANM-GP-001`, `ANM-UI-025`, `ANM-UI-027` |

## 5. Captions and text alternatives

- **Caption bus:** bottom-centre, max 2 lines × 60 characters, 24 px Atkinson Hyperlegible, cream `#F7EEDB` on panel `#123B45` at 92 % opacity, 1 px ink outline; appears for ≥ 2.0 s with 300 ms fade; queues without dropping critical cues; never overlaps Sync Lanes (caption band sits above lanes) or story text. Toggle in Settings › Accessibility › Captions (default On); story text is unaffected and always visible.
- **Caption catalogue examples:** `[gentle clockwork chime]` (wake), `[bell rings — push sent along rail]`, `[drum clicks 1 of 3]`, `[harmony pulse 1 of 2]`, `[gate opens]`, `[lift rises one step]`, `[Past bridge shimmers into place]`, `[finch flutters free]`, `[the clock here rewinds]`, `[Progress saved]`. Musical captions only for meaningful stingers: `[restoration music swells]` at chapter restoration.
- **Speakers and text:** every story beat displays speaker name + full text (localized); portraits have labels; non-verbal chirps are not captioned as dialogue. The ending and restoration overlays use live text.
- **Accessibility announcements:** screen-reader queue mirrors caption events, room goal card, state badge, lane SYNC state, rescue progress, hint offer and focus changes; duplicates within 500 ms are coalesced.

## 6. Localization plan

- **Launch languages:** **English (en)** only. Rationale: small team, English-only store copy and UI in v1.0, and no language list requested in the brief (`ASM-007`, `DEC-013`). All strings are keyed from day one so later languages can be added without re-authoring; `OQ-009` owns expansion.
- **String keys:** every user-facing string has a unique key in `Localization/Strings_en.csv` (UTF-8, columns: `key,en,context,max_chars,notes`). Key namespaces: `ui.*`, `screen.*`, `hud.*`, `prompt.*`, `tutorial.*`, `hint.<room>.*`, `stb.<NNN>.line1/2`, `rest.<NN>.*`, `end.*`, `vig.<NN>.*`, `credits.<role>`, `legal.*`, `error.*`, `tip.*`, `captions.*`, `room.<id>.title/goal`, `region.<id>.name`. **No text is baked into sprites, images, audio or animation; no runtime UI string literals** (static scan required; debug-only strings allowed in developer builds and stripped from release).
- **Fonts:** display **Fraunces** (SIL OFL 1.1), body **Atkinson Hyperlegible** (SIL OFL 1.1); fallbacks Georgia/Arial for development. Coverage check for all English glyphs, punctuation (curly quotes/em dash), numerals and symbols; any future language requires verified glyph coverage or a new fallback font and licence update.
- **Text expansion:** allow **≥ 40 %** expansion for body, buttons, chips and tooltips; test with pseudo-localization strings (e.g., accented prefix/suffix + 40 % padding) at 100 % and 150 % text on RES-01..06; buttons wrap to max 2 lines then grow; chips ellipsize only non-critical helper text, never actions.
- **Plurals / numbers / formats:** use keyed plural forms for counts (`0/12`, `1/12`, `12/12`; "1 blossom", "2 blossoms"; "1 pulse", "2 pulses"); numbers via invariant grouping but localized digits when future locales require; **no dates, currencies, clock times or countdowns are displayed** in v1.0 (avoid timezone/clock issues and pressure UI). If dates/currency are ever added, define locale formats and test.
- **Right-to-left:** not needed for English launch. If Arabic or Hebrew is added later, mirror all layouts and directional icons (Back, Nudge Left/Right icons must mirror logically while key labels stay physical), use an RTL-capable font, mirror progress direction, test all screens and the Atlas. The UI code uses anchor-based layout and start/end tokens to allow mirroring.
- **Workflow:** author `Strings_en.csv` with context and char limits → automated key extraction scan (no missing keys, no unused keys, no hard-coded literals) → pseudo-localization +40 % layout test → translation (if future languages) → in-context QA at 150 % text → store metadata localization (if applicable) → content/age-appropriateness check per language.
- **Store metadata:** English only at launch; store copy follows `release-legal.md` §3. No guarantee of additional languages in marketing copy (`OQ-009`).
- **Content check:** all copy is family-friendly 10+; no profanity, violence, gambling, shame, urgency or false claims in any language; idioms (e.g., "make the first swing", "measure", "rest") get translator notes in the CSV context column.

## 7. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a test case (`§1`, `TC-A11Y-001..012`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-003/004`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified (`§1`, `TC-A11Y-002/005/006`).
- [x] Keyboard-only full flow and screen-reader labels are specified (`§1`, `TC-A11Y-007/009`); mobile/web touch flows are `N/A — PC only`.
- [x] Launch languages, fonts, RTL plan, expansion rule and string-key workflow are specified (`§6`).
- [x] No text is baked into images (`art-assets.md`, `asset-engine.md`; live TMP only).
- [x] Settings contain independent sound, music, haptics, reduced-motion, high-contrast, text-size, game-speed and captions toggles (`§3`).
- [x] Pointer targets and focus order are measured/specified; one-hand reachability is `N/A — no touch target` (primary actions stack vertically for easy pointer travel).
- [ ] Runtime verification: sound-off/reduced-motion/colourblind pass, contrast token checker, 150 % layouts, screen-reader pass, flash review and 5-player accessibility playtest — **HOLD** until build and testers exist (`OQ-005`, `TC-A11Y-*`, `TC-PT-001`).
- [ ] OS screen-reader bridge feasibility verified at M2; if blocked, gap logged as P1 with owner (`OQ-005`).

**Compliance note:** Accessibility is treated as an ethical requirement, not a post-launch add-on. All measurements are specified or computed; no runtime pass is claimed. The game can be completed without sound, without motion effects, without colour discrimination and with keyboard or gamepad only; no accessibility feature is monetized, advertised as a purchase, or gated behind progress.
