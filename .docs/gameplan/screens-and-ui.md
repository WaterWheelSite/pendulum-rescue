# UI, Screens and Design System — Pendulum Rescue: The Clock That Forgot Time

Owner module: UI and screens. This file owns the screen map, navigation/back/popup rules, screen specifications, design tokens, typography, layout, component states, UI asset mapping, and the Unity scene/prefab plan. Visual depth rules (2.5D look) and asset contract/atlas rules live in `art-assets.md`; motion/audio IDs and timings live in `animation-audio.md`; measurable accessibility/localization rules live in `accessibility-localization.md`; reward-hit colours live in `reward-map.md` and `references/game-feel-and-reward.md`.

All screen sizes are logical reference pixels at **1920×1080** unless noted. PC-only launch (Windows via Steam; keyboard+mouse and gamepad); touch/mobile screens are `N/A`. There are no ads, purchases, shops, daily rewards, consent/analytics switches or notifications.

## 1. Screen map and flow

**18 screens/overlays** (all reachable; every path returns cleanly):

| Screen ID | Name | Type | Purpose | Entered from | Primary exit |
|---|---|---|---|---|---|
| `SCR-BOOT-01` | Boot / splash | Full-screen | Show emblem/splash, load settings/save metadata; first-run starts new-game flow after intro beat | App launch | `SCR-MENU-01` (or `SCR-ERROR-01` on corrupt save) |
| `SCR-LOAD-01` | Loading | Full-screen | Load chapter/room assets, validate room, show spinner/progress; brief gameplay tip (text) | Atlas/Continue/next room | `SCR-GOAL-01` (room) or `SCR-MAP-01` |
| `SCR-MENU-01` | Main menu | Full-screen | Continue/Play, Echo Shelf, Settings, Quit; shows restored diorama and next-stop card | Boot, Credits, back from Atlas/Settings/Echo | `SCR-MAP-01` / `SCR-ECHO-01` / `SCR-SETTINGS-01` / `SCR-CONFIRM-01` / quit |
| `SCR-MAP-01` | Chronora Atlas | Full-screen | Choose unlocked room/chapter; see restoration, Echo Blossom count, replay nodes; start room | Menu Continue, Complete, Chapter overlay, Pause (return), Echo back | `SCR-GOAL-01` → room; `SCR-MENU-01`; `SCR-ECHO-01` |
| `SCR-GOAL-01` | Room Goal Card | Modal overlay | Show room title, one-line goal, required icons (rescue/blossom/drum/gate), 2.5 s auto-begin or Begin/Skip guidance | `SCR-LOAD-01` | `SCR-PLAY-01` |
| `SCR-PLAY-01` | Gameplay HUD | In-game | Play the room: world + HUD bar, Sync Lanes, key prompts, tutorial coach, outcome labels, rewind overlay, toasts | `SCR-GOAL-01`, `SCR-STORY-01` (resume), `SCR-HINT-01` (resume), `SCR-PAUSE-01` (resume) | Pause/Hint/Story/Complete/Rewind loop/Error |
| `SCR-PAUSE-01` | Pause | Modal overlay | Resume, Hint, Reset room (confirm), Settings, Controls, Replay guidance, Return to Atlas (confirm; checkpoint saved), Quit to desktop | `SCR-PLAY-01`, focus loss | Back to `SCR-PLAY-01` or destinations |
| `SCR-SETTINGS-01` | Settings | Full-screen overlay | Audio, Display, Accessibility, Controls link, Language, Notices; all changes saved immediately | Menu, Pause | Back to opener |
| `SCR-CONTROLS-01` | Controls & Remapping | Full-screen overlay | Show/rebind keyboard and gamepad actions; reset defaults; show conflict warnings | Settings, Pause | Back to opener |
| `SCR-HINT-01` | Hint overlay | Modal overlay | Show free tiered hint (T1/T2/T3) for current step; highlight target; simulation frozen | `SCR-PLAY-01`, `SCR-PAUSE-01`, 3-rewind chip | Back to `SCR-PLAY-01` or `SCR-PAUSE-01` |
| `SCR-STORY-01` | Story beat | Modal overlay | Show max-2-line skippable dialogue with speaker portrait/nameplate; autosave beat seen; replayable | Room exit after Complete, menu/Atlas Echo replay, ending | `SCR-COMPLETE-01`, `SCR-MAP-01`, `SCR-CHAPTER-01`, `SCR-ECHO-01`, `SCR-CREDITS-01` |
| `SCR-COMPLETE-01` | Room Complete / Afterglow | Full-screen overlay | Seal, room title, counts (rescued, Echo Blossom, mechanism), quiet summary; Continue (primary), Replay, Atlas | `SCR-PLAY-01` Complete latch | Story beat → next room/Atlas/Chapter overlay |
| `SCR-CHAPTER-01` | Chapter Restoration | Full-screen cinematic overlay | Curtain + restored region reveal, seal, 2 lines, Continue/Skip; 4.5–6 s, skippable | Chapter final room + story beat | `SCR-MAP-01` or next chapter `SCR-GOAL-01` |
| `SCR-ECHO-01` | Echo Shelf | Full-screen overlay | Tabs Moments / Vignettes / Epilogue; 12 Blossom slots + 5 vignette cards; locked conditions; replay beats; show progress 0/12 | Menu, Atlas, Chapter overlay, Complete | Back to opener; `SCR-STORY-01` replay |
| `SCR-CREDITS-01` | Credits | Full-screen overlay | Scroll credits (roles, fonts, tools, notices), back | Menu, ending | `SCR-MENU-01` |
| `SCR-CONFIRM-01` | Confirmation dialog | Modal popup | Destructive/confirmable actions: New Journey, Reset room, Return to Atlas, Quit to desktop | Menu, Pause, Settings | Confirm action or Back/Cancel → opener |
| `SCR-ERROR-01` | Save / load recovery | Modal popup | Friendly recovery for save write failure, corrupt save, room load failure; Retry/Continue options; no raw codes | Boot, save failure, load failure | Retry or continue to safe screen |
| `SCR-NOTICE-01` | Legal & notices | Full-screen overlay | Privacy (no data collected), licences, accessibility statement, rating summary, support-via-store note; text only, no external links | Settings, Credits | Back to opener |

**N/A screens (not built; no empty files/screens):**

| Screen / pattern | Status and reason |
|---|---|
| `SCR-SHOP-01`, `SCR-PURCHASE-01`, `SCR-RESTORE-01`, `SCR-IAP-*` | N/A — premium one-time purchase; no IAP, shop or restore flow. |
| `SCR-AD-01` / ad offer popups | N/A — no ads or rewarded offers. |
| `SCR-CONSENT-01` / consent management | N/A — no analytics, ads, accounts or personal data collected; privacy notice is informational only. |
| `SCR-DAILY-01` / `SCR-DAILY-PUZZLE-01` / `SCR-STREAK-01` | N/A — no daily loop, streaks or live events. |
| `SCR-RATE-01` | N/A — no in-game rating prompt; store handles reviews; no incentivized prompt. |
| `SCR-PARENT-GATE-01` | N/A — no purchases, external links, chat/UGC or data sharing in v1.0; rating covers age guidance. If a future update adds external links/purchases, a parent gate becomes required before shipping that update (`release-legal.md`). |
| `SCR-NOTIFY-01` / notification settings | N/A — no notifications. |
| `SCR-LANGUAGE-01` separate screen | N/A — language selector lives inside `SCR-SETTINGS-01`; English only at launch. |
| Android back / web focus loss / mobile notches | N/A — Windows PC only; equivalent PC rules (Esc/Back, focus loss auto-pause, window resize/fullscreen) are specified below. |

### Navigation flow

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01] --> MENU[SCR-MENU-01]
  MENU -->|Continue / Play| MAP[SCR-MAP-01]
  MENU -->|Echo Shelf| ECHO[SCR-ECHO-01]
  MENU -->|Settings| SET[SCR-SETTINGS-01]
  MENU -->|Quit / Start fresh| CONFIRM[SCR-CONFIRM-01]
  MAP -->|choose room| LOAD[SCR-LOAD-01] --> GOAL[SCR-GOAL-01] --> PLAY[SCR-PLAY-01]
  PLAY -->|Esc / Back| PAUSE[SCR-PAUSE-01]
  PLAY -->|H| HINT[SCR-HINT-01]
  PLAY -->|complete + exit| COMP[SCR-COMPLETE-01]
  PLAY -->|rift/fall| PLAY
  PAUSE -->|Resume| PLAY
  PAUSE -->|Hint| HINT
  PAUSE -->|Settings| SET
  PAUSE -->|Controls| CTRL[SCR-CONTROLS-01]
  PAUSE -->|Reset / Atlas / Quit| CONFIRM
  SET --> CTRL
  SET --> NOTICE[SCR-NOTICE-01]
  COMP -->|Continue| STORY[SCR-STORY-01]
  STORY -->|chapter end| CHAPTER[SCR-CHAPTER-01] --> MAP
  STORY -->|next room| LOAD
  STORY -->|back| MAP
  MAP -->|Echo Shelf| ECHO
  ECHO -->|replay beat| STORY
  ECHO -->|unlocked epilogue + ending| CHAPTER
  CHAPTER -->|Continue| CREDITS[SCR-CREDITS-01]
  CREDITS --> MENU
  MENU -->|Credits| CREDITS
  BOOT -.->|corrupt save| ERROR[SCR-ERROR-01]
  ERROR --> MENU
```

### Back / escape rules (every screen)

| Context | Esc / gamepad B / Menu | Notes |
|---|---|---|
| `SCR-PLAY-01` with no popup | Opens `SCR-PAUSE-01` | Never loses progress; simulation freezes immediately; auto-pause on focus loss opens Pause without needing input. |
| `SCR-HINT-01` / `SCR-STORY-01` / `SCR-CONFIRM-01` | Closes that popup; returns to exact opener and frozen state | Popup stack closes top first. Story Skip (`Esc` on story card) is a button, not the back action. |
| `SCR-PAUSE-01` | Resume to `SCR-PLAY-01` | `Esc` again resumes. |
| `SCR-SETTINGS-01` / `SCR-CONTROLS-01` / `SCR-NOTICE-01` | Back to opener (`MENU` or `PAUSE`) | Settings changes persist immediately; no unsaved-changes dialog. |
| `SCR-MAP-01` / `SCR-ECHO-01` / `SCR-CREDITS-01` | Back to opener (`MENU`, or `MAP` from Echo) | `SCR-ECHO-01` opened from Menu returns to Menu; from Map returns to Map. |
| `SCR-COMPLETE-01` | No destructive exit; Esc does nothing until Continue/Replay/Atlas chosen | Prevent accidental skip of save; Continue is focused first; rewards already saved. |
| `SCR-CHAPTER-01` | Esc skips reveal to final static card; second Esc/Continue goes to Atlas | Skip is always visible. |
| `SCR-LOAD-01` / `SCR-BOOT-01` | No back during <2 s load; after loading opens Goal Card | Alt+F4/OS close uses normal save-on-pause/quit if in gameplay. |
| `SCR-CONFIRM-01` | Cancel/Back; Confirm only on second explicit action | Destructive confirms default focus to **Cancel**; New Journey/Reset/Quit text says exactly what changes. |
| `SCR-ERROR-01` | Back returns to safe parent where possible | Retry focused; no error codes shown. |

**Focus loss / window lifecycle:** if the window loses focus during gameplay, simulation immediately pauses and audio ducks/mutes; on focus return `SCR-PAUSE-01` is shown (Resume focused). In menus/settings/story/hints, focus loss freezes animations and audio; no progress is lost. Window resize/fullscreen exit reflows UI instantly (`ANM-UI-046`); an in-flight card flip completes. First launch opens at 1920×1080 borderless window or fullscreen per saved display setting (default fullscreen); Alt+Enter toggles fullscreen. Alt+F4 during gameplay triggers the same safe save-at-checkpoint path as Quit (suspend snapshot written).

**Rapid taps / debounce:** navigation, confirm, reset, quit, and all menu actions ignore repeats for **300 ms** after activation (`REQ-017`). Gameplay inputs use the fixed-tick input queue (`mechanics.md` §5). Buttons show immediate pressed feedback even if the action is debounced.

## 2. Screen specifications

Each table covers the required fields: ID, purpose, requirements, preconditions, layout, elements (with asset/audio IDs), states, actions (destination + SFX/ANM), animations in/out, sounds, back behaviour, edge cases, accessibility and analytics (none; local data only).

### `SCR-BOOT-01` — Boot / Splash

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-BOOT-01`; show brand emblem/splash, load settings/save metadata, route first-run or returning players. |
| Requirement IDs | `REQ-017`, `REQ-026`, `REQ-027` |
| Preconditions | App launch. |
| Layout | Full-bleed `AST-UI-003` splash with centred `AST-UI-002` emblem at 38 % width, bottom-centre small loading spinner `ANM-UI-062`; no primary buttons. Fades to menu at ≥ 2.0 s or first input after 0.6 s. |
| Elements | `AST-UI-003`, `AST-UI-002`, studio/legal line as live TMP text (Settings › Notices), loading spinner. |
| States | Initial; loading (settings/save read); first-run; returned; recoverable-error redirect. |
| Actions | Auto → `SCR-MENU-01`; if save corrupt → `SCR-ERROR-01`; any confirm/click after 0.6 s skips remaining splash. |
| Animations in / out | `ANM-UI-001` fade in (300 ms); `ANM-UI-002` fade out (250 ms); spinner `ANM-UI-062`; `ANM-UI-069` menu ambient only once `SCR-MENU-01` loads. |
| Sounds | `MUS-001-BASE` fades in 1000 ms on menu; no SFX on splash. |
| Back | Ignored; cannot exit except OS close. |
| Edge cases | Save missing → first-run flags; corrupt save → recovery dialog; slow disk > 8 s shows spinner + "Still loading…" after 8 s; rapid confirm presses debounced 300 ms. |
| Accessibility | Emblem has alt/accessibility label "Pendulum Rescue"; motion only spinner (static text alternative under reduced motion: "Loading…"); high-contrast keeps text; no flashing. |
| Analytics / data | N/A — no analytics. Local: reads save/settings; writes `first_open`-equivalent local flag only (no network). |

### `SCR-LOAD-01` — Loading

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-LOAD-01`; load chapter/room assets and validate room data; show progress and one skippable-free tip. |
| Requirement IDs | `REQ-017`, `REQ-027` |
| Preconditions | Room/chapter selected; `SCR-MAP-01`/`SCR-COMPLETE-01`/`SCR-CHAPTER-01`. |
| Layout | Deep-teal backdrop with `AST-UI-003` blurred/dimmed at 30 % and `AST-UI-002` top-left; centred progress bar (`AST-UI-020-BASE` styling with fill `ANM-UI-024`), spinner `ANM-UI-062`, room name and one-line tip in live TMP text; tip area bottom-centre. |
| Elements | Progress bar, spinner, room title, tip text (localized keys `tip.<nn>`), no buttons. |
| States | Loading assets (0–100 %); validating room data; ready (auto-advance); load error → `SCR-ERROR-01`. |
| Actions | Auto → `SCR-GOAL-01` when loaded and validated; if load fails → `SCR-ERROR-01` with Retry/Atlas. |
| Animations in / out | `ANM-UI-001` in (300 ms); progress `ANM-UI-024`; `ANM-UI-002` out (250 ms) into Goal Card `ANM-UI-003`. |
| Sounds | `MUS-012-BASE` soft bed fades in 400 ms; no stinger; audio stops on room load. |
| Back | Disabled while loading; Esc does nothing (load < 2 s budget). |
| Edge cases | Load takes > 2 s → spinner continues, progress text "Loading… %"; invalid room data → error dialog "This room couldn't be opened. Your other progress is safe." with Retry/Return to Atlas; never raw parser errors. |
| Accessibility | Progress announced via accessible label/value; spinner replaced by static "Loading… %"; text ≥ 22 px; high-contrast palette; no flashing. |
| Analytics / data | N/A — no analytics. Local: room asset handle, validation report (debug build only). |

### `SCR-MENU-01` — Main Menu

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-MENU-01`; launch point: continue/play, Echo Shelf, settings, quit/credits; show world restoration and next stop without pressure. |
| Requirement IDs | `REQ-017`, `REQ-018`, `REQ-033`, `REQ-014` |
| Preconditions | Boot complete. |
| Layout | Full-screen restored-diorama background (`AST-ENV-101..128` + `ANM-UI-069` ambient; restored layers per progress), emblem/logo top-left (x=96, y=72), title live TMP `Fraunces 700 76 px`, menu stack left-centre (x=96, width 480, gap 16): primary `Continue` (or `Begin` on first run) 96 px tall at y≈620, then `Echo Shelf`, `Settings`, `Quit` (secondary 84 px); small text links bottom-left: `Credits`, `Legal & Notices`, `Start fresh` (only when save exists; opens Confirm); bottom-right next-stop card (E1 Card) with room ID/title, `0/12` blossom chip and progress; HUD-free, calm. |
| Elements | `AST-UI-002`, `AST-UI-010` primary button, `AST-UI-011` secondary buttons, `AST-UI-016` next-stop card, `AST-UI-042` blossom icon, `AST-UI-060` etc. icons, `AST-UI-024` input-mode chip (shows current device), live text. |
| States | First run (no save): primary label `Begin`, `Start fresh` hidden, next-stop card shows "A clock tower is waiting."; returning: `Continue` + next room; all complete: `Continue` focuses Atlas/Free replay, next-stop card shows `12/12`/epilogue state; locked Echo Shelf? always available after `LVL-01-01`; before that shows disabled with tooltip "Complete the first room to open the Echo Shelf."; no save corruption state (handled at Boot). |
| Actions | `Continue` → `SCR-MAP-01` (`SFX-UI-010`, `ANM-UI-014`); `Echo Shelf` → `SCR-ECHO-01` (`SFX-UI-016`); `Settings` → `SCR-SETTINGS-01` (`SFX-UI-008`); `Quit` → `SCR-CONFIRM-01` (confirm text "Close the game? Your progress is saved at completed rooms and lanterns."; then quit); `Start fresh` → `SCR-CONFIRM-01` (warn clears progress, requires Cancel default; confirm calls new-game save reset after backup); `Credits` → `SCR-CREDITS-01`; `Legal & Notices` → `SCR-NOTICE-01`. |
| Animations in / out | `ANM-UI-001` in; `ANM-UI-002` out; button states `ANM-UI-007..016`; ambient `ANM-UI-069`; next-stop shimmer `ANM-UI-070`; focus `ANM-UI-047`; no popup animations except `ANM-UI-003/004`. |
| Sounds | `MUS-001` layers per adaptive rule; `SFX-UI-001/002/008/016`; button click 90 ms; no loud stinger on open. |
| Back | Esc/B: if popup open closes it, otherwise no-op (does not quit accidentally); Quit only via explicit button + confirm. |
| Edge cases | No save: Begin starts new game directly into Boot→Atlas intro flow; Complete save: Continue opens Atlas at First Clock summit; deleted/corrupt save: handled at Boot; long translated text (planned languages) wraps to 2 lines, buttons grow vertically not horizontally; 21:9 extra width shows more diorama, menu stack stays x=96; 1280×800 scales to 0.667 and text remains ≥ 14 px physical; rapid clicks debounced 300 ms. |
| Accessibility | Focus starts on `Continue`; logical order top→bottom; icons paired with labels; live title text not baked; ambient motion removed with reduced motion; sound-off fine; 150 % text reflows button stack (may need scroll) and keeps all actions visible; screen-reader labels: "Continue — next room: The Sleeping Sap", "Echo Shelf — 3 of 12 blossoms". |
| Analytics / data | N/A — no analytics. Local: reads progress, last room, settings; writes last input mode only on change. |

### `SCR-MAP-01` — Chronora Atlas

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-MAP-01`; choose unlocked rooms/chapters, view restoration and Echo Blossom totals, launch room or open Echo Shelf. |
| Requirement IDs | `REQ-014`, `REQ-017`, `REQ-018` |
| Preconditions | Save loaded; at least `LVL-01-01` unlocked (new game). |
| Layout | Full-bleed `AST-MAP-001`; top bar: title "Chronora Atlas" (left), Blossom counter `x/12` (right) with `AST-UI-042`, Back-to-menu button; map area centre with 7 region medallions (`AST-MAP-002..007`, `AST-MAP-010`) connected by `AST-MAP-008` path beads and room nodes `AST-UI-022` arranged per chapter (8 nodes per chapter around its region); selected room detail card (E2 right panel, 520 px wide) shows room title, tier/type label, one-line goal, required icons (mechanism/rescue/blossom), best status (Complete / New / Replay), `Play` primary, `Replay story beat` secondary when seen; bottom-left hint: "Completed rooms can be replayed anytime."; bottom-right `Echo Shelf` secondary. |
| Elements | `AST-MAP-001..010`, `AST-UI-010/011/022/024/042`, `AST-UI-017` panel, `AST-UI-018` toast (save chip), icons `AST-UI-030/031/032/033/034/035/036/041/042/050`, live TMP labels. |
| States | New game (only 01-01 open, rest locked); in-progress (current node highlighted, completed mint, locked dark dashed); chapter complete (restored medallion + path + halo); all complete (First Clock dawn medallion); selected node; locked node selected shows unlock condition + `Complete LVL-xx-yy` in detail card with Play disabled. |
| Actions | Select node (focus/click) → detail card updates (`SFX-UI-014`); `Play` → `SCR-LOAD-01` (room); `Replay story beat` → `SCR-STORY-01`; `Echo Shelf` → `SCR-ECHO-01`; `Back` → `SCR-MENU-01`; D-pad/stick moves spatially between adjacent nodes; `Tab` cycles regions. |
| Animations in / out | `ANM-UI-001` in; node unlock `ANM-UI-064`; path draw `ANM-UI-065`; marker move `ANM-UI-066`; region reveal `ANM-UI-067`; ambient `ANM-UI-068`; card select `ANM-UI-021`; locked wiggle `ANM-UI-013`; popup `ANM-UI-003/004`. |
| Sounds | `MUS-001`/region restoration layer; `SFX-UI-014` select, `SFX-UI-015` unlock, `SFX-UI-013` locked, `SFX-UI-021` focus, `SFX-UI-003` back. |
| Back | Returns to `SCR-MENU-01` (or `SCR-ECHO-01` if Echo was opened from here and returned). |
| Edge cases | All complete: Play on completed rooms replays; no next room → detail card offers `Open Echo Shelf`; locked selection cannot launch (focus stays on Play with disabled tooltip); rapid Play clicks debounced; 21:9 adds spacing, 16:10 reduces map height but detail panel scrolls; 150 % text detail card scrolls; save chip flashes when room completion saves. |
| Accessibility | Region medallions and room nodes have accessible names ("Broken Bridge, 3 of 8 rooms complete"); locked nodes announce requirement; focus order: top bar → current region nodes → detail card → actions; shape/icon backups for states; reduced motion removes path draws/ambient shimmer; high-contrast map uses flat medallions with bold outlines. |
| Analytics / data | N/A — no analytics. Local: room completion flags, blossom count, selected node index (not saved), restoration states. |

### `SCR-GOAL-01` — Room Goal Card

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-GOAL-01`; prepare the player with room identity, one-sentence goal, required icons and optional Echo Blossom hint before play. |
| Requirement IDs | `REQ-012`, `REQ-017` |
| Preconditions | Room loaded and validated (`SCR-LOAD-01`). |
| Layout | Dimmed room preview behind `AST-UI-017-E2` panel (centred, 900×560): region banner frame `AST-UI-023-*` top, room title `Fraunces 600 48 px`, goal sentence (live TMP, ≤ 110 chars), row of 4 requirement chips (e.g., `REACH EXIT`, `RESCUE FROST FINCH`, `ECHO BLOSSOM — optional`) with icons, `Begin` primary button (focused), and for tutorial rooms a checkbox-style toggle "Show guidance" (default on unless tutorial already complete) + "Skip guidance" secondary; auto-begins after 2.5 s only when no input/focus on a toggle. |
| Elements | `AST-UI-017-E2`, `AST-UI-023-*`, `AST-UI-010`, `AST-UI-011`, `AST-UI-013` toggle, icons `AST-UI-030/040/042`, `AST-UI-024`, live text. |
| States | Standard; tutorial with guidance toggle; relax room (goal chip "No hazards — relax"); rescue room (extra `CRT-*` chip); room with optional Echo Blossom (slot shown as 0/1 optional); returning player with tutorial complete (guidance off by default). |
| Actions | `Begin` → `SCR-PLAY-01` (`SFX-UI-010`); toggle guidance (`SFX-UI-004/005`, state saved); `Esc` = Begin (no block); timer pauses while a control is focused. |
| Animations in / out | `ANM-UI-003` popup in; `ANM-UI-004` out; toggle `ANM-UI-017`; focus `ANM-UI-009/047`; progress not used. |
| Sounds | `MUS-012-BASE` fades; `SFX-UI-008/009`, `SFX-UI-004/005`, `SFX-UI-010`. |
| Back | `Esc`/B begins the room (no harm) — or resumes if this is a resume from pause? Only entered from Loading, so Begin. |
| Edge cases | Auto-begin timer cancels if any key/pointer focus occurs; if tutorial flag already set, no guidance prompts unless toggled; 150 % text makes panel scrollable; first-run only after tutorial complete flag not yet set; no room appears without a valid goal text. |
| Accessibility | Goal sentence read by screen reader on open; chips have text + icon; auto-begin disabled under screen-reader mode/any focus for predictability; reduced motion instant popup; Begin focused first; 48 px min targets. |
| Analytics / data | N/A — no analytics. Local: guidance toggle saved to settings (`guidance_replay`). |

### `SCR-PLAY-01` — Gameplay HUD

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-PLAY-01`; the playfield and HUD; carries all moment-to-moment feedback without obscuring the world. |
| Requirement IDs | `REQ-002..012`, `REQ-016`, `REQ-017`, `REQ-018`, `REQ-022`, `REQ-033` |
| Preconditions | Goal card dismissed; room in `STATE-PLAYING`. |
| Layout | World full-screen with orthographic camera; **top HUD bar** (`AST-UI-019`, 160 px tall logical, 9-sliced) contains: left = Back/Pause icon button + room title + goal chips; centre = Time state badge (`AST-OBJ-016` 96 px + live `PAST`/`FUTURE`/`SEAM` label and 0.15 s seam bar when relevant); right = Echo Blossom counter (if room has one), save chip ("Saved" or "Progress saved"), Hint icon button, Undo icon button, Rhythm Lanes toggle icon button (shows on/off), Pause icon button. **Bottom-centre Sync Lanes** (`AST-UI-020`, max 4 lanes, each 1024×72 logical, auto-shown when a Harmony link is active and Pendo is at a linked post; toggled with Tab/R3; hidden if no link active in room) with beat markers `AST-UI-021`, strike line, lane labels (`P1..P4`). **Bottom-left key prompt cluster** (`AST-UI-024` chips): contextual Nudge Left/Right, Time Lock, Jump; only actions available at current post; hidden when no post in range (movement hint only in first tutorial). **World-anchored labels**: outcome labels near bob, rescue ring, door/exit prompts, Kicker arrow labels (all live TMP text, 24 px). **Tutorial coach** bottom-centre above lanes (`AST-UI-025` hand/arrow + `AST-UI-017-E3` card, skippable). **Toasts** top-right under HUD (`AST-UI-018`). **Rewind overlay** full-screen during `STATE-REWINDING` (`ANM-UI-053..055`). |
| Elements | `AST-UI-019`, `AST-OBJ-016`, `AST-UI-020/021/024/017/018/025/029/012`, icons `AST-UI-032/034/035/037/038/039/040/046/058`, all `AST-OBJ-*`, `AST-CHAR-*`, `AST-ENV-*`. |
| States | Playing; Paused; Hint; Story; Rewinding; Complete; Lane hidden/visible/match/SYNC; state badge PAST/FUTURE/SEAM/PINNED; post idle/ready/pinned; outcome labels; hint offer chip (once after 3 rewinds, auto-fades 6 s); save chip "Saving…"/"Saved"/"Save failed" (toast); tutorial step active/complete. |
| Actions | Move/Jump/Nudge L/R/Time Lock/Undo/Reset(hold)/Hint/Lanes toggle/Pause per `mechanics.md` §2; `Y`/Undo rewinds last command; `H`/D-pad Up opens Hint; `Tab`/R3 toggles lanes; `Esc`/Menu opens Pause; button focus via keyboard/gamepad when using HUD buttons (mouse click or focus with stick + A). |
| Animations in / out | HUD in via `ANM-UI-001`; lanes `ANM-UI-029/030`; markers `ANM-UI-025/026/027/028`; badge `ANM-UI-040/041`; outcome ripples `ANM-GP-003..006`; pendulum swing `ANM-GP-001`; mechanism timelines `ANM-GP-008..012`; seam `ANM-OBJ-013`; rewind `ANM-UI-053..055`; tutorial `ANM-UI-035..039`; hint highlight `ANM-UI-058`; from complete `ANM-UI-050..052`. |
| Sounds | Gameplay SFX `SFX-GP-*`, `SFX-CHAR-*`; region music stems `MUS-002..008`; optional metronome `SFX-GP-024` off by default (Settings › Captions/Audio extras: "Beat ticks" optional, default off); no purchase/ad sounds exist. |
| Back | Opens Pause (never instantly abandons). If Hint/Story/Confirm open, back closes top popup first. |
| Edge cases | Focus loss auto-pauses; rapid mashing cooldown; post overlap nearest-post rule; lane panel auto-hides under Hint/Story/Pause/Complete; save failure shows toast + error card, gameplay continues from memory; long labels ellipsize never overlap lanes; 21:9 HUD anchors to safe area; 150 % text HUD collapses secondary labels into icons + tooltips, lanes move to bottom with scroll-safe height; tutorial skipped → prompts hidden, hint still available; if room has no lanes (e.g., drive-drum rooms), lane panel stays hidden. |
| Accessibility | Every control remappable; Sync Lanes always visual with shape labels; state badge colour + shape + word; non-colour amplitude k chip; captions for state/mechanism/rescue/cue sounds; reduced motion replaces swirls/slow-mo/hand bounce with fades/static; high contrast simplifies backgrounds at 35 % dim and strengthens outlines; 0.75× speed available; tutorial variants; screen-reader announcements for room goal, state changes, pulses, mechanism steps, rescue, hint offer, save. |
| Analytics / data | N/A — no analytics. Local: domain state/snapshot, checkpoint save, session flags (no per-input logging). |

### `SCR-PAUSE-01` — Pause

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-PAUSE-01`; stop and resume safely; access Hint, Reset, Settings, Controls, guidance replay, Atlas/quit. |
| Requirement IDs | `REQ-017`, `REQ-026`, `REQ-033` |
| Preconditions | Gameplay `STATE-PLAYING` or auto-pause on focus loss. |
| Layout | World dimmed/desaturated behind; E2 panel centred-left 560×720: title "Paused" + room name; buttons stacked (96/84 px): **Resume** (primary, focused), Hint, Reset room (secondary; opens Confirm), Settings, Controls, Replay guidance (only if tutorial prompts exist; off in non-tutorial rooms hidden), Return to Atlas (opens Confirm; copy "Return to the Atlas? This room's last lantern checkpoint is saved."), Quit to Desktop (opens Confirm); right side of panel shows a compact room recap card (goal, required icons, `Echo Blossom 0/1`, "Autosaved at lantern") and control legend (keyboard/gamepad chips). |
| Elements | `AST-UI-017-E2`, `AST-UI-010/011/016`, `AST-UI-024`, `AST-UI-042`, icons `AST-UI-030/032/034/035/036/037/038/039/040/041`, live text. |
| States | Default; focus-loss auto-pause (same layout, Resume focused, small chip "Paused when the window lost focus"); save-writing (brief "Saving checkpoint…" disabled nothing); Reset unavailable? never unavailable in playing (complete overlay prevents pause); guidance option visible only when tutorial prompts exist. |
| Actions | Resume → `SCR-PLAY-01`; Hint → `SCR-HINT-01` (returns to Pause); Reset → `SCR-CONFIRM-01` → Reset room; Settings → `SCR-SETTINGS-01`; Controls → `SCR-CONTROLS-01`; Replay guidance toggles flag and shows toast "Guidance will replay in the next room" (or replays current room's prompts after resume without resetting? Choose: replays current room's tutorial steps from step 1 on resume; non-destructive); Return to Atlas → Confirm → suspend-save + `SCR-MAP-01`; Quit → Confirm → suspend-save + quit. |
| Animations in / out | `ANM-UI-060` in (200 ms), `ANM-UI-061` out (180 ms); buttons `ANM-UI-007..016`; Confirm `ANM-UI-003/004`. |
| Sounds | `MUS-*` low-pass/duck; `SFX-GP-027` in, `SFX-GP-028` out, `SFX-UI-002`, `SFX-UI-008`. |
| Back | Resume to `SCR-PLAY-01`; if a Confirm popup is open, Back closes popup first. |
| Edge cases | Focus loss while already paused does nothing; rapid Esc toggles debounced 300 ms; opening Pause during seam/turnaround freezes exact phase; Quit/Return uses suspend snapshot; if save write fails, Confirm action shows `SCR-ERROR-01` and stays in Pause; 150 % text panel scrolls; 16:10 fits by reducing gap; no click-through to hidden HUD. |
| Accessibility | Focus starts on Resume; linear top→bottom order, recap card not in tab order; shortcut hints in labels ("Hint (H)"); all controls reachable by keyboard/gamepad; icons labelled; reduced motion removes desaturation/blur (plain dim); screen-reader announces "Paused, room [name]". |
| Analytics / data | N/A — no analytics. Local: writes suspend snapshot + checkpoint on pause/quit; settings if changed via sub-screens. |

### `SCR-SETTINGS-01` — Settings

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-SETTINGS-01`; central place for audio, display, accessibility, language and notices; changes apply and save immediately. |
| Requirement IDs | `REQ-018`, `REQ-022`, `REQ-033` |
| Preconditions | Opened from Menu or Pause. |
| Layout | Full-screen overlay with top title "Settings" + Back; left vertical tabs (`AST-UI-015`) **Audio**, **Display**, **Accessibility**, **Language**; content panel E2 (x≈420, width 1320, scrollable) with rows (label left, control right, helper text below): **Audio** — Master, Music, SFX, UI, Characters sliders (0–100 %, step 5; defaults 80/70/80/65/75), Beat ticks toggle (default off, optional metronome); **Display** — Display Mode (Fullscreen / Borderless Window / Windowed), Resolution (supported list; native in fullscreen/borderless, selectable render resolution in windowed), VSync toggle (default on), Brightness slider (80–120 %, default 100); **Accessibility** — Reduced Motion, High Contrast, Text Size (Standard 100 % / Large 150 %), Game Speed (1.0× / 0.75×), Colourblind Palette (Default / Colourblind-safe), Captions (On default / Off), Haptics (enabled when gamepad connected; default On), Screen-reader announcements (default On when OS bridge available), Reset accessibility defaults button; **Language** — English (launch only) with note "More languages may be added after launch" (no greyed-out future entries). Bottom: "Controls…" secondary button, "Legal & Notices" link. |
| Elements | `AST-UI-015`, `AST-UI-014` slider parts, `AST-UI-013` toggles, `AST-UI-011` secondary button, `AST-UI-017-E2`, icons `AST-UI-033/044/045/046/047/048/049/054/053/055/059/060`, live labels/values. |
| States | Tab selected; slider dragging/focused/disabled; toggle on/off/disabled; display mode changes; gamepad haptics row disabled with note "Connect a controller to use haptics"; settings changed (save chip "Saved"); reset confirm if used. |
| Actions | Adjust any control → applies immediately (`SFX-UI-004/005/006`, `ANM-UI-017/020`), saves settings; `Controls…` → `SCR-CONTROLS-01`; `Legal & Notices` → `SCR-NOTICE-01`; Back → opener. Display mode change applies over 300 ms; if resolution unsupported, falls back to previous and shows inline error. |
| Animations in / out | `ANM-UI-001/002` (overlay), tabs `ANM-UI-019`, toggles `ANM-UI-017`, slider `ANM-UI-020`, focus `ANM-UI-009/047`, toast `ANM-UI-005/006`. |
| Sounds | `MUS-001` low-pass when open; `SFX-UI-001/002/004/005/006/007/021`. Audio slider changes preview via its own tick sound. |
| Back | Returns to opener (Pause if opened there); unsaved changes: none — settings save immediately. |
| Edge cases | Text Size Large reflows rows (controls wrap below label); 150 % + 1280×800 requires scroll; Game Speed change while Pause open applies on resume; display resolution change during active fullscreen may briefly blank (OS-level); gamepad disconnect flips haptics row to disabled without resetting saved value; rapid toggle clicks debounced per control; settings save failure shows toast + `SCR-ERROR-01` on close. |
| Accessibility | Tabs and rows fully keyboard/gamepad navigable; focus order tabs→content rows→footer; sliders adjustable by arrows/stick in 5 % steps; all toggles have state in label ("Reduced Motion: Off"); 150 % supported; high contrast applies immediately; screen-reader reads labels/values/help. |
| Analytics / data | N/A — no analytics. Local: settings written immediately, atomic save. |

### `SCR-CONTROLS-01` — Controls & Remapping

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-CONTROLS-01`; show and rebind keyboard and gamepad controls; reset defaults. |
| Requirement IDs | `REQ-001`, `REQ-018`, `REQ-022`, `REQ-033` |
| Preconditions | From Settings or Pause. |
| Layout | Full-screen overlay; title "Controls"; two columns: **Keyboard & Mouse** and **Gamepad** binding lists (action icon + name + primary binding chip + secondary binding chip if any); actions: Move Left, Move Right, Jump, Nudge Left, Nudge Right, Time Lock, Undo, Reset (hold), Hint, Rhythm Lanes, Pause, Confirm/Interact, Back; each row clickable/A to rebind (press any key/button; Esc cancels); conflict detection prompts "Swap binding with [action]?" or refuses with inline note; bottom: `Reset to Defaults` secondary, `Back` button; foot note "Mouse: menus only; gameplay is keyboard or gamepad."; small diagram of Tempo Post prompt chips. |
| Elements | `AST-UI-017-E2`, `AST-UI-011`, `AST-UI-024`, icons `AST-UI-038/039/040/037/035/036/034/046/032/053/054/055`, live labels. |
| States | Default; listening for input (row highlighted, "Press a key…"); conflict warning inline; rebound success toast; reset defaults success; gamepad disconnected → gamepad column greyed with note, bindings preserved. |
| Actions | Select row → listen; capture binding → validate not reserved (e.g., Alt+F4/Esc reserved for cancel; Esc cannot be bound to gameplay action? Allow gamepad B? Keep `Esc`/Menu always Pause and not rebindable; confirm/cancel UI keys not rebindable; gameplay intents rebindable); conflict → swap or cancel; `Reset to Defaults` → immediate reset with toast (no confirm needed; non-destructive to progress); Back → opener. |
| Animations in / out | `ANM-UI-001/002`, focus `ANM-UI-047`, button states, toast `ANM-UI-005/006`. |
| Sounds | `SFX-UI-002/008/012/021`. |
| Back | If listening, cancels listening; otherwise returns to opener. |
| Edge cases | Duplicate binding → conflict swap prompt; binding a key already reserved → refusal message; removing a binding allowed only if alternate device binding exists or reset offered (keep at least one binding per action for keyboard and one for gamepad where applicable); controller unplug during listen cancels; rapid rebind spam debounced; unknown gamepad not supported? Input System handles generic gamepads; show detected device name? Avoid vendor names; "Gamepad connected". |
| Accessibility | Full keyboard/gamepad operation; rows labelled with action + current binding; listening state announced; no timing pressure in capture (timeout none; Esc cancels); 150 % scrolls; high contrast. |
| Analytics / data | N/A — no analytics. Local: bindings saved to settings; defaults stored in code/data. |

### `SCR-HINT-01` — Hint Overlay

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-HINT-01`; free, unlimited, tiered hint for the current step; freezes simulation; highlights target. |
| Requirement IDs | `REQ-011`, `REQ-017`, `REQ-029` |
| Preconditions | In `SCR-PLAY-01` or `SCR-PAUSE-01`. |
| Layout | World dimmed 35 % behind; E2 panel right side (560×520): header "Hint" + tier pips (3 dots, current highlighted) + close button; body card with tier label (`INSIGHT`, `NEXT STEP`, `EXACT STEP`) and hint text (live TMP 24 px), optional small diagram/icon chip (`AST-UI-024`) for keys/post; footer buttons: `Show next hint` (primary, hidden at Tier 3), `Close` (secondary); small caption "Hints are always free. No penalties." If no hints authored for state → text "Try Reset from Pause if the room looks different from the start." |
| Elements | `AST-UI-017-E2`, `AST-UI-011/010`, `AST-UI-024`, `AST-VFX-013` highlight in world, live text. |
| States | Tier 1, Tier 2, Tier 3; opened from Playing (simulation frozen, highlight pulses) vs from Pause (same); no-hint fallback; hint offer came from 3-rewind chip (same screen). |
| Actions | `Show next hint` cycles tier (`SFX-GP-026`, `ANM-UI-059`, highlight updates); `Close`/Back resumes exact prior state; any gamepad buttons guide focus; no purchase/ads exist. |
| Animations in / out | Popup `ANM-UI-003/004`; card slide `ANM-UI-059`; highlight `ANM-UI-058`, world shimmer `ANM-VFX-012`; focus ring. |
| Sounds | Music ducks; `SFX-GP-026` reveal, `SFX-UI-009` close. |
| Back | Close → exact prior state (`PLAYING` or `PAUSED`). |
| Edge cases | Rapid tier clicks debounced 300 ms; Tier 3 hides Next; hint state advances with room progress (if player solves part, next hint reflects current state via hint service); stale hint cannot occur because hints come from validated solution; 150 % text panel scrolls; 21:9 panel anchored to right safe area; screen reader reads tier label and hint text on open/change. |
| Accessibility | Text readable at 150 %, icons mirrored with text; simulation frozen so no timing pressure; highlight uses outline + arrow + glow, not colour only; reduced motion static highlight; no audio required. |
| Analytics / data | N/A — no analytics. Local: hint tier used in session (not saved as penalty; no score); no state change to progress. |

### `SCR-STORY-01` — Story Beat

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-STORY-01`; deliver a max-2-line story beat with portrait and speaker name; skippable, replayable from Echo Shelf. |
| Requirement IDs | `REQ-015`, `REQ-017`, `REQ-022` |
| Preconditions | Beat not currently playing; triggered at room exit, Echo Shelf replay, or ending. |
| Layout | Bottom overlay (`AST-UI-026-LEFT/RIGHT/NARRATION`, width min(1500, 86 % of screen), height 320, bottom margin 48 px) over dimmed/blurred world (or Echo Shelf backdrop); portrait bust in 256 px socket (left or right per speaker), speaker nameplate live TMP 26 px, two lines live TMP 26 px/36 line height, type-on 24 chars/s; top-right buttons: `Skip` (secondary, always visible) + `Auto` not needed; bottom-right `Next` / `Done` indicator; a small "1 of 2" or "1 of 1" line indicator is unnecessary because both lines show together? Spec says beat has two short lines; we can display both lines simultaneously, each line speaker-tagged if two speakers (e.g., Pendo line1, Tock line2) so no advancing needed except Skip/Continue. That simplifies: portrait shows first speaker then second speaker as lines reveal? Let's display two lines with speaker chips (`Pendo`) and portraits of both if two speakers? Layout: left portrait socket shows speaker of line 1; line 2 prefixed with speaker name in bold; for two-speaker beats, a small second portrait circle 96 px beside line 2. Simpler and clearer: both lines reveal sequentially with type-on; Skip available; press Advance completes first line, second press completes/closes. We'll document sequential reveal. |
| Elements | `AST-UI-026`, `AST-CHAR-001..004` portraits, `ANM-CHAR-012..020` idle portraits, `AST-UI-011`, `AST-UI-024` skip chip, live text. |
| States | Line 1 typing; line 1 complete; line 2 typing; line 2 complete; skipped (advance immediately); first-time vs replay (no "NEW" chip on replay); ending variant uses narration frame + Morrow soft portrait; skippable during entire beat with hold-to-skip. |
| Actions | Advance (`Space/Enter/A/click`): complete type-on then move to line 2/close; `Skip` button or hold `Space/A` 0.4 s: close beat immediately, mark skipped; close → destination passed by caller (Complete→next/Atlas/Chapter, Echo→Echo, ending→credits). |
| Animations in / out | `ANM-UI-043` in 300 ms; `ANM-UI-044` out 220 ms; `ANM-UI-045` line advance 120 ms; portraits `ANM-CHAR-012..020`; type-on is text reveal, not an animated sprite. |
| Sounds | Small character chirp `SFX-CHAR-010/012/014/015` under text; `SFX-UI-022` advance; `SFX-UI-023` close; music ducks −6 dB. |
| Back | Esc/B = Skip (closes beat, same as Skip); never blocks progress. |
| Edge cases | Rapid advance debounced 150 ms per line (but always responsive); hold skip triggers at 0.4 s; app focus loss pauses type-on; 150 % text grows card height (max 420 px) and wraps; 21:9 card centered max 1500 px; subtitles always on (this is the text itself); no audio required; beats without portrait use narrations; replay from Echo uses same overlay over Echo backdrop; story never opens during gameplay input. |
| Accessibility | Text is the content (fully readable, no audio dependency); portraits labelled with speaker; type-on can be completed instantly by Advance; screen-reader reads full beat as a live region in order; skip button reachable first in focus? Focus starts on Skip? Better focus on overlay, Advance via A; Skip accessible via shoulder? Let's say `Skip` is focusable with right/D-pad and has keyboard shortcut hold; screen-reader announce beat text and "Skip story beat" button. Reduced motion: no slide, fade 150 ms, instant text with option (type-on disabled under reduced motion? make type-on instant under reduced motion). High contrast supported. |
| Analytics / data | N/A — no analytics. Local: `beat_seen[STB]`, `beat_skipped[STB]` saved; Echo Shelf updated. |

### `SCR-COMPLETE-01` — Room Complete / Afterglow

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-COMPLETE-01`; close the room loop with a clear payoff, honest summary and clean stopping point. |
| Requirement IDs | `REQ-010`, `REQ-016`, `REQ-017`, `REQ-029` |
| Preconditions | Room `Complete` latched; save committed. |
| Layout | Playfield visible behind payoff (`ANM-UI-050..051`); E2 panel center-right or centre 880×640 after payoff: top seal `AST-UI-027-ROOM_COMPLETE` (presses at 200 ms), title "Room Restored" + room name; summary rows with icons: `Goal complete`, `Rescued: Frost Finch` (if any), `Echo Blossom 0/1` or `1/1` (if room has one; updates from collected flag), `Checkpoint saved`; small line "No rush — continue when you're ready."; buttons appear at 2000 ms: **Continue** (primary, focused) → plays exit story beat then routes to next room/Atlas/Chapter overlay; **Replay Room** (secondary) → resets room (progress already safe); **Atlas** (secondary) → Map. Skip button? Hold skip only fast-forwards payoff to buttons at 800 ms? Pressing Continue button only appears at 2000 ms; allow `Space/Enter/A` at any time after 600 ms to fast-forward to final panel (doesn't skip save or summary). |
| Elements | `AST-UI-027-ROOM_COMPLETE`, `AST-UI-017-E2`, `AST-UI-010/011`, `AST-UI-018` (saved toast), icons `AST-UI-030/031/041/042/052`, `AST-VFX-005` confetti, `AST-CHAR-008`, live text. |
| States | Payoff playing (0–2 s); summary ready; Echo Blossom collected vs missed (0/1); no-blossom room hides row; room 8 of chapter routes to story → Chapter overlay; ending room routes to ending sequence (`DM-020`) instead of normal Complete? For LVL-04-08, Complete triggers ending sequence first then STB-032; in that case Complete panel is skipped or shown after? Design: finale Complete latches → `ANM-GP-018` ending dawn sequence + STB-032 + `REST-07`, then normal Afterglow-like summary with "The New Measure begins" and Continue→Credits; reuse component with `FULL_RESTORE` seal. Document in edge cases. |
| Actions | Continue → story overlay (`SCR-STORY-01`) → next room (`SCR-LOAD-01`) or `SCR-MAP-01` or `SCR-CHAPTER-01`; Replay Room → `SCR-LOAD-01` same room; Atlas → `SCR-MAP-01`; `Space/Enter` after 0.6 s fast-forwards payoff. |
| Animations in / out | `ANM-UI-050` slow-mo start, `ANM-VFX-007` quiet dip (audio/visual), `ANM-UI-051` ribbons/confetti, `ANM-UI-031` seal press, `ANM-CHAR-008`, `ANM-UI-052` buttons rise, `ANM-UI-001/002` transitions. |
| Sounds | Quiet dip 200 ms → `SFX-GP-023` + `MUS-010` (or region outro rules in `animation-audio.md` §6); `SFX-UI-010/002`; saved toast `SFX-UI-020`. |
| Back | No back/escape exit until after story beat or summary; Esc does nothing on Complete panel; buttons only. |
| Edge cases | Echo Blossom collected then Undo? Complete latches and commits collected flag only; no Undo after Complete. If final room, first-time ending plays once; replaying finale skips ending sequence after first time (still plays short `REST-07` card and credits option); save failure before Complete panel shows `SCR-ERROR-01` on top with Retry/Continue without saving (but blocks Continue until resolved or acknowledged); no room score/stars/time shown; 150 % text panel scrolls; 21:9 centered. |
| Accessibility | Reduced motion: no slow-mo/confetti/pull-back; static seal card with summary; Continue focused first; screen-reader announces title, summary, "Continue" button; all info text; 3–6 s afterglow never forced (Continue available and waits forever); no sound required. |
| Analytics / data | N/A — no analytics. Local: commits room complete, blossoms, rescues, beat_seen routing, `REST-*` flags; writes save immediately; updates Atlas. |

### `SCR-CHAPTER-01` — Chapter Restoration

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-CHAPTER-01`; celebrate a region restoration milestone with visible world change and a clean chapter stop. |
| Requirement IDs | `REQ-014`, `REQ-015`, `REQ-016`, `REQ-017` |
| Preconditions | Milestone trigger (`REST-01..07`) after the relevant room's Complete + story beat. |
| Layout | Full-screen overlay: deep teal curtain (`ANM-UI-048` 800 ms) → restored region diorama (RESTORED layers of the region, 1920×1080) with E2 banner bottom-centre containing `AST-UI-023-*` region frame, `AST-UI-027-CHAPTER_RESTORE` seal, title "Chapter Restored" (or region name for in-chapter rests) and 2 lines from `REST-01..07` (live TMP, max 2 short lines); buttons appear at end of reveal (≥ 2400 ms or immediately on Skip): **Continue** (primary) and **Skip** (shown throughout; becomes Continue after skip). |
| Elements | `AST-ENV-201/202`, region `AST-ENV-*` RESTORED layers, `AST-UI-027-CHAPTER_RESTORE`, `AST-UI-023-*`, `AST-UI-010/011`, `AST-VFX-006` halo, `AST-VFX-015/016`, live text. |
| States | Curtain; reveal animation (2.4 s); skipped (instant final card); chapter endpoint (this overlay appears after any `REST-01..07` milestone, including mid-chapter milestones `REST-02` after `LVL-02-04` and `REST-06` after `LVL-04-04`; its Continue button reads "Continue to [next room]" mid-chapter and at chapter end routes to the next chapter or Atlas). Chapter-end variants: after LVL-01-08, 02-08, 03-08 → Continue to next chapter (Load next `the next chapter's first room or Atlas`); after LVL-04-04 mid-chapter → Continue to `LVL-04-05`; after LVL-04-08 ending handled separately with MAP/FULL seal + Credits. `REST-02` after LVL-02-04 triggers a shorter 3 s version ("Forest Restored") with Continue to next room. |
| Actions | Skip (or Esc) → jump to final static card (including when reveal still playing); Continue → next destination (next room `SCR-LOAD-01`, `SCR-MAP-01`, or `SCR-CREDITS-01` for ending); buttons wait indefinitely (clean stop). |
| Animations in / out | `ANM-UI-048` curtain, `ANM-UI-049` reveal, `ANM-UI-031` seal press, `ANM-VFX-006` halo, `ANM-UI-001/002`; reduced-motion replaces with static final-state card fade 300 ms (no curtain/halo/particles). |
| Sounds | Quiet dip 200 ms → `MUS-009` (24 s or cut at 12 s on skip) + `SFX-UI-018` chapter stamp; Continue `SFX-UI-010`; end crossfade to next music. |
| Back | Esc skips reveal to final card; Esc again = Continue; never loses progress. |
| Edge cases | If the milestone's room is replayed later, overlay does not replay (`rest_seen` flag); if story beat was skipped, restoration still plays (world change independent); 150 % text card grows upward; 21:9 shows extra restored landscape; skip is always visible; no autoplay beyond final card. |
| Accessibility | Text captions carry the restoration meaning; reduced motion static before/after illustration; no audio required; Skip/Continue keyboard/gamepad focusable; screen-reader announces region restored + lines; no flashing (halo ≤ 1 flash/s). |
| Analytics / data | N/A — no analytics. Local: sets `rest_seen[REST-xx]`, updates Atlas/map restoration. |

### `SCR-ECHO-01` — Echo Shelf

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-ECHO-01`; show collection progress, read Memory Vignettes, replay seen story beats, view epilogue. |
| Requirement IDs | `REQ-014`, `REQ-015`, `REQ-017` |
| Preconditions | `LVL-01-01` complete (otherwise entry disabled with tooltip from Menu/Atlas). |
| Layout | Full-screen overlay over dimmed diorama; top bar title "Echo Shelf", total `x/12` Blossoms, Back; left/top tabs `Moments`, `Vignettes`, `Epilogue` (`AST-UI-015`); Moments tab: 4 chapter groups, each with a region banner frame `AST-UI-023-*`, 3 Echo Blossom card slots (`AST-UI-028-BACK` locked / `FACE_BLOSSOM` unlocked, showing room source `LVL-*` and `Collected` check) + 1 wide `Memory Vignette` card (`FACE_VIGNETTE` if unlocked, else BACK with condition "Collect 3 blossoms in this chapter") + `Replay key beat` button for seen beats; Vignettes tab: list/grid of 5 vignette cards (`VIG-01..05`) with lock conditions; selecting unlocked opens detail overlay with illustration window + 2 lines + `Replay chapter beat`; Epilogue tab: `VIG-05` card with condition "All 12 blossoms + finish the story"; shows `Ending seen` check. Detail side panel 520 px shows selected card title, status, unlock condition, and action button. |
| Elements | `AST-UI-017-E2`, `AST-UI-015`, `AST-UI-028-*`, `AST-UI-042`, `AST-UI-011/010`, icons `AST-UI-042/043/035/041`, `AST-CHAR-008` wisp, `AST-VFX-015`, live text. |
| States | Tabs; card locked (shows condition; never teases unreleased/promised content beyond authored); unlocked/new; selected; replaying; all complete `12/12` + epilogue unlocked; pre-ending epilogue locked; chapter 3/3 vignette unlocked. |
| Actions | Tab switch (`SFX-UI-007`, `ANM-UI-019`); select card (`ANM-UI-021`, `SFX-UI-001`); open face flip (`ANM-UI-032/033`, `SFX-UI-017/016`); replay beat → `SCR-STORY-01` then return to Echo; Back → opener. |
| Animations in / out | `ANM-UI-001/002`; card flip `ANM-UI-032/033`; tab `ANM-UI-019`; optional halo `ANM-VFX-006` static-ish for epic; focus ring. |
| Sounds | `MUS-012` calm; `SFX-UI-016/017/007/001/003`. |
| Back | Returns to opener (Menu or Atlas); if detail overlay open, closes it first. |
| Edge cases | Locked cards never show "last chance"/FOMO copy; all 12 collected before ending → epilogue shows "Finish the story to unlock"; ending done with <12 → shows remaining count per chapter; story beat replay skips unlocking animations; 150 % text scrolls grid/detail; 21:9 grid gains columns, max card width fixed; no network. |
| Accessibility | Cards labelled "Echo Blossom 4 of 12 — collected in The Listening Glade" or "Locked — collect 3 blossoms in The Forgotten Forest"; focus order tabs→grid→detail→actions; card flip instant with reduced motion; high contrast faces/text; all info textual. |
| Analytics / data | N/A — no analytics. Local: reads `blossom_collected`, `beat_seen`, `vignette_unlocked`, `ending_seen`; no writes except `vignette_seen` (first-open halo flag). |

### `SCR-CREDITS-01` — Credits

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-CREDITS-01`; acknowledge team roles, fonts, tools, licences and notices; return to menu/ending. |
| Requirement IDs | `REQ-017`, `REQ-032` |
| Preconditions | From Menu, ending, or Chapter final card. |
| Layout | Full-screen scrolled list on deep teal with a static gear border (ambient `ANM-UI-069` only when reduced motion is off); sections: title "Pendulum Rescue — The Clock That Forgot Time"; role lines from localization keys `credits.<role>` for Game Design, Engineering, Art, Audio, QA, Localization, Special Thanks (real names supplied at production; none invented here); Fonts: Fraunces (SIL OFL 1.1, Undercase Type / Google Fonts), Atkinson Hyperlegible (SIL OFL 1.1, Braille Institute); Engine: Unity (Unity Companion License; logo use per current Unity brand guidelines — verify before release); tools; thanks; legal line. Back button top-right; scroll via wheel/right stick/arrow keys at 40 px/s; hold confirm fast-forwards 4×. |
| Elements | `AST-UI-017-E1` scroll frame; `AST-UI-002` emblem; `AST-UI-011` Back; icons `AST-UI-050/051/053`, live text. |
| States | Scrolling; end reached (stops at bottom with Back focused; no loop); skipped/closed. |
| Actions | Scroll (wheel/stick/arrows); Fast-forward while holding confirm (4×); Back/Esc at any time → return to opener (Menu or Chapter overlay → Menu). |
| Animations in / out | `ANM-UI-063` scroll; `ANM-UI-001/002`. |
| Sounds | `MUS-011` ending version or `MUS-012` when opened from menu; `SFX-UI-019` subtle tick; `SFX-UI-003` back. |
| Back | Closes credits to opener; Esc works immediately; no forced watch. |
| Edge cases | Credits skipped entirely by Back at any time; 150 % text lines wrap and scroll length extends; 21:9 column max width 1100 px centered; no external links; names empty impossible at release (validation `TC-REL-001`). |
| Accessibility | Keyboard/gamepad scroll; Back always available; text readable at 150 %; reduced motion no background gears; no audio dependency; screen-reader reads credits in column order. |
| Analytics / data | N/A — no analytics. Local: none. |

### `SCR-CONFIRM-01` — Confirmation Dialog

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-CONFIRM-01`; confirm destructive or meaningful actions and return the result. |
| Requirement IDs | `REQ-017`, `REQ-026`, `REQ-033` |
| Preconditions | Invoked by Menu (`Start fresh`, `Quit`), Pause (`Reset room`, `Return to Atlas`, `Quit to desktop`), Settings (`Reset accessibility defaults` if used). |
| Layout | Centre E2 popup 760×420 over dimmed parent: title 34 px, body text 22 px explaining exact consequence (e.g., "Reset this room to its entrance? Completed rooms and collected Echo Blossoms from other rooms stay safe."), two buttons: `Cancel` (secondary, focused by default for destructive) and `Confirm` (primary; label action-specific: "Reset Room", "Start Fresh", "Return to Atlas", "Quit Game"). For non-destructive confirms (e.g., Reset room?) all confirmable actions here are meaningful; Cancel default for Start Fresh/Reset; for Quit/Return to Atlas Cancel also default (safer). |
| Elements | `AST-UI-017-E2`, `AST-UI-011`, `AST-UI-010`, icons `AST-UI-050/052/057`, live text. |
| States | Open; confirming (300 ms disabled to prevent double activation, then returns result); cancelled (closes). |
| Actions | Confirm → invoke caller's action once; Cancel/Back → close with no change. Focus trap within dialog; left/right or up/down switches buttons; Enter/A activates. |
| Animations in / out | `ANM-UI-003/004`; button states; focus ring. |
| Sounds | `SFX-UI-008/009`, `SFX-UI-002/010/011`. |
| Back | Cancel. |
| Edge cases | Rapid double-confirm debounced 300 ms and idempotent caller; app focus loss keeps dialog open; 150 % text grows body and buttons wrap vertically; no click-through behind modal backdrop; if called while another popup open (should not happen), stack max 1 confirm. |
| Accessibility | Focus starts on Cancel; role=alertdialog; title/body announced; button labels action-specific; keyboard/gamepad/trap; high contrast. |
| Analytics / data | N/A — no analytics. Local: none (caller performs action). |

### `SCR-ERROR-01` — Save / Load Recovery

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-ERROR-01`; plain-language recovery for save write failures, corrupted save, or room load failure; no raw error codes. |
| Requirement IDs | `REQ-026`, `REQ-017`, `REQ-034` |
| Preconditions | Raised by save layer or loader; can overlay Boot, Pause, Complete, or Loading. |
| Layout | Centre E2 popup 800×460: warning icon `AST-UI-057` (soft, not red alarm), title per case, body plain language + what is safe, primary recovery action, secondary safe action; small "Details are written to a local diagnostic file without personal data" line (debug builds only? don't mention file to players; instead "Nothing personal is collected."). Cases: (a) Save write failed — "We couldn't save just now. Your place in this room is still in memory. Check that the drive has free space, then try again." Buttons: `Try Again` (primary), `Continue Without Saving` (secondary; returns to Pause so player can free space; progress in memory stays); (b) Corrupt primary save at Boot — "We couldn't read your latest save. We found a backup and restored it. You can continue from there." Buttons: `Continue with Backup` (primary), `Start Fresh` (secondary → nested confirm); (c) No backup / unreadable — "We couldn't read your save and no backup was found. You can start a new journey." `Start New Journey` (primary), `Quit` (secondary); (d) Room load failed — "This room couldn't be opened. Your completed rooms are safe." `Return to Atlas` (primary), `Quit` (secondary). |
| Elements | `AST-UI-017-E2`, `AST-UI-010/011`, `AST-UI-057`, `AST-UI-018-WARNING` styling, live text. |
| States | Write failure overlay (return to caller); Boot recovery; load failure; action pending (300 ms debounce); resolved. |
| Actions | Per case as above; `Try Again` retries atomic write up to 3 times (then leaves only secondary); Return to Atlas/Quit routes normally. |
| Animations in / out | `ANM-UI-003/004`; soft warning wiggle none (no shake for errors); button states. |
| Sounds | `SFX-UI-012` soft error on open; `SFX-UI-010` on retry; music ducks/mutes on Boot error. |
| Back | Same as secondary safe action (never force data loss); on write failure Back returns to Pause (continue without saving). |
| Edge cases | Repeated failure does not loop aggressively (manual Retry only); raw error/exception logged only to local diagnostic in non-release builds (sanitized; no paths/PII); no PII in error text; disk full/permission denied/removed drive covered by same UI; corrupted backup → bootstrap recovery path; 150 % text scrolls body; 21:9 centered. |
| Accessibility | Focus on primary recovery action; readable plain language; icon + title; screen-reader alertdialog; high contrast; no sound reliance; no time pressure. |
| Analytics / data | N/A — no telemetry. Local: sanitized error category enum and timestamp in a local diagnostic log (no PII, no full paths) only when diagnostics enabled in developer builds; player text never includes raw codes. |

### `SCR-NOTICE-01` — Legal & Notices

| Field | Content |
|---|---|
| Screen ID / purpose | `SCR-NOTICE-01`; display privacy, licence, rating and support notices; informational only. |
| Requirement IDs | `REQ-032`, `REQ-034`, `REQ-017` |
| Preconditions | Opened from Settings or Credits. |
| Layout | Full-screen scroll panel (E1, width min(1200, 86 %)), title "Legal & Notices", Back; sections (live TMP text): Privacy summary ("Pendulum Rescue does not collect, transmit or share personal data. Progress and settings are stored only on this computer."); Data stored (local save fields, deletion by deleting save or in-game New Journey? No "delete save" screen; deletion via store/local file; mention Start Fresh overwrites); Age rating line (filled at submission); Licences list (Fraunces OFL 1.1, Atkinson Hyperlegible OFL 1.1, Unity engine notice, generated art/audio provenance/disclosure); Accessibility statement summary; Support ("For help, use the store page's support/community options; the game has no account system."); Copyright line. No external URL buttons to avoid unverified links; plain text. |
| Elements | `AST-UI-017-E1`, `AST-UI-011` Back, live text, scroll view. |
| States | Scrolled; content only (no editable fields); loaded from localization table (with English fallback). |
| Actions | Scroll; Back → opener. |
| Animations in / out | `ANM-UI-001/002`; focus ring on Back. |
| Sounds | `MUS-001`/`MUS-012` low-pass; `SFX-UI-003` back. |
| Back | Returns to Settings or Credits. |
| Edge cases | Text can be long; scrollbar always visible; 150 % scrolls; 21:9 max width center; no network calls; no external links; credits/legal names filled at production. |
| Accessibility | Scrollable by keyboard/gamepad; Back focused; screen-reader reads headings and paragraphs in order; high contrast; no motion. |
| Analytics / data | N/A — no analytics; no data writes. |

## 3. System UI rules

| Area | Rule |
|---|---|
| Main menu | Max 4 primary actions (`Continue/Play`, `Echo Shelf`, `Settings`, `Quit`); `Continue` largest; visible next-stop progress; settings in one place; first-launch overlay none (no ads/purchases/consent); all buttons show icons+labels. |
| Back / navigation | Back closes top popup first, then parent; in gameplay opens Pause; never instantly loses progress; every screen reachable and returnable; deep flows (Menu→Settings→Controls→back×2) preserve focus. |
| Rapid taps / debounce | 300 ms debounce on navigation/confirm/quit/reset/purchase-free actions; gameplay inputs handled by fixed-tick queue. |
| Lifecycle | Focus loss auto-pauses gameplay, freezes animations and ducks/mutes audio; resume only after acknowledgment; save on pause/quit/background; window resize/fullscreen reflow instant; in-flight card flips complete. |
| Popups | One modal layer at a time except Confirm over Pause/Settings; back closes top; focus trapped in modal; background not click-through; toasts never block input and auto-dismiss (3 s; hint offer 6 s); tooltips non-blocking. |
| Rate prompt | N/A — no in-game rate prompt. |
| Consent / privacy | N/A — no analytics/ads/consent switches; informational notice only. |
| Parent gate | N/A for v1.0 (no purchases/external links/online); required before adding such features later. |
| Offline / error | Friendly plain language, Retry + safe alternative; no raw codes; never blame player. |
| Loading | Show progress and static "Loading…" text; no fake delays; room load ≤ 2 s target. |

## 4. Visual identity and 2.5D look

Art identity and full 2.5D look values are owned by `art-assets.md` §1–§3 (five adjectives: **whimsical, tactile, brass-lit, storybook, hopeful**; six word-references; fixed top-left 45° key light; 3-layer sprites; bevel/extrusion tokens; soft drop shadows E0–E3; gradients; 4 px ink outline; perspective cues; 3 background layers + 1 foreground; reduced-motion/flat high-contrast fallback). Every UI panel, button, card, popup, icon and HUD element uses those tokens: **no flat unshaded final rectangles** outside high-contrast mode. UI elevation tokens are E0 (base, 0 px bevel/no shadow), E1 cards/panels (0/6/12 px 35 % shadow, 10 px bevel, 2 px edge), E2 popups (0/12/24 px 45 %, 12 px bevel, 2 px brass rim), E3 toasts/chips (0/16/32 px 50 %, 14 px bevel, 3 px rim). Typography and copy use live TMP text, never baked lettering except the brand emblem's non-text emblem and live-typeset title.

## 5. Colour tokens

| Token | Hex | Usage | Measured contrast / notes |
|---|---|---|---|
| `bg_deep` | `#071C24` | App backdrop, boot, deepest world shadow | Primary text `#F7EEDB` **15.17:1**; muted `#B9D3D4` **11.10:1**; brass `#D9A441` **7.78:1**; focus `#8BE9FF` **12.66:1** |
| `bg_mid` | `#0D2B34` | Menus/panels backdrop, atlas | Muted text **9.44:1** |
| `panel` | `#123B45` | E1/E2 surfaces, HUD bar, cards | Primary text **10.48:1**; muted **7.67:1**; brass **5.37:1**; focus **8.75:1**; error **5.33:1**; success **7.43:1**; warning **7.58:1** |
| `raised` | `#1B4C57` | Raised secondary buttons, active cards | Primary text **8.21:1**; muted **6.01:1**; brass highlight **6.02:1**; focus **6.85:1** |
| `border` | `#2F6A74` | Decorative separators/filigree only (never the only boundary of an essential control) | 2.86:1 on bg, 1.98:1 on panel — decorative only; essential rims use `primary`/`focus` (≥3:1) |
| `primary` | `#D9A441` | Primary buttons, brass rims, active accents | With ink text `#05151C`: **8.26:1**; on bg **7.78:1**; on panel **5.37:1** |
| `primary_hi` | `#F2C96B` | Hover/gradient top, selected rim, highlights | Ink text **11.80:1**; on raised **6.02:1** |
| `primary_pressed` | `#B8862F` | Primary button pressed body | Ink text ratio ≥ 5.4:1 (darkened body; verify with token checker) |
| `secondary` | `#55D6C2` | Future aqua, secondary highlights, success-adjacent accents | Ink text `#05151C` **10.42:1**; on bg **9.81:1**; on panel **6.78:1** |
| `secondary_glow` | `#9FF3E6` | Future glow, match state rim | Decorative glow / non-text highlight |
| `accent` | `#F5A65B` | Past amber, secondary warm accent | Ink text **9.28:1**; on bg **8.74:1**; on panel **6.04:1** |
| `violet` | `#B58CFF` | Echo Blossom, Morrow, echoes | On bg **6.80:1**; on panel **4.70:1** |
| `text_primary` | `#F7EEDB` | All primary text/icons on dark surfaces | 8.21–15.17:1 on all dark surfaces; ink text on light/brass surfaces **16.11:1** (cream) |
| `text_secondary` | `#B9D3D4` | Captions, helper text, disabled-free secondary info | 6.01–11.10:1 on dark surfaces |
| `ink` | `#05151C` | Text/icons on brass, amber, aqua, cream; outlines | On primary **8.26:1**, on secondary **10.42:1**, on accent **9.28:1**, on primary_hi **11.80:1** |
| `success` | `#6FE0A8` | Saved, complete checks, safe | On bg **10.75:1**; on panel **7.43:1** |
| `warning` | `#FFC266` | Soft warnings, hint-offer accents | On bg **10.96:1**; on panel **7.58:1** |
| `error` | `#FF8A8A` | Soft error rim/text (never harsh red, always with text/icon) | On bg **7.71:1**; on panel **5.33:1** |
| `disabled_fill` | `#6B858A` | Disabled button/toggle fills | 3.08:1 against panel — non-text boundary; disabled text uses next token |
| `disabled_text` | `#8AA4A8` | Disabled labels | On panel **4.58:1**; on bg **6.63:1**; on raised **3.59:1** (use ≥ 22 px bold or place on panel/bg) |
| `focus` | `#8BE9FF` | Focus ring/bracket, selection halo | On bg **12.66:1**; panel **8.75:1**; raised **6.85:1**; always paired with 1 px ink outer contour |
| `selected` | `#F2C96B` | Selected/active rim, current tab gem | Ink text on it **11.80:1** |
| `pressed` | `#B8862F` | Pressed brass body | Ink text ≥ 5.4:1 |
| Gameplay Past | `#F5A65B` + solid circle | Past-state badge and motifs | Always with live `PAST` label/caption and circle shape |
| Gameplay Future | `#55D6C2` + diamond | Future-state badge and motifs | Always with live `FUTURE` label/caption and diamond shape |
| Gameplay Rift | `#7B6F94` + torn-paper swirl | Static Rift hazard visual | Always paired with shape + caption/feedback; never colour-only |
| Colourblind-safe variant | Past `#E69F00`, Future `#56B4E9` | Settings › Accessibility › Colourblind Palette | Uses same shapes/labels; tested in protanopia/deuteranopia/tritanopia simulation |

All text/background pairs used in the UI must pass **≥ 4.5:1** normal text and **≥ 3:1** large text (≥ 24 px regular or ≥ 18.66 px bold) and essential non-text UI boundaries; measured values above are from the WCAG 2.x relative-luminance formula. Any new pair must be measured and added here. Reward-hit colours are owned by `reward-map.md`; they are never used as base text/background pairs.

## 6. Typography

| Role | Font family | Weight / size at 1920×1080 | Line height | Usage |
|---|---|---|---|---|
| Display / Title | **Fraunces** (`AST-FONT-001`, SIL OFL 1.1) | 700, 76 px; tracking +1 % | 88 px | Logo live title, chapter names, ending title |
| H1 Screen title | Fraunces | 600, 52 px | 62 px | Screen headings (Atlas, Settings, Echo Shelf) |
| H2 Section | Fraunces | 600, 36 px | 46 px | Region headers, tab section titles, story speaker nameplate optional |
| H3 Card title | Fraunces | 600, 28 px | 36 px | Room names, card titles, modal headings |
| Body Large | **Atkinson Hyperlegible** (`AST-FONT-002`, SIL OFL 1.1) | 400, 26 px | 36 px | Goal sentences, hint text, story lines |
| Body Medium (default) | Atkinson Hyperlegible | 400, 22 px | 32 px | General UI labels, descriptions, dialogue secondary, captions on buttons |
| Caption / helper | Atkinson Hyperlegible | 400, 20 px | 28 px | Helper text, timestamps-none, status chips, legal body |
| Button label | Atkinson Hyperlegible | 700, 24 px | 30 px | All button/chip labels |
| Number / counter | Atkinson Hyperlegible (tabular numbers) | 700, 26 px | 32 px | Blossom counts, pulse/pip counts, timer-free values |
| Fallback fonts | Display: Georgia, serif; Body: Arial, sans-serif (system fallback; verify glyph coverage) | — | — | Fallback if TMP font asset missing; not shipped as primary |

Rules: minimum body text **20 px** at 1080p (Steam Deck 1280×800 → ~13.3 px physical on 7-inch; verify in Deck test); Text Size Large multiplies by **1.5** (Body Medium 33 px, Caption 30 px, Button 36 px, H1 78 px; layouts scroll/reflow). No text baked into images; all strings use localization keys; numbers use invariant culture + localized grouping; no currencies/dates/times displayed except optional "last saved" none (avoid clock). Text expansion allowance ≥ 40 % for future languages (see `accessibility-localization.md`). English glyph coverage verified; if RTL language added later, mirror layouts and icons and use fonts with Arabic/Hebrew coverage (`accessibility-localization.md`). Buttons wrap to max 2 lines then grow vertically; never clip.

## 7. Layout and resolution

- **Reference resolution:** 1920×1080 landscape. `CanvasScaler`: Scale With Screen Size, reference 1920×1080, Match Width Or Height = 0.5; Canvas renders in Screen Space Overlay; `SafeAreaRoot` handles OS safe areas (windowed/borderless) via Screen.safeArea; minimum 32 px outer margin at 1080p, 48 px on menu primary panels.
- **Supported aspect ratios:** 16:9 (1920×1080), 16:10 (1920×1200), 21:9 (2560×1080), 3:2 (1620×1080; rare), 16:9 at 1280×720 and 2560×1440, Steam Deck 1280×800. 21:9 / 32:9: extra width shows more background; UI anchors to a centred 16:9-ish safe frame expanded to 21:9 max; 32:9 is clamped to 21:9 layout with pillarbox for UI only. 4:3 or portrait: not supported for gameplay; render with letterbox and show notice "Please use a 16:9 or wider display."
- **Grid/spacing:** 8 px base; tokens 4, 8, 12, 16, 24, 32, 48, 64, 96; standard panel padding 32 px (E2 40 px); vertical gap between buttons 16 px; touch/pointer target min 48×48 px logical (primary buttons 96 px tall, secondary 84 px, icon buttons 72×72 px with 80×80 hit area).
- **Layout test matrix:**

| ID | Resolution | Aspect | Purpose |
|---|---|---|---|
| `RES-01` | 1280×720 | 16:9 | Small laptop / min window |
| `RES-02` | 1920×1080 | 16:9 | Reference |
| `RES-03` | 1280×800 | 16:10 | Steam Deck |
| `RES-04` | 2560×1080 | 21:9 | Ultrawide |
| `RES-05` | 2560×1440 | 16:9 | High-res / 150 % text |
| `RES-06` | 1920×1200 | 16:10 | Desktop 16:10 |

Every screen must pass at `RES-01..06` at 100 % and 150 % text (scroll where needed) without overlapping/clipping, with all actions reachable.

## 8. Components

All components use E-level depth tokens from `art-assets.md` §3 and state animations from `animation-audio.md`. Pointer hit area ≥ 48×48 px logical; keyboard/gamepad focus uses `ANM-UI-009/047` with #8BE9FF ring + 1 px ink contour.

| Component | Source asset(s) | Display size (1080p) | Bevel / depth | States | Animations (`ANM`) | Sounds (`SFX`) |
|---|---|---|---|---|---|---|
| Primary button | `AST-UI-010-DEFAULT/HOVER/PRESSED/FOCUSED/DISABLED` | 360–420×96 (grows to fit) | 10 px / E2 | Default, hover, pressed, focused, disabled, loading N/A | `ANM-UI-007..015` | `SFX-UI-001/002/010/012` |
| Secondary button | `AST-UI-011-*` | 280–360×84 | 8 px / E1 | Default, hover, pressed, focused, disabled | `ANM-UI-007..015` | `SFX-UI-001/002/011/012` |
| Icon button | `AST-UI-012-*` + `AST-UI-030..060` | 72×72 round (80×80 hit) | 8 px / E1 | Default, selected, hover, pressed, focused, disabled | `ANM-UI-007..016` | `SFX-UI-001/002/013` |
| Toggle | `AST-UI-013-OFF/ON/FOCUSED/DISABLED` | 128×64 | 6 px / E1 | Off, on, focused, disabled | `ANM-UI-017/018` | `SFX-UI-004/005` |
| Slider | `AST-UI-014-TRACK/FILL/KNOB_*` | 420×32 track, knob 48×48 | 6 px / E1 | Default, dragging, focused, disabled, min/max | `ANM-UI-020` | `SFX-UI-006` |
| Tab | `AST-UI-015-*` | 220×72 (auto width) | 6 px / E1 | Default, selected, hover, focused, disabled | `ANM-UI-019` | `SFX-UI-007` |
| Card | `AST-UI-016-*` | 360×240 min; Atlas detail 520 wide; Echo card 300×450 | 12 px / E1 | Default, selected, hover, focused, locked | `ANM-UI-021/022` | `SFX-UI-001/013` |
| Popup panel | `AST-UI-017-E1/E2/E3` | 560–1280 wide (9-slice) | 10/12/14 px / E1–E3 | E1 panel, E2 popup, E3 toast/chip | `ANM-UI-003/004` | `SFX-UI-008/009` |
| Toast | `AST-UI-018-INFO/SUCCESS/WARNING` | 420×88 max 560 wide | 8 px / E3 | Info, success, warning, auto-dismiss | `ANM-UI-005/006` | `SFX-UI-020/010/012` |
| Progress bar / pips | `AST-UI-020-BASE` + fill or `AST-UI-021` pips | 420×16; pips 28×28 | 6 px / E1 | Empty, partial, full, match, preview | `ANM-UI-024/026/027` | `SFX-GP-006/010` |
| Badge / state chip | `AST-OBJ-016-*`, `AST-UI-024-*` | 96×96 badge; chips 128×48+ | 6 px / E1 | Past, Future, Seam, Pinned; keyboard/gamepad/active | `ANM-UI-039/040/041` | `SFX-GP-015/016/017` |
| Tooltip / helper | `AST-UI-017-E3` mini | ≤ 360×auto | 8 px / E3 | Hidden, shown (on focus/hover) | `ANM-UI-005/006` | `SFX-UI-001` |
| List item / row | `AST-UI-016-DEFAULT` slim | full width×64 | 6 px / E1 | Default, hover, focused, selected, disabled | `ANM-UI-009/021` | `SFX-UI-001/014` |
| Room node | `AST-UI-022-LOCKED/OPEN/CURRENT/COMPLETE` | 96×96 (120 current) | 8 px / E1 | Locked, open, current, complete, focused | `ANM-UI-013/064/066` | `SFX-UI-013/014/015` |
| Loading spinner | `ANM-UI-062` + `AST-UI-002` | 64×64 | flat (motion indicates state) | Spinning, complete, static fallback | `ANM-UI-062` | none |
| Scroll view | `AST-UI-017-E1` viewport + mask | per screen | E1 | At top/mid/bottom, overscroll, scrollbar visible | `ANM-UI-023` | `SFX-UI-006` (subtle) |
| Confirmation dialog | `AST-UI-017-E2` + buttons | 760×420 | E2 | Open, confirming, cancel | `ANM-UI-003/004` | `SFX-UI-008/009/010/011` |
| Story overlay | `AST-UI-026-*` + `AST-CHAR-*` | min(1500, 86 %)×320 | E2 | Left/right/narration; line typing/complete/skip | `ANM-UI-043..045` | `SFX-UI-022/023` |
| Rhythm Lane frame | `AST-UI-020-*` + `AST-UI-021-*` | 1024×72 per lane | E1 | Base, match, preview-sync, marker strike | `ANM-UI-025..030` | `SFX-GP-024` (optional) |
| Screen-reader label | invisible | N/A | N/A | Applied to all interactive elements | N/A | N/A |

Components not applicable: currency chip, star rating, daily gift, parent-gate input, consent toggle, purchase/restore button, ad offer popup (`N/A — corresponding features do not exist`).

## 9. Icon and asset inventory (UI/map)

All UI assets are specified in `data/asset-register.csv` and `art-assets.md` §5; prompts are in `asset-engine.md` Batches 1–2. Summary:

| Group | Asset IDs | Notes |
|---|---|---|
| Brand | `AST-UI-001` app icon, `AST-UI-002` text-free emblem, `AST-UI-003` splash | Title lettering is live Fraunces text, not baked into art |
| Buttons/inputs | `AST-UI-010..015` | Full state sets: primary 5, secondary 5, icon 5, toggle 4, slider parts 5, tab 4 |
| Containers/feedback | `AST-UI-016..021`, `AST-UI-026..029` | Cards, panels E1–E3, toasts, HUD bar, lane frames, beat markers, room nodes, region banners (7), key chips, tutorial hand set, story frames, seals, Echo cards, focus/selection |
| Icons | `AST-UI-030..060` | 31 icons: Play, Continue, Pause, Settings, Hint, Undo, Reset, Time Lock, Nudge Left/Right, Jump, Atlas, Echo Blossom, Lock, Sound, Music, Reduced Motion, High Contrast, Text Size, Game Speed, Back, Close, Confirm, Gamepad, Keyboard, Mouse, Save, Warning, Rewind, Captions, Haptics |
| Atlas/map | `AST-MAP-001..010` | Background, 6 region medallions, path beads (2), Pendo marker, First Clock summit |
| Characters/portraits | `AST-CHAR-001..004`, `AST-CHAR-005..011` | Portraits + 6 rescued creatures × FROZEN/FREED + Echo Wisp; animation sheets in `asset-engine.md` Batch 8 |
| Fonts | `AST-FONT-001` Fraunces, `AST-FONT-002` Atkinson Hyperlegible | Source-only; licences in `release-legal.md` |

Naming convention, atlas plan (UI atlases ≤ 2048², 4 px padding, no mipmaps, BC7), compression/import, web/mobile budgets (`N/A`), placeholder policy (`TEMP-ASSET-*` replaced before beta) and source/9-slice standards live in `art-assets.md` §6; they are not duplicated here.

## 10. Unity scene and prefab plan

| Item | Decision |
|---|---|
| Scenes | `Boot` (bootstrap, save load, settings), `MainMenu`, `Atlas`, `Gameplay_ChapterXX` (additive, per chapter Addressables group) with a persistent `Core` scene (Input, Audio, Save, UI root, transition curtain); `UIOverlays` prefabs loaded additively or instantiated under persistent Canvas. Loading strategy: Boot → Menu (loads Atlas + Core UI); Gameplay rooms load as prefabs/data inside the chapter scene with room assets in Addressables groups; unload on Atlas/pause-quit. |
| Prefabs — UI | `UI_CanvasRoot`, `UI_SafeArea`, `UI_Screen_Boot`, `UI_Screen_Menu`, `UI_Screen_Atlas`, `UI_Screen_Settings`, `UI_Screen_Controls`, `UI_Screen_EchoShelf`, `UI_Screen_Credits`, `UI_Screen_Notice`, `UI_Popup_GoalCard`, `UI_Popup_Pause`, `UI_Popup_Hint`, `UI_Popup_Story`, `UI_Popup_Confirm`, `UI_Popup_Error`, `UI_Screen_Complete`, `UI_Screen_ChapterRestore`, `UI_Toast`, `UI_HUD_TopBar`, `UI_SyncLanesPanel`, `UI_PromptCluster`; components `Btn_Primary`, `Btn_Secondary`, `Btn_Icon`, `Toggle_Row`, `Slider_Row`, `Tab_Group`, `Card_Base`, `RoomNode`, `EchoCard`, `RegionBanner`, `KeyChip`, `HintCard`, `StoryLine`. |
| Prefabs — world | `Pendulum_Normal`, `Pendulum_Chronal`, `TempoPost`, `DriveDrum`, `KickerBell`, `HarmonyGate`, `ClockLift`, `SwingBridge`, `StateObject`, `EchoBlossom`, `RescueRing`, `Creature`, `AnchorLantern`, `ExitChronolamp`, `StaticRift`, `ChronoArch`, `FirstClockPedestal`, `ParallaxLayer(FAR/MID/NEAR/FOREGROUND)`, `RoomRoot`, `Player_Pendo`, `Companion_Tock`, `VFX_*` pools. |
| Canvas structure | Canvas #1 `Canvas_Game` (Screen Space - Overlay, sortingOrder 100, CanvasScaler 1920×1080 match 0.5, `SafeAreaRoot` child). Layers: `Layer_HUD` (110), `Layer_Tutorial` (120), `Layer_Toast` (130), `Layer_Popup` (200, modal blocker), `Layer_Confirm` (300), `Layer_Screen` (50 for full-screen menus replacing HUD), `Layer_Transition` (400 fade curtain). Only one screen stack; popups push on top; toasts live above popups but below transitions and never block input. |
| Sorting layers / world hierarchy | Unity sorting layers (back → front): `Parallax_Far` (-40, parallax 0.10, `ANM-ENV-*` far), `Parallax_Mid` (-30, 0.30), `Parallax_Near` (-20, 0.60), `World_Back` (-10 decor), `World_Gameplay` (0, Pendo/creatures/objects), `World_FX` (10, VFX/pulses), `Foreground` (20, parallax 1.25), `World_UIAnchor` (30, world labels/prompts). Each layer has a `ParallaxLayer` component with factor and reduced-motion disable. |
| Button / panel prefab components | `Image` (or 9-slice `Image` from `AST-UI-010..029`), `Button`/custom `FocusableButton` with Selectable navigation + focus ring child (`AST-UI-029-FOCUS` overlay), `CanvasGroup` for fades, `UIStateAnimator` implementing `ANM-UI-007..016`, `UISoundEmitter` (`SFX-UI-*`), `AccessibleLabel` (name, role, state, hint, screen-reader bridge), `HitAreaExpander` (min 80×80 px for icon buttons). Button/popup prefabs do not hard-code colours; they use token assets. |
| Folder structure | `Assets/_Project/Scripts/Domain`, `Application`, `Presentation`, `Infrastructure`, `Content`; `Assets/_Project/Prefabs/UI`, `World`; `Assets/_Project/Scenes`; `Assets/_Project/Art/UI`, `Env`, `Characters`, `Objects`, `VFX`, `Atlas`; `Assets/_Project/Audio/SFX`, `Music`; `Assets/_Project/Localization`; `Assets/_Project/Data/Rooms`, `Chapters`; `Assets/_Project/Tests/EditMode`, `PlayMode`; `Assets/ThirdParty` (only verified packages; none runtime third-party beyond Unity packages). Addressable groups: `core-ui`, `menu-atlas`, `audio-core`, `chapter-01`..`chapter-04`; unload `chapter-XX` on room exit/Atlas; keep `core-ui` and `menu-atlas` resident. |
| Navigation stack | `UIManager` stack: Screen → Popup → Confirm → Toast (non-stack). Only top modal receives input; gameplay domain only ticks when top state is `PLAYING` (no popup) and window focused. Back calls `UIManager.Back()` which closes the top popup or delegates to screen back; gameplay Pause is a screen-level popup. |

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states and edge cases (`§1`, `§2`, 18 screens; N/A list complete).
- [x] Every interactive element has an asset ID or defined typography token (`§2`, `§8`, `§9`).
- [x] Every component has every required state and a visible focus state (`§8`; keyboard/gamepad used).
- [x] 2.5D look applied consistently by referencing `art-assets.md` §3 tokens; no flat unshaded rectangles outside high-contrast mode (`§4`).
- [x] Every background/foreground/character/button state has real `ANM` IDs per `animation-audio.md` (`§2`, `§8`).
- [x] Reward colour combo from `reward-map.md` is wired to combo/reward UI elements (`SCR-COMPLETE-01`, `SCR-CHAPTER-01`, HUD payoff assets).
- [ ] All layouts pass the RES-01..06 matrix and 150 % text without overlap/clipping — **HOLD**: specified in `§7`; verification requires build/layout tests (`TC-UI-004/005`).
- [x] Text readable at 150 % without losing actions by design (reflow/scroll rules; body min 20 px at 1080p; `§6`).
- [x] No colour-only information and no unsafe flashing by design (`§5`, `§8`; flash review pending).
- [x] All sounds, animations and local data actions use real IDs (`§2`, `§8`); analytics N/A.
- [x] First-launch overlays comply with ethics rules: no ads, no purchases, no consent popup (none needed), no rate prompt (`§1`, `§3`).
- [ ] Back, debounce, focus-loss and pause rules verified at runtime — **HOLD** (`TC-UI-002/003`, `TC-UI-010`).

**Compliance note:** The UI is calm, legible and free of dark patterns: no shop, ad offer, fake urgency, purchase prompt, streak, notification prompt or gambling imagery exists. All colours/contrast values were measured with the WCAG relative-luminance formula. Live text is always used for labels, and every control has keyboard/gamepad, screen-reader and 150 % text provisions. Runtime verification remains honestly open (`OQ-005`).
