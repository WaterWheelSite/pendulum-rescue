# Narrative and World — Pendulum Rescue: The Clock That Forgot Time

Owner module: Narrative and world. Story supports the puzzle and restoration experience; gameplay carries the main story through visible change. Premise, hero and chapter titles come from the user brief (`FACT-USER`, 2026-12-24). Tone, cast, beats, mystery boxes and ending are design decisions (`DEC-012`).

All story text uses localization keys (`stb.<nnn>.line1`, `stb.<nnn>.line2`, `char.<name>.name`); no text is baked into images. Every beat is **skippable**, **max two short lines**, and replayable from the Echo Shelf once seen.

## 1. Premise, role, tone and world rules

**Premise.** In the world of **Chronora**, time never flowed on its own. It was kept by enormous ancient **pendulums** hidden across the land, each governing the days of its region. When a pendulum swings, its region moves through morning, afternoon and night; its two sides also hold the region's **Past** and **Future** moments side by side. One day every pendulum stopped. Villages froze mid-motion, trees held their breath, rivers stood still, and people and creatures slipped "between moments". The old Keepers had stopped the network on purpose, to trap something that was walking through time along the pendulum rails.

**Player role.** **Pendo**, a tiny clockwork creature no taller than a kettle, wakes inside the abandoned **Clocktower of Chronora**. His chest holds a small pendulum-heart that can nudge and catch the great swings. He is not a fighter and has no weapon; his gift is **listening to rhythm and keeping a beat**.

**Tone.** Warm, hopeful, storybook-clockwork, gently funny, never grim. Stakes are real (people are stuck between moments; a lonely traveller is disappearing), but no character is evil, nobody is hurt, and every mistake is a soft clockwork rewind. Antagonist **Morrow** is lonely and wrong, not monstrous; the resolution includes rather than destroys them.

**Audience.** 10+ / E10+ / PEGI 7 target (`ASM-004`), all ages readable.

**World rules (canon; do not contradict in rooms or copy):**
1. Chronora's time is local and rhythmic. Each region's pendulum keeps its own measure; when it stops, the region is caught between Past and Future.
2. A pendulum has two sides: **Past** (amber, round, warm, things younger / intact / alive) and **Future** (aqua, diamond, cooler, things older / changed / mechanical). Pendo always remains himself in both.
3. Stopped time does not kill. People, animals and plants become "half-here": waiting between moments, able to return when the right moment is held or a tide of time moves again.
4. The **Tempo Posts** are service hatches built by the old Horologists so a Keeper could stand safely and push or catch a swing. Pendo fits them.
5. **Time Lock** is a Horologist's "hold" tool: it pins one moment at a controller pendulum so a Keeper can cross safely. It is not a weapon and cannot be used from far away.
6. The **First Clock** (in Chapter 4) is the original pendulum-and-clock that set every other pendulum's measure. It was stopped last and "closed" by the Keepers to stop Morrow from using the combined swinging network to travel between eras.
7. **Morrow** is not a demon or a ghost. They are a traveller who lost their own era and borrowed small moments (a sunrise, a laugh, a warm kettle) to keep existing; those borrowed gaps are why some places feel thin. They can be hurt by nothing Pendo does; the question is whether time's return leaves room for them.
8. **The New Measure (ending rule):** Pendo restarts time not by erasing Morrow or by locking the world forever, but by adding a "rest" beat to the First Clock's measure: time resumes, forgotten moments return as gentle echoes, and Morrow becomes the **Keeper of the Pause**, tending the quiet space between beats. Nothing is destroyed; the world moves again.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Pendo** | Player character; tiny clockwork Keeper with a pendulum-heart. | **Wants** to know why the clocks stopped and to set everything right; **flaw:** rushes to push things before listening to their rhythm; **change:** learns to read, wait and conduct rather than force. | Curious, earnest, quietly funny, brave in small ways; speaks in short, wondering lines. | 45 cm tall round brass-and-teal clockwork body, big warm amber glass eyes, round chest door showing a tiny pendulum-heart, oversized winding key on his back, stubby legs, short clock-hand scarf; silhouette = round body + key + round head; palette brass `#D9A441`, teal `#1F6F78`, cream `#F7EEDB`. | Ticks softly when idle; chest pendulum glows on a perfect beat; leans toward swings when listening. | Soft tick-tock chime, tiny spring giggle (`SFX-CHAR-001..009`). |
| `CH-02` | **Tock** | Guide and companion; a pocket-watch hummingbird who lives in Pendo's key. | **Wants** to keep Pendo safe and get the tower running; **flaw:** assumes nothing can be fixed and says "you can't push time"; **change:** trusts Pendo's rhythm and learns to hope. | Dry, affectionate, a little fussy; delivers tutorial guidance and gentle jokes. | Palm-sized hummingbird made of a pocket-watch case and brass wing gears, cream face, teal enamel back, one small monocle lens, tail like a clock hand. | Hovers by Pendo's shoulder; points with a wing; winds itself tighter when worried. | Quick clockwork chirps and wing-whirr (`SFX-CHAR-010..013`). |
| `CH-03` | **Keeper Wren** | Last clockkeeper of the Frozen Village; memory-echo and rescue witness. | **Wants** to keep her village's perfect morning safe; **flaw:** held one moment so tightly that the whole morning froze; **change:** lets the morning move and finds it still warm. | Warm, brisk, grandmotherly, practical; speaks with gentle authority and a kettle always nearby. | Elderly woman with silver hair in a brass gear-bun, patched coat of tiny clock faces, amber shawl, round spectacles, soot on one cheek; in Past she is mid-pour, in Future she is thawed and smiling. | Pours tea nobody can drink; taps a spoon to a beat; hugs her kettle. | Warm wooden tock and soft laugh (`SFX-CHAR-014`). |
| `CH-04` | **Morrow** | The Unraveler; lonely traveller walking between eras, framed by the Keepers as "the Unmade". | **Wants** to find a home/era to belong to; **flaw:** borrows moments from others without asking, leaving thin gaps; **change:** asks to stay and chooses to tend the pauses instead of taking from them. | Soft-spoken, wistful, curious, never cruel; apologises awkwardly; likes small beautiful things. | Tall slender figure made of layered translucent blue-violet dusk and paper-thin clock pages, edges softly unfinished, two calm star-like eyes, a satchel of borrowed small moments (a sunbeam, a leaf, a cup of steam); no sharp teeth, no weapons. | Leaves brief floating "missing" paper silhouettes; tilts head when listening; glows warmer when thanked. | Glasswind hum and soft reversed bell (`SFX-CHAR-015`). |

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `ARC-01` | **Hook — The First Swing** | `LVL-01-01`–`LVL-01-08` (Ch1) | The Clocktower wakes section by section; gears turn, the Great Clock face glows, and a Keeper's echo reveals time was stopped on purpose. | Wonder, gentle mystery, first mastery. |
| `ARC-02` | **Rising action — Lost Moments** | `LVL-02-01`–`LVL-02-08` (Ch2) | The Forgotten Forest unfurls into green and blossom; the Frozen Village thaws, the kettle steams, creatures return; players learn Past/Future and rescue. | Curiosity, warmth, empathy for the frozen villagers. |
| `ARC-03` | **Midpoint turn — The Endless Swing** | `LVL-03-01`–`LVL-03-08` (Ch3) | The Broken Bridge mends; the Railworks light up; Morrow steps out of the gaps and explains why the Keepers stopped the network. | Surprise/reframing: the "monster" is a lonely traveller; the old Keepers' choice becomes understandable. |
| `ARC-04` | **Climax — The Final Moment** | `LVL-04-01`–`LVL-04-08` (Ch4) | The Sleeping Giant wakes; the First Clock runs through four dawn quarters; the sky turns to dawn and every region glows restored. | Awe, competence, moral warmth, release. |
| `ARC-05` | **Epilogue and loop — The New Measure** | Post-credits; Echo Shelf | Morrow becomes Keeper of the Pause; 7 region restorations remain in the Atlas; Echo Blossom vignettes and epilogue stay available; rooms replayable from the Atlas. | Closure, ownership, a world worth revisiting. |

## 4. Story delivery table

All beats play at the **exit Afterglow** of the listed room (after the room-complete payoff and before "Continue"), except `STB-032`, which plays in the final ending sequence after the First Clock's dawn. A beat is **always skippable** (visible "Skip" and hold-to-skip) and replayable from the Echo Shelf.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `LVL-01-01` exit | Pendo / Tock | "The bell rang when I pushed! Did I do that?" / "You did, little cog. You've got a feel for the swing." | Yes | First pride and wonder; companion warmth. | After Tutorial room 1 — easy win. |
| `STB-002` | `LVL-01-02` exit | Tock / Pendo | "Push with the swing and it climbs. Push against it and it listens." / "So it isn't just about being strong." | Yes | Name the core lesson in character voice. | After Easy room 2. |
| `STB-003` | `LVL-01-03` exit | Pendo / Tock | "Three clicks and the bridge remembered how to be a bridge!" / "The old clockworks only need someone to keep the beat." | Yes | Joy of momentum transfer; world is waking. | After Easy room 3. |
| `STB-004` | `LVL-01-04` exit | Pendo / Tock | "Soft and steady. The little bell likes that." / "Aye. Not every door wants a hammer." | Yes | Gentle humour; patience is a skill. | After Easy/Medium room 4. |
| `STB-005` | `LVL-01-05` exit | Tock / Pendo | "Two swings, one breath. That's a harmony pulse." / "It felt like they were listening to each other." | Yes | Rhythm as relationship; first sync triumph. | After Medium room 5. |
| `STB-006` | `LVL-01-06` exit | Pendo / Tock | "One swing woke the other! Like a whisper down a wire." / "The whole tower is connected. Even the quiet parts." | Yes | Chain insight; belonging. | After Medium room 6. |
| `STB-007` | `LVL-01-07` exit | Tock / Pendo | "The Great Clock stopped on purpose, you know. Someone closed it." / "On purpose? Who would stop time?" | Yes | Plant the chapter mystery; curiosity. | After Medium room 7 — rising tension. |
| `STB-008` | `LVL-01-08` exit | Wren (echo) / Pendo | "We closed the clock to keep the Unmade out." / "Then something must have been outside... or inside." | Yes | Chapter cliffhanger; reframes the stopped world. | After Hard room 8 — relief then question. |
| `STB-009` | `LVL-02-01` exit | Tock / Pendo | "This is the Forgotten Forest. Half of it is still yesterday." / "The amber light feels warmer. Let's walk there." | Yes | Introduce Past's warmth; visual identity. | After Medium room 9 (first Chronal). |
| `STB-010` | `LVL-02-02` exit | Pendo / Tock | "When the bob went left, the young bridge appeared!" / "Past is on the left of this swing. Future is on the right." | Yes | Confirm the time-side rule through observation. | After Medium room 10. |
| `STB-011` | `LVL-02-03` exit | Tock / Pendo | "You can ride the window too, if you're quick and calm." / "Like hopping a train made of sunlight." | Yes | Calm confidence with time windows. | After Medium room 11. |
| `STB-012` | `LVL-02-04` exit | Pendo / Tock | "The old tree became a sapling. It's growing while we watch." / "No. It's growing because you came back for it." | Yes | Emotional midpoint of the forest; care. | After Relax room 12 — relief. |
| `STB-013` | `LVL-02-05` exit | Tock / Pendo | "This is the Frozen Village. Everyone is half here, half elsewhere." / "Then we'll bring them back to the warm half." | Yes | Introduce half-here villagers without fear. | After Medium rescue room 13. |
| `STB-014` | `LVL-02-06` exit | Pendo / Tock | "The finch fluttered right into the Past!" / "They aren't gone. They were only waiting between moments." | Yes | Answer the Ch2 mystery with comfort. | After Medium rescue room 14. |
| `STB-015` | `LVL-02-07` exit | Wren / Pendo | "I held the kettle so tightly the whole morning stopped." / "You wanted to keep it. That's not a bad thing." | Yes | Empathy for the Keepers' fear. | After Medium room 15. |
| `STB-016` | `LVL-02-08` exit | Wren / Pendo | "The hour is moving again. I'd forgotten how warm steam feels." / "Let's see what the next moment brings." | Yes | Warm chapter closure; village restored. | After Hard room 16 — release. |
| `STB-017` | `LVL-03-01` exit | Tock / Pendo | "The Broken Bridge. Past is whole here; Future has other plans." / "Then we'll carry both across." | Yes | New region looked at in two time states. | After Medium room 17. |
| `STB-018` | `LVL-03-02` exit | Pendo / Tock | "When I pinned the Past, the stones remembered their places." / "Hold a moment too long, and it forgets how to let go." | Yes | Theme of holding vs letting go. | After Medium room 18. |
| `STB-019` | `LVL-03-03` exit | Pendo / Tock | "One swing woke the other, and the other woke the bridge!" / "That's a chain. The whole world's built from them." | Yes | Pride in a hard chain; interconnectivity. | After Hard room 19. |
| `STB-020` | `LVL-03-04` exit | Wren / Pendo | "The traveller only wanted somewhere to belong." / "Then why did they take moments from everyone?" | Yes | Plant Ch3 mystery with moral complexity. | After Relax room 20 — reflection. |
| `STB-021` | `LVL-03-05` exit | Tock / Pendo | "Mind the gear-lifts. They only exist in one year at a time." / "I'll check the badge before I step." | Yes | Light pacing beat before darkening truth. | After Medium room 21. |
| `STB-022` | `LVL-03-06` exit | Morrow / Pendo | "I borrow small moments. A sunrise. A laugh. Enough to keep going." / "You never asked if you could." | Yes | Meet Morrow; gentle confrontation. | After Hard room 22. |
| `STB-023` | `LVL-03-07` exit | Morrow / Tock | "The Keepers stopped the pendulums to stop me. I only wanted home." / "So that's why time went quiet..." | Yes | Answer Ch1/Ch3 mysteries; reframe everything. | After Medium room 23 — midpoint revelation. |
| `STB-024` | `LVL-03-08` exit | Pendo / Morrow | "We can't just start everything and let you disappear again." / "Then what would you do with me?" | Yes | Chapter-end question; sets up finale. | After Hard room 24 — cliffhanger. |
| `STB-025` | `LVL-04-01` exit | Tock / Pendo | "The Sleeping Giant carries the first heartbeat of Chronora." / "Then let's give it a rhythm worth waking for." | Yes | Awe and purpose for the finale. | After Medium room 25. |
| `STB-026` | `LVL-04-02` exit | Pendo / Tock | "The cave is breathing! A little closer, a little slower." / "That's the giant's heart. It likes steady company." | Yes | Scale and warmth; rhythm as heartbeat. | After Medium room 26. |
| `STB-027` | `LVL-04-03` exit | Morrow / Pendo | "I've been so tired of being missing." / "Maybe being remembered doesn't mean being kept in a cage." | Yes | Empathy climax; Morrow becomes sympathetic. | After Expert room 27 — quiet beat after hard. |
| `STB-028` | `LVL-04-04` exit | Narration / Pendo | "The giant's heartbeat rolled through the valley like a warm bell." / "Three swings, one breath. Hello, old friend." | Yes | Triumph, affection, restoration. | After Expert/Relax room 28 — relief. |
| `STB-029` | `LVL-04-05` exit | Tock / Pendo | "The First Clock is just ahead. It began every other pendulum." / "Then it deserves the best measure we have." | Yes | Build anticipation for the final instrument. | After Hard room 29. |
| `STB-030` | `LVL-04-06` exit | Morrow / Pendo | "If time starts again, I'll remember everything I took." / "And we'll remember you. That's different." | Yes | Answer the fear at the heart of Morrow. | After Expert room 30. |
| `STB-031` | `LVL-04-07` exit | Wren / Pendo | "Stopping time kept us safe, but it kept us from living too." / "Let's open the clock. Together this time." | Yes | The Keepers' theme completed; invitation. | After Expert room 31. |
| `STB-032` | `LVL-04-08` ending | Morrow / Pendo | "What happens to me when the first swing begins?" / "You stay. Not erased. Just... part of the rhythm." | Yes | Final answer; compassion and belonging. | After Finale room 32 — payoff/afterglow. |

## 5. Mystery boxes

| World / chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| Ch1 — Clocktower | Who stopped the Great Clock — and why? | `STB-007` (`LVL-01-07` exit) | `STB-008` (`LVL-01-08` exit) | `STB-023` (`LVL-03-07` exit) |
| Ch2 — Lost Moments | Where do frozen villagers and creatures go? | `STB-013` (`LVL-02-05` exit) | `STB-014` (`LVL-02-06` exit) | `STB-014` + `STB-015` (`LVL-02-07` exit) |
| Ch3 — Endless Swing | Who is walking between eras, and what do they want? | `STB-020` (`LVL-03-04` exit) | `STB-022` (`LVL-03-06` exit) | `STB-023` (`LVL-03-07` exit) |
| Ch4 — Final Moment | Must what was erased stay erased? | `STB-024` (`LVL-03-08` exit) | `STB-030` (`LVL-04-06` exit) | `STB-032` + ending (`LVL-04-08`) |

## 6. World restoration milestones

Restoration is shown in the room's exit afterglow, the Atlas diorama, the main menu diorama, and the chapter restoration overlay (`SCR-CHAPTER-01`). Each region's four art layers have `STOPPED` and `RESTORED` variants (`art-assets.md`); the switch happens at these milestones.

| Milestone ID | Trigger | Visible change in the world | Lines shown (not a story beat; skippable overlay) |
|---|---|---|---|
| `REST-01` | Complete `LVL-01-08` | Clocktower region: great gears turn, tower windows glow warm, dust motes drift, brass chimes sway; Atlas Clocktower medallion turns brass. | "The clock tower breathes again." / "One measure down. A whole world of moments waits outside." |
| `REST-02` | Complete `LVL-02-04` | Forgotten Forest: dead grey trunks gain young green canopies, branch ladders leaf out, fireflies wake, amber dust turns to drifting petals. | "The forest remembers how to grow." / "Every branch you climbed is a year it gets back." |
| `REST-03` | Complete `LVL-02-08` | Frozen Village: chimneys puff warm smoke, icicles melt into sparkles, windows glow, frozen villagers finish their steps and smile; the kettle sings. | "The village finishes its morning." / "Nobody has to stay frozen to keep a good moment safe." |
| `REST-04` | Complete `LVL-03-04` | Broken Bridge: missing spans mend with brass clasps, ropes tighten, mist thins, warm lanterns light along the rail. | "The bridge remembers both sides." / "Past and Future hold hands across the gap." |
| `REST-05` | Complete `LVL-03-08` | Resonance Railworks: rail pulses run through the arches, gear-lifts turn, signal lamps blink in sequence, the sky shifts from slate to soft violet. | "The rails are singing again." / "Every swing passes its motion on." |
| `REST-06` | Complete `LVL-04-04` | Sleeping Giant: the giant's eyes open, moss-and-brass shoulders rise, aurora ribbons flow, the valley blooms around its heart lantern. | "The Sleeping Giant wakes." / "Its heartbeat is the oldest rhythm in Chronora." |
| `REST-07` | Complete `LVL-04-08` | First Clock and all regions: clock hands sweep through dawn, the sky turns gold, all six region layers switch to RESTORED, Morrow's paper-thin edges become a warm lavender-and-gold Keeper mantle; the Atlas shows every path lit. | "The first swing begins a new measure." / "Time never truly stopped. It was waiting for someone to make the first swing." |

## 7. Ending and Echo Shelf

**Finale flow (`LVL-04-08`):** align P1/P2 → first two harmony pulses open the inner stair; pin Past to reach P3 and align it; pin Future to reach P4 and align it; four-pendulum link completes 4 phrases → First Clock hand sweeps through four dawn quarters (`ANM-OBJ-009` ×4, `MUS-013` layers 1→4, slow-motion `ANM-GP-019`). Exit Chronolamp becomes READY; touching it triggers the ending:
1. 0.0–1.2 s: world goes quiet (200 ms quiet dip), clock hand settles on dawn.
2. 1.2–4.0 s: dawn light washes the First Clock chamber; Morrow steps forward; `STB-032` dialogue card (2 lines, skippable).
3. 4.0–8.0 s: Morrow accepts the Keeper's mantle (lavender-gold), the clock begins a gentle new measure with one soft rest beat between swings; all seven regions appear restored in a panorama.
4. 8.0–12.0 s: title line "The New Measure begins." and `REST-07` overlay; then Credits (`SCR-CREDITS-01`), then Atlas with all completed rooms replayable and Echo Shelf unlocked.
There is one authored ending, no branch and no fail variant. No character dies or is erased.

**Echo Shelf rewards:**
- Each chapter has 3 Echo Blossoms hidden in three of its 8 rooms (`BLOSSOM-001..012`; placement in `levels.md`). Collecting all 3 unlocks that chapter's **Memory Vignette** (a two-line narrative card plus a small illustration and a replay of the chapter's key beat):
  - `VIG-01` "The Kettle's Morning" (Ch1/Ch2 reward: Wren sets the kettle down and lets the morning move).
  - `VIG-02` "The Finch's First Flight" (Ch2 reward: the Frost Finch returns to the branch it left between moments).
  - `VIG-03` "The Traveller's Satchel" (Ch3 reward: Morrow opens the satchel; a sunrise, a laugh and a cup of steam float out and are gently returned).
  - `VIG-04` "A Giant's Lullaby" (Ch4 reward: the Sleeping Giant remembers the first Keeper's lullaby).
- Collecting all 12 Echo Blossoms + completing the game unlocks `VIG-05` **"Keeper of the Pause"** — the epilogue card: Morrow tends a quiet little station between clock beats for travellers who need to rest a moment before moving on.
- Vignettes change no ending, grant no currency or power, and are never required to finish the story. Before completion, the Echo Shelf shows all cards with "?" backs and visible progress (0/3 per chapter; 0/12 total).

## 8. Dialogue, localization and state format

- **String keys:** beat lines `stb.<NNN>.line1` / `stb.<NNN>.line2`; speakers `char.pendo.name`, `char.tock.name`, `char.wren.name`, `char.morrow.name`, `char.narration.name`; restoration lines `rest.<NN>.line1/2`; ending lines `end.<key>`; Echo vignettes `vig.<NN>.line1/2`. The English table lives in `Localization/Strings_en.csv` once the project is bootstrapped; no scene/prefab text literals.
- **Narrative state variables (saved):** `beat_seen[STB-001..032]` (bool), `beat_skipped[STB-*]` (bool), `rest_seen[REST-01..07]` (bool), `room_complete[LVL-*]` (bool), `blossom_collected[BLOSSOM-001..012]` (bool), `vignette_unlocked[VIG-01..05]` (bool), `ending_seen` (bool), `tutorial_complete` (bool), `guidance_replay` (bool). No choice flags or branching consequences exist.
- **Continuity validation:** beat IDs map 1:1 to rooms in `levels.md` (`story_beat` field); all beat text is validated ≤ 2 quoted lines and ≤ 72 English characters per line by `tools/validate_package.py`; all characters named in beats exist in the cast; all mystery plant/recall/answer IDs exist and occur in the stated order; all restoration triggers exist in `levels.md`.
- **Story playback:** story overlay pauses simulation; type-on 24 characters/s (instant reveal on second press); `Space/Enter/A` advances, hold 0.50 s skips; Skip button always visible; beats automatically added to Echo Shelf when first shown, even if skipped. No autoplay audio; non-verbal character chirps only (`OQ-013` default).

## 9. Narrative acceptance criteria

- [x] Every character has a want, flaw and change (`§2`).
- [x] Every beat maps to a room, is skippable and has exactly two quoted short lines (`§4`); 32 beats = 32 rooms.
- [x] Each chapter's mystery box is planted, recalled and answered (`§5`).
- [x] Story text is in localization keys, not baked into art (`§8`).
- [x] Characters appear in animation and sound tables (`animation-audio.md`: `ANM-CHAR-012..027`, `SFX-CHAR-010..017`; `art-assets.md`: `AST-CHAR-001..011`).
- [x] No guilt, shame, panic or scary content beyond the intended 10+ rating; no character begs, scolds, dies or is erased (`§1`, `§7`).
- [x] Gameplay carries restoration through visible world changes (`§6`, `REST-01..07`, 7 regions × STOPPED/RESTORED layers).
- [x] Closure per room and chapter cliffhangers only at chapter ends (`§3`, `§4`).
- [ ] Runtime text rendering, skip/replay and Echo Shelf flows verified in build: **HOLD** (`OQ-005`).

**Compliance note:** Narrative is authored to serve the puzzle/world promise, not to pad playtime; every beat is short, skippable and warm. The ending honours the brief's question about what was erased without introducing horror, blame or a "kill the villain" resolution.
