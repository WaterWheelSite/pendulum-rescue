"""Structured audio specification for Pendulum Rescue.

SFX rows expand to one prompt per variant; MUSIC rows expand to one prompt per stem/layer.
"""
from __future__ import annotations

SFX = []

def sfx(id, target, action, description, variants, length_ms, pitch, priority, mix_group, substitute, loop=False, envelope="clean attack 5-15 ms, natural decay; no clicks"):
    vlist = [f"v{i}" for i in range(1, variants + 1)] if isinstance(variants, int) else list(variants)
    SFX.append({"id": id, "target": target, "action": action, "description": description, "variants": vlist, "variant_count": len(vlist),
                "length_ms": length_ms, "pitch": pitch, "priority": priority, "mix_group": mix_group,
                "substitute": substitute, "loop": loop, "envelope": envelope})

# Character base SFX (SFX-CHAR-001..017)
sfx("SFX-CHAR-001", "Pendo", "Idle tick", "soft tiny clockwork tick-tock plus a warm marimba note; gentle, friendly, like a pocket watch breathing", 3, 180, "C5 +/- 40 cents", "P3", "Character", "Pendo idle animation and a tiny chest glow pulse; no meaning is carried by sound alone")
sfx("SFX-CHAR-002", "Pendo", "Footstep", "tiny brass boot tap on wood or stone with a soft spring creak; light, rounded, never clicky or harsh", 3, 120, "random pitch 520-620 Hz +/- 3 percent", "P3", "Character", "footstep dust puff and foot contact animation")
sfx("SFX-CHAR-003", "Pendo", "Jump", "short upward spring boing with a rising toy xylophone flick and a tiny key rattle", 2, 220, "A4 to E5 upward glide", "P2", "Character", "jump frame and upward arc lines")
sfx("SFX-CHAR-004", "Pendo", "Land", "soft two-part landing thump on wood/brass with a tiny spring settle and dust puff", 2, 160, "G3 to C4 soft thud", "P2", "Character", "land squash animation and dust puff")
sfx("SFX-CHAR-005", "Pendo", "Nudge effort", "playful little clockwork wind-up chirp and a soft key-wand whoosh; conveys effort and direction without words", 3, 260, "E4 to A4 depending on outcome; +/- 2 percent", "P1", "Character", "nudge wand animation, arc ripple and outcome label")
sfx("SFX-CHAR-006", "Pendo", "Time Lock focus", "warm glassy focus hum with a tiny lock click at the end; calm, steady, two syllables of tone", 2, 420, "D4 to A4 steady fifth", "P1", "Character", "Time Lock arm animation, pin lock ring and 'PAST HELD'/'FUTURE HELD' caption")
sfx("SFX-CHAR-007", "Pendo", "Cheer", "bright happy three-note spring giggles and a little key twirl; warm and childlike, never smug", 2, 680, "C5-E5-G5 major arpeggio", "P1", "Character", "Pendo cheer dance animation, sparkles and seal reveal")
sfx("SFX-CHAR-008", "Pendo", "Rewind", "soft backward clockwork whirr curling down into a cushiony landing tick; reassuring, not dizzy or scary", 2, 520, "G4 down to C4 gentle slide", "P1", "Character", "rewind swirl/fade animation and lantern arrival glow", envelope="soft fade-in 30 ms, cushioned fade-out")
sfx("SFX-CHAR-009", "Pendo", "Soft bump", "tiny padded boing when bumping a wall or ignored prompt; friendly, never a buzzer", 2, 180, "A3 to G3 soft bounce", "P3", "Character", "small wobble animation, no text needed")

# Tock / Wren / Morrow / creatures
sfx("SFX-CHAR-010", "Tock", "Idle chirp", "quick hummingbird clockwork chirp with a tiny wing-whirr and a bright tuning-fork ping", 3, 240, "G5 to C6 quick chirp", "P3", "Character", "Tock hover animation and occasional tiny sparkle")
sfx("SFX-CHAR-011", "Tock", "Guide call", "two-note rising pocket-watch chirp with a soft wing flutter; sounds like a friendly pointer", 3, 320, "E5 to A5", "P2", "Character", "Tock guide-point animation and hint marker")
sfx("SFX-CHAR-012", "Tock", "Cheer", "bright fluttering trill and tiny bell-like giggle, ending with a happy wing pop", 2, 420, "C6-E6 quick trill", "P2", "Character", "Tock cheer loop and brass sparkles")
sfx("SFX-CHAR-013", "Tock", "Worry", "soft lowered two-note hum with a tiny watch tick and a gentle question-lift at the end; caring, not scolding", 2, 300, "A4 to F4 soft fall", "P3", "Character", "Tock worry head tilt and hint-offer chip")
sfx("SFX-CHAR-014", "Wren", "Warm thanks", "warm grandmotherly hummed two-note phrase (non-verbal) with a soft kettle whistle and wooden spoon tock; cozy and grateful", 2, 700, "F4 to C5 warm third", "P2", "Character", "Wren thanks animation, amber bloom and friendly caption")
sfx("SFX-CHAR-015", "Morrow", "Soft release", "breathy glasswind hum that warms from minor to major with a soft reversed bell; lonely then hopeful, never eerie or menacing", 2, 900, "D4 minor third warming to E4 major third", "P1", "Character", "Morrow soften animation; lavender-gold mantle glows; captions show lines", envelope="long soft 120 ms fade-in, 400 ms fade-out")
sfx("SFX-CHAR-016", "Creature", "Rescue sparkle", "light four-note music-box sparkle with a tiny species chirp: finch trill, beetle bell, snail warm hum, moth flutter, hare hop, tortoise low tick; all gentle and happy", 2, 650, "E5-G5-A5-C6 music-box rise", "P1", "Character", "creature rescue animation, rescue ring bloom and caption")
sfx("SFX-CHAR-017", "Sleeping Giant", "Heartbeat", "deep gentle two-beat heartbeat like a soft bass drum under warm stone, with a faint brass harmonic on the second beat; comforting, not ominous", 2, 1100, "C2/C3 soft octave", "P1", "Character", "giant heart-lantern pulse rings and gentle camera breath (disabled in reduced motion)", envelope="slow swell 80 ms, long 500 ms decay")

# Gameplay SFX-001..028
sfx("SFX-GP-001", "Pendulum", "Wake", "bright brass chime with a tiny ratchet wind-up and a warm bell bloom; the swing takes its first breath", 3, 380, "C5 with +fifth sparkle", "P1", "SFX", "bob glow, 'WAKE' outcome label and arc ripple")
sfx("SFX-GP-002", "Pendulum", "Pump (+1)", "rising two-note wooden marimba pop with a tiny gear ratchet; energy grows", 3, 220, "C5 to D5", "P1", "SFX", "bob rim flash, reach ring expands and 'PUMP +1' label")
sfx("SFX-GP-003", "Pendulum", "Brake (-1)", "soft descending two-note wood tap with a muted bell; gentle slow-down", 3, 200, "D5 to C5", "P1", "SFX", "reach ring contracts and 'BRAKE -1' label")
sfx("SFX-GP-004", "Pendulum", "Catch / reverse", "crisp wooden clack with a bright spring flip and a tiny reversing whoosh; precise and satisfying", 3, 260, "E5 with quick upward flick", "P1", "SFX", "bob turn ring, reversed arc arrows and 'CATCH'/'REVERSE' label")
sfx("SFX-GP-005", "Pendulum", "Max amplitude", "shimmering brass-glass bell chord with a small ascending sparkle run; celebration of reach 3", 2, 420, "C5-E5-G5 soft chord", "P1", "SFX", "reach ring shines, 'MAX 3' chip and max halo")
sfx("SFX-GP-006", "Drive Drum", "Tooth contact", "short brass ratchet click with a tiny hollow wooden pop; one of three", 3, 160, "G4 +/- 3 percent", "P2", "SFX", "drum pip fills and '1/3' or '2/3' HUD count")
sfx("SFX-GP-007", "Drive Drum", "Release", "satisfying heavy brass clunk with a spring-release pop and a short warm chord", 2, 380, "E4 with E5 harmonic", "P1", "SFX", "drum release lever snaps, mechanism moves and '3/3 -> STEP' label")
sfx("SFX-GP-008", "Kicker Bell", "Bell strike", "bright small brass handbell ring with a curved spring ping and a tiny rail hum", 3, 420, "E5 with bell overtones", "P1", "SFX", "bell ring animation, rail pulse bead and target post outline")
sfx("SFX-GP-009", "Kicker rail", "Pulse travel", "quick glassy zip that rises along a short curved rail and ends in a soft tick; travel confirmation only", 2, 300, "G4 to G5 upward glide", "P2", "SFX", "rail glows and bead travels; target ring flashes")
sfx("SFX-GP-010", "Harmony Link", "Harmony pulse", "warm glass chime with a soft fifth and a tiny linked-ring shimmer; feels like two swings breathing together", 3, 360, "pitched by colour step E5; +/- 1 percent", "P1", "SFX", "lane markers merge, phrase pip fills and sync ribbon travels")
sfx("SFX-GP-011", "Harmony Link", "Phrase complete", "fuller warm chord of marimba, glass bell and soft brass with a gentle lift; 3-4 notes", 2, 700, "G5 chord (G-B-D) soft", "P1", "SFX", "mechanism moves, phrase pips reset and 'PHRASE COMPLETE' badge")
sfx("SFX-GP-012", "Harmony Gate", "Gate opens", "heavy rounded brass door slide with a low wooden rumble and a locking clack at the end", 2, 620, "D3 to A3 low slide", "P2", "SFX", "gate doors open animation and collider visibly clears")
sfx("SFX-GP-013", "Clock Lift", "Lift rises", "soft ratcheting gear turn with a warm wooden rise and a gentle chime at the arrival tier", 2, 700, "G3 to D4 rise", "P2", "SFX", "lift rises, tier indicator counts up")
sfx("SFX-GP-014", "Swing Bridge", "Bridge extends", "plank-and-brass extension series: three quick soft clacks and a final solid wooden thunk with a small chime", 2, 520, "E4 clack to C5 chime", "P2", "SFX", "bridge segments extend and solid span appears")
sfx("SFX-GP-015", "Chronal field", "Seam Past to Future", "warm amber glass tone that cools into an aqua crystal shimmer with a soft paper sweep; half the switch is audible before the cut", 2, 480, "A4 warm to E5 cool", "P1", "SFX", "seam ribbon sweeps, badge flips to aqua diamond with 'FUTURE' caption")
sfx("SFX-GP-016", "Chronal field", "Seam Future to Past", "cool aqua shimmer that warms into an amber glass tone with a soft paper sweep; rounder and cosier", 2, 480, "E5 cool to A4 warm", "P1", "SFX", "seam ribbon sweeps, badge flips to amber circle with 'PAST' caption")
sfx("SFX-GP-017", "Time Lock", "Pin click", "crisp brass lock clack with a settling glass tone and a calm sustained hum", 2, 240, "D5 to A4 settle", "P1", "SFX", "lock ring closes around bob, pin badge appears and 'PAST HELD'/'FUTURE HELD' caption")
sfx("SFX-GP-018", "Time Lock", "Unpin click", "reversed soft lock click with a rising spring and a little glass exhale", 2, 200, "A4 to D5 rise", "P1", "SFX", "lock ring springs open and badge shows swinging")
sfx("SFX-GP-019", "Echo Blossom", "Collect", "violet glass chime with a small petal rustle and a bright golden ping; delicate and collectible", 2, 520, "E5 with violet C6 overtone", "P2", "SFX", "blossom blooms, petals float and HUD counter increments")
sfx("SFX-GP-020", "Anchor Lantern", "Lantern lights", "warm lamp glass ignites with a soft whoosh and a tiny comforting bell; safe feeling", 2, 420, "C5 soft bell", "P2", "SFX", "lantern glows, save chip pulses and 'Saved' appears")
sfx("SFX-GP-021", "Static Rift", "Touch", "soft muffled paper puff and a little elastic pop; surprising but never harsh or buzzer-like", 2, 300, "A4 to F4 soft puff", "P2", "SFX", "rift puffs, rewind overlay starts and caption appears")
sfx("SFX-GP-022", "Recovery", "Rewind / undo / reset whoosh", "rounded backwards swirl of airy clockwork with a soft landing tick; reassuring, never dizzy or loud", 2, 560, "D5 down to G4 gentle sweep", "P1", "SFX", "rewind swirl/undo spin/reset wipe and lantern arrival glow", envelope="fade-in 40 ms, soft 160 ms tail")
sfx("SFX-GP-023", "Room complete", "Payoff swell", "warm orchestral-music-box swell: soft pad bloom, four-note major pentatonic arpeggio landing on A5, gentle brass and glass shimmer; 2.2 s", 1, 2200, "A5 arpeggio over C major pentatonic", "P0", "SFX", "payoff sequence, seal reveal, confetti and afterglow summary", envelope="quiet 200 ms dip before; 60 ms attack, 700 ms release")
sfx("SFX-GP-024", "Rhythm metronome", "Beat tick", "very soft wooden clock tick with a tiny cream bell ping; optional support for beat lanes and never louder than gameplay", 3, 90, "C6 tiny tick +/- 2 percent", "P3", "SFX", "lane marker crosses strike line with a flash and shrink")
sfx("SFX-GP-025", "Input feedback", "Ignored / too soon / out of range", "very soft padded wooden 'tok' with a gentle upward question-flick; no buzzer, no shame", 2, 140, "F4 to A4 soft", "P3", "SFX", "post gives a gentle outline wobble and caption explains why")
sfx("SFX-GP-026", "Hint", "Hint revealed", "soft page-glint chime with a warm single bell and paper rustle; helpful and calm", 2, 300, "C5 muted bell", "P2", "SFX", "hint card slides in and target outline pulses")
sfx("SFX-GP-027", "Pause", "Pause in", "quick muffled clockwork hush with a single soft descending tick", 1, 220, "G4 to E4 muted", "P2", "SFX", "pause panel opens and world dims")
sfx("SFX-GP-028", "Pause", "Pause out", "quick bright clockwork hush lifting with a soft ascending tick", 1, 180, "E4 to G4 muted", "P2", "SFX", "pause panel closes and world restores")

# UI SFX-001..023
sfx("SFX-UI-001", "UI", "Button hover / focus", "tiny soft cream tick with a faint glass harmonic; 60 ms", 2, 60, "A5 tiny tick", "P3", "UI", "hover highlight and focus ring movement")
sfx("SFX-UI-002", "UI", "Button click", "rounded wooden clock button press with a tiny brass click and spring return; 90 ms", 2, 90, "E5 click", "P2", "UI", "button press travel and release spring; visible focus change")
sfx("SFX-UI-003", "UI", "Back", "soft descending wooden click with a gentle paper turn; 100 ms", 2, 100, "D5 to C5", "P2", "UI", "screen transition out and focus returns to parent")
sfx("SFX-UI-004", "UI", "Toggle on", "bright two-part click-up with a tiny aqua glass ping; 130 ms", 2, 130, "E5 to G5", "P2", "UI", "knob slides right, track glows aqua, state label changes")
sfx("SFX-UI-005", "UI", "Toggle off", "soft click-down with a warm muted thunk; 120 ms", 2, 120, "G5 to E5 muted", "P2", "UI", "knob slides left, track dims, state label changes")
sfx("SFX-UI-006", "UI", "Slider tick", "single soft detent tick, 50 ms, quiet, like a fine clock adjuster", 2, 50, "C6 tiny", "P3", "UI", "slider value label updates and knob moves")
sfx("SFX-UI-007", "UI", "Tab switch", "light paper tab flick with a soft bell tick; 110 ms", 2, 110, "A4 flick", "P2", "UI", "tab lifts and underline gem slides")
sfx("SFX-UI-008", "UI", "Popup open", "gentle rising wooden whoosh with a soft glass lift; 160 ms", 2, 160, "C5 to E5 soft", "P2", "UI", "panel scales in with shadow growth")
sfx("SFX-UI-009", "UI", "Popup close", "gentle falling wooden whoosh with a soft tap; 130 ms", 2, 130, "E5 to C5 soft", "P2", "UI", "panel scales out and focus returns")
sfx("SFX-UI-010", "UI", "Confirm", "warm two-note rising bell-tick (C5-E5) with a soft wooden base; 180 ms", 2, 180, "C5 to E5", "P2", "UI", "button success flash and selection/confirmation state")
sfx("SFX-UI-011", "UI", "Cancel", "soft two-note falling tick (E5-C5) with a muted tap; 150 ms", 2, 150, "E5 to C5", "P2", "UI", "dialog closes and focus returns")
sfx("SFX-UI-012", "UI", "Error soft", "gentle two-note 'not possible' wooden knock with a soft coral-tinted bell, no buzzer; 220 ms", 2, 220, "F4 to D4 soft", "P2", "UI", "error shake or static coral rim plus plain-language message")
sfx("SFX-UI-013", "UI", "Locked tap", "small dulled brass tap with a tiny muted spring; 120 ms", 2, 120, "B3 muted", "P2", "UI", "locked wiggle, padlock rim flash and unlock-condition caption")
sfx("SFX-UI-014", "UI", "Atlas node select", "small brass bead click with a soft glass ring; 140 ms", 2, 140, "G5 soft", "P2", "UI", "node lifts, focus ring moves, Pendo marker hops")
sfx("SFX-UI-015", "UI", "Atlas node unlock", "happy three-note glass-brass chime with a tiny gear whirr; 420 ms", 2, 420, "C5-E5-G5", "P1", "UI", "node scale pop and restored path bead lighting")
sfx("SFX-UI-016", "UI", "Echo Shelf open", "warm music-box phrase with a soft page slide; 260 ms", 2, 260, "A4-C5-E5", "P2", "UI", "shelf cards rise/fade in with soft rim glows")
sfx("SFX-UI-017", "UI", "Echo card flip", "paper card flip with a gentle glass ping; 180 ms", 2, 180, "D5 soft", "P2", "UI", "card flips to its face and content appears")
sfx("SFX-UI-018", "UI", "Chapter stamp", "soft heavy brass seal press with a warm low tap and brief shimmering tail; 520 ms", 1, 520, "F3 thump + C5 shimmer", "P1", "UI", "chapter seal presses in and ribbon unfolds")
sfx("SFX-UI-019", "UI", "Credits scroll tick", "very quiet page/clock scroll tick; 260 ms; low volume", 2, 260, "C6 tiny muted", "P3", "UI", "credits scroll position and section headings highlight")
sfx("SFX-UI-020", "UI", "Save confirm", "tiny warm click with a soft upward fifth, 160 ms", 2, 160, "C5 to G5 soft", "P3", "UI", "save chip pulses and 'Progress saved' text appears")
sfx("SFX-UI-021", "UI", "Focus move", "ultra-soft cream tick, 50 ms", 2, 50, "G5 tiny", "P3", "UI", "focus bracket slides to new control")
sfx("SFX-UI-022", "UI", "Story text advance", "soft paper tick with a tiny character chirp tail; 80 ms", 2, 80, "A4 paper tick", "P2", "UI", "current line completes or next line fades in")
sfx("SFX-UI-023", "UI", "Story close", "soft paper slide with a warm resolution bell; 160 ms", 2, 160, "E5 soft bell", "P2", "UI", "story overlay slides out and gameplay resumes")

# Music cues and stems (MUS-001..013)
MUSIC = []

def mus(id, title, when, mood, bpm, key, length_s, loop_start_s, loop_end_s, layers, instruments):
    MUSIC.append({"id": id, "title": title, "when": when, "mood": mood, "bpm": bpm, "key": key,
                  "length_s": length_s, "loop_start_s": loop_start_s, "loop_end_s": loop_end_s,
                  "layers": layers, "instruments": instruments})

mus("MUS-001", "Main Menu - A Clock Waiting", "Main menu, pause menu (low-pass version)", "calm, curious, inviting, a little wistful", 72, "C major with added 6th", 96, 8, 88,
    [("BASE", "Warm pad drone and soft low strings; always on in menu", "warm sustained pad, soft cello-like low strings, gentle air"),
     ("CLOCKWORK", "Sparse clock ticks and soft gear rhythm; always on at low level", "soft woodblock clock tick, tiny brass gear ratchet, brushed shaker"),
     ("MELODY", "Music-box and celesta melody; on after menu idle 2 s or when Continue is focused", "music-box celesta melody, warm nylon-like pluck, soft glockenspiel answers")],
    "warm pad, soft strings, music-box celesta, gentle woodblock ticks, brushed shaker; no drums, no vocals")
mus("MUS-002", "Clocktower - The First Swing", "Chapter 1 Clocktower rooms; Atlas when Clocktower restored", "tactile, curious, gently mechanical, hopeful", 84, "C major pentatonic", 112, 8, 104,
    [("BASE", "Warm pad, pizzicato bass, soft harp", "round pad, pizzicato low strings, harp arpeggios"),
     ("TICK", "Clockwork ticks and soft ratchet percussion; enters on first pendulum wake", "soft clock ticks, small brass ratchet, hand percussion brushes"),
     ("MELODY", "Marimba and music-box melody; enters when a Harmony link is active or after 25 percent room progress", "marimba melody, music-box countermelody, soft bell accents")],
    "warm pad, pizzicato bass, harp, marimba, music-box, soft clockwork ticks; no heavy drums or vocals")
mus("MUS-003", "Forgotten Forest - Growing Again", "Chapter 2 Forgotten Forest; Atlas when Forest restored", "airy, green, gentle wonder, warm sun through leaves", 76, "G major pentatonic", 120, 8, 112,
    [("BASE", "Warm strings pad, soft flute-like air, plucked harp", "warm sustained strings, airy ocarina-like flute, harp plucks"),
     ("STRINGS", "Gentle string countermelody; enters on Past state in forest rooms", "bowed string quartet-like swell, muted viola line"),
     ("BELLS", "Glass bells and small chimes; enters on rescue, blossom or Future state", "glass bells, gentle glockenspiel, soft wind-chime overtones")],
    "warm string pad, airy flute, harp, glass bells, soft chimes, gentle leaf-like shaker; no drums, no vocals")
mus("MUS-004", "Frozen Village - The Kettle Waits", "Chapter 2 Frozen Village; Atlas when Village restored", "cozy, frost-tinted, nostalgic, warming", 72, "F major with mixolydian warmth", 120, 8, 112,
    [("BASE", "Soft piano-like felt pad, warm clarinet-like line, gentle bass", "felt piano pad, warm clarinet-like woodwind, soft upright bass"),
     ("MUSICBOX", "Music-box melody with tiny clock ticks; plays throughout village rooms", "music-box melody, tiny clock ticks, soft celesta harmony"),
     ("WARM_SWELL", "Warm string and bell swell; enters when Past-state rescue succeeds or after a state window opens", "warm string swell, celesta, soft horn-like pad")],
    "felt piano, music-box, warm clarinet-like woodwind, soft strings, gentle clock ticks; no vocals, no harsh bells")
mus("MUS-005", "Broken Bridge - Carry Both Across", "Chapter 3 Broken Bridge; Atlas when Bridge restored", "open, steady, determined, hopeful canyon air", 80, "D major pentatonic", 112, 8, 104,
    [("BASE", "Open pad, gentle low strings, plucked guitar-like harp", "open fifth pad, low string drone, plucked harp-guitar"),
     ("RAIL_PULSE", "Soft rhythmic pulse like rope taps and rail ticks; enters when a pendulum reaches k>=2", "soft muted pulse, rope-tap woodblock, light rail tick"),
     ("MELODY", "Solo flute-like melody with warm cello answers; enters after first mechanism step", "breathy flute-like melody, warm cello counterline, soft bell accent")],
    "open pad, plucked harp-guitar, soft pulse, warm flute-like lead, cello; no heavy drums, no vocals")
mus("MUS-006", "Resonance Railworks - Every Swing Passes On", "Chapter 3 Railworks; Atlas when Railworks restored", "inventive, rhythmic, glowing, quietly exciting", 92, "E minor pentatonic -> G major lift", 112, 8, 104,
    [("BASE", "Warm bass pad, muted mallet ostinato, airy pad", "round bass pad, mallet ostinato, soft airy pad"),
     ("RHYTHM", "Playful hand-percussion and rail ticks; enters when a Kicker or Drive Drum fires", "soft hand percussion, rail ticks, brushed shaker, muted kick-pulse"),
     ("BRASS", "Warm low brass and celesta melody; enters when harmony pulses flow", "mellow horn-like brass, celesta melody, soft cymbal swell")],
    "warm bass pad, mallet ostinato, soft hand percussion, rail ticks, mellow brass, celesta; no aggressive drums, no vocals")
mus("MUS-007", "Sleeping Giant - Three Heartbeats", "Chapter 4 Sleeping Giant; Atlas when Giant restored", "vast, gentle, reverent, slowly awakening", 64, "A minor moving to C major", 128, 8, 120,
    [("BASE", "Deep warm pad, slow harp, airy choir-like pad (wordless)", "deep warm pad, slow harp arpeggios, wordless airy choir pad"),
     ("HEARTBEAT", "Soft two-beat low drum heartbeat; enters when Pendo nears the Giant's cave", "soft low frame-drum heartbeat, gentle bass pulse, no sharp hits"),
     ("CHOIR_PAD", "Wordless warm choir-like swell and bells; enters when Grand Harmony pulses begin", "wordless warm choir-like pad, glass bells, soft horn swell")],
    "deep warm pad, slow harp, wordless choir-like pad, soft heartbeat drum, glass bells; no lyrics, no menacing textures")
mus("MUS-008", "The First Clock - The Measure Before Dawn", "Chapter 4 First Clock rooms; Finale base", "luminous, poised, wondrous, on the edge of dawn", 76, "C major with lydian shimmer", 128, 8, 120,
    [("BASE", "Luminous pad, harp, soft low strings, distant clock ticks", "luminous pad, harp arpeggios, soft low strings, distant clock ticks"),
     ("CLOCKWORK", "Ornate clockwork rhythm and music-box pattern; enters when Pendo reaches CP1 or aligns a pendulum", "clockwork ticks, music-box pattern, soft brushed pulse, tiny ratchet"),
     ("FULL_ORCHESTRA", "Warm string melody, mellow brass, bells and timpani-like soft rolls; enters when all four pendulums are awake/aligned", "warm string melody, mellow brass, glass bells, soft timpani rolls, celesta sparkle")],
    "luminous pad, harp, music-box, warm strings, mellow brass, glass bells, soft timpani rolls; no vocals until ending; no bombast")
mus("MUS-009", "Restoration - A World Remembers", "Chapter restoration overlay (DM-018, DEFAULT 24 s; can be shortened to 12 s edit)", "tender, swelling, proud, warm release", 72, "F major to C major", 24, 0, 24,
    [("SINGLE", "Single 24 s cue: soft harp pickup, warm string swell, 6-note music-box phrase, gentle bell chord, resolved pad tail; no vocals", "harp pickup, warm strings, music-box phrase, glass bells, soft pad; 24 s non-looping cue")],
    "warm strings, harp, music-box, glass bells, soft pad; no percussion hit louder than -6 dBFS, no vocals")
mus("MUS-010", "Room Complete - A Small Dawn (stinger)", "Room complete payoff (DM-017); 5 s non-looping", "warm, proud, compact, resolved", 84, "C major pentatonic", 5, 0, 5,
    [("SINGLE", "Single 5 s stinger: 200 ms quiet, music-box arpeggio C5-D5-E5-G5-A5 into a warm string/marimba chord, soft bell tail; non-looping", "music-box arpeggio, warm strings, marimba, soft glass bell; 5 s")],
    "music-box, warm strings, marimba, glass bell; no vocals, no cymbal crash")
mus("MUS-011", "Dawn Ending - The New Measure", "Ending sequence and credits (DM-020); 180 s loopable under credits", "hopeful, tender, expansive, peaceful joy", 72, "C major with added 9th", 180, 12, 172,
    [("BASE", "Warm full pad, harp arpeggios, soft low strings, gentle sunrise swell", "warm full pad, harp arpeggios, soft low strings, gentle cymbal-like air swell"),
     ("MELODY", "Lead melody on music-box/celesta and flute-like air; enters after Morrow's line at 4 s", "music-box celesta lead, airy flute-like countermelody, soft strings"),
     ("CHOIR", "Wordless warm 'ah' choir pad; enters at REST-07 dawn title and stays through credits", "wordless warm choir pad, glass bells, soft horn pad")],
    "warm strings, harp, music-box, airy flute-like lead, wordless choir pad, glass bells; no lyrics, no dark tension")
mus("MUS-012", "Echo Shelf and Quiet Glades - Calm", "Echo Shelf, Relax rooms LVL-02-04/03-04/04-04, pause-adjacent calm", "still, cozy, reflective, safe", 66, "G major pentatonic", 96, 8, 92,
    [("BASE", "Soft pad, felt piano-like notes, quiet air", "soft warm pad, felt piano-like sparse notes, quiet room tone"),
     ("MUSICBOX", "Sparse music-box melody and tiny clock ticks; enters when reading a vignette or after 10 s idle", "music-box melody, tiny clock ticks, soft celesta shimmer")],
    "soft pad, felt piano-like notes, music-box, tiny clock ticks; no percussion, no vocals, no tension")
mus("MUS-013", "Four-Beat Dawn - Finale Layers", "LVL-04-08 finale; layers stack with each clock quarter pulse", "building wonder, steady pulse, joyful inevitability", 80, "C major pentatonic", 96, 8, 88,
    [("LAYER_1", "Layer 1 (pulse 1/4): warm bass pad + soft heartbeat pulse + clock ticks", "warm bass pad, soft low pulse, gentle clock ticks"),
     ("LAYER_2", "Layer 2 (pulse 2/4): add harp arpeggios + airy pad", "harp arpeggios, airy pad, soft strings"),
     ("LAYER_3", "Layer 3 (pulse 3/4): add music-box melody + warm string counterline", "music-box melody, warm string counterline, celesta sparkle"),
     ("LAYER_4", "Layer 4 (pulse 4/4): add full warm strings, mellow brass, glass bells and soft timpani-like roll", "full warm strings, mellow brass, glass bells, soft timpani-like roll")],
    "layered warm pad, harp, music-box, strings, mellow brass, glass bells, soft timpani-like roll; no vocals (choir enters in MUS-011 ending)")

# Haptics (HAP-001..006) - optional, PC gamepad rumble only; never only feedback.
HAPTICS = [
    ("HAP-001", "Light tick (nudge/toggle/drum tooth/anchor)", "single 60-80 ms soft low-amplitude tap", "Light", "Gamepad rumble (Xbox-compatible on PC, when connected)", "Settings > Haptics toggle (independent of audio/motion)"),
    ("HAP-002", "Confirm pulse (nudge accepted, pin, max reach)", "two soft 60 ms taps 80 ms apart", "Light-medium", "Gamepad rumble", "Settings > Haptics toggle; visual label + sound always present"),
    ("HAP-003", "Mechanism pulse (drum release, gate, lift, phrase complete, clock quarter)", "single 140-180 ms gentle rising pulse", "Medium", "Gamepad rumble", "Settings > Haptics toggle; mechanism animation + label always present"),
    ("HAP-004", "Warm double pulse (rescue, blossom, thanks)", "two 100 ms soft pulses 140 ms apart", "Light-medium", "Gamepad rumble", "Settings > Haptics toggle; blossom/rescue animation + caption always present"),
    ("HAP-005", "Celebration wave (room complete, chapter restore, ending)", "single 300-400 ms gentle swell wave", "Medium", "Gamepad rumble", "Settings > Haptics toggle; seal, caption and music always present"),
    ("HAP-006", "Comfort puff (rewind, reset)", "single soft 120 ms low pulse", "Light", "Gamepad rumble", "Settings > Haptics toggle; fade/swirl + caption always present"),
]

if __name__ == "__main__":
    outs = sum(len(s["variants"]) for s in SFX)
    stems = sum(len(m["layers"]) for m in MUSIC)
    ids = [s["id"] for s in SFX] + [m["id"] for m in MUSIC] + [h[0] for h in HAPTICS]
    assert len(ids) == len(set(ids))
    print("SFX bases", len(SFX), "outputs", outs, "| MUSIC cues", len(MUSIC), "stems", stems, "| haptics", len(HAPTICS))
