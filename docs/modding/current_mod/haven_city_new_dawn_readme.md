# Haven City: New Dawn — Developer guide

This guide explains how Haven City: New Dawn works, for a developer who has never written GOAL
Lisp: the ideas the mod relies on, why each change was made, and how to make the common changes
yourself (a color variant, a new hook). How each other feature works (the city, its loading, the
places, the traffic, the sound, the tools) is in
[`haven_city_new_dawn_reference.md`](haven_city_new_dawn_reference.md). Players only need the root
[`README.md`](../../../README.md). The mod's artifact, the README's features shown with GIFs and
screenshots from the smoke tests, is <https://claude.ai/artifact/5peELRx1Fe35Vt8Ys91aLu>: a change
to the mod updates it in the same work. The in-game tests are in
[`haven_city_new_dawn_tests.md`](haven_city_new_dawn_tests.md).

**Contents**

1. [The mod in one page](#1-the-mod-in-one-page)
2. [GOAL for this mod](#2-goal-for-this-mod)
3. [Changing Jak 3 without breaking it: hooks](#3-changing-jak-3-without-breaking-it-hooks)
4. [From Jak 2's disc to Jak 3 levels: the level port](#4-from-jak-2s-disc-to-jak-3-levels-the-level-port)
5. [The war mode, step by step](#5-the-war-mode-step-by-step)
6. [Color variants](#6-color-variants)
7. [What the repository holds, and what it doesn't](#7-what-the-repository-holds-and-what-it-doesnt)
8. [Building and testing](#8-building-and-testing)
9. [Known issues](#9-known-issues)
10. [The modes of Jak 3's city](#10-the-modes-of-jak-3s-city)

## 1. The mod in one page

The mod puts Jak 2's Haven City and the places around it inside Jak 3, as they are at the end of
Jak 2, and adds a war mode: in Jak 2's world, Jak 2's Krimzon Guards fight Jak 3's Freedom
League. A second mode, Breath of Peace, acts in Jak 3's own city, with the Praxis invasion as one of
its options; each was once a mod of its own ([10](#10-the-modes-of-jak-3s-city)). Three kinds of work
make it:

| Kind | Where | Made by |
|---|---|---|
| Level data: geometry, actors, doors, navigation, models, sounds | `custom_assets/jak3/levels/`, `custom_assets/jak3/models/custom_levels/` | Generated from your Jak 2 disc by the level port ([4](#4-from-jak-2s-disc-to-jak-3-levels-the-level-port)), never committed |
| The mod's GOAL code | `goal_src/jak3/pc/features/jak2-haven-city-*.gc`, `goal_src/jak3/levels/havenj2/`, `goal_src/jak3/levels/city/war/` | Written by hand |
| A few lines in Jak 3's own code | Lines marked `og:jak2-haven-city added` | Written by hand, each calling the mod ([3](#3-changing-jak-3-without-breaking-it-hooks)) |

Two rules shape every change:

- **Off by default.** The mod and its war mode are off at each boot. Off, Jak 3 behaves as the
  original game: every hook gives back Jak 3's own answer.
- **Generated data is never edited by hand.** A fix to a level goes into the port's manifest or
  into the level port itself, then the level port runs again.

## 2. GOAL for this mod

GOAL is the Lisp the Jak games are written in. You don't need all of it to work on this mod; these
are the ideas it uses most. Worked code examples live in the shared Lisp wiki
([`.agents/skills/goal-lisp/wiki/`](../../../.agents/skills/goal-lisp/wiki/index.md)); this guide
links to them instead of copying them.

### 2.1 Files, objects and DGOs

Each `.gc` file compiles to an object file (`.o`). Objects are shipped in packages:

- **GAME.CGO** is loaded once at boot and stays loaded. The mod's shared code is there: its menu,
  the war mode's switch, the weather, the doors used by several levels. A new GAME file is listed
  in `goal_src/jak3/dgos/game.gd`.
- **A level's DGO** (`HJ2.DGO` for the city hub, `HJR.DGO` for Dead Town...) is loaded and unloaded
  with its level. Code that only one level needs goes there.

Why it matters: when a level unloads, the types its code defined disappear. A class used by two
levels that can be loaded together, or by an actor that outlives a level, must live in GAME.

`goal_src/jak3/game.gp` holds the build steps; the mod adds one line there that loads the level
port's generated build file, `goal_src/jak3/levels/havenj2/jak2-haven-city.gp`.

### 2.2 Processes and states

Everything that moves in the game is a **process**: a guard, a door, a transport, the war's
director. A process has its own small memory (its heap) and runs a little each frame. Its
behavior is written as **states** (`defstate`): code run when it enters the state, every frame
while in it, and when it leaves. `go` switches to another state; `suspend` gives the frame back
and continues on the next one.

Example in the mod: the city's guard turret has an `idle` state (hidden under its lids) and a
`hostile` state (popped up, firing). Every frame in `idle`, it checks whether Jak drives a vehicle
nearby during an alert or is Dark Jak or Light Jak (`hj2-cty-guard-turret-target?`), and turns its
model blue if it isn't yet
(`hj2-cty-guard-turret-color`, `goal_src/jak3/levels/havenj2/havenj2-obs.gc`).

A `defbehavior` is a function that runs as a process (it can read `self`). The war's death cloud
is one: `hj2-war-death-fx` runs 15 frames in a small process of its own, then exits.

### 2.3 Handles, not pointers

A process can die at any time, and its memory is then given to another process. Keeping a plain
pointer to it is a bug waiting to happen. A **handle** (`process->handle`) remembers the process
and its id; `handle->process` gives `#f` once that process is gone. The mod keeps handles
everywhere a process is remembered across frames: the death cloud keeps the dying guard's handle,
the transport its guards' handles, the war director its transport's.

### 2.4 Types, methods and `define-extern`

`deftype` declares a type (its fields and methods), `defmethod` writes one of its methods. A
child type can call its parent's version of a method (`method-of-type`), which is how the mod
changes a stock behavior from the outside: the wiki's
[Wrapping a stock method](../../../.agents/skills/goal-lisp/wiki/jak3.md#410-wrapping-a-stock-method-from-a-game-file)
shows it.

`define-extern` tells the compiler the type of a function or global written in another file, so
that a file can call code linked after it. Jak 3's `guard.gc` calls the mod's GAME functions this
way.

### 2.5 Models: art groups and skeleton groups

A model is an **art group** (`<name>-ag`): its skeleton, its meshes and its animation clips, in a
fixed order. A **skeleton group** (`defskelgroup`, or the shorter `def-actor`) says which art
group a class uses, its bounds and its mesh for each distance. A process gets its model once, at
init, with `initialize-skeleton`.

The mod rebuilds Jak 2's models with `build-actor`, OpenGOAL's tool for custom models: the level
port writes a `.glb` per model, and the build turns it into an art group. Two models built from
the same Jak 2 file share their skeleton and clips, which is what makes the color variants cheap
([6](#6-color-variants)) and lets a red guard play the blue guard's clips.

### 2.6 Particles, effects and clocks

- **Particles** (sparks, rain, smoke) come from launchers; each particle follows the clock of the
  process that launched it. The mod stops one of the game's clocks to hold the hour, which froze
  the rain in the air until the weather's particles were moved to the particle clock.
- **Effects** are events written into animation clips: a footstep sound at frame 12, the purple
  dissolve `death-default` at the end of a death clip. A model runs them only if it has an
  effect control, which `build-actor` models lack ([5.6](#56-death-the-purple-cloud)).

## 3. Changing Jak 3 without breaking it: hooks

Most of the mod's behavior changes in Jak 3's own code follow one pattern:

1. The mod writes a function in GAME that takes Jak 3's own answer and returns either that answer
   (mod or war off) or the mod's.
2. One line of Jak 3's code calls it, marked `;; og:jak2-haven-city added`.

**Example: a guard's weapon.** Every weapon change of a Jak 3 guard goes through
`crimson-guard-method-267` (`goal_src/jak3/levels/city/traffic/citizen/guard.gc`). The marked line
at its top passes the weapon Jak 3 picked to `hj2-war-guard-type`
(`goal_src/jak3/pc/features/jak2-haven-city-war.gc`), which returns:

| Guard | War off | War on |
|---|---|---|
| Blue (Freedom League) | Jak 3's choice | The rifle, or the grenade launcher for one guard in three |
| Red or yellow Krimzon Guard | (none exist) | Its model's weapon: rifle, or grenade launcher |

Why this way:

- **Native non-regression:** with the war off, the function returns its input, so Jak 3 runs as
  before.
- **Small diffs:** one marked line per hook in Jak 3's files; the logic lives in the mod's file.
  `git grep "og:jak2-haven-city added"` lists every change to Jak 3's code.
- **One place per rule:** every caller goes through the same method, so the rule can't be missed
  by a path nobody tested.

The hooks the war mode and the color variants add:

| Jak 3 file | Calls | Purpose |
|---|---|---|
| `levels/city/common/guard-rifle.gc`, `guard-grenade.gc`, `guard-states.gc` | `hj2-war-melee-ok?` | No rifle butt during the war unless Jak is the guard's target |
| `levels/city/common/guard-grenade.gc` (`grenade-throw-post-reloading`) | `hj2-war-reload-break-ok?` | A grenade guard breaks off its reload for Jak only ([5.4](#54-the-rifle-butt)) |
| `levels/city/traffic/citizen/guard.gc` (`crimson-guard-method-270`) | `hj2-war-guard-type` | The off-screen weapon change compares the weapon the guard would really get ([5.3](#53-weapons)) |
| `engine/ai/enemy.gc` (`'death-start`) | `hj2-war-death-start` | A Krimzon Guard dissolves as a blue guard does (Jak 3's cloud, rebuilt) |
| `levels/wascity/traffic-util.gc` | `hj2-war-cell-dist` | Units spawn further out during the war |
| `levels/city/traffic/traffic-engine.gc` | (a test, no call) | No pedestrian spawned when its navigation mesh isn't loaded |
| `levels/city/traffic/traffic-engine.gc` (`level-unlink`) | (no call) | A level that unloads takes off every vehicle still driving on its navigation branches, not only those whose branch ends in it ([9](#9-known-issues)) |

Two changes in Jak 3's code are fixes, made whether the mod is on or off:

| Jak 3 file | Change | Why |
|---|---|---|
| `levels/city/traffic/traffic-engine.gc` (`level-unlink`) | The pass above | A Hellcat in Jak 2's city crashed the war (an access violation in `nav-branch` method 15, about 8 s after a district unloaded): its controller still pointed at a branch of the unloaded district's navigation mesh |
| `engine/game/game-save.gc` (`load-game`) | The save's subtitle and audio languages are skipped (`og:preserve-this`, commented out) | Loading a save made in another language switched the voices and subtitles to it, a French game to English: the languages now come from the game's options alone (`pc-settings`) |

## 4. From Jak 2's disc to Jak 3 levels: the level port

Nothing of the city is modeled by hand. The level port (`scripts/level_port`, a Python tool)
reads what the decompiler extracts from Jak 2's disc and writes Jak 3 custom levels. This mod is
not code in the tool: it is the tool's **manifest**,
`custom_assets/jak3/ports/jak2-haven-city/port.jsonc`, which lists the levels, the doors, the
models and the sounds to take.

```text
iso_data/jak2 (your disc's files)
   | decompiler (the port's extract step)
   v
decompiler_out/jak2/levels/<level>/*.glb      Jak 2's models ("rips")
out/jak2/fr3/<level>.fr3                       backgrounds, collision, textures
   | python scripts/level_port <manifest>
   v
custom_assets/jak3/levels/hj2-*/               level files
custom_assets/jak3/models/custom_levels/*.glb  models rebuilt for build-actor
goal_src/jak3/levels/havenj2/*-part.gc ...     particles, build steps (generated)
   | goalc (mi)
   v
out/jak3/iso/HJ*.DGO, out/jak3/fr3/*.fr3       what the game loads
```

A model entry of the manifest, the troop transport:

```json
"hj2-transport": {"model": "hj2-transport", "rip": "forestb/transport-lod0.glb",
                  "prims": null, "collide": null, "anims": ["idle", "hatch-open", "hatch-close"]}
```

`rip` is Jak 2's model as the decompiler exported it, `prims` the parts kept (`null`: all), `anims`
the clips kept in the order the GOAL code expects them. The level port writes
`hj2-transport.glb`; the build makes `hj2-transport-ag` of it.

Run it from the repository root (it extracts what is missing first):

```bash
task level-port -- custom_assets/jak3/ports/jak2-haven-city/port.jsonc
```

Where each generated file goes: [reference, 2](haven_city_new_dawn_reference.md#2-where-things-are);
what the level port can do with a model: [reference, 7](haven_city_new_dawn_reference.md#7-jak-2s-models-in-jak-3).

## 5. The war mode, step by step

The war mode (Mods menu, Haven City: New Dawn > "War between KG and FF") puts Jak 2's Krimzon Guards against
Jak 3's Freedom League in Jak 2's city and the places around it. It never reaches Jak 3's city
(`hj2-war-jak2-on?`). It reuses Jak 3's traffic code: the guards are Jak 3's `crimson-guard`, the jetpack guards Jak 3's
`flying-turret`. The mod only changes how they look, which side they are on and a few rules.

![A red jetpack guard firing over the slums](../../img/mod/war-jetpack-guard.jpg)

### 5.1 The switch

The menu's war entry is greyed out and can't be chosen while the mod is off: the shared
`popup-menu-flag` draws a disabled flag grey and ignores a confirm on it (master-dev's
`popup-menu.gc`, Lisp wiki
[4.36](../../../.agents/skills/goal-lisp/wiki/jak3.md#436-the-mods-menu-a-greyed-out-flag)).

Switching the war rebuilds the traffic of the city loaded now, because a guard's look is chosen
when its process is made.

### 5.2 Looks and sides

During the war, each new guard takes the look that is furthest below its share in proportion: 10
blue, 4 red rifles, 3 red grenade launchers, 2 yellow rifles, 1 yellow launcher, out of 20. In
proportion, so that the first guards made alternate the sides: counted in guards missing, the
blue look came first six times, and the traffic wakes a pool's first guards first. A red or yellow
guard is drawn with Jak 2's model but plays the blue guard's clips (`crimson-guard-ag`, Jak 3's),
so it walks, shoots and dies exactly like one. This holds for every Krimzon Guard of the mod: on
foot in the traffic, out of a transport, piloting a red Hellcat or bike, and the soldiers of the
places (`hj2-war-guard-clips`, called by each of them once its skeleton is set up). From the first
frame too: the clip the skeleton's setup puts on a channel, the model's own idle, is swapped for
the blue guard's clip of the same index.

Measured in game (tests `war-clips` and `place-soldiers`, [the test notebook](haven_city_new_dawn_tests.md)),
every unit sampled 4 times a second: in 60 s of war in the slums, 1,726 samples of Krimzon Guards on
foot and 39 of Krimzon Guard pilots, all on Jak 3's guard clips, the same 19 clips the blue guards
played (walk, run, shoot kneeling, grenade throw and reload, knocked down, getting up...); in Dead
Town, 1,920 samples of soldiers, all on Jak 3's guard clips.

![Krimzon Guards and blue guards fighting in the slums](../../img/mod/war-fight.gif)

Who fights whom comes from Jak 3's **attack controller**, a table of hatreds between kinds of
units. The Krimzon Guards (and the red jetpack guards) are the faction praxis-kguard: they register
with a type of their own, 13 (`HJ2_TARGET_PRAXIS`). Jak 3 makes the controller for 17 types and uses
0 to 12, so 13 is free, and Jak 3's table has nothing for it: the KG robots and the Metal Heads
leave the faction alone, as it leaves them. The director adds its entries (`hj2-war-hatred-set!`,
`hj2-war-city.gc`):

| Who | Seeks | Hatred | Distance |
|---|---|---|---|
| Blue guards | Krimzon Guards | 0.9 | up to 160 m (full up to 100 m) |
| Krimzon Guards | Blue guards | 0.9 | up to 160 m |
| Krimzon Guards | Citizens | 0.7 | up to 100 m |
| Krimzon Guards | Jak | 1.2 | up to 100 m (full at 0 m, half from 60 m) |

Counted in a test, 3 minutes of war: 7 to 10 Krimzon Guards aiming at blue guards and as many blue
guards aiming at them, every 10 s. Until then the Krimzon Guards registered as KG robots (9), which
made them one faction with Jak 3's robots.

A unit picks the target with the best score, its hatred times a distance factor. With 0.4 the
Krimzon Guards never chose a citizen over a guard; 0.7 has 4 to 7 of them chasing citizens at once.
Jak's 1.2 falls 0.01 a meter: a Krimzon Guard within 30 m of him scores him above a blue guard
(0.9), one further away keeps to the guards. A target already held counts double, so a Krimzon
Guard busy with a blue guard stays on it, and each attacker Jak gains lowers his score (4 at most,
`attacker-scale` 0.01): the Krimzon Guard fights Jak and the Freedom League at once.
The stock table comes back when the war stops, unless a Jak 3 mission set its own.

### 5.3 Weapons

Blue guards fight with the rifle and the grenade launcher only ([3](#3-changing-jak-3-without-breaking-it-hooks)).
The hook alone was not enough: the traffic keeps guards in a pool and reuses them, and a pooled
guard keeps the weapon it had before the war. The director re-arms the tazer-armed ones every
0.5 s (`hj2-war-rearm-guards`). Test: 9 blue guards of 12 still had the tazer before, none after.

A lesson on hooks, from the war's worst bug. When a hook changes what a stock function decides,
read the callers of that function too. Off screen, every 16 frames, Jak 3 offers each guard
another weapon (`crimson-guard-method-270`): it calls the weapon method, then answers "changed",
and its callers send the guard to its hostile state again. With the hook, a Krimzon Guard keeps
its rifle, so nothing changed, yet the answer was still "changed": every Krimzon Guard out of view
restarted its attack state 4 times a second, and the city crashed within a minute or two, in
places that had nothing to do with it (the kernel, the minimap, the transport). A bisection found
it: Krimzon Guards with the squad's weapons ran 4 times without a crash, with rifles only they
crashed 3 times in 4. The fix is one marked line: the off-screen change compares the weapon the
guard would really get. Since then, 16 test runs of war, none crashed.

The same hook hid a second bug. A transport wakes its guards with the weapon code 11, "keep the
one you have", and a pooled blue guard then kept the squad's guard type for a vehicle's gunner,
which no guard on foot has. Landing from the jump, it looked for its attack state by weapon, found
none, and its code ran to its end, which kills a process: the blue guards vanished as they touched
the ground. The hook now gives a blue guard of the war the rifle or the launcher for anything but
those two.

### 5.4 The rifle butt

Jak 3's guards strike with the rifle butt when their target is close. During the war two guards
of opposite sides meet often, and they spent the fight hitting each other. Now a guard strikes
only when its target is Jak (`hj2-war-melee-ok?`); against another guard it keeps shooting. Three
paths lead to the strike (the rifle's, the grenade launcher's, and the general check of a close
target in `guard-states.gc`); with the first two only, a guard still struck another one in about
one count in three. With the three: none in 24 counts of 60 s of war.

A grenade guard reloading breaks off when its target comes within half its keep-away distance.
With another guard as its target, that looped within one frame: the reload broke off to back away,
the backing away was already over and sent it back to its grenade state, which sent it to reload
again, each step a `go` from a state's `trans` running the next one at once, and a new reload
grenade spawned each time, until the stack overflowed (the crashes of [9](#9-known-issues)). It now
breaks off for Jak only (`hj2-war-reload-break-ok?`). In 3 runs of 3 minutes of war with extra
transports, the rule held a reload 235 and 241 times a run, and no run crashed (2 crashes in 7 runs
before).

### 5.5 Spawn distance and density

Jak 3's traffic makes units appear in the street cells near the camera: within 20 m off screen for
guards and citizens, 120 m for vehicles. During the war the mod widens these to 80 m and 180 m
(`hj2-war-cell-dist`), so guards come from further away and the fights look larger.

How many at once (`jak2-haven-city-war.gc`): 20 guards (`HJ2_WAR_GUARDS`), the most the traffic
holds of one unit type (its arrays keep 20 of each), 4 jetpack guards, 1 citizen of each of the 3
citizen types (`HJ2_WAR_WALKERS`: a few fleeing the war, 4 of each was too many) and 3 vehicles of each of the 6 vehicle types
(`HJ2_WAR_VEHICLES`), plus the ships of [5.8](#58-transports-and-vehicles). Every unit on foot holds
a place on its district's navigation mesh, 64 by default: a crowd past it gets none (`unable to
allocate nav-mesh` in the log, and with 30 guards the game crashed). The districts' meshes take 128
(`hj2-nav-max-users`, called by a hook in `nav-mesh.gc` as a district loads; 288 bytes of the
district's heap a place). More guards on foot would need a second guard type in the traffic.

Measured in game (test `war-crowd`, [the test notebook](haven_city_new_dawn_tests.md)), once a
second for 60 s: in the slums, on average 16.9 guards (9.3 blue, 7.6 red and yellow), 2.7 citizens
(3 at most), 11.8 ground vehicles, 5.9 ships and 3.4 jetpack guards; at the port, where fewer
guards come out, 4.8 guards, 1.6 citizens and 20.1 ground vehicles. With four citizens of each
type, the slums had 5.5 citizens on average and 10 at most: too many for a war zone.

### 5.6 Death: the purple cloud

A Krimzon Guard dies exactly like a blue guard: the same death clip (the blue guard's,
[5.2](#52-looks-and-sides)), the same fall, and Jak 3's dissolve, the blue guard's purple cloud.
The blue guards keep Jak 3's own death, war on or off.

Jak 3's dissolve is the `death-default` effect that a guard's death clip carries. It switches the
model to the game's generic renderer for 16 frames: the mesh shows for the first 4 and is hidden
after, and the renderer launches a purple spark (part 53) from one vertex in 10 to 20 of the mesh.
A spark is a white glow at first, and after 0.1 to 0.165 s turns into a smaller one that drifts
away: the cloud is white for about 10 frames, then spreads as purple sparks.

The red and yellow guards first fell and stayed. Four causes, found one after the other:

1. **No effect control.** A `build-actor` model has none, so its clips' effects never ran. The mod
   makes one when the guard is created (`hj2-war-guard-clips`).
2. **A crash.** `death-default` then switched the model to the generic renderer, which can't draw a
   custom model: the game crashed. Drawing the blue guard's own mesh on the Krimzon Guard for the
   dissolve (same skeleton) crashed too, in the renderer, at the first death of the war. So
   `hj2-war-death-start` cancels the switch, and `hj2-war-death-fx` rebuilds the dissolve by hand:
   for the 4 frames the mesh shows, 60 sparks a frame, each on a bone of the guard (between a joint
   and its parent) and up to 35 cm off it, where the mesh's vertices are; then the mesh is hidden.
3. **Invisible sparks.** The spark particle has no texture of its own; the game adds it only when
   launching through `merc-death-spawn`. Launched any other way, nothing showed.
4. **The soldiers of the places** (`hj2-kg-soldier`, a `nav-enemy`): a guard's death clip doesn't
   run `death-default` itself, it sends the guard `'event-death`, and the guard's own event handler
   runs the effect. A `nav-enemy` ignores that event. The soldier now handles it like Jak 3's guard
   does (`jak2-haven-city-kg.gc`).

The code and the evidence are in the wiki,
[4.35](../../../.agents/skills/goal-lisp/wiki/jak3.md#435-build-actor-models-their-effects-the-death-cloud-another-mesh-at-runtime).

How the rebuilt cloud was matched (test `war-death`): a Krimzon Guard and a blue guard brought next
to Jak, the other guards near him removed, and killed in the same frame. Both play `crimson-guard-die`;
the blue guard's death timer runs (Jak 3's dissolve), the Krimzon Guard's is cleared and its death
process runs. Shot from each one's own start, at the same frames (the Krimzon Guard on top, the blue
guard below): the same glow, the same white cloud, the same burst of sparks at the same frame.
Sparks launched for all 16 frames of the timer kept the red cloud white twice as long; 100, then
50, sparks a frame made it whiter than the blue one.

![A Krimzon Guard's death (top) and a blue guard's (bottom), from each one's start, at the same frames](../../img/mod/war-death-compare.jpg)

![A blue guard (left) and a Krimzon Guard (right) dying in the war](../../img/mod/war-death-alike.gif)

With the war off (test `war-off`), a blue guard killed the same way keeps Jak 3's dissolve: its
death timer runs, no death process of the mod.

### 5.7 Voice lines

Jak 2 waits, after a guard's line ends, for the next line's delay before starting it; Jak 3 counts
the delay from the last line of the same kind, so lines came one after the other, and its two
speech channels could talk at once. In Jak 2's city the mod applies Jak 2's rule and lets no line
start while the other channel speaks (`hj2-speech-ready?`). During the war the Krimzon Guards say
Jak 2's lines, the blue guards Jak 3's; a guard saying Jak 2's lines in a fight uses those Jak 2
had for a driving or a Dark Jak target when Jak is one. Every war line is picked at random among
its set.

| Lines a war guard can say (per voice, read in game) | Before | Now |
|---|---|---|
| Krimzon Guard | Jak 2's 222, in a fixed order | Jak 2's 261 (39 more for a driving or Dark Jak target), at random |
| Blue guard | The same 222 as the Krimzon Guards | Jak 3's 66, with Jak 3's voices, at random |

Measured in game, 2 minutes of war in the slums, the lines as they were before (the type hook off,
no random order) against now:

| | Before (2 runs) | Now (3 runs) |
|---|---|---|
| Lines heard | 39 and 24 | 21, 19 and 16 |
| Different lines | 35 and 24 | 19, 16 and 16 |
| Blue guards' lines from Jak 3 | 0 of 11, 0 of 8 | 8 of 8, 2 of 2 (no blue guard near in the third) |

One trap on the way: the blue guards first used Jak 3's speech tables as they are, whose own
spacing holds a type's next line 15 to 23 s for every guard; with Jak 2's spacing on top, they spoke
0 to 2 lines in 2 minutes and silenced the channel. They now use copies of those tables
(`*hj2-war-blue-speeches*`, `havenj2-traffic.gc`), spaced like Jak 2's line of the same type; Jak 3's
own tables stay as they are for Jak 3's city.

### 5.8 Transports and vehicles

A troop transport comes down near Jak every 45 to 90 s and drops guards of its side, the two
sides in turn: a red Krimzon Guard ship with red and yellow guards, a blue Freedom Fighters ship
with blue guards ([5.3](#53-weapons) for why the blue ones once vanished on landing). It hovers at
the height the Hellcats and bikes fly at there: the upper lane of `*traffic-height-map*`, 1.5 m
over its flight level, as `hvehicle-physics` holds a flying vehicle, kept 4 to 14 m above the
ground (`HJ2_TRANSPORT_HOVER_MIN`, `HJ2_TRANSPORT_HOVER_MAX`; a guard jumping from the hatch looks
for the ground up to 20 m below). Its guards jump down from there.

Test, war on, one blue transport sent in the slums of Jak 2's city: it hovered 11.1 m above the
street, on that lane (11.0 m); 12 guards landed in 40 s (its own and the war's red ship's) and
fought, 0 vanished.

![A Freedom Fighters transport dropping a blue guard](../../img/mod/war-transport-blue-drop.jpg)

The Hellcats and guard bikes fly the lanes during the war too, half red, half blue: four Hellcats
and four guard bikes at once (`HJ2_WAR_AIR_VEHICLES`, `hj2-guard-vehicle-caps`), whatever the alert
switch, since the war keeps the alert at 0.
Each is flown by a guard of its side: a red or yellow Krimzon Guard in a red one
(`hj2-hellcat-pilot setup-lods`). Each goes after the other side (`hj2-war-vehicle-foe`, every
frame while it has no target): a red one after the nearest blue guard on foot or Jak within 100 m,
a blue one after the nearest red or yellow guard, never Jak (`hj2-war-vehicle-may-hunt-jak?`
keeps it out of the alert's chase and of Jak's hits too). Seen in a test: a blue Hellcat with its
blue pilot chasing a Krimzon Guard, a red bike with a red pilot chasing a blue guard. Three runs
of 3 minutes of war, every vehicle's pilot checked against its color as it came out: 18 pilots, 0
of the wrong side. The transports' guards in the last two: 39 landed and fought (rifle, grenade
launcher, or knocked back on landing), 0 vanished.

The city's anti-air turrets (`hj2-cty-guard-turret`, `havenj2-obs.gc`) are the Freedom League's
during the war: they never rise for Jak, even as Dark Jak or driving
(`hj2-cty-guard-turret-target?`). A red ship within 100 m of one (`hj2-cty-guard-turret-ship`, the
nearest from the flying traffic) makes it rise and fire, turning at the speed Jak 2 gave it for a
driving Jak; out of range or destroyed, it takes the next red ship in range, else sinks. Test
`war-turrets`, 120 s by a turret of the industrial section: it rose twice, each time for a red
ship within 100 m, and fired on 4,585 frames; never for Jak. The port has no turret: Jak 2 put them
in the industrial sections, the slums, Genc and the stadium's street.

Jak's gun aims by itself at no unit of his side during the war: a blue guard or a blue ship answers
the target search with `abort` (`get-search-info-flag`: `pki-no-aim?` for the guards, `guard.gc`;
`hj2-war-ship-search-flag` for the ships). His shots still hit them when he aims by hand. Test
`no-aim`: 20 s of war, the search skipped 10 of 10 blue guard samples and 40 of 40 blue ship
samples, and none of the 136 red guard and 80 red ship samples.

### 5.9 Jetpack guards

Each side has its jetpack guards: red ones with the Krimzon Guards, blue ones with the Freedom
League. They are Jak 3's `flying-turret` drawn with Jak 2's jetpack guard (`hj2-war-turret-skel-name`),
4 out at most during the war (`HJ2_WAR_JETPACKS`), two of each side, and none with the war off.

Who they shoot (`hj2-war-hover-hatred`): a jetpack guard of the other side first (0.9), then the
other side's guards on foot (0.5); Jak for a red one (0.6); never their own side. The guards on foot of
each side shoot the other side's jetpack guards and leave their own alone (the red ones register
as the faction praxis-kguard, the blue ones as Jak 3's rifle guards, `hj2-war-attacker-type`).

Jak 3's flying turret only aims at what is below it (`kg-squad-member-method-219`,
`flying-turret.gc`): of two jetpack guards at about the same height, only the higher one aimed at
the other. A jetpack guard of the war also sees the other side's above it, within the same 60 m
across and 15 m up or down (`hj2-war-hover-sees?`).

Their clips, built at 15 frames a second, loop at 0.25 frame a 60th of a second
(`HJ2_HOVER_RATE`); 0.5 played their hover twice too fast.

Measured in game (tests `jetpacks` and `jets-fight`, [the test notebook](haven_city_new_dawn_tests.md)),
90 s of war in the slums, sampled 4 times a second:

| | Before | Now |
|---|---|---|
| Jetpack guards out at once, at most | 1 red, 2 blue | 2 red, 2 blue |
| Samples of a red jetpack guard aiming at a blue one | 54 of 316 | 62 of 547 |
| Samples of a blue jetpack guard aiming at a red one | 78 of 602 | 157 of 518 |
| Guards on foot aiming at a jetpack guard of their own side | (not counted) | 0 |

A red and a blue jetpack guard brought in front of Jak, the guards near him removed: before
`hj2-war-hover-sees?`, the blue one aimed at the red one for 5 s and the red one at a guard on foot;
after, each aimed at the other in 299 frames of 300.

![A blue and a red jetpack guard](../../img/mod/war-jetpacks.jpg)

![A red and a blue jetpack guard fighting over the slums](../../img/mod/war-jetpacks-fight.gif)

## 6. Color variants

### 6.1 The models and their textures

The objects asked for, with the Jak 2 model each is rebuilt from (under
`decompiler_out/jak2/levels/`) and the models the level port writes (under
`custom_assets/jak3/models/custom_levels/`):

| Object | Jak 2 model (rip) | Generated models | Textures |
|---|---|---|---|
| Krimzon Guard (unit) | `forresca/crimson-guard-lod0.glb` | `hj2-kg-red`, `hj2-kg-red-gl`, `hj2-kg-yellow`, `hj2-kg-yellow-gl` | 46, among them the red armor `cguardgame-metalered-01`, `-shouldershield`, `-armshield`, `-scarf` and the yellow armor `darkguard-headshield`, `-scarf`, `-shouldershield`, `-armshield` |
| Krimzon Guard (jetpack) | `forresca/crimson-guard-hover-lod0.glb` | `hj2-hover-red`; `hj2-hover-blue` is made by `mod_models` ([6.5](#65-the-blue-jetpack-guard-textures-from-jak-3)) | 19, red: `cguardgame-metalered-01`, `cguardgame-shouldershield` |
| KG transport | `forestb/transport-lod0.glb` | `hj2-transport`, `hj2-transport-blue` | `kgtrns-side01`, `kgtrns-side01-envmap-strength`, `kgtrns-wing01`, `kgtrns-box01`, `kgtrns-topjet01`, `kgtrns-hatch01`, `war-armor-weathered` |
| City anti-air turret | `ctywide/cty-guard-turret-lod0.glb`, `ctywide/cty-guard-turret-explode-lod0.glb` | `hj2-cty-guard-turret`, `hj2-cty-guard-turret-explode`, `hj2-cty-guard-turret-blue`, `hj2-cty-guard-turret-explode-blue` | `kgt-ribs01`, `kgt-rim01`, `kgt-logo01`, `kgt-gun01` to `kgt-gun05` |
| Hellcat | `lwidea/hellcat-lod0.glb` | `hj2-hellcat-red`, `hj2-hellcat-blue` (Jak 3's city: Breath of Peace's `bop-hellcat-blue`, below) | 23: `wing01`, `wing02`, `wing02grey01`, `jetTop01`, `jets01`, `backThing01`, `stripe03`, `hood01`, `grillRim01`, `post01`, `turret01`, `lightCase01`, `rail01`, `kcfrontend01`, `light01`, `dash01`, `gunBoxBack01`, `gunbox01`, `gunbox02`, `gunBoxFront01`, `seat01`, `gauge01`, `windshield01` |
| Krimzon Bike | `lwideb/crimson-bike-lod0.glb` | `hj2-guard-bike` (blue), `hj2-guard-bike-red` | `kcbackjet01`, `kccorg01`, `kcfrontend01`, `kcfrontgard01`, `kccushion01`, `bike-02` |

Where the game uses each color:

| Object | Out of the war | During the war |
|---|---|---|
| Anti-air turret | Blue | Blue (the city's turrets are the Freedom League's) |
| Transport | (none) | Red for the Krimzon Guard's ships, blue for the Freedom Fighters' |
| Hellcat | Blue (Jak 2's city, and Breath of Peace's patrols in Jak 3's city) | Half red, half blue (by process id), four at most, a pilot of its side |
| Guard bike | Blue | Half red, half blue, four at most, a rider of its side |
| Jetpack guard | (none) | Red or blue, by side |

Every Hellcat is Jak 2's model: `h-hellcat`, the Hellcat of Jak 2's city, draws `hj2-hellcat-blue`
or, during the war, its side's color, never Jak 3's own Hellcat (`hellcat-ag`, another model). A
build-actor model has no collision mesh and no shadow: `hj2-hellcat-skeleton` (`havenj2-traffic.gc`)
takes them from Jak 3's `hellcat-ag`, loaded with havenj2 (same six joints, the mesh on joint 3), as
the meshes Jak's hits and Jak himself collide with. Breath of Peace's Hellcat in Jak 3's city finds
no mesh (`hellcat-ag` is not in `CTYPESA`): its sphere prims meet Jak instead
(`mod-haven-city-breath-of-peace-spheres-hit-jak`, [the Breath of Peace guide](haven-city-breath-of-peace_readme.md)).
Tests `hellcat-look` and `bop-hellcat-hit`: [the test notebook](haven_city_new_dawn_tests.md).

![Jak 2's Hellcat in blue, parked in Jak 2's port (test `hellcat-look`)](../../img/mod/nd-hellcat-blue.jpg)

Breath of Peace's patrols in Jak 3's city are Jak 2's Hellcat and guard bike recolored blue by the
same rule, made by master-dev's `mod_models` (`custom_assets/jak3/models/models.jsonc`), not by the
level port: `bop-hellcat-blue` and `bop-guard-bike-blue`, from the rip of Jak 2's `LWIDEA.DGO`, built
by `game.gp` (`build-actor`) into `CTYPESA` and baked into `ctypesa.fr3` by `task extract`. The mod's
texture pack is unchanged.

**Damage states.** Jak 2's Hellcat and guard bike hold each section in three states, intact, dented
and broken, and the vehicle's code shows one of them by the hits it took, through the model's
segment table (`setup-masks`). Every Hellcat and guard bike model of the mod gives each state the
mesh segment it has in Jak 2 (`"segments"`, segment then first and last primitive of the rip, in
`models.jsonc` and the port manifest), and `build-actor` writes the table from them. The Hellcat
keeps Jak 3's `damage-seg-array`, the same as Jak 2's; the guard bike's constants set Jak 2's own
(`*hj2-guard-bike-constants*`, `*mod-haven-city-breath-of-peace-bike-constants*`). How the segments
were found: Lisp wiki, `jak3.md`, 4.35.

![New Dawn's blue Hellcat intact, dented and broken (test `ships-damage`, brightened)](../../img/mod/ships-hellcat-damage.jpg)

![A blue anti-air turret](../../img/mod/turret-blue.jpg)

| | |
|---|---|
| ![Breath of Peace's Hellcat in red and in blue, intact (test `ships-look`)](../../img/mod/ships-hellcats-blue-red.jpg) | ![Breath of Peace's guard bike in red and in blue (test `ships-look`)](../../img/mod/ships-bikes-blue-red.jpg) |

| | |
|---|---|
| ![A Krimzon Guard Hellcat, Jak at its controls](../../img/mod/war-hellcat-red.jpg) | ![A Freedom Fighters Hellcat, Jak at its controls](../../img/mod/war-hellcat-blue.jpg) |
| ![A Krimzon Guard transport dropping red guards](../../img/mod/war-transport-red.jpg) | ![A Freedom Fighters transport dropping a blue guard](../../img/mod/war-transport-blue.jpg) |

### 6.2 How a variant is made: `recolor`

A variant is one more model entry in the manifest, made from the same rip with a `recolor` rule.
A rule turns the hue of some texels: those whose hue is in a window, in degrees on the color
wheel (red is 0, blue about 217), and whose saturation is high enough (greys are left alone).
It changes no geometry and stores no texture in the repository: the recolored textures are made
on each machine from the player's own Jak 2.

The blue transport:

```json
"hj2-transport-blue": {"model": "hj2-transport-blue", "rip": "forestb/transport-lod0.glb",
                       "prims": null, "collide": null, "anims": ["idle", "hatch-open", "hatch-close"],
                       "recolor": {"hues": [-15, 15], "rotate": 217, "min_saturation": 0.3}}
```

The texels within 15 degrees of red, at 30 % saturation or more, turn by 217 degrees: blue. A
rule can be limited to some textures (`"textures": [...]`), and `recolor` can be a list of rules
applied in order.

Why the bike and Hellcat rules name their textures and go one way only: the mod's texture pack
paints some of those textures blue, and the rips are extracted with the pack when it is installed.
A red-to-blue rule leaves an already blue texel as it is, a blue-to-red rule turns it red, so
each variant comes out the same with or without the pack. Limiting the rule to the textures the
pack paints, with the Hellcat's red gauge frame and windshield band (`gauge01`, `windshield01`), keeps
the rest as it is: the windshield's glass, bluish, is outside the red window. The blue Hellcats take a
wider window, 25 degrees of red at 20 % saturation (`hj2-hellcat-blue`, `bop-hellcat-blue`): at 15
degrees and 30 %, a quarter of `wing02`'s texels stayed red.

### 6.3 Making a new variant

1. **Find the hues.** List the textures of the rip and their main hues, from the repository root
   (a reading aid, nothing to commit):

   ```bash
   python -c "
   import base64, colorsys, json, struct, sys
   sys.path.insert(0, 'scripts')
   from level_port.common.glb import png_decode
   data = open(sys.argv[1], 'rb').read()
   gltf = json.loads(data[20:20 + struct.unpack_from('<I', data, 12)[0]])
   for im in gltf['images']:
       w, h, px = png_decode(base64.b64decode(im['uri'].split(',', 1)[1]))
       bins = {}
       for i in range(0, len(px), 4):
           hue, sat, val = colorsys.rgb_to_hsv(*(c / 255 for c in px[i:i + 3]))
           if sat >= 0.3:
               b = round(hue * 12) % 12 * 30
               bins[b] = bins.get(b, 0) + 1
       top = sorted(bins.items(), key=lambda kv: -kv[1])[:3]
       print(im['name'], f'{w}x{h}', ', '.join(f'{b} deg: {100 * n // (w * h)} %' for b, n in top))
   " decompiler_out/jak2/levels/forestb/transport-lod0.glb
   ```

   Each line names a texture and its most common saturated hues, in steps of 30 degrees (0: red,
   30: orange-brown, 60: yellow, 210: blue).

2. **Add the model** to the manifest's `models`: copy the original entry, give it a new `model`
   name and a `recolor` rule (or a list of rules).
3. **Load it** where the game needs it: add the name to the `models` list of the level that uses
   it (`havenj2` for the city; the war's `hj2-war` too for Jak 3's city, and its art group in
   `goal_src/jak3/dgos/ctypesa.gd` with a line in `game.gp`, as `hj2-transport-blue`), or to the
   original's `extras` to put it in the same levels.
4. **Declare it in GOAL** with `def-actor`, the same bounds and origin joint as the original, and
   choose it in the class's code: at init (the transport takes its side's,
   `hj2-transport-init-by-other`), or at runtime (the turret,
   [wiki 4.35](../../../.agents/skills/goal-lisp/wiki/jak3.md#435-build-actor-models-their-effects-the-death-cloud-another-mesh-at-runtime)).
5. **Build:** run the level port, then `(mi)` ([8](#8-building-and-testing)).

A rule only turns hues: a darker or lighter version needs a new key in `recolor_pixels`
(`scripts/level_port/common/glb.py`), or a retouched texture (6.4).

### 6.4 The variants' textures in a texture pack

Each run of the level port writes every recolored texture as a PNG, in a texture pack's layout:
`docs/modding/current_mod/texture_packs/variants/custom_assets/jak3/texture_replacements/_all/`
(31 files; made from the player's games, so kept out of git). Each takes its variant's name,
`<texture>-<model>`: `kgtrns-side01-hj2-transport-blue.png`, `kcfrontgard01-hj2-guard-bike-red.png`...

Why new names: a texture pack replaces textures by name, everywhere. A blue `kgtrns-side01.png`
in a pack would paint the red transport too, and the level port takes Jak 2's models with the
installed pack applied. Under its own name, a variant's texture changes that variant only.

The existing pack (v1.0.0) already paints some of these textures blue under their original names
(`hood01`, `wing01`, `kc*`, `kgt-gun05`...). That is why the red variants turn those textures back
to red (their `recolor` rule lists them; the red turret since this change: its `kgt-gun05` came out
blue with the pack installed), and why the blue ones come out the same with or without it.

The pack v1.1.0 (`docs/modding/current_mod/texture_packs/haven-city-new-dawn-textures-v1.1.0.zip`)
holds the 25 files of v1.0.0 and the 31 variant textures. The next release ships it: the release
workflow uploads every zip of that folder and registers it in `index.json` by itself
(`scripts/modding/update_mod_catalog.py`), so nothing else is needed.

To retouch a variant and ship it in a new pack:

1. Edit its PNG in the variants folder (an image editor; keep the file name).
2. Make the new pack: the latest pack's files (never overwritten: a variant whose name a pack file
   already has is left out and reported), plus the variants' files, version raised (1.2.0 after
   1.1.0):

   ```bash
   python custom_assets/jak3/ports/jak2-haven-city/make_texture_pack.py
   git add -f docs/modding/current_mod/texture_packs/haven-city-new-dawn-textures-v1.2.0.zip
   ```

   The folder ignores zips (`.gitignore`), so the pack you ship needs `git add -f`.
3. With the pack's PNG in `custom_assets/jak3/texture_replacements/_all/`, the level port uses it
   for that variant instead of recoloring (`texture_dir` of `rebuild_model`).

A release does not make the pack: its runners have no Jak 2 to make the variants from. Make it on
your machine and commit it before the release. Without retouches no pack is needed: every install
recolors the variants itself.

Checked: a pack file `kgtrns-wing01-hj2-transport-blue.png` replaced that texture in the rebuilt
model and the export, the transport's 6 other textures were recolored; in game, the red turret, the
blue transport, Hellcat and guard bike drew with their renamed textures.

### 6.5 The blue jetpack guard: textures from Jak 3

The blue jetpack guard is not a recolor: it wears the Jak 3 blue guard's own textures, as the
Battlefront mod's does. Jak 2's and Jak 3's guards name their textures the same (`cguardgame-*`),
red in Jak 2, blue in Jak 3, so the model is Jak 2's jetpack guard with each `cguardgame-*` image
taken from Jak 3's guard (16 of its 19 textures; the face, a strap and the jet's own stay Jak 2's).

It is made by master-dev's `scripts/modding/mod_models.py` from the mod's
`custom_assets/jak3/models/models.jsonc` (`textures_from`, `texture_prefix`), from the player's
two discs: at a launcher install the extractor runs it before the decompile, the level port after.
In development: `task modding-models`, then `task level-port`. Its entry in the port's manifest only
says `"made_by": "mod_models"`: the port checks the file is there, adds the model to its levels with
its `build_actor` options, and leaves out build-actor's `:gen-mesh` (the port's models carry
invisible collide meshes for it; this one has none, and a collide mesh made from its render mesh
fails on a primitive of more than 255 vertices). Its `.glb` is in `.gitignore`, above the port's
own list.

A texture pack that replaces a `cguardgame-*` texture changes it on the blue jetpack guard as on
Jak 3's blue guards: they are the same texture.

## 7. What the repository holds, and what it doesn't

The repository never holds what is made from the games' files. Each player's install makes it
from their own Jak 2 and Jak 3:

| In the repository | Made on each machine |
|---|---|
| The mod's GOAL code, the level port, the manifest | Every level file of `custom_assets/jak3/levels/hj2-*/` and `havenj2/` |
| Torn's voice lines for the speakers, the user's own recordings, and their encoder: `custom_assets/jak3/ports/jak2-haven-city/voices/` | Every model `.glb` of `custom_assets/jak3/models/custom_levels/hj2-*` (the variants included) |
| These screenshots and the mod's two covers, `mod_cover_opengoal.png` (4:5) and `mod_cover_youtube.png` (16:9) (`docs/img/mod/`) | The particles, sounds, music and voice lines taken from Jak 2 |
| The script that makes a texture pack of the variants (`make_texture_pack.py`, [6.4](#64-the-variants-textures-in-a-texture-pack)) | The variants' textures (`texture_packs/variants/`) |
| The mod's texture pack as a zip (`texture_packs/`) | The extracted games (`iso_data/`, `decompiler_out/`, `out/`) |

How it stays that way: a full run of the level port writes the list of every file it generated
into a block of `.gitignore` (the manifest's `ignore_outputs`), so a new model is ignored as soon
as the port has made it once. At install, the launcher runs the mod's extractor, which runs the
level port on the player's discs; Jak 2 and Jak 3 must both be installed in the launcher first.
The texture pack is optional: the color variants come out the same without it.

Two things the repository still holds, now that it is public:

- **Old commits still hold `.glb` files**: 124 files, 172 versions, 61 MB (16 MB packed), level
  meshes and models added before they were generated at install. Removing them rewrites the
  history; it is not done, by the owner's choice (2026-11-04). The procedure below was tested on a
  throwaway copy: 70 commits rewritten in about a minute, no `.glb` of the mod left, the upstream
  test models (`test-actor.glb`, `test-zone2.glb`) kept, the last commit's files unchanged, and
  `master-dev`'s commits untouched (only the mod's own commits are rewritten, so later syncs from
  `master-dev` stay clean).
- **The texture pack zips** (`docs/modding/current_mod/texture_packs/`, v1.0.0 and v1.1.0) hold
  textures of the games, repainted. They are committed so that the release workflow finds them.

The history rewrite, when the owner decides it: in a bare clone of the mod's repository
(`git clone --bare`), where `main` and the two release tags are the refs to rewrite. `dd14a7829`
is the first commit that added one of these files; `bac2f2e07` is the last `master-dev` commit
merged into the mod (take the current one: `git merge-base main master-dev`). Excluding what
`master-dev` holds matters: `filter-branch` drops commit signatures, so rewriting `master-dev`'s
merged commits would change their hashes even without a file removed. Name the refs: `--all`
would also rewrite every other branch and remote of a clone that holds several mods.

```bash
git filter-branch --tag-name-filter cat --index-filter   'git rm -r -q --cached --ignore-unmatch -- "custom_assets/jak3/models/custom_levels/hj2-*.glb" "custom_assets/jak3/levels/*/hj2-*-mesh.glb" "custom_assets/jak3/levels/havenj2/havenj2-mesh.glb"'   -- main haven-city-new-dawn-v1.0.0 haven-city-new-dawn-v1.0.1 --not bac2f2e07 dd14a7829^
git push --force origin main haven-city-new-dawn-v1.0.0 haven-city-new-dawn-v1.0.1
```

Tested exactly so on a copy (2026-11-04): `main` and both tags rewritten, none of them holding a
`.glb` of the mod any more, their files otherwise identical.

After it: the two release tags (`haven-city-new-dawn-v1.0.0`, `-v1.0.1`) point to the rewritten
commits (`--tag-name-filter cat`), every clone and worktree of the mod must be made again, and
GitHub may keep the old objects until its own cleanup (its support can run one on request).

## 8. Building and testing

```bash
task set-game-jak3
task build-release-game       # the level builder and the runtime changed
task build-release-decomp     # the decompiler changed
task level-port -- custom_assets/jak3/ports/jak2-haven-city/port.jsonc
task compile-check            # headless (mi)
task boot-game                # debug boot; task boot-game-retail for the launcher's
```

After switching to this mod from another one in the same clone, force the first build with
`(make-group "iso" :force #t)`: the shared `out/` folders can hold the other mod's files.

**Kept tests.** The war's animations and deaths (both sides, the places' soldiers, the war off)
and a screenshot tour of Jak 2's world are scenarios of
[`haven_city_new_dawn_smoke.gc`](haven_city_new_dawn_smoke.gc), run one at a time with
`scripts/modding/smoke_test.py`; [the test notebook](haven_city_new_dawn_tests.md) gives the
commands and each test's last result. Installing a scenario changes GAME, so the compile after it
rebuilds about 1,250 targets (1 to 3 minutes).

**How the war mode and the color variants were tested.** A temporary GAME file (never committed) starts a process at
boot that switches the mod and the war on, warps Jak, moves models in front of the camera, counts
units and their targets, and takes screenshots (`pc-screen-shot`), printing `HJ2TEST` lines to the
log. A small Python script starts `gk` in debug mode (`-boot -fakeiso -debug`), reads the log and
stops the game at the end of the scenario or on a crash. The scenario process runs on the real
clock (`*display*`'s `real-clock`) so that it goes on while a menu pauses the game.

Each test run starts a fresh `gk` after the build, so it is a cold boot. The final run
was a retail boot (`task boot-game-retail`'s arguments, no debug segment): the mod and the war
switched on through the Mods menu's own entries, the warp taken through the "Warp to Haven City
(Jak 2)" submenu, then a minute of war. To see a vehicle up close,
the scenario puts Jak at its controls (`'change-mode 'pilot` with that vehicle): the camera follows
it.

A cold boot is the final check: code reloaded into a running game can look right while a fresh
start fails. Saves and settings stay from one boot to the next
(`%APPDATA%/OpenGOAL/jak3/saves/` and `settings/pc-settings.gc`).

## 9. Known issues

- **Not played by a player yet:** the war modes, the color variants and the alert's end were
  tested in boots driven by test scenarios, the last one a retail boot ([8](#8-building-and-testing)).
- **Crashes under stress, fixed:** a test that sends two extra blue transports on top of the war's
  own (up to three ships at once, which the war never does) crashed in 2 of 7 runs of 3 minutes, in
  native collision code and as a guard's reload grenade entered its first state. The cause was a
  grenade guard's reload looping within one frame ([5.4](#54-the-rifle-butt)); after the fix, 3
  runs went through. The war's vehicles and panic also skip a guard whose place is NaN
  (`hj2-war-pos-ok?`), as Jak 3's own squad code does; none was seen in those runs.
- **The war's vehicle crash, fix not yet seen at work:** the `level-unlink` pass of
  [3](#3-changing-jak-3-without-breaking-it-hooks) prints `traffic-engine level-unlink: <level>: <n>
  vehicle(s) on its branches forced off` when it takes a vehicle off. Two war runs through seven
  districts (warps, then Jak carried at a Hellcat's pace, 2026-12-11) ended without a crash and
  without that line: the case was not reproduced. A play of the war that flies across districts
  is the check.
- **The repository's history** still holds `.glb` files, and the repository is public: [7](#7-what-the-repository-holds-and-what-it-doesnt).
- More open points: [reference, 18](haven_city_new_dawn_reference.md#18-not-done-yet).

## 10. The modes of Jak 3's city

Two modes of the mod act in Jak 3's own city, not in Jak 2's: **Breath of Peace** (Jak 2's blue
Hellcats and guard bikes, busier streets, peace, Jak 2's alert) and its option the **Praxis
invasion** (Jak 2's Krimzon Guard, on foot, with jetpacks and in red Hellcats and guard bikes, fights
the Freedom League in the conflict zones). Each was a mod of its own until the three became one; each
keeps its own developer notes:
[`haven-city-breath-of-peace_readme.md`](haven-city-breath-of-peace_readme.md) and
[`praxis_kg_invasion_readme.md`](praxis_kg_invasion_readme.md). This section is how they live
together.

**Two Mods menu entries, one mode at a time.** "Haven City: New Dawn" (`jak2-haven-city-menu.gc`)
and "Breath of Peace" (`haven-city-breath-of-peace-menu.gc`). Each opens on "Enabled"; its other
entries are greyed out while it is off (`entry-disabled?`), and "Select conflict zones" also while
the invasion is off. Switching one mode on switches the other off, and switching New Dawn off while
Jak is in Jak 2's world sends him to Jak 3's Freedom HQ (the continue `freehq-start`). Switching
Breath of Peace on switches Peace and the alert on with it; switching it off switches every option
off, the invasion too. The invasion and the alert exclude each other: each one's entry switches the
other off as it switches itself on. Every mode is off at each boot.

**A mode change ends the alert.** Every switch of New Dawn, its war, Breath of Peace, its alert system
or the invasion calls `mod-haven-city-mode-changed!` (`haven-city-breath-of-peace-menu.gc`), which
bumps `*mod-haven-city-mode-serial*`. The squad of the city loaded now sees the change at its next
update and ends the alert, whichever system ran it: alarm, fight music, red minimap and hunters off,
level 0, no ending phase. Jak 3's city does it in `mod-haven-city-breath-of-peace-mode-reset` (run by
`mod-haven-city-breath-of-peace-update`), Jak 2's in havenj2's `ff-squad-control-method-45` (with
`hj2-alarm-off`, as a change of `*mod-jak2-haven-city-alert*` already did). Without it an alert
outlived its mode: Breath of Peace switched off mid-alert left Jak 3's own alert running at the same
level (`ff-squad-control-method-45` takes the level as it finds it). Test `mode-reset`: [the test notebook](haven_city_new_dawn_tests.md).

The entries' slugs are `haven-city-new-dawn-1` and `haven-city-new-dawn-2-breath-of-peace`: the Mods
menu sorts its entries by slug with `string<=?`, which calls a string that is the start of another
equal to it, so a bare `haven-city-new-dawn` came last or first by chance (Lisp wiki, `common.md`).

| Mode | Enabled switches on | Its options |
|---|---|---|
| New Dawn | Jak 2's world, its warps and time gates | War between KG and FF, Warp to Haven City (Jak 2), Time of day (Jak 2) |
| Breath of Peace | Jak 2's blue Hellcats and guard bikes (3 of each, 5 from alert level 3), the busier streets, Peace and the alert | Peace in Haven City, Jak 2 Alert System, Praxis Invasion, Select conflict zones, Music |

**Music.** Breath of Peace's Music page keeps two picks, `#f` for the game's own:
`*mod-haven-city-breath-of-peace-city-music*` (`'j2city1`, Jak 2's Haven City, in place of Jak 3's
`city1` out of a fight and out of a mission: `mod-haven-city-breath-of-peace-city-music`, on the
faction manager's key `'cty-faction-music`) and `*mod-haven-city-breath-of-peace-fight-music*`
(`fight1`, `portattk`, `'pkidang4`, `'j2fortre`), which the alert's music and the invasion's
(`pki-fight-music`) take in Jak 3's city. Jak 2's tracks are the level port's copies.

**Saves made in Jak 2's world.** Every mode is off at boot, so a save whose continue point is in
Jak 2's world would start where no level loads: `load-game` (`jak2-haven-city-world.gc`) switches
New Dawn on (Breath of Peace off) when the save's continue is in `*havenj2-levels*`, before the
game starts there. `save-game` writes `HJ2S` in word 4 of the save's preview data, registered
with master-dev's `mods-saves.gc` (`mods-save-mark-register`): another game of the same modding
base, without New Dawn, greys that slot out on its load screen, writes "Mod not installed" under
it and refuses to load it. The plain OpenGOAL game doesn't read the mark. Test `save-mark`.

![A New Dawn save greyed out where its mark is unknown (test `save-mark`)](../../img/mod/save-mod-not-installed.jpg)

**Peace and the invasion together.** Peace keeps the Freedom League and the citizens out of each
other's way in the whole city; the invasion puts the conflict zones at war all the same, so with both
on the zones fight and the rest of the city stays at peace. The peace's watch leaves the flying
turrets alone while the invasion is on, and its aliases of Jak 3's attacker types follow the
invasion (`patch-aliases`).

**Red ships.** With the invasion on, Breath of Peace adds 3 red Hellcats and 3 red guard bikes to its
blue ones (`MOD_HAVEN_CITY_BREATH_OF_PEACE_HELLCATS_RED`). A pooled ship takes its side once, at
`init-rbody-control!`: `pki-ship-pick-red?` (`praxis-kg-invasion.gc`) gives red to every other ship
of each kind, and the ship keeps that skeleton (`bop-hellcat-red`, `bop-guard-bike-red`, the blue
models recolored by `models.jsonc`, in `CTYPESA`) and its pilot (`skel-pki-kg-red`, a Krimzon Guard).
`pki-wake-ok?` wakes a red ship in a conflict zone only, and there wakes the side with fewer ships
awake first.

| | Red ship | Blue ship |
|---|---|---|
| Attacker type in Jak 3's attack controller | 13 (`PKI_TARGET_PRAXIS`), citizens and ships ignored (`red-hatred`) | 4, a guard; citizens and ships ignored (`blue-hatred`) |
| Fights | Jak and the Freedom League's guards on the ground | The Krimzon Guard's units on the ground |
| Under attack by Jak | Hunts him (`red-angry`) | Jak 2's alert, as before |
| Thief knocked off | No alert, its Krimzon Guard pilot vanishes (`vehicle-rider.gc`) | The squad's alert on Jak, at its top level 4 while Breath of Peace's alert is on |
| Jak's auto-aim | Aims at it | Skips it (`ship-search-flag`) |

A ship registers in the attack controller each frame it flies itself and the invasion is on
(`ship-foe`), and leaves it when it lands, boards, dies or the invasion ends (`ship-release`). The
controller picks its enemy; the ship follows it as its foe (`foe?`) while Jak 2's alert is quiet, and
drops it (`ship-drop-foe`, ending its pursuit) when the enemy goes. Jak 3's controller holds 64
attackers; the Krimzon Guard and the ships filled it, and a citizen given none crashed on it, so the
mod raises it to 128 (`cty-attack-controller.gc`, `og:praxis-kg-invasion`).

**A stolen ship raises the alert.** Jak taking a guard ship knocks its pilot off (`target-pilot.gc`),
and the pilot asks the squad for an alert on Jak (`squad-control-method-18`, `vehicle-rider.gc`): of
level 4, the top, while Breath of Peace's alert is on (`mod-haven-city-breath-of-peace-theft-level`),
else Jak 3's 2. Jak first hangs on the ship's edge, Triangle again takes it
(`mod-haven-city-breath-of-peace-hang-first?`, `vehicle-util.gc`).
Jak 3's squad tells only its ships (`'alert-begin`); the guards on foot follow Jak 2's alert of
Breath of Peace. So the ships answer `'alert-begin` only while that alert is on, and the alert is on
by default: the ships and the guards then hunt Jak together.

**Each mode keeps to its own city.** Every hook asks its mode first:

| Mode | Acts while | Asks |
|---|---|---|
| War | switched on and a level of Jak 2's world active | `hj2-war-on?` (`jak2-haven-city-war.gc`) |
| Praxis invasion | switched on, Jak 3's city (`ctywide`) active, no Jak 3 mission | `pki-on?` (`praxis-kg-invasion.gc`) |
| Breath of Peace | a switch on and Jak 3's city's code linked | `mod-haven-city-breath-of-peace-city?` (`haven-city-breath-of-peace-menu.gc`) |

**Hooks on the same line.** The war and the invasion hook the same lines of Jak 3's guard,
jetpack and traffic code. Each mode's function gives back Jak 3's own answer outside its mode and
knows its own models by their art group's name (`hj2-kg-*`, `pki-kg-*`), so on a shared line the two
calls are composed:

| Kind of hook | Composed as | Example |
|---|---|---|
| A value | The invasion's call around the war's | `pki-attacker-type` of `hj2-war-attacker-type` of Jak 3's type |
| A test | Both must pass | `hj2-war-melee-ok?` and `pki-melee-ok?` |
| An action | Both called | `hj2-war-death-start`, then `pki-death-start` |
| A model's name | The war's, else the invasion's when the war gives Jak 3's own | `hj2-war-guard-skel-name`, then `pki-guard-skel-name` |
| A pace (1.0 for any other unit) | Their product | `hj2-war-shuffle-rate` times `pki-shuffle-rate` |

`git grep "og:praxis-kg-invasion"` lists the invasion's lines; `git grep "MOD haven-city-breath-of-peace"`
Breath of Peace's.

**Jak 3's city code in Jak 2's city.** Jak 2's city level (`havenj2`) links Jak 3's city objects
(CWI's list, [reference](haven_city_new_dawn_reference.md)) but the ones in the port manifest's
`traffic.skip` list. The two modes' CWI files are on it (`haven-city-breath-of-peace`, `pki-city`):
they are for Jak 3's city alone. Jak 3's own files still call into Breath of Peace's code, so those
calls ask `mod-haven-city-breath-of-peace-city?` first.

**One type name, one layout.** Jak 3 declares `h-hellcat` without defining it; the mod's Jak 2 city
(`havenj2-traffic.gc`) and Breath of Peace each defined it, with different fields. The war's keeps the
name; Breath of Peace's classes are `mod-haven-city-breath-of-peace-hellcat` and
`mod-haven-city-breath-of-peace-bike`, spawned by its own copy of `vehicle-spawn`, both with `h-hellcat`'s
vehicle type (its level, `CTYPESA`, holds both models); the bike takes Jak 3's `h-bike-a` physics.
No vehicle type maps to the guard bike's traffic type, so `traffic-object-spawn`
(`traffic-manager.gc`) has a `guard-bike` case calling the mode.

**Models in the guards' level.** `CTYPESA`, the borrow level of Jak 3's guards, carries the war's
models, the invasion's and Breath of Peace's Hellcats and guard bikes (blue and red), largest first (`ctypesa.gd`): about 2.6 MB of
its 4.2 MB slot (`DEBUG_LEVEL_HEAP_MULT` 10). The jetpack guards of both modes are in `CTYPESC`.

**Tests.** Each mode keeps its scenarios ([`haven_city_new_dawn_smoke.gc`](haven_city_new_dawn_smoke.gc),
[`haven-city-breath-of-peace_smoke.gc`](haven-city-breath-of-peace_smoke.gc),
[`praxis-kg-invasion_smoke.gc`](praxis-kg-invasion_smoke.gc)); the [test notebook](haven_city_new_dawn_tests.md)
gives each mode's results next to the standalone mod's, the merged menu (`merged`), a stolen ship
(`stolen-ship`, scenario 13) and the red ships against the blue (`red-vs-blue`, scenario 14).
