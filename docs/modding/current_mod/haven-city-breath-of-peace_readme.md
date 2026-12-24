# Breath of Peace, a mode of Haven City: New Dawn for Jak 3's city: technical notes

How the Breath of Peace mode is built: its files, the vanilla hook points, how each feature works on
Jak 3's city code and what to check in game. It was its own mod, Haven City: Breath of Peace, until it
became part of Haven City: New Dawn; how the mod's modes share Jak 3's code, its menu and its tests is
in the mod's developer guide, [`haven_city_new_dawn_readme.md`](haven_city_new_dawn_readme.md#10-the-modes-of-jak-3s-city).
Player-facing description: the root [`README.md`](../../../README.md). GOAL patterns referenced here
live in the Lisp wiki ([`.agents/skills/goal-lisp/wiki/`](../../../.agents/skills/goal-lisp/wiki/index.md)).

## 1. Features

The mode is off at each boot. Its entry of the Mods menu, [L3 + SELECT] > Mods > Breath of Peace,
opens on "Enabled"; the other entries are greyed out while it is off. It is one of Haven City: New
Dawn's two modes, one at a time: switching it on switches New Dawn off, and switching New Dawn on
switches it off. Switching it on also switches Peace and the alert on, its defaults: no conflict in
any district, and Jak 2's alert system.

| Entry | Effect |
|---|---|
| Enabled | The mode on: the Freedom League's patrols of Jak 2's Hellcats and guard bikes, the busier streets, and Peace and the alert. Off switches every entry below off |
| Peace in Haven City | Freedom League guards in every district, Metal Head zone included. Citizens in every district except the Metal Head zone. No Krimson Guard robots and no Metal Heads (traffic and flitter spawners). Steps aside while a mission drives the city's factions. |
| Jak 2 Alert System | Jak 2's wanted level: hitting a civilian or attacking a guard starts an alert (levels 0-4), guards then hunt Jak, the city plays its battle music and the minimap pulses red. Every 8 kills raise the level. The alert lasts 30 s after the last offence (faster while Jak hides), then ends once no guard, Hellcat or guard bike hunts anymore. |
| Praxis Invasion | Jak 2's Krimzon Guard, on foot, with jetpacks and in red Hellcats and guard bikes, fights the Freedom League in the conflict zones; the rest of the city keeps the peace. Off at each boot. One of the invasion and the alert at a time: switching one on switches the other off (the guards fight the Krimzon Guard, not Jak). How it works: [`praxis_kg_invasion_readme.md`](praxis_kg_invasion_readme.md), and for the red ships the mod's guide, [10](haven_city_new_dawn_readme.md#10-the-modes-of-jak-3s-city) |
| Select conflict zones | Greyed out while the invasion is off. Whole city, or any of the 9 districts (Port, Port Metal Head border, Industrial Sections A and B, Slums A, B and C, Genc, Metal Head city); the whole city by default |
| Music | The city's music out of a fight: Jak 3's `city1` (default) or Jak 2's Haven City, `'j2city1` (`mod-haven-city-breath-of-peace-city-music`, which writes it on `'cty-faction-music` while the city plays `city1` and no mission runs). The fights' music: the default (the alert's `fight1`, the invasion's `'pkidang4`), Jak 3's city fight `fight1`, Jak 3's port attack `portattk`, Jak 2's fight against Praxis `'pkidang4` or Jak 2's fortress `'j2fortre`. Both kept in `*mod-haven-city-breath-of-peace-city-music*` and `-fight-music*`, `#f` for the default; Jak 2's tracks are the ones New Dawn's level port copies from the Jak 2 disc |

What "Enabled" brings:

| Feature | Effect |
|---|---|
| Patrols | Three Hellcats and three guard bikes, Jak 2's models recolored Freedom League blue, fly in the city's air traffic, each with a Freedom League guard at the controls (five of each from alert level 3). With the alert on they chase and shoot Jak from alert level 2, or when he attacks one. Jak steals one in two steps: Triangle near it makes him grab its edge and hang on, from any height around it; Triangle again throws its pilot off and he takes the controls. The pilot turns into a guard on foot, and with the alert on the theft raises it to its maximum, 4: the guards on foot and every patrol hunt him (2, Jak 3's own, with the alert off). Flying it, Jak fires its front gun with R1. Jak's gun never aims by itself at a blue patrol or a Freedom League guard. With the Praxis invasion on, three red Hellcats and three red guard bikes of the Krimzon Guard join them in the conflict zones: the red ones attack the Freedom League's guards on the ground, the blue ones the Krimzon Guard's. |
| Busier streets | Citizen pools 16 male, 16 female, 10 fat (stock 10, 10, 3), so about one citizen in four is a fat citizen. Guard caps x2.6 (16 instead of 7 at alert level 0: 7 tazers, 7 rifles, 2 grenadiers). Only types the story currently allows get more. |

![Jak 2's Hellcat in Krimzon Guard red and Freedom League blue, in Jak 3's port](../../img/mod/ships-hellcats-blue-red.jpg)

## 2. Files

| File | DGO | Role |
|---|---|---|
| `goal_src/jak3/pc/features/haven-city-breath-of-peace-menu.gc` | GAME | The mode's switch (`mod-haven-city-breath-of-peace-set-enabled`), its options and its entry of the Mods menu (slug `haven-city-new-dawn-2-breath-of-peace`, after New Dawn's). Also the data the city code points GAME structures at (the peace borrow alias, the saved stock aliases), so nothing dangles when CWI unloads. |
| `goal_src/jak3/levels/city/haven-city-breath-of-peace/haven-city-breath-of-peace.gc` | CWI | All gameplay code: peace, the alert port, the Hellcat and guard bike classes and their pilot, the crowd pools. Linked right after `ctywide-init.o`. Left out of the DGO of New Dawn's Jak 2 city, which links CWI's other objects (the `traffic.skip` list of `custom_assets/jak3/ports/jak2-haven-city/port.jsonc`). |

Vanilla touch points, each marked `MOD haven-city-breath-of-peace`. New Dawn's Jak 2 city links the
city's vanilla files without the mode's CWI code, so each hook that calls into that code asks
`mod-haven-city-breath-of-peace-city?` (Jak 3's own city linked) first:

| File | Change |
|---|---|
| `levels/city/common/ff-squad-control.gc` | `update` runs the mod's alert instead of `ff-squad-control-method-45` while the alert toggle is on, then calls the mod's per-frame entry point. |
| `levels/city/traffic/citizen/guard.gc` | `damage-enemy-from-attack!`: an attack by Jak on a guard raises the alert to 1 (alert toggle only). `get-search-info-flag`: a Freedom League guard answers `abort` to the gun's target search (`pki-no-aim?`), so Jak's auto-aim skips it. |
| `levels/city/traffic/vehicle/vehicle-util.gc` | `vehicle-method-129`, the boarding check: a patrol still flown by its pilot makes Jak grab its edge first (`mod-haven-city-breath-of-peace-hang-first?`), from any height the check accepts. |
| `levels/city/traffic/vehicle/vehicle-rider.gc` | The pilot knocked off raises the alert to `mod-haven-city-breath-of-peace-theft-level`: 4 with the mode's alert on, else Jak 3's 2. |
| `levels/city/traffic/traffic-manager.gc` | `traffic-object-spawn`: a `guard-car` case spawning the mode's Hellcat (`mod-haven-city-breath-of-peace-hellcat-spawn`) and a `guard-bike` case spawning its guard bike (`mod-haven-city-breath-of-peace-bike-spawn`). Stock spawns neither (want-count 0). |
| `levels/city/ctywide-obs.gc` | `flitter-spawner`: no flitter while peace is enforced. |
| `dgos/game.gd`, `dgos/cwi.gd` | The two new objects. |
| `dgos/ctypesa.gd` | `bop-hellcat-blue-ag` and `bop-guard-bike-blue-ag`, art block kept sorted by decreasing size. |
| `game.gp` | `build-actor` of the two models. |
| `custom_assets/jak3/models/models.jsonc` | The two models' recipe for master-dev's `mod_models`: Jak 2's `LWIDEA.DGO` rip, its Hellcat and its guard bike with their damage states (`"segments"`), recolored red to blue on the textures named (hues -15 to 15, rotated 217 degrees, saturation 0.3 or more). |

Jak 3's `cgo-file` finds a new `.gc` by name under `goal_src/jak3` (`set-gsrc-folder!` indexes the
tree), so `game.gp` needs no change.

## 3. How it works

### 3.1 Who spawns where

Every frame the faction manager (`cty-faction-manager`, `levels/wascity/cty-faction.gc`) answers
"may this faction spawn or walk in this territory" through `cty-faction-manager-method-14`:
`faction-array[territory]` (one of `*default-faction-info*`'s 21 entries) plus modifiers set by
story commands (`faction-strength`, at most +-5). Positive lets a faction spawn, zero lets it walk
through, negative keeps it out. Territories 18-20 are the Metal Head zone.

Peace swaps the 21 pointers for two mod entries (+60 guards, +60 citizens, -60 robots and Metal
Heads; citizens -60 in territories 18-20). No modifier can flip those signs. Story commands never
write `faction-array`, so restoring the default pointers is a full restore. The mod then flushes
the permission cache (`cty-faction-manager-method-19`) and rebuilds the territory list
(`cty-faction-manager-method-22`), which also ends any war mode.

Citizens also need their art (`ctypepa`) loaded. Which borrow levels load is set by the
`ctywide-*` aliases, rewritten by each story node. While peace is enforced, every alias that only
borrows stock city levels is switched to the stock `ctywide-ff` list (guards, cars, bikes,
citizens) and `add-borrow-levels` is called. Aliases that borrow a mission level (`lctyass`,
`lctyprot`, `lpatkcs`...) are left alone.

Peace is suspended (stock tables and aliases restored) while a mission drives the city: an open
task node with faction commands, `kg-enemy-settings` or `mh-enemy-settings`, or a
`faction-command` setting.

### 3.2 The alert

Jak 3 kept Jak 2's alert state machine as `ff-squad-control-method-45` and still raises it when
Jak hits a civilian (`citizen-method-210`), but nothing reacts to it: guards ignore `'alert-begin`,
the music and minimap pulse are gone, `*alert-level-settings*` holds one level of five (levels 1+
read past it) and `ff-squad-control-method-48` (live guard count) returns nothing, so an alert
never ends. With the toggle on, the mod's `mod-haven-city-breath-of-peace-alert-update` replaces
method-45:

| Part | Behavior |
|---|---|
| Settings | Jak 2's five-level table in Jak 3's layout. Level 0 is Jak 3's stock level 0 (3 tazers, 3 rifles, 1 grenadier). Levels 1-4 scale Jak 2's guard counts by Jak 3's denser patrol and keep Jak 2's aim and fire timings. |
| Raise | Civilian hit by a shot or explosion, or twice in melee (stock). Any attack on a guard (mod hook). Attack on a Hellcat: level 2. Kill escalation: 8 kills per level of civilians, guards and their vehicles. |
| Hunt | Every frame of an active alert, each guard receives `'member-attacked` (Jak 3's own "angry at Jak" hatred switch) and each blue Hellcat and guard bike `'alert-begin`. A ship answers `'alert-begin` only while the alert is on: Jak 3's squad sends it alone (`ff-squad-control-method-47`) when a pilot is knocked off, which the guards ignore, so with the alert off the ships hunted a thief and the guards did not. |
| End | After 30 s without offence the alert enters its ending phase: no new guard or Hellcat activates, and the hunters that lost Jak stand down (hatred reset, `'end-pursuit`, `'alert-end`), while those still in contact chase on, as Jak 2's guards did until they lost him: a guard within 60 m of Jak, a Hellcat or guard bike within 100 m (`mod-haven-city-breath-of-peace-in-contact?`). Three seconds after the last hunter stood down, the level drops to 0. Jak 2 waited for every guard to leave; Jak 3's denser patrols would keep that from ever happening, so only the hunters count. |
| Mode change | A switch of Breath of Peace, its alert system, the invasion, New Dawn or its war ends the alert at once, whichever system ran it: `mod-haven-city-breath-of-peace-mode-reset` turns the alarm off (`mod-haven-city-breath-of-peace-alarm-off`) and sets level 0 when `*mod-haven-city-mode-serial*` moved ([New Dawn's guide](haven_city_new_dawn_readme.md)). |
| Music | Jak 3's city battle track `fight1` (or the Music page's fight pick), written each frame on the faction manager's own persistent key `'cty-faction-music`, so it never flickers back mid-alert. `city1` is restored at the end the way the game does it. |
| HUD | `*game-info* wanted-flash`, which still drives the red minimap ring. |
| Pool | While alerted, the guard pool is the alert's target count + 4 (traffic cap: 20 per type). |

Turning the toggle on or off resets the alert state, so an alert Jak 3 raised silently before is
not inherited.

### 3.3 The Hellcats and guard bikes

Jak 3 declares `h-hellcat`, maps it to traffic type `guard-car` and ships `*h-hellcat-constants*`,
but never defines the class nor loads a Hellcat in its city; its traffic type `guard-bike` has no
vehicle type at all. The mode:

- defines two classes, `mod-haven-city-breath-of-peace-hellcat` on `h-car-base` and
  `mod-haven-city-breath-of-peace-bike` on `h-bike-base` (Jak 3's own name `h-hellcat` stays New
  Dawn's: its Jak 2 city defines an `h-hellcat` of its own, and a type name has one layout). Its own
  copy of `vehicle-spawn` makes either one with `h-hellcat`'s vehicle type. The Hellcat has the
  collision Jak 3's `h-warf` uses on the same art and `*h-hellcat-constants*`. That collision's mesh
  prim is the one meeting Jak (the constants' flag 8: `alloc-rbody-control!`, `vehicle.gc`), and it
  finds no mesh (the build-actor model has none, Jak 3's `hellcat-ag` is not in `CTYPESA`), so
  `mod-haven-city-breath-of-peace-spheres-hit-jak` gives the six spheres `vehicle-mesh` and Jak's
  collide-with bits, as Jak 3's cars without flag 8 have: Jak, his blows and his shots hit it; the bike Jak 2's guard
  bike collision and a copy of Jak 3's `*h-bike-a-constants*` with Jak 2's guard bike settings
  (`guard-bike` object type). Each has Jak 2's front turret firing `guard-shot`;
- draws Jak 2's models, made from the player's Jak 2 disc by master-dev's `mod_models`
  (`bop-hellcat-blue`, `bop-guard-bike-blue`) and built into `CTYPESA`, the guards' borrow level, so
  pilot and vehicle always load together without a fourth small borrow slot (the borrow manager caps
  them at 3);
- spawns a pilot, `mod-haven-city-breath-of-peace-pilot`: a `vehicle-rider` on the Freedom League
  guard model, seated (`crimson-guard-car-stance-ja` in a Hellcat, `crimson-guard-bike-stance-ja` on a
  guard bike).
  `crimson-guard-ag` holds every mesh variant at once (blue and dark guard bodies, weapons): the pilot
  sets the masks a guard on foot sets in `crimson-guard-method-267` (hide bits 1-4, show 3), without
  a weapon;
- registers `vehicle-levels` slot `h-hellcat` and `traffic-object-levels` slot `guard-bike` to
  `ctypesa` while that level is loaded (a traffic restart or `lwide-deactivate` clears them) and
  sets both types' pools and caps each frame: 3, or 5 from alert level 3. Off, it clears them and
  recalls the vehicles (`'deactivate-by-type`);
- ports Jak 2's guard-vehicle pursuit, shared by both classes: line of sight through
  `squad-control-method-17`, pursuit through `vehicle-method-104`/`105`, intercept steering through
  the controller's direct mode, turret bursts with the alert level's Hellcat settings, give-up after
  8 s out of sight;
- lets Jak steal one: both use the city vehicles' pilot stance, so the stock boarding code works once
  the `no-hijack` flag is left off. That code (`vehicle-method-129`) takes a car at once unless Jak's
  feet are more than 5.5 m below its root, and then makes him grab its edge (`'pilot-edge-grab`, the
  nearest of its grab rails); while he hangs, Triangle takes it.
  A patrol always makes him grab first (`mod-haven-city-breath-of-peace-hang-first?`). Taking it
  knocks the pilot off (`target-pilot.gc`); his `vr3` flag turns him into a guard on foot and raises
  the alert (`squad-control-method-18`, clamped to the squad's top level, 4) to
  `mod-haven-city-breath-of-peace-theft-level`, which sends the guards and the patrols after Jak. A red ship's Krimzon Guard pilot raises nothing and vanishes. Entering `player-control`
  drops the vehicle's alert and chase, so the alert stops counting it as a hunter. While Jak flies
  it, the game holds `ctypesa` loaded (`'player-enter-vehicle` sets `borrow-hold-perm` to the type's
  level);
- gives Jak its gun: `vehicle-method-94`, the per-frame camera update while he flies it, aims the
  front gun 40 m straight ahead with no spread and fires on R1 every 0.35 s (Jak 2 vehicle-guard
  player gunnery). R1 is free (constants flag `#x800` off, which would map it to the L1 action); R2
  still changes altitude. The rounds are owned by Jak, so they raise the alert like his own shots.

Without peace, the patrols only fly where Freedom League guards may spawn (they share the guards'
faction slot and art level).

With the Praxis invasion on, every other ship of each kind is red (`pki-ship-pick-red?`): the
recolored models `bop-hellcat-red` and `bop-guard-bike-red`, a Krimzon Guard pilot, an attacker of
Jak 3's attack controller that hunts Jak and the Freedom League's guards on the ground in the
conflict zones only. The blue ones, rifle guards for the controller, fight the Krimzon Guard's units
on the ground there. Neither side's ships take a citizen or another ship as a foe (their
`hatred-map-callback`, `mod-haven-city-breath-of-peace-air-or-citizen?`). A blue ship answers `abort`
to the gun's target search: Jak's auto-aim skips it. The mod's guide, [10](haven_city_new_dawn_readme.md#10-the-modes-of-jak-3s-city),
explains the sides, the controller and the foe logic.

### 3.4 Busier streets

Each pedestrian activation picks the type furthest below its cap (`target-count`, the peace-time
one), within its pool (`want-count`), which `traffic-manager-method-22` rewrites every frame from the
faction spawn level (10 male, 10 female, 3 fat by default). Stock code sets the citizens' caps only
in `restore-default-settings`, to pool - 1 from the pools of that moment: when the traffic starts
the fat citizen's pool is 1, so its cap is 0 until a later restore brings it to 2. That is why fat
citizens are rare.

With the mode on, the mod rewrites pool and cap of the three citizen types each frame after
method-22 (16/15, 16/15, 10/9), multiplies the guard caps by 2.6 through `guard-target-level` and
gives guards a pool of cap + 4 (engine cap: 20 per type). A type whose stock pool is 0 (turned off
by the story or a mission) is left alone. Switching off restores multiplier 1.0 and caps of pool - 1.
War-mode territories keep their own caps.

## 4. Rebuild and tests

The mode builds with the rest of Haven City: New Dawn ([its guide, 8](haven_city_new_dawn_readme.md#8-building-and-testing)):
`task modding-models` makes the two models, then `task extract` bakes them into
`out/jak3/fr3/ctypesa.fr3`. Its smoke scenarios are in
[`haven-city-breath-of-peace_smoke.gc`](haven-city-breath-of-peace_smoke.gc), their results in the
mod's [test notebook](haven_city_new_dawn_tests.md); the checks below are the ones played by hand.

## 5. In-game checks

| Check | Expected |
|---|---|
| Mode off | Stock Haven City. |
| Peace on, in a KG or Metal Head district | Robots and Metal Heads vanish. Guards walk in. Citizens appear in KG districts, not in the Metal Head zone. |
| Peace on, start a city mission with enemies (port fight, HQ defence) | The mission's enemies spawn: peace steps aside. |
| Alert on, shoot a civilian | Minimap ring pulses red, battle music starts, guards attack Jak. |
| Alert on, wait about 30 s away from guards | Guards stand down, music and minimap return to normal. Guards still on Jak's heels keep hunting him until he gets away from them. |
| Mode on | Blue Hellcats and guard bikes with a guard at the controls fly the traffic lanes. |
| Alert on, shoot a Hellcat or a guard bike | It chases Jak and fires its front gun. |
| A pilot | Blue guard, no dark guard mesh, no weapon. |
| Triangle near a flying Hellcat or guard bike | Jak hangs on its edge. |
| Triangle while hanging | Jak flies it; the pilot drops as a guard on foot, the alert reaches 4 (alert on) and the guards on foot and the patrols attack Jak. |
| Invasion on, in a conflict zone | Red Hellcats and guard bikes with a Krimzon Guard pilot fight the blue ones and the Freedom League; none outside the zones. |
| Fly a stolen one, hold R1 | The front gun fires straight ahead about three times a second. |
| Mode on, the streets | Noticeably more citizens and guards, about one fat citizen in four. |
| Die during an alert | Respawn without the alert, Hellcats still spawn. |

## 6. Known limits

- Jak 2's Dark Jak alert triggers (transforming raised the alert) are not ported.
- Jak 2's alarm sound effect is not played: the alert uses the battle music only.
- Jak cannot use his own gun while flying a Hellcat or a guard bike (constants flag `#x20` off,
  unlike the city cars): the vehicle's front gun replaces it.
- Units vanishing on screen were reported once and not reproduced: in 100 s at the port (scenario 15
  of the mod), 5,307 samples of units drawn within 60 m, none went out without dying.
