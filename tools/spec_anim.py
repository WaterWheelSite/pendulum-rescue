"""Structured animation specification for Pendulum Rescue.

Generated sheet rows are consumed by asset-engine.md; procedural rows become
implementation specs in animation-audio.md and implementation rows in asset-engine.md.
"""
from __future__ import annotations

PENDO_VIS = ("Pendo: palm-sized round clockwork hero, brushed brass round body, teal enamel belly plate #1F6F78, big warm amber glass eyes, "
             "round chest door with tiny glowing pendulum-heart, oversized winding key on his back, cream clock-hand scarf #F7EEDB, short stubby legs")
TOCK_VIS = ("Tock: palm-sized pocket-watch hummingbird, brass watch-case body, cream face, teal enamel back #1F6F78, two tiny brass gear wings, "
            "one round monocle lens, clock-hand tail")
WREN_VIS = ("Keeper Wren: elderly clockmaker, silver hair in a brass gear-bun, patched teal-and-cream coat with tiny clock faces, amber shawl #F5A65B, "
            "round spectacles, warm brown skin, copper kettle")
MORROW_VIS = ("Morrow: gentle tall traveller made of layered dusk-violet #B58CFF and indigo paper-thin clock pages, soft unfinished paper edges, "
              "two calm star-like cream eyes, small satchel of borrowed moments, no sharp teeth, no weapons, not monstrous")
CREATURE_VIS = {
    "Frost Finch": "tiny round frost-blue #BFE7F2 songbird with cream chest, amber beak, clockwork wing hinges, curled teal crest",
    "Bell Beetle": "small friendly round beetle with polished brass bell shell, tiny gear legs, teal glass underbelly, cream smiling face",
    "Moss Snail": "gentle round snail with mossy spiral shell shaped like a tiny geared fern, cream body, amber eye stalks",
    "Lantern Moth": "small round friendly dusk-violet moth with aqua eye-spots on wings, glowing amber lantern-like fuzzy body, tiny brass antennae, cream collar",
    "Snow Hare": "plump round snow-white hare, powder-blue shaded fur, long brass-tipped ears, tiny teal knitted scarf, moss-green paw pads",
    "Dawn Tortoise": "gentle round tortoise with sunrise-gold and aqua clock-face shell, mossy green feet, tiny gear-pattern scales, warm amber eyes",
}
GIANT_VIS = ("the Sleeping Giant: mountain-sized gentle stone-and-brass giant curled around a valley, mossy terraces on its back, glowing heart-lantern in its chest, "
             "round closed eyes opening to warm gold pupils, brass pendulum pendant on a cord")
SHEET_TOKENS = {
    "Pendo": PENDO_VIS, "Tock": TOCK_VIS, "Wren": WREN_VIS, "Morrow": MORROW_VIS, "Giant": GIANT_VIS,
    **CREATURE_VIS,
}

ANIMS = []

def sheet(id, target, trigger, description, frames, cols, rows, frame_size, fps, loop, sound, haptic, priority,
          reduced, interrupt, sentence, sheet_token=None):
    dur = round(frames / fps * 1000)
    ANIMS.append({
        "id": id, "target": target, "trigger": trigger, "description": description, "duration_ms": dur,
        "easing": "frame-by-frame sprite sheet (timing baked)",
        "loop": loop, "layers": "sprite sheet", "interrupt": interrupt, "reduced": reduced, "sound": sound,
        "haptic": haptic, "priority": priority, "kind": "sheet", "frames": frames, "cols": cols, "rows": rows,
        "frame_size": frame_size, "fps": fps, "sheet_token": sheet_token, "sheet_sentence": sentence,
    })

def proc(id, target, trigger, description, duration_ms, easing, loop, layers, interrupt, reduced, sound, haptic,
         priority, anchor=""):
    ANIMS.append({
        "id": id, "target": target, "trigger": trigger, "description": description, "duration_ms": duration_ms,
        "easing": easing, "loop": loop, "layers": layers, "interrupt": interrupt, "reduced": reduced, "sound": sound,
        "haptic": haptic, "priority": priority, "kind": "procedure", "anchor": anchor,
    })

# ---------------------------------------------------------------------------
# Generated frame sheets: characters (ANM-CHAR-001..027)
# ---------------------------------------------------------------------------
sheet("ANM-CHAR-001", "Pendo", "Idle in gameplay/dialogue", "Pendo idle loop: settles on his feet, chest pendulum-heart sways gently, one blink, key turns a quarter notch.",
      6, 6, 1, "512x512", 8, True, "SFX-CHAR-001", "None", "P2",
      "static standing pose with soft outline breathing; blink omitted", "Any move/nudge/jump interrupts; resets to frame 0 cleanly",
      "Idle loop of Pendo standing on a brass floor line; chest pendulum-heart swings left-centre-right-centre-left-centre; soft blink on frames 3-4; winding key ticks one quarter turn; loop frame 6 returns seamlessly to frame 1; anchor at feet center-bottom; no background.", "Pendo")
sheet("ANM-CHAR-002", "Pendo", "Move left/right while grounded", "Pendo walk cycle: short quick steps, key bobbing, scarf trailing, one arm swinging.",
      8, 8, 1, "512x512", 12, True, "SFX-CHAR-002", "None", "P2",
      "static neutral walk pose; no bob", "Direction change reverses in place; jump/pause cancels",
      "Walk-cycle sprite sheet, 8 frames left-to-right in a single row, 512x512 each; Pendo walks toward the right in profile with short stubby steps, chest pendulum swinging, key bobbing up-down, cream scarf trailing; frame 8 loops seamlessly to frame 1; feet aligned on a common ground line at y=88 percent; no background.", "Pendo")
sheet("ANM-CHAR-003", "Pendo", "Jump pressed while grounded or in coyote window", "Pendo jump: squash, spring up, arms tucked, scarf lifting.",
      4, 4, 1, "512x512", 12, False, "SFX-CHAR-003", "None", "P2",
      "single upward pose held as static sprite with outline", "Landing animation interrupts; returns to idle/fall",
      "Jump sprite sheet, 4 frames left-to-right, 512x512 each; frame 1 squash, frame 2 spring launch with key trailing, frame 3 rising with arms tucked, frame 4 apex float with scarf lifted; Pendo faces right; transparent background; common feet anchor at bottom center.", "Pendo")
sheet("ANM-CHAR-004", "Pendo", "In air moving downward", "Pendo fall loop: gentle wobble, scarf and key trailing upward, worried-but-calm eyes.",
      2, 2, 1, "512x512", 10, True, "SFX-CHAR-004", "None", "P2",
      "single falling pose held static", "Landing cancels immediately",
      "Fall-loop sprite sheet, 2 frames left-to-right, 512x512 each; Pendo descending with arms slightly out, scarf and key trailing upward, legs tucked, eyes calm; two frames form a gentle side-to-side wobble loop; transparent background.", "Pendo")
sheet("ANM-CHAR-005", "Pendo", "Landing after jump/fall", "Pendo land: soft squash, key bounces once, scarf settles, tiny dust puff from the feet.",
      3, 3, 1, "512x512", 12, False, "SFX-CHAR-004", "None", "P2",
      "single squash pose for 120 ms then static idle", "Move/jump cancels after frame 1",
      "Landing sprite sheet, 3 frames left-to-right, 512x512 each; frame 1 deep squash with key dipping, frame 2 rebound with dust puff at feet, frame 3 recovered near-idle; Pendo faces right; transparent background.", "Pendo")
sheet("ANM-CHAR-006", "Pendo", "Nudge Left accepted", "Pendo nudge-left: plants feet, leans left, swings a small brass tuning key-hand left with a bright arc.",
      5, 5, 1, "512x512", 12, False, "SFX-CHAR-005", "HAP-002", "P1",
      "single lean-left pose with static arrow-free arc outline", "Cannot interrupt 80 ms wind-up; ends by 417 ms into idle",
      "Nudge-left action sprite sheet, 5 frames left-to-right, 512x512 each; Pendo faces LEFT, plants both feet, winds up, and pushes a small brass key-wand outward to the left with a small arc of golden light from the wand; cheek determined, scarf swinging; transparent background; feet anchored bottom-center.", "Pendo")
sheet("ANM-CHAR-007", "Pendo", "Nudge Right accepted", "Pendo nudge-right: mirrored nudge-left, pushes right with a golden ring arc.",
      5, 5, 1, "512x512", 12, False, "SFX-CHAR-005", "HAP-002", "P1",
      "single lean-right pose with static arc outline", "Cannot interrupt 80 ms wind-up; ends by 417 ms",
      "Nudge-right action sprite sheet, 5 frames left-to-right, 512x512 each; Pendo faces RIGHT, plants both feet, winds up, and pushes a small brass key-wand outward to the right with a small arc of golden light; determined expression, scarf swinging; transparent background; feet anchored bottom-center; not a mirror of any other frame order.", "Pendo")
sheet("ANM-CHAR-008", "Pendo", "Room Complete / chapter milestone", "Pendo cheer: hops, arms up, key spins, chest pendulum-heart flares gold, scarf swirls.",
      6, 6, 1, "512x512", 8, False, "SFX-CHAR-007", "HAP-005", "P1",
      "single joyful pose with static halo ring", "Loops once then holds final pose; skip jumps to final pose",
      "Celebration sprite sheet, 6 frames left-to-right, 512x512 each; Pendo crouches, springs into a happy hop with arms raised, key spinning on back, chest pendulum-heart flaring warm gold, scarf swirling, eyes curved in joy; last frame holds a proud pose with one arm raised; transparent background.", "Pendo")
sheet("ANM-CHAR-009", "Pendo", "Rewind starts (post-rewind arrival pose)", "Pendo rewind: curls into a little clockwork ball, spins once, uncurls dazed-but-fine with key ticking backward.",
      6, 6, 1, "512x512", 10, False, "SFX-CHAR-008", "HAP-006", "P1",
      "single calm curled pose with fade, no spin", "Played once; input returns after 800 ms total rewind flow",
      "Rewind comfort sprite sheet, 6 frames left-to-right, 512x512 each; Pendo curls arms around his knees into a round clockwork ball, rotates one gentle half-turn, uncurls with a tiny shake and a calm blink, key ticking backwards slightly; no fear or pain; soft aqua-cream fade ring; transparent background.", "Pendo")
sheet("ANM-CHAR-010", "Pendo", "Time Lock accepted (pin or unpin)", "Pendo pin-time: plants feet at the Chronal post, touches a palm to the post dial, a small lock-ring pulses, then relaxes.",
      5, 5, 1, "512x512", 10, False, "SFX-CHAR-006", "HAP-002", "P1",
      "single hand-on-post pose with static lock-ring outline", "Played once; ends in idle by 500 ms",
      "Time Lock action sprite sheet, 5 frames left-to-right, 512x512 each; Pendo stands at a small brass pedestal edge, places one palm on its dial, a soft amber-or-aqua ring pulse travels up his arm, then he nods and lowers his hand; calm focused expression; transparent background; feet anchored bottom-center.", "Pendo")
sheet("ANM-CHAR-011", "Pendo", "Grounded on moving Clock Lift or platform", "Pendo ride loop: braced stance, knees slightly bent, scarf and key balancing with the movement.",
      2, 2, 1, "512x512", 5, True, "SFX-CHAR-002", "None", "P2",
      "single braced static pose", "Stepping off cancels into idle",
      "Ride-loop sprite sheet, 2 frames left-to-right, 512x512 each; Pendo balances on a moving platform with knees slightly bent, arms out a little, scarf and key swaying gently in opposition; two frames form a slow balance loop; transparent background; feet on common ground line.", "Pendo")
sheet("ANM-CHAR-012", "Tock", "Tock idle hover", "Tock idle loop: hovers by Pendo's shoulder, wings blur softly, monocle glints, tail ticks.",
      4, 4, 1, "256x256", 5, True, "SFX-CHAR-010", "None", "P3",
      "static hovering pose with tiny outline bob", "Any guide/cheer/worry animation interrupts cleanly",
      "Idle hover loop of Tock the pocket-watch hummingbird, 4 frames left-to-right, 256x256 each; wings alternate up/down in a soft blur, tail clock-hand ticks, monocle glints once per loop, body bobs 4 px; frame 4 loops to frame 1; transparent background.", "Tock")
sheet("ANM-CHAR-013", "Tock", "Tutorial/hint guide prompt", "Tock guide-point: turns, extends one wing toward a target, nods twice.",
      4, 4, 1, "256x256", 10, False, "SFX-CHAR-011", "None", "P2",
      "static point pose", "Returns to hover after 400 ms",
      "Guide-point sprite sheet of Tock, 4 frames left-to-right, 256x256 each; Tock turns toward screen-right, raises one wing to point, bobs twice with an encouraging nod, monocle wide; transparent background.", "Tock")
sheet("ANM-CHAR-014", "Tock", "Room complete / player success", "Tock cheer: loop-the-loop, wings spread, tiny brass sparkles, happy open beak.",
      4, 4, 1, "256x256", 8, False, "SFX-CHAR-012", "None", "P2",
      "single happy spread-wing pose with static sparkle", "Ends in hover after 500 ms",
      "Cheer sprite sheet of Tock, 4 frames left-to-right, 256x256 each; Tock loops upward once, spreads both gear-wings, opens beak in a happy chirp, tiny brass sparkles trail; transparent background.", "Tock")
sheet("ANM-CHAR-015", "Tock", "3-rewind hint offer / player stuck", "Tock worry: tilts head, tucks wings, holds a tiny key, soft concerned brow, never scolding.",
      3, 3, 1, "256x256", 7, False, "SFX-CHAR-013", "None", "P3",
      "single gentle worried pose, static", "Dismiss/hint opens returns to hover",
      "Gentle worry sprite sheet of Tock, 3 frames left-to-right, 256x256 each; Tock tilts head, tucks wings close, holds a tiny brass key with both wings, brows tilted with care not anger; soft teal-and-cream palette; transparent background.", "Tock")
sheet("ANM-CHAR-016", "Wren", "Frozen Village Past-state witness", "Wren past-idle: pours tea from the copper kettle, frozen steam curl hangs in the air, tiny frost glints, warm amber halo; slow loop.",
      4, 4, 1, "384x384", 5, True, "SFX-CHAR-014", "None", "P3",
      "static Past Wren pose with amber circle badge outline", "Story overlay close fades out; no interruption mid-hold",
      "Past-moment idle loop of Keeper Wren, 4 frames left-to-right, 384x384 each; she tilts a copper kettle with a thin frozen curl of steam hanging in mid-air, tiny frost sparkles, warm amber rim light, subtle breath motion; frame 4 loops to frame 1; transparent background.", "Wren")
sheet("ANM-CHAR-017", "Wren", "Frozen Village Future/restored witness", "Wren future-idle: kettle steaming freely, icicles melting into sparkles, warm smile, rosy cheeks; slow loop.",
      4, 4, 1, "384x384", 5, True, "SFX-CHAR-014", "None", "P3",
      "static Future Wren pose with aqua diamond badge outline", "Story overlay close fades out",
      "Future-moment idle loop of Keeper Wren, 4 frames left-to-right, 384x384 each; kettle lid lifting with free curling steam, tiny melt-drops turning into sparkles, warm smile, rosy cheeks, soft cream-gold window light; frame 4 loops to frame 1; transparent background.", "Wren")
sheet("ANM-CHAR-018", "Wren", "Rescue / chapter thanks", "Wren thanks: sets the kettle down, clasps hands, bows head warmly, a tiny bloom appears at her feet.",
      6, 6, 1, "384x384", 7, False, "SFX-CHAR-014", "HAP-004", "P2",
      "single hands-clasped pose with static bloom", "Plays once, holds final frame until overlay closes",
      "Thank-you sprite sheet of Keeper Wren, 6 frames left-to-right, 384x384 each; she sets the copper kettle down, clasps both hands, bows her head with a warm closed-eye smile, and a tiny amber blossom blooms beside her feet; transparent background.", "Wren")
sheet("ANM-CHAR-019", "Morrow", "Chapter 3–4 appearances, veiled", "Morrow veiled-idle: floats gently, paper-thin edges flickering, star eyes dim, loose page silhouettes drift away and return; slow, wistful, not scary.",
      4, 4, 1, "512x512", 3, True, "SFX-CHAR-015", "None", "P3",
      "static calm veiled Morrow pose with dashed outline", "Story overlay close fades out; dialogue skip holds final frame",
      "Veiled idle loop of Morrow, 4 frames left-to-right, 512x512 each; tall slender figure of layered dusk-violet #B58CFF and indigo paper-thin clock pages, soft unfinished edges, two calm star-like cream eyes, satchel clasped shut, loose small paper silhouettes drifting away and softly back; gentle, lonely, never frightening; transparent background.", "Morrow")
sheet("ANM-CHAR-020", "Morrow", "Finale softens / Keeper of the Pause", "Morrow softens: paper edges warm with lavender-gold mantle, star eyes brighten into a gentle smile, small sunbeam and leaf float from the open satchel.",
      6, 6, 1, "512x512", 5, False, "SFX-CHAR-015", "HAP-004", "P2",
      "single softened Morrow pose with static lavender-gold mantle", "Plays once; holds final pose for ending overlay",
      "Softening sprite sheet of Morrow, 6 frames left-to-right, 512x512 each; the paper-thin violet edges gain warm lavender-gold rim light and stitched star borders, star eyes brighten with a gentle smile, the satchel opens and a tiny sunbeam curl, green leaf and cup of steam float out and settle as badges on the new mantle; hopeful, never monstrous; transparent background.", "Morrow")
_creatures = [
    ("ANM-CHAR-021", "Frost Finch", "frozen pose defrosts into colour, wings flutter once, hops up with a chirp and a little snow-sparkle"),
    ("ANM-CHAR-022", "Bell Beetle", "frozen pose warms, bell shell rings softly, tiny gear legs wiggle, hops upright with a happy nod and a brass sparkle"),
    ("ANM-CHAR-023", "Moss Snail", "frozen pose thaws, mossy shell unfurls tiny fern leaves, eye stalks rise, slow happy sway with amber sparkles"),
    ("ANM-CHAR-024", "Lantern Moth", "frozen pose warms, wings open showing aqua eye-spots, lantern body glows amber, flaps once upward with soft motes"),
    ("ANM-CHAR-025", "Snow Hare", "frozen pose defrosts, long ears spring up, nose wiggles, hops in place with a tiny scarf bounce and snow sparkle"),
    ("ANM-CHAR-026", "Dawn Tortoise", "frozen pose thaws, clock-face shell ticks forward one notch, warm eyes blink, slow happy head lift with tiny sunrise rays"),
]
for aid, nm, action in _creatures:
    sheet(aid, nm, f"Rescue Moment for {nm}", f"{nm} rescue animation: {action}.", 4, 4, 1, "256x256", 7, False,
          "SFX-CHAR-016", "HAP-004", "P1", "single freed pose with static sparkle and no motion",
          "Plays once; holds final freed pose until room exit/reset",
          f"Rescue sprite sheet of the {nm} ({CREATURE_VIS[nm]}), 4 frames left-to-right, 256x256 each; starts in a pale frost-tinted paused half-state with tiny icicles and a dashed ghost outline, then {action}; ends in a happy full-colour pose; transparent background.", nm)
sheet("ANM-CHAR-027", "Giant", "Grand Harmony complete in LVL-04-03 / LVL-04-04", "Sleeping Giant wake: eyes slowly open from closed arcs to warm gold pupils, moss lifts, heart-lantern brightens, tiny aurora ribbon rises, giant settles with a contented blink.",
      8, 4, 2, "1024x512", 2, False, "SFX-CHAR-017", "HAP-005", "P1",
      "static AWAKE giant illustration with simple 300 ms fade from ASLEEP", "Plays once; holds final AWAKE frame",
      "Wake sprite sheet of the Sleeping Giant, 8 frames arranged 4 columns by 2 rows, left-to-right then top-to-bottom, 1024x512 per frame; mountain-sized gentle stone-and-brass giant curled around a valley, moss terraces, heart-lantern in chest; frames 1-2 eye arcs twitch, frames 3-5 eyes open to warm gold pupils, frames 6-7 heart-lantern blooms gold-aqua and a thin aurora ribbon lifts, frame 8 settles with a contented half-blink; no menace; transparent background.", "Giant")

# ---------------------------------------------------------------------------
# Generated frame sheets: objects (ANM-OBJ-001..015)
# ---------------------------------------------------------------------------
sheet("ANM-OBJ-001", "Drive Drum", "Each valid tooth contact or release", "Drive drum turn: drum rotates one notch, pip seats with a brass click, ring brightens; release adds a spring pop and small burst.",
      4, 4, 1, "256x256", 12, False, "SFX-GP-006", "HAP-001", "P2",
      "final state swap (pip count changes) with 80 ms flash", "New contact restarts from current notch frame; release from full frame",
      "Drive Drum notch animation sprite sheet, 4 frames left-to-right, 256x256 each; frame 1 drum rests, frame 2 drum rotates a quarter notch with a brass pip seating, frame 3 second pip and a brighter gear ring, frame 4 full three pips with a small aqua-gold spring pop at the output crank; no numerals or text; transparent background.", None)
sheet("ANM-OBJ-002", "Kicker Bell", "Kicker fires", "Kicker bell ring: clapper strikes, bell tilts left-right twice, three cream-gold sound arcs spread, small sparks.",
      4, 4, 1, "256x256", 12, False, "SFX-GP-008", "HAP-003", "P2",
      "static tilted bell with three static arcs for 200 ms", "Re-trigger restarts from frame 2; ends in idle rest",
      "Kicker bell ring sprite sheet, 4 frames left-to-right, 256x256 each; a polished brass bell on a teal bracket is struck by its clapper, tilts, vibrates, and emits three rounded cream-gold sound arcs with tiny sparks; last frame returns near rest; transparent background.", None)
sheet("ANM-OBJ-003", "Harmony Gate", "Harmony latch completes", "Harmony gate open: interlocked rings separate, double doors unfold in a smooth heavy slide, aqua inner light spills, rings re-lock gold at the top.",
      6, 6, 1, "384x512", 10, False, "SFX-GP-012", "HAP-003", "P2",
      "final OPEN/LATCHED sprite swap with 120 ms flash", "Opening is one-way; room reset snaps closed instantly",
      "Harmony Gate opening sprite sheet, 6 frames left-to-right, 384x512 each; ornate brass-and-teal double doors set in a rounded arch with two interlocked ring emblems at the seam; frame 1 closed, frame 2 rings separate with a bright seam, frames 3-5 doors swing open in stages with aqua light spilling, frame 6 doors rest open with golden interlocked rings latched at the top center; transparent background outside arch.", None)
sheet("ANM-OBJ-004", "Swing Bridge", "Bridge mechanism advances step", "Bridge mending: dashed ghost planks solidify one by one with warm golden mend rivets and tiny blossom sprigs; final frame shows full solid span.",
      5, 5, 1, "512x128", 10, False, "SFX-GP-014", "HAP-003", "P2",
      "final SOLID/MENDED sprite swap with 100 ms fade", "Plays once; holds final solid frame",
      "Swing bridge mending sprite sheet, 5 frames left-to-right, 512x128 each; an empty dashed-six-tile-gap marker with end posts fills from left to right with solid oak-and-brass plank segments, golden mend rivets glowing at each seam, vine and tiny pink blossom sprouting on the rail at the final frame; transparent background.", None)
sheet("ANM-OBJ-005", "Echo Blossom", "Collected", "Echo blossom bloom: bud opens petal by petal, gold gear center lights, two tiny leaves lift, a few violet petals float off.",
      4, 4, 1, "128x128", 8, False, "SFX-GP-019", "HAP-004", "P2",
      "final BLOOM sprite swap with static sparkle", "Plays once; holds bloom until Rewind/reset",
      "Echo Blossom bloom sprite sheet, 4 frames left-to-right, 128x128 each; five-petal violet blossom with brass gear center opens from closed bud to full bloom with golden center light, tiny cream star freckles and two floating violet petals; transparent background.", None)
sheet("ANM-OBJ-006", "Anchor Lantern", "Activated (touch)", "Anchor lantern light: glass warms from blue to cream-gold, a tiny pendulum-flame lights inside, small halo blooms, three motes rise.",
      4, 4, 1, "192x320", 8, False, "SFX-GP-020", "HAP-001", "P2",
      "final LIT sprite swap with static halo", "Plays once; re-activation after reset/replay plays again",
      "Anchor Lantern lighting sprite sheet, 4 frames left-to-right, 192x320 each; a wall-and-post brass lantern's blue glass warms to cream-gold as a tiny pendulum-shaped flame lights inside, a soft halo blooms, and three gold motes rise; transparent background.", None)
sheet("ANM-OBJ-007", "Exit Chronolamp", "All required goals satisfied", "Exit chronolamp ready: dark glass warms sunrise-gold, petal shutters open one by one, gear halo begins to turn, a small aqua gem lights.",
      4, 4, 1, "256x384", 7, False, "SFX-GP-023", "HAP-003", "P2",
      "final READY/COMPLETE sprite swap with static glow", "One-way to COMPLETE on exit touch",
      "Exit Chronolamp ready sprite sheet, 4 frames left-to-right, 256x384 each; a tall brass arch-lamp with petal glass shutters; dark blue glass warms to sunrise gold, petals open in stages, a small gear halo turns at the top and an aqua gem lights; final frame is a wide inviting golden bloom; transparent background.", None)
sheet("ANM-OBJ-008", "Chronal pendulum bob", "Continuous while swinging", "Chronal bob pulse loop: soft rim glow breathes in Past amber or Future aqua, small inner circle/diamond glyph pulses, tiny seam shards orbit slowly.",
      4, 4, 1, "320x320", 5, True, "SFX-GP-015", "None", "P3",
      "static glow, no breathing or shard orbit", "Pin freezes on a neutral glow frame; unpin resumes",
      "Chronal bob pulse loop, 4 frames left-to-right, 320x320 each; a circular brass-rimmed bob split into amber Past circle motif on the left and aqua Future diamond motif on the right; rim glow gently brightens and dims while three tiny seam shards drift one step around; frame 4 loops to frame 1; transparent background.", None)
sheet("ANM-OBJ-009", "First Clock hand", "Each dawn quarter phrase", "First Clock hand quarter: the ornate hand sweeps 90 degrees clockwise with a trail of gold-rose light, a clock-face quarter petal brightens, tiny stars wake.",
      4, 4, 1, "512x512", 5, False, "SFX-GP-011", "HAP-003", "P1",
      "final quarter state swap with 150 ms cross-fade", "Next quarter starts from current quarter; cannot go backwards",
      "First Clock hand quarter-turn sprite sheet, 4 frames left-to-right, 512x512 each; an ornate brass clock face with soft dot markers (no numerals) and one decorative crescent-moon-like hand that sweeps 90 degrees clockwise in stages, leaving a gold-rose light trail as one quarter-petal on the rim brightens, small four-point stars waking; no letters or numbers; transparent outside the round face.", None)
sheet("ANM-OBJ-010", "Giant heart lantern", "MECH-GIANT latched / awake; idle loop once awake", "Giant heart pulse loop: gentle heartbeat rings expand, petals open and close a fraction, warm gold-aqua core brightens, tiny moss blossoms sway.",
      4, 4, 1, "384x384", 3, True, "SFX-CHAR-017", "None", "P3",
      "static AWAKE lantern pose with no rings", "Loop always; reduced motion holds static frame",
      "Giant heart-lantern pulse loop, 4 frames left-to-right, 384x384 each; a round mossy stone-and-brass lantern shaped like a gentle heart with four open brass petal shutters, warm gold-aqua core; soft ring ripples expand and fade, petals breathe slightly, two tiny moss blossoms sway; frame 4 loops to frame 1; transparent background.", None)
sheet("ANM-OBJ-011", "Static Rift wisp", "Idle when visible", "Rift wisp idle loop: torn-paper spiral slowly rotates and flexes, a few square paper flecks drift, pale cream core breathes; strange, calm, not scary.",
      4, 4, 1, "256x256", 5, True, "None", "None", "P3",
      "static swirl pose with dashed outline", "Touch/touch-burst interrupts; disappears on rewind",
      "Static Rift wisp idle loop, 4 frames left-to-right, 256x256 each; a small swirling torn-paper anomaly of muted violet-grey ribbons around a pale cream core, tiny square flecks drifting, soft dashed outer ring; strange and calm, no eyes, no teeth, not horror; frame 4 loops to frame 1; transparent background.", None)
sheet("ANM-OBJ-012", "Static Rift wisp", "Touched by Pendo", "Rift wisp touch: soft circular puff of paper flecks, core dims, ripple expands; no harsh red or explosion.",
      3, 3, 1, "256x256", 10, False, "SFX-GP-021", "HAP-006", "P2",
      "single soft ripple frame for 150 ms", "Cancels idle immediately; hidden during rewind transition",
      "Static Rift touch burst sprite sheet, 3 frames left-to-right, 256x256 each; the paper spiral loosens into a soft round puff of square flecks and a gentle expanding ripple while the cream core dims; friendly, no fire, no harsh red, not horror; transparent background.", None)
sheet("ANM-OBJ-013", "Time seam ribbon", "Field polarity switches after seam", "Time seam sweep: translucent ribbon of amber circles and aqua diamonds sweeps across the field, cream seam line travels, small shards settle.",
      5, 5, 1, "512x128", 17, False, "SFX-GP-015", "None", "P2",
      "static 100 ms colour-and-symbol wash with no sweep", "One-shot per switch; new switch restarts cleanly",
      "Time seam sweep sprite sheet, 5 frames left-to-right, 512x128 each; a wide translucent horizontal ribbon transitions from Past amber circles on the left to Future aqua diamonds on the right while a bright cream seam line and small paper shards sweep from left to right and settle; translucent enough to read gameplay behind; transparent background.", None)
sheet("ANM-OBJ-014", "Tempo Post", "Player enters range or wakes a pendulum", "Tempo post awaken: top ring lights, two small chevrons rise, dial clears, soft pulse runs down the pedestal.",
      4, 4, 1, "256x384", 11, False, "SFX-GP-024", "None", "P2",
      "final READY sprite swap with static glow", "Leaving range reverses after 200 ms",
      "Tempo Post awaken sprite sheet, 4 frames left-to-right, 256x384 each; ornate brass pedestal, top ring lights from dim to warm brass-aqua, two small upward chevrons rise, a soft pulse runs down to the footplate; no letters; transparent background.", None)
sheet("ANM-OBJ-015", "Platform / state object", "State object becomes solid after a field switch", "Platform restore: a ghost dashed state object settles into solid colour from left to right, small gold rivet sparkles, stable shadow appears.",
      4, 4, 1, "512x96", 7, False, "SFX-GP-016", "None", "P2",
      "instant swap from ghost to solid with static outline when reduced motion is on", "Interruptible by reverse field switch; ends in solid or ghost state",
      "State object restore sprite sheet, 4 frames left-to-right, 512x96 each; a dashed translucent aqua blueprint platform solidifies from left to right into a warm regional solid platform with gold rivet sparkles and a soft drop shadow; final frame fully solid; transparent background.", None)

# ---------------------------------------------------------------------------
# Procedural UI and screen animations (ANM-UI-001..070)
# ---------------------------------------------------------------------------
def ui(num, target, trigger, desc, dur, ease, loop=False, anchor="", reduced="no motion; instant state change or static highlight", sound="", haptic="None", priority="P2", interrupt="Interruptible by navigation; snaps to final state"):
    proc(f"ANM-UI-{num:03d}", target, trigger, desc, dur, ease, loop, "UI layer", interrupt, reduced, sound, haptic, priority, anchor)

ui(1, "Screen root", "Screen opened", "Fade from deep teal #071C24 to screen content with a tiny scale-in from 98 percent", 300, "ease-out cubic", anchor="AST-UI-017", sound="SFX-UI-008")
ui(2, "Screen root", "Screen closed", "Fade to deep teal #071C24", 250, "ease-in quad", sound="SFX-UI-009")
ui(3, "Popup panel", "Popup opens", "Panel scales 94 to 100 percent and fades in over dimmed backdrop; shadow grows from E1 to E2", 220, "back-out 1.4", anchor="AST-UI-017", sound="SFX-UI-008")
ui(4, "Popup panel", "Popup closes", "Panel scales 100 to 96 percent and fades out; backdrop clears", 180, "ease-in quad", sound="SFX-UI-009")
ui(5, "Toast", "Toast appears", "Toast slides up 24 px and fades in at top-right below HUD; auto-dismiss timer starts", 200, "ease-out cubic", anchor="AST-UI-018", sound="SFX-UI-008")
ui(6, "Toast", "Toast times out or dismissed", "Toast slides up 12 px and fades out", 160, "ease-in quad")
ui(7, "All buttons", "Idle ambient while interactive", "Subtle 1.5 px vertical breathing and a soft highlight drift across the top-left bevel; 1.8 s loop; paused offscreen and in reduced motion", 1800, "sine in-out", True, anchor="AST-UI-010", reduced="no idle loop; static button", priority="P3")
ui(8, "All buttons", "Pointer hover / first focus", "Brightness rises 6 percent, top-left highlight strengthens, 1 px lift and glow bloom over 100 ms", 100, "ease-out quad", anchor="AST-UI-010", sound="SFX-UI-001")
ui(9, "All buttons", "Focused via keyboard/gamepad", "Focus ring #8BE9FF pulses from 80 to 100 percent opacity with a 2 px halo; applied to every interactive component", 900, "sine in-out", True, anchor="AST-UI-029", reduced="static solid #8BE9FF ring, no pulse", priority="P2")
ui(10, "All buttons", "Press down", "Element translates down by its bevel height (primary 10 px, secondary 8 px, icon 8 px, tab 4 px) within 70 ms; shadow shrinks; highlight dims", 70, "ease-out quad", anchor="AST-UI-010", sound="SFX-UI-002", priority="P1")
ui(11, "All buttons", "Release / logical activation", "Element springs back up by bevel height with 12 percent overshoot and settles in 180 ms; shadow restores; success flash may follow", 180, "spring (stiffness 420, damping 26)", anchor="AST-UI-010", sound="SFX-UI-002", priority="P1")
ui(12, "All buttons", "Disabled state entered", "Instant swap to disabled plate; breathing loop stops; no pointer/hover response; focus may land with tooltip explaining why", 0, "step", anchor="AST-UI-011", reduced="same instant swap")
ui(13, "Locked buttons/cards/nodes", "Activation attempted while locked", "Horizontal damped wiggle 0 -> -4 -> +3 -> 0 px over 300 ms plus a small lock rim flash and locked SFX; never harsh", 300, "ease-in-out sine x3", anchor="AST-UI-012", reduced="static lock rim pulse + caption", sound="SFX-UI-013")
ui(14, "Buttons / confirm actions", "Action succeeds", "Brief cream-gold rim flash and a small upward spark, returning to default in 350 ms", 350, "ease-out cubic", anchor="AST-UI-010", reduced="static success outline for 350 ms", sound="SFX-UI-010")
ui(15, "Buttons / forms", "Invalid action on an enabled control", "Horizontal shake -6 -> +5 -> -3 -> 0 px over 280 ms with soft coral rim", 280, "ease-in-out sine x3", anchor="AST-UI-011", reduced="static coral rim and error caption, no shake", sound="SFX-UI-012")
ui(16, "Icon buttons", "Selected/hover/press state change", "Cross-fade between icon-button plates in 150 ms with 4 px glow pulse", 150, "ease-out quad", anchor="AST-UI-012", sound="SFX-UI-001")
ui(17, "Toggle", "Toggled", "Knob slides across the pill in 160 ms with a 6 px overshoot; track cross-fades OFF to ON; pip color swaps", 160, "back-out 1.3", anchor="AST-UI-013", reduced="instant knob swap, no slide", sound="SFX-UI-004", priority="P1")
ui(18, "Toggle", "Focused", "Focus ring pulses as in ANM-UI-009", 900, "sine in-out", True, anchor="AST-UI-029", reduced="static focus ring")
ui(19, "Tabs", "Tab selected", "Selected tab lifts 4 px, underline gem slides under it in 180 ms, content panel cross-fades 120 ms", 180, "ease-out cubic", anchor="AST-UI-015", sound="SFX-UI-007")
ui(20, "Slider knob", "Dragging", "Knob follows pointer/stick immediately with a 60 ms catch-up spring and tiny tick marks every 5 percent", 60, "linear", anchor="AST-UI-014", reduced="instant value follow, no spring", sound="SFX-UI-006")
ui(21, "Cards / list rows", "Selected", "Card lifts 6 px with a 160 ms ease-out and bright #F2C96B rim glow", 160, "ease-out quad", anchor="AST-UI-016", reduced="static selected rim, no lift", sound="SFX-UI-001")
ui(22, "Locked card", "Activation attempted", "Card wiggles 4 px and shows a dashed lock stitch pulse; locked caption", 300, "ease-in-out sine x3", anchor="AST-UI-016", reduced="static lock badge + caption", sound="SFX-UI-013")
ui(23, "Scroll view", "Reach top/bottom edge", "Content overscrolls 12 px and springs back over 200 ms", 200, "spring (stiffness 360, damping 24)", anchor="AST-UI-017", reduced="no overscroll")
ui(24, "Progress bars / phrase pips", "Value increases", "Fill extends to new value over 300 ms with ease-out and a small highlight sweep", 300, "ease-out cubic", anchor="AST-UI-020", reduced="instant fill update with numeric label change", sound="SFX-UI-006")
ui(25, "Sync Lane markers", "Always during PLAYING while lanes visible", "Each beat marker travels right toward the strike line at 120 px/s (PARAM-016), spawning 2 beats ahead; markers are spaced exactly by T/2 in game time", 1000, "linear", True,
   anchor="AST-UI-021", reduced="markers remain at exact game-time positions (essential information); remove trails and glow pulse only", priority="P1",
   interrupt="Lanes pause/freeze exactly with the simulation; resume continues from same positions")
ui(26, "Sync Lane frame", "Linked pendulums match within W", "Frame rim glows aqua and match icon pulses once over 240 ms; repeats at most once per 0.5 s", 240, "ease-out quad", anchor="AST-UI-020", reduced="static match frame + 'MATCH' label", sound="SFX-GP-010")
ui(27, "Sync Lane ghost preview", "Catch preview valid (SYNC)", "Ghost marker and 'SYNC' chip pulse gently with gold rim (opacity 75-100 percent) every 300 ms while valid", 300, "sine in-out", True, anchor="AST-UI-021", reduced="static ghost marker + solid 'SYNC' chip, no pulse", priority="P1")
ui(28, "Sync Lane marker", "Marker crosses strike line", "Marker flashes and shrinks into the line over 120 ms; small ring expands once", 120, "ease-out quad", anchor="AST-UI-021", reduced="marker colour/check swap for 120 ms, no expansion", sound="SFX-GP-024")
ui(29, "Sync Lanes panel", "Lanes shown (entering linked post or toggled on)", "Panel slides up 32 px and fades in over 200 ms; markers start at true positions", 200, "ease-out cubic", anchor="AST-UI-020", reduced="instant show, no slide")
ui(30, "Sync Lanes panel", "Lanes hidden", "Panel slides down 24 px and fades out over 160 ms", 160, "ease-in quad", anchor="AST-UI-020", reduced="instant hide")
ui(31, "Chapter stamp / seal", "Awarded on overlay", "Brass seal presses down 8 px with a 6 percent squash, ink-like ring pops, tiny sparks", 700, "back-out 1.5", anchor="AST-UI-027", reduced="static seal fade-in 150 ms, no press", sound="SFX-UI-018")
ui(32, "Echo Shelf card", "Flipped/revealed", "Card rotates around Y from 0 to 180 degrees over 320 ms (scale X 1 -> 0.05 -> 1 with face swap at midpoint)", 320, "ease-in-out cubic", anchor="AST-UI-028", reduced="instant face swap with 120 ms cross-fade", sound="SFX-UI-017")
ui(33, "Echo Shelf card", "Newly unlocked card revealed", "Card rises 16 px, rim glows, three small petals drift up; once per open", 400, "ease-out cubic", anchor="AST-UI-028", reduced="static rim glow + 'NEW' chip, no particles", sound="SFX-UI-016")
ui(34, "Save chip", "Save write succeeds", "Save icon pulses 104 percent and a small ring fades; text 'Progress saved' appears 1.5 s", 300, "ease-out quad", anchor="AST-UI-019", reduced="static icon swap and text, no pulse", sound="SFX-UI-020")
ui(35, "Tutorial hand", "Coach step active", "Hand taps downward 12 px and back at 0.7 s loop with a soft tap ring", 700, "ease-in-out sine", True, anchor="AST-UI-025", reduced="static hand + static ring, no bounce", sound="SFX-UI-001")
ui(36, "Tutorial arrow", "Coach step active", "Arrow bounces 16 px toward target at 0.6 s loop", 600, "ease-in-out sine", True, anchor="AST-UI-025", reduced="static arrow", priority="P3")
ui(37, "Tutorial highlight ring", "Coach step active", "Ring expands 90 to 110 percent and fades at 1.2 s loop", 1200, "sine in-out", True, anchor="AST-UI-025", reduced="static ring", priority="P3")
ui(38, "Tutorial nudge", "Wrong/ignored input during tutorial", "Gentle 6 px side-to-side head/wand wobble on the prompt target with soft two-note 'not yet' cue; never blocks", 400, "ease-in-out sine x2", anchor="AST-UI-025", reduced="static prompt outline + caption", sound="SFX-GP-025")
ui(39, "Key prompt chip", "Matching key/button held/pressed", "Chip depresses 4 px and rim lights cream-gold for 100 ms", 100, "ease-out quad", anchor="AST-UI-024", reduced="static active rim", sound="SFX-UI-002")
ui(40, "Time state badge", "Field polarity changes (post-seam)", "Badge flips over 240 ms with amber circle or aqua diamond facing front; caption swaps at midpoint; no colour-only change", 240, "ease-out cubic", anchor="AST-OBJ-016", reduced="instant icon + caption swap, no flip", sound="SFX-GP-015", priority="P1")
ui(41, "Pin badge", "Time Lock toggled", "Small padlock/lock-ring snaps 90 degrees into place over 200 ms with a brief ring pulse", 200, "back-out 1.3", anchor="AST-UI-012", reduced="instant lock icon swap", sound="SFX-GP-017")
ui(42, "Hint offer chip", "3-rewind assist offered", "Chip slides in from right 24 px and fades; auto-fades after 6 s; never intercepts input", 220, "ease-out cubic", anchor="AST-UI-018", reduced="instant appear with 6 s static display", sound="SFX-CHAR-011")
ui(43, "Story overlay", "Beat opens", "Frame slides up 28 px and fades in over 300 ms; portrait fades in 200 ms later", 300, "ease-out cubic", anchor="AST-UI-026", reduced="instant or 120 ms fade, no slide", sound="SFX-UI-022")
ui(44, "Story overlay", "Beat closes", "Frame slides down 20 px and fades out over 220 ms", 220, "ease-in quad", anchor="AST-UI-026", reduced="instant or 120 ms fade", sound="SFX-UI-023")
ui(45, "Story text", "Line advances or type-on completes", "Current line completes type-on instantly; next line slides 8 px and fades in over 120 ms", 120, "ease-out quad", anchor="AST-UI-026", reduced="instant text swap", sound="SFX-UI-022", priority="P3")
ui(46, "Canvas / layout", "Resolution or safe-area changes", "Reflow layout instantly; no tween; any in-flight card flip completes", 0, "step", anchor="AST-UI-017", reduced="same")
ui(47, "Focus marker", "Focus moves between controls", "Focus bracket slides 90 ms ease-out to the new control's bounds; old focus ring fades", 90, "ease-out quad", anchor="AST-UI-029", reduced="instant focus ring move", sound="SFX-UI-021", priority="P2")
ui(48, "Chapter restoration overlay", "Chapter milestone begins", "Deep teal curtain washes down from top over 800 ms with a soft dim and quiet dip; simulation is paused", 800, "ease-in-out cubic", anchor="AST-UI-027", reduced="300 ms fade to static card", sound="MUS-009", priority="P1")
ui(49, "Chapter restoration overlay", "Curtain complete", "Restored region diorama reveals behind the seal while STAGE panels cross-fade; caption lines type on; 2.4 s; skippable", 2400, "ease-out cubic", anchor="AST-UI-027", reduced="static before/after card with caption, no animated reveal", sound="MUS-009")
ui(50, "Room complete sequence", "Complete latched", "Brief 0.35x slow-motion ramp on world presentation for 600 ms (domain complete, input locked); camera eases back 5 percent", 400, "ease-out quad", anchor="AST-UI-027", reduced="no slow-mo, no camera move; 150 ms card fade", sound="SFX-GP-023", priority="P1")
ui(51, "Room complete ribbons", "Payoff begins", "Clock-bloom confetti and ribbons fall/fan across screen for 1.5 s with quiet-dip setup; stops on skip", 1500, "ease-out quad", anchor="AST-VFX-005", reduced="static ribbon card, no particles", priority="P3")
ui(52, "Afterglow buttons", "Payoff complete", "Seal and summary settle; Continue/Atlas buttons rise 12 px and fade in over 300 ms; Continue focused first", 300, "ease-out cubic", anchor="AST-UI-010", reduced="instant appear, focus ring static", sound="SFX-UI-010")
ui(53, "Rewind overlay", "Rewind triggered", "Soft aqua-teal swirl closes from screen edges around a small lantern spark for 500 ms; reduced-motion fallback fades instead", 500, "ease-in-out quad", anchor="AST-VFX-012", reduced="250 ms teal fade with lantern icon, no swirl", sound="SFX-GP-022", priority="P1")
ui(54, "Rewind overlay", "Mid rewind (arrival)", "Fade from teal back to gameplay with a small lantern bloom at Anchor; 300 ms settle", 300, "ease-out quad", anchor="AST-OBJ-011", reduced="200 ms fade only", sound="SFX-GP-020")
ui(55, "Rewind overlay", "Overlay cleanup", "Clear residual vignette and re-enable HUD in 250 ms; input already enabled by 800 ms end-to-end", 250, "ease-out quad", anchor="AST-UI-019", reduced="instant cleanup")
ui(56, "Undo action", "Undo pressed with history", "Screen content (world layer only) spins backward 1/12 turn around center and settles in 220 ms; vignette pulse; HUD stays fixed", 220, "ease-out cubic", anchor="AST-UI-035", reduced="static snapshot flash/label 'Undo', no spin", sound="SFX-GP-022")
ui(57, "Reset action", "Reset hold completes or pause Reset confirmed", "Clock-hand wipe: a soft radial clock sweep clears world layer in 320 ms; HUD stays fixed", 320, "ease-in-out quad", anchor="AST-UI-036", reduced="180 ms fade, no wipe", sound="SFX-GP-022")
ui(58, "Hint highlight", "Hint card open", "Target object outline pulses at 0.9 s loop (opacity 55-100 percent); paused when hint closed", 900, "sine in-out", True, anchor="AST-VFX-013", reduced="static outline + arrow, no pulse", priority="P2")
ui(59, "Hint card", "Hint opened or tier advanced", "Card slides in from left 24 px and fades; tier pips update; 220 ms", 220, "ease-out cubic", anchor="AST-UI-017", reduced="instant card update", sound="SFX-GP-026")
ui(60, "Pause overlay", "Pause opened", "World layer desaturates 25 percent and blurs 2 px over 200 ms while pause panel scales 96 to 100 percent", 200, "ease-out quad", anchor="AST-UI-017", reduced="no blur/desaturation; static dim 120 ms", sound="SFX-GP-027")
ui(61, "Pause overlay", "Pause closed", "World layer restores sharpness/colour over 180 ms; panel fades", 180, "ease-out quad", anchor="AST-UI-017", reduced="instant restore", sound="SFX-GP-028")
ui(62, "Loading spinner", "Room/chapter loading", "Small brass pendulum arc spinner swings 30 degrees each way in 1 s loop; progress bar fills asynchronously; paused when loading completes", 1000, "sine in-out", True, anchor="AST-UI-002", reduced="static progress bar and percentage text, no spinner", priority="P3")
ui(63, "Credits", "Credits screen opens", "Credits scroll upward at 40 px/s; any input enables fast-forward 4x while held; skippable to end", 60000, "linear", True, anchor="AST-UI-017", reduced="same scroll (user-controlled content), no motion background")
ui(64, "Atlas room node", "Room unlocked", "Node scales 0.9 to 1.06 and settles (500 ms) with a small brass ring pop and path bead lighting", 500, "back-out 1.4", anchor="AST-UI-022", reduced="static unlock glow + 'New' chip", sound="SFX-UI-015")
ui(65, "Atlas path", "Region/path restored", "Restored bead path draws left to right over 600 ms with a moving aqua highlight", 600, "ease-out cubic", anchor="AST-MAP-008", reduced="instant RESTORED bead state, no draw", sound="SFX-UI-015")
ui(66, "Atlas Pendo marker", "Current room changes", "Marker hops along path arcs to the new room node over 400 ms with a tiny landing squash", 400, "ease-in-out cubic + bounce", anchor="AST-MAP-009", reduced="instant marker teleport with static focus ring", sound="SFX-UI-014")
ui(67, "Atlas region", "Chapter newly restored", "Region medallion brightens from STOPPED to RESTORED, a soft gold halo expands once, tiny sparks over 900 ms", 900, "ease-out cubic", anchor="AST-MAP-001", reduced="instant restored medallion + 'Restored' chip", sound="SFX-UI-015")
ui(68, "Atlas ambient", "Atlas idle", "Tiny brass beads along restored paths shimmer in a slow wave (2.4 s loop) and small clouds drift in far layer", 2400, "sine in-out", True, anchor="AST-MAP-001", reduced="no shimmer or drift; static map", priority="P3")
ui(69, "Main menu ambient", "Main menu open/idle", "Gears in the menu diorama turn slowly (12 s loop), dust motes drift, pendulum sways gently 3 degrees; pauses when a popup/settings opens or window loses focus", 12000, "linear", True, anchor="AST-ENV-101", reduced="static background illustration, no gear/dust/pendulum motion", priority="P3")
ui(70, "Main menu Continue chip", "Main menu idle", "Next-stop marker shimmer travels across the Continue card once every 2.2 s; never blocks or highlights purchases (none exist)", 2200, "sine in-out", True, anchor="AST-UI-016", reduced="static next-stop text and icon, no shimmer", priority="P3")

# ---------------------------------------------------------------------------
# Gameplay procedural (ANM-GP-001..019)
# ---------------------------------------------------------------------------
def gp(num, target, trigger, desc, dur, ease, loop=False, anchor="", reduced="final state swap with static outline, no motion", sound="", haptic="None", priority="P1", interrupt="Newest state wins; snaps to analytic domain position"):
    proc(f"ANM-GP-{num:03d}", target, trigger, desc, dur, ease, loop, "World/Gameplay", interrupt, reduced, sound, haptic, priority, anchor)

gp(1, "All pendulums", "Always swinging", "Presentation reads domain phase and k each frame: bob rotates around pivot along arc with horizontal offset k*sin(2*pi*phi) and visual arm length 4 tiles; 60 Hz interpolation; no presentation-driven timing; when pinned, rotation freezes exactly", 0, "analytic / linear", True,
   anchor="AST-OBJ-001", reduced="same analytic swing (essential gameplay information); disable motion-blur/trail/ambient sway only", priority="P0",
   interrupt="Domain state is always authoritative; pause/hint/story/complete freeze the transform at its current value")
gp(2, "Reach ring around pivot", "Player at post of a pendulum, or k changes", "Dotted arc rings show current reach k (solid) and next reach k+1 (dotted) around the pivot; ring pulses once when k changes", 300, "ease-out quad", anchor="AST-UI-021", reduced="static ring with 'k=1/2/3' label", sound="SFX-GP-002")
gp(3, "Nudge arc ripple", "Nudge outcome accepted", "A short ripple of 5 golden spark dots travels along the nudge direction arc from Pendo's post toward the bob; 240 ms; direction matches LEFT/RIGHT nudge", 240, "ease-out quad", anchor="AST-VFX-017", reduced="static arrow-free arc outline + outcome label for 240 ms", sound="SFX-CHAR-005")
gp(4, "Pump feedback", "Outcome = PUMP or MAXED", "Bob rim flashes bright brass/gold, reach ring expands to new k with a small ring pop, float label rises 24 px and fades; 180 ms", 180, "ease-out cubic", anchor="AST-VFX-002", reduced="static rim highlight + persistent label 'PUMP +1' / 'MAX'", sound="SFX-GP-002", haptic="HAP-002")
gp(5, "Brake feedback", "Outcome = BRAKE", "Bob rim flashes soft cream, ring contracts one band with a small inward tick, label rises; 180 ms", 180, "ease-out cubic", anchor="AST-VFX-002", reduced="static rim highlight + persistent label 'BRAKE -1'", sound="SFX-GP-003", haptic="HAP-002")
gp(6, "Catch / reverse feedback", "Outcome = CATCH or REVERSE", "A crisp half-ring snaps around the bob at the turn, the swing arc reverses with a short clack and two opposing chevrons; 260 ms", 260, "back-out 1.3", anchor="AST-VFX-002", reduced="static turn ring + persistent label 'CATCH' / 'REVERSE'", sound="SFX-GP-004", haptic="HAP-002")
gp(7, "Tempo Post range highlight", "Nearest post in range / out of range", "Post ring breathes (opacity 70-100 percent) and key prompt chips fade in near Pendo's feet; leaving range fades out over 200 ms", 200, "ease-out quad", True, anchor="AST-OBJ-004", reduced="static lit ring + key prompt chips", sound="SFX-GP-024", priority="P2")
gp(8, "Drive Drum release lever", "Drum releases at 3 teeth", "Output crank snaps forward 30 degrees, small spring coils, a 6 px pulse travels along the link line to the mechanism; 300 ms", 300, "back-out 1.4", anchor="AST-OBJ-005", reduced="instant output tick + 'STEP' label, no lever snap", sound="SFX-GP-007", haptic="HAP-003")
gp(9, "Kicker rail pulse", "Kicker fires", "A bright aqua-gold bead travels along the curved brass rail from bell to target post in 350 ms; logical effect lands at fire tick, bead is confirmation only; maximum 3 simultaneous rail pulses pooled", 350, "ease-in-out linear", anchor="AST-OBJ-006", reduced="static lit rail line and target post ring, no traveling bead", sound="SFX-GP-009", priority="P2")
gp(10, "Swing Bridge extension", "Bridge mechanism step lands", "Segments extend from left to right with a 400 ms ease-out deck slide and small rivet sparks; collider solid at step tick, visual settles within 400 ms", 400, "ease-out cubic", anchor="AST-OBJ-009", reduced="instant solid segments with 120 ms fade", sound="SFX-GP-014", haptic="HAP-003")
gp(11, "Clock Lift movement", "Lift mechanism step lands", "Lift platform and telescoping column rise one tier over 600 ms with ease-in-out; Pendo rides (carry handled logically at step tick); small gear-turn overlays", 600, "ease-in-out cubic", anchor="AST-OBJ-008", reduced="instant tier snap with 100 ms fade; Pendo still carried", sound="SFX-GP-013", haptic="HAP-003")
gp(12, "Harmony Gate doors", "Harmony latch step lands", "Gate doors slide open over 500 ms with a heavy ease-out; collider removed at latch tick; small dust puffs at jambs", 500, "ease-out cubic", anchor="AST-OBJ-007", reduced="instant open frame with 120 ms fade", sound="SFX-GP-012", haptic="HAP-003")
gp(13, "Chronal field layers", "Field polarity changes after seam", "For each active layer object, ghost layer fades out and solid layer fades in over 300 ms with a quick opacity cross-fade and seam wash; colliders change exactly at switch tick", 300, "ease-out quad", anchor="AST-OBJ-015", reduced="instant 0 ms visibility swap + badge change, no wash", sound="SFX-GP-015", priority="P1")
gp(14, "Pendo safe push-out", "SafePushOut event", "Pendo blinks twice (opacity 40/100 percent) at the new safe position with a small aqua ring under his feet; 240 ms", 240, "linear", anchor="AST-UI-025", reduced="static 'SAFE' outline pulse only", sound="SFX-UI-010", priority="P1")
gp(15, "Chronal bob pin lock", "TIME_LOCK accepted (pin)", "A brass lock ring with two brackets closes around the bob, a small keyhole cap snaps on, glow steadies; 240 ms", 240, "back-out 1.4", anchor="AST-OBJ-003", reduced="instant PINNED sprite + 'LOCKED' label", sound="SFX-GP-017", haptic="HAP-002")
gp(16, "Chronal bob unpin", "TIME_LOCK accepted (unpin)", "Lock ring springs open and shrinks away; bob bobbles 4 degrees and resumes; 200 ms", 200, "ease-out cubic", anchor="AST-OBJ-003", reduced="instant AWAKE sprite + 'UNLOCKED' label", sound="SFX-GP-018", haptic="HAP-002")
gp(17, "First Clock hand / clock face", "HARM-DAWN pulse", "Hand advances one quarter over 800 ms with a gold-rose trail; quarter pip on rim fills; ring hum increases; domain step lands at pulse tick", 800, "ease-out cubic", anchor="AST-ENV-202", reduced="instant quarter hand position + pip fill + caption '1/4'; no trail", sound="SFX-GP-011", haptic="HAP-003", priority="P1")
gp(18, "Finale camera and world", "Fourth dawn phrase completes", "Authored dawn: camera eases back 8 percent, presentation slow-motion 0.5x for 800 ms, sky layers flip to DAWN, aurora ribbons start, giant eyes open; input locked until ending overlay; total authored ending 12 s skippable", 1200, "ease-in-out cubic", anchor="AST-ENV-202", reduced="no slow-mo or pull-back; static DAWN illustration cross-fade 300 ms + captions; same skippable flow", sound="MUS-011", haptic="HAP-005", priority="P0")
gp(19, "Gameplay camera", "Playing (no popup)", "Gentle 2 px vertical breathing drift and 8 px horizontal follow look-ahead on Pendo with 0.15 s lag; camera clamped to room bounds; pauses in hint/story/pause/rewind/complete", 6000, "sine in-out", True, anchor="AST-UI-019", reduced="locked static room framing, no look-ahead or drift", priority="P3")

# ---------------------------------------------------------------------------
# VFX timeline procedures (ANM-VFX-001..012)
# ---------------------------------------------------------------------------
def vfx(num, target, trigger, desc, dur, ease, loop=False, anchor="", reduced="static colour card/outline + caption, no particles or flash", sound="", haptic="None", priority="P2", interrupt="Interruptible; particles decay naturally; no state dependence"):
    proc(f"ANM-VFX-{num:03d}", target, trigger, desc, dur, ease, loop, "World/VFX + UI/VFX", interrupt, reduced, sound, haptic, priority, anchor)

vfx(1, "Colour-combo step 1 Tick", "Small success tick (DM-001/003/015)", "4-6 brass four-point sparks pop from the action point and drift up 18 px while fading; bob/post outline pulses 2 px; C5 note; 100 ms", 100, "ease-out quad", anchor="AST-VFX-001", reduced="static 2 px brass outline for 100 ms + outcome label", sound="SFX-CHAR-005", haptic="HAP-001")
vfx(2, "Colour-combo step 2 Pop", "Small success pop (DM-002/010)", "One amber ring expands from 60 to 108 percent and 8 sparks; object scale 1.0->1.08->1.0; D5 note; 160 ms", 160, "ease-out cubic", anchor="AST-VFX-002", reduced="static amber ring + label for 160 ms", sound="SFX-GP-005", haptic="HAP-002")
vfx(3, "Colour-combo step 3 Burst", "Chain/burst (DM-004/005/007/014)", "Aqua gear-bloom sprite scales 0.5->1.12->1.0 with 12-16 triangular sparks, ≤2 px camera impulse; E5 note; 260 ms", 260, "back-out 1.3", anchor="AST-VFX-003", reduced="static aqua double-ring icon + caption for 260 ms, no sparks/shake", sound="SFX-GP-010", haptic="HAP-003")
vfx(4, "Colour-combo step 4 Chain", "Strong chain/phrase/rescue (DM-006/008/013)", "Two ribbon bursts and linked-ring sprites fan out with 20-24 particles, ≤3 px camera impulse; G5 (A5 on final hop/rescue); 380 ms", 380, "ease-out cubic", anchor="AST-VFX-004", reduced="static linked-chain badge + caption for 380 ms, no particles/shake", sound="SFX-GP-011", haptic="HAP-003")
vfx(5, "Colour-combo step 5 Payoff", "Room complete (DM-017)", "Quiet dip 200 ms -> 40-56 clock-bloom confetti in gold/aqua/violet arcs, ribbon burst, camera pull-back 5 percent with 0.35x slow-mo 600 ms, seal scale 1.0->1.2; A5 arpeggio; total 1800 ms", 1800, "ease-out cubic", anchor="AST-VFX-005", reduced="static gold seal card + afterglow summary; no confetti/slow-mo/pull-back", sound="SFX-GP-023", haptic="HAP-005", priority="P1")
vfx(6, "Colour-combo step 6 Milestone", "Chapter restoration / ending / epilogue (DM-018/020/021/022)", "Quiet dip 200 ms -> concentric halo rings expand 0.6->1.25 with aurora ribbons, petal drift and horizon wash; dawn-amber to aqua; C6 chord; 4500 ms chapters, 10000 ms ending dawn", 4500, "ease-in-out cubic", anchor="AST-VFX-006", reduced="static restored final-state illustration + caption; no rings/wash/particles", sound="MUS-009", haptic="HAP-005", priority="P1")
vfx(7, "Quiet dip", "Immediately before DM-017/018/020/022", "Music ducks -6 dB over 80 ms into a soft pad; high-frequency sparkle emitters pause; world light dims 8 percent; 200 ms; then payoff begins", 200, "ease-in quad", anchor="AST-UI-019", reduced="same audio dip; no visual dim", priority="P2", interrupt="Always completes before payoff; never skipped by input")
vfx(8, "Sync pulse ribbon", "Harmony pulse (DM-005)", "A thin aqua ring travels from the match icon along a gentle arc to the target mechanism with 6 linked ring dots; 350 ms", 350, "ease-in-out quad", anchor="AST-VFX-014", reduced="static lit link line + target outline", sound="SFX-GP-010")
vfx(9, "Time seam wash", "Field switch (DM-009/011)", "A soft translucent wash of old-state colour to new-state colour crosses the field with paper shards; 300 ms; never covers Pendo or markers", 300, "ease-out quad", anchor="AST-OBJ-015", reduced="no wash; instant badge + caption", sound="SFX-GP-016", priority="P2")
vfx(10, "Rescue swirl", "Rescue Moment completes (DM-013)", "Warm amber-aqua blossom swirl of 16 petals rises around the creature while the rescue ring blooms; 600 ms", 600, "ease-out cubic", anchor="AST-VFX-010", reduced="static warm card + 'RESCUED' caption, no swirl", sound="SFX-CHAR-016", haptic="HAP-004")
vfx(11, "Blossom collect burst", "Echo Blossom collected (DM-014)", "12 violet petals and 6 gold sparks fan upward; HUD counter counts 0.4 s; 450 ms", 450, "ease-out cubic", anchor="AST-VFX-011", reduced="static counter increment + blossom final frame, no particles", sound="SFX-GP-019", haptic="HAP-004")
vfx(12, "Hint path shimmer", "Hint open with target highlighted", "3 soft gold arrow-glow dots travel from Pendo toward target on a 0.7 s loop, clearly slower/softer than reward hits; pauses when hint closes", 700, "ease-in-out sine", True, anchor="AST-VFX-013", reduced="static arrow + outline, no traveling dots", sound="SFX-GP-026", priority="P3")

# ---------------------------------------------------------------------------
# Environment ambient loops (ANM-ENV-001..028)
# ---------------------------------------------------------------------------
REGION_AMBIENT = [
    ("Clocktower", "gears turning with tooth glints", "pendulum shadow sway and drifting dust", "chains swaying 2 degrees and lantern warmth", "dust motes and soft light shaft drift", "all gears stop, dust hangs, cold blue"),
    ("Forest", "clouds and canopy sway", "fireflies and leaf glints", "branch sway and blossom drift", "drifting leaves, petals and light shafts", "bare branches still, no fireflies or petals"),
    ("Village", "aurora-like cloud drift and snow fall", "chimney smoke curl and icicle glints", "lantern sway and gentle snowfall", "snow sparkles and steam wisps", "no smoke, still snow, dim windows"),
    ("Bridge", "canyon mist drift and cloud shadows", "rope sway and lantern swing", "banner sway and dust drift", "mist wisps and falling leaf specks", "heavy still mist, no lantern light"),
    ("Railworks", "dusk cloud drift and far signal blinks", "signal lamp pulse and steam curls", "rail pulse dots and cable sway", "steam puffs and drifting sparks", "dark dead signals, no pulses, no steam"),
    ("Giant", "thin aurora ribbons and star twinkle", "giant breathing moss sway and heart-lantern glow", "grass sway and tiny lantern flicker", "aurora ribbons and drifting petals", "dull sky, still moss, dim heart"),
    ("FirstClock", "star-ring rotation and slow sky gradient", "pendulum shadow sway and gear halo glints", "lantern flicker and step dust", "light rays and floating gold dust", "stopped night, dim stars, no rays"),
]
_idx = 1
LAYER_NAMES = ["FAR", "MID", "NEAR", "FOREGROUND"]
for rname, far, mid, near, fg, stopped in REGION_AMBIENT:
    for layer, desc, par in zip(LAYER_NAMES, [far, mid, near, fg], ["0.10", "0.30", "0.60", "1.25"]):
        dur = {"FAR": 30000, "MID": 18000, "NEAR": 12000, "FOREGROUND": 9000}[layer]
        reduced = f"no {layer.lower()} ambient motion; static STOPPED or RESTORED layer art, particles disabled"
        proc(f"ANM-ENV-{_idx:03d}", f"{rname} - {layer.title()} ambient", "Gameplay in region while not paused", f"Looping ambient for {rname} {layer.lower()} layer: {desc}; parallax factor {par}; stops on RESTORED switch from '{stopped}' to active motion; pauses on Pause/Hint/Story/Complete overlays and focus loss; low-cost (max 24 pooled particles on foreground, 0-8 on others)", dur, "linear / sine in-out", True, f"World/Parallax {layer.title()}", "Hard stop and resume from same phase; RESTORED state starts at phase 0", reduced, "", "None", "P3" if layer != "FOREGROUND" else "P2", f"AST-ENV-{100+_idx:03d}")
        _idx += 1

if __name__ == "__main__":
    sheets = [a for a in ANIMS if a["kind"] == "sheet"]
    procs = [a for a in ANIMS if a["kind"] == "procedure"]
    ids = [a["id"] for a in ANIMS]
    assert len(ids) == len(set(ids)), "duplicate ANM ids"
    print("total", len(ANIMS), "sheets", len(sheets), "procedural", len(procs))
    from collections import Counter
    print(Counter(a["id"].split("-")[1] for a in ANIMS))
