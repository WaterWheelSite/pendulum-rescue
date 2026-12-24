# Sample room data — `pendulum-room/1`

This folder contains the machine-readable definitions for the **8 fully specified sample rooms** in `levels.md` §4. They are examples authored from `tools/spec_levels.py`; the full 32-room set is specified in the launch map and will be authored as ScriptableObjects + JSON during production.

| File | Room | Tier / type | Focus |
|---|---|---|---|
| `LVL-01-01.json` | A Small Push | Tutorial / tutorial | Move/Jump, Tempo Post, wake, nudge-right bell, gate |
| `LVL-01-03.json` | Higher, Little Clock | Easy / tutorial | Pump to k=2, Drive Drum, bridge |
| `LVL-02-01.json` | The Sleeping Sap | Medium / standard | Chronal field, seam, Time Lock pin, Past bridge |
| `LVL-02-04.json` | The Listening Glade | Relax / relax | No-hazard Past/Future windows |
| `LVL-02-05.json` | The Kettle That Waited | Medium / standard | Time windows + Frost Finch rescue |
| `LVL-03-03.json` | The Long Span | Hard / standard | Kicker wake + Harmony gate + Drive Drum bridge |
| `LVL-04-03.json` | Three Heartbeats | Expert / standard | 3-pendulum Grand Harmony + Past ledge pin |
| `LVL-04-08.json` | The First Swing | Expert / story_spectacle | 4-pendulum Four-Beat Dawn finale + ending |

## Schema (`pendulum-room/1`)

Top-level keys: `schema, id, chapter, region, index, title, tier, type, teaching, bounds, spawn, goal, solution, hints, story_beat, music, expected_time_s, accessibility_variant, layout, anchors, exit, rifts, posts, pendulums, fields, state_objects, harmony_links, kickers, drive_drums, mechanisms, creatures, blossoms, optional_blossoms`.

Field rules, entity limits, traversal-gap rule (required-bridge gaps ≥ 6 tiles) and validation criteria are owned by `levels.md` §3. Each `solution` step references existing UIDs; each sample's hints match its canonical Solution at design level. These JSON files are validated structurally by `python tools/validate_package.py` from the repository root. Runtime replay/solver validation (`VAL-SIM-07`) is **HOLD** until the Unity project exists.
