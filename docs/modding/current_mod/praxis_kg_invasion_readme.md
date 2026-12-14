# The Praxis invasion, an option of Breath of Peace in Haven City: New Dawn — developer notes

This document explains how the Praxis invasion works: its switch and zones, the Jak 2 models, the
hooks in Jak 3's code, and how it was tested. The player guide is the root `README.md`. The feature
began in Haven City: New Dawn as the war's second mode, was its own mod for a while (Praxis KG
Invasion) and is part of New Dawn again, as an option of its Breath of Peace mode; how the mod's modes share Jak 3's code, its menu and its
tests is in the mod's developer guide,
[`haven_city_new_dawn_readme.md`](haven_city_new_dawn_readme.md#10-the-modes-of-jak-3s-city).

## 1. What it does

With the switch on (Mods menu, L3 + SELECT, **Breath of Peace > Enabled**, then **Praxis Invasion**,
then the districts in **Select conflict zones**, greyed out while the invasion is off), in Jak 3's
city, at any point of the story:

- the faction praxis-kguard (Jak 2's red and yellow Krimzon Guards, and red jetpack guards) fights
  the Freedom League's blue guards and blue jetpack guards in the conflict zones;
- both sides move and die alike: a Krimzon Guard plays the blue guard's clips and dissolves like a
  blue guard;
- in a zone the two sides are all there is: no KG robot, spydroid, Metal Head or Wastelander comes
  out; outside the zones the city is Jak 3's;
- Breath of Peace's guard ships fly for both sides: three red Hellcats and three red guard bikes
  with a Krimzon Guard pilot, in the zones only, against its blue ones (the mod's guide, 10). The red
  ships attack the Freedom League's guards on the ground (and Jak), the blue ones the Krimzon Guard's;
  no ship takes a citizen or another ship as its foe. No troop transport flies;
- the invasion and Breath of Peace's alert are one at a time: switching one on switches the other
  off, so that the guards fight the Krimzon Guard rather than Jak;
- Jak's gun never aims by itself at a Freedom League guard or a blue ship (`pki-no-aim?`);
- the citizens flee, and the Krimzon Guards attack them and Jak: Jak's hatred, 1.2, falls 0.01 a
  meter, so a Krimzon Guard within 30 m of him takes him before a Freedom League guard (0.9), up to
  four at once (Jak 3's `attacker-scale`), and the others keep fighting the guards;
- the fight music, unless Breath of Peace's Music page picks another, is Jak 2's music of the fight against Baron Praxis (Jak 2's `DANGER4.MUS`,
  `drill-baron.gc`'s `'danger4`) instead of Jak 3's `fight1`: copied from the player's Jak 2 disc to
  `custom_assets/jak3/music/PKIDANG4.MUS` with the models (section 3), then by `game.gp` next to Jak
  3's files, played as `'pkidang4` (the two games share the music format; Haven City: New Dawn plays
  Jak 2's this way).

A Jak 3 mission in the city (a `task-manager` process) sets its own factions and units: the
invasion steps aside until it ends. The switch is off at every boot; nothing changes while it is off.
It is an option of Breath of Peace: greyed out while that mode is off, switched off with it. With
Breath of Peace's peace on, the zones fight all the same and the rest of the city keeps the peace.

## 2. Files

| File | Role |
|---|---|
| `goal_src/jak3/pc/features/praxis-kg-invasion.gc` (GAME) | Switch, zones, models' skeleton groups, looks and sides (the ships' too), every hook Jak 3's code calls; its menu entries are Breath of Peace's (`haven-city-breath-of-peace-menu.gc`) |
| `goal_src/jak3/levels/city/war/pki-city.gc` (CWI) | The director: mission check, looks count, hatreds, citizens' panic; started by a wrapper of `traffic-manager-method-16` (which wraps the war's own wrapper, `hj2-war-city.gc`, linked before it). Left out of the DGO of New Dawn's Jak 2 city (the port manifest's `traffic.skip` list) |
| `custom_assets/jak3/models/models.jsonc` | The six models' and the fight music's recipe for master-dev's `mod_models` |
| `custom_assets/jak3/models/custom_levels/pki-*.glb` | The models `build-actor` reads |
| `custom_assets/jak3/models/ctypesa/`, `ctypesc/` | The same meshes, baked into those levels' `.fr3` by `task extract` |
| `goal_src/jak3/dgos/game.gd`, `cwi.gd`, `ctypesa.gd`, `ctypesc.gd`, `goal_src/jak3/game.gp` | Links the two `.gc` files and the six art groups |
| `docs/modding/current_mod/praxis-kg-invasion_smoke.gc` | The smoke test scenarios (section 6) |

## 3. Models

None of them is kept in the repository. `custom_assets/jak3/models/models.jsonc` describes them, and master-dev's `mod_models`
makes them from the player's own discs (`task modding-models`; at a launcher install the extractor
runs it before its decompile; [guide](../guides/models_from_the_discs.md)): it rips Jak 2's
`FRA.DGO` (forresca: `crimson-guard-lod0.glb`, `crimson-guard-hover-lod0.glb`) and Jak 3's
`CTYPESA.DGO` (`crimson-guard-lod0.glb`, the skeleton and clips) when they are missing, and copies
Jak 2's `MUS/DANGER4.MUS`. Checked: the same bytes as the models the mod first kept.

| Model | Content | Level |
|---|---|---|
| `pki-kg-red` | Jak 2 guard mesh, normal armor, rifle, on Jak 3's guard skeleton and clips | CTYPESA |
| `pki-kg-red-gl` | The same with the grenade launcher | CTYPESA |
| `pki-kg-yellow` | Dark guard armor (yellow), rifle | CTYPESA |
| `pki-kg-yellow-gl` | Dark guard armor, grenade launcher | CTYPESA |
| `pki-hover-red` | Jak 2 jetpack guard, its 17 clips, idle, fly-forward and shoot0 first | CTYPESC |
| `pki-hover-blue` | The same, its `cguardgame-*` images taken from Jak 3's blue guard (`textures_from`, the mod Battlefront's recipe) | CTYPESC |

The primitive lists come from Haven City: New Dawn's level port. A guard's model is chosen when its
process is made (`pki-guard-skel-name`); a Krimzon Guard then plays the blue guard's clips from
`crimson-guard-ag` (`pki-guard-clips`), which keeps Jak 3's animation pace, the clip already on its
channels at birth swapped too, so that not even its first frames play the model's own clip.

A jetpack guard is a `flying-turret` drawn with `pki-hover-red` or `pki-hover-blue`: the first four
processes of the turrets' pool (`PKI_JETPACKS`), two of each side (`pki-pick-look`); the others stay
stock turrets, which only go out outside the zones. Its idle and forward-flight clips loop at 0.25
clip frame a 60th of a second (`PKI_HOVER_RATE`: the rip's 15 frames a second; 0.5 played them twice
too fast, the mod Battlefront's measure). A red one registers as the faction praxis-kguard, a blue one
as a rifle guard (type 4), so that each side's guards seek out the other side's jetpacks only. The
jetpack guards hate the other side's jetpacks most (0.9, `pki-hover-hatred`), then Jak for a red
one (0.6), then the other side's guards (0.5).
Jak 3's flying turret only targets what is below it (`kg-squad-member-method-219`): `pki-hover-sees?`
lets a jetpack guard also target the other side's jetpack above it, within the same 60 m across and
15 m up or down (without it, of two jetpacks at the same height only the higher one aimed at the
other: the mod Haven City: New Dawn's test).

### Death

A blue guard's death (`death-default`) switches its model to the generic renderer for a dissolve: the
mesh shows 4 frames, then part 53 sparks drift from its vertices. The generic renderer can't draw a
build-actor model (the game crashed), so a Krimzon Guard's death timer is cleared as it is set
(`pki-death-start`, on `'death-start`) and `pki-death-fx` rebuilds the dissolve: 60 sparks a frame on
its bones for the 4 frames the mesh shows, then the mesh hidden. Frame by frame it matches a blue
guard's (the mod Haven City: New Dawn's comparison); a blue guard keeps Jak 3's own.

## 4. Zones

`*mod-praxis-kg-invasion-zones*` holds one bit per district, all nine on by default:

| Bit | Menu entry | Territories (`nav-territory-type`) |
|---|---|---|
| 0 | Port | `port-ff-deep`, `port-ff-near-kg`, `port-ff-kg-border` |
| 1 | Port, Metal Head border | `port-ff-near-mh`, `port-ff-mh-border` |
| 2 | Industrial Section A | `inda-kg-ff-border`, `inda-kg`, `inda-kg-deep` |
| 3 | Industrial Section B | `indb-kg-deep`, `indb-kg`, `indb-kg-ff-border` |
| 4 | Slums A | `sluma-ff-kg-border`, `sluma-ff`, `sluma-ff-deep` |
| 5 | Slums B | `slumb-ff-deep` |
| 6 | Slums C | `slumc-ff-deep` |
| 7 | Genc | `genc-border`, `genc` |
| 8 | Metal Head city | `mhcity-mh-ff-border`, `mhcity-mh`, `mhcity-mh-deep` |

These are the 21 regular territories of Jak 3's city; the `special*` ones are missions'. Changing the
switch or a zone rebuilds the city's traffic (`ctywide-activate`, as a death does), except during a
mission. Setting the switch to the value it already has rebuilds nothing: a rebuild followed in the
same frame by a warp inside the city leaves it empty (the test notebook's note).

## 5. Hooks in Jak 3's code

Each marked line (`og:praxis-kg-invasion`) calls a function of `praxis-kg-invasion.gc` that answers
like the stock code while the invasion is off. Most of them sit next to a war hook of the mod
(`og:jak2-haven-city`) on the same line of Jak 3's code: the two calls are composed there, each
answering like the stock code outside its own mode (the mod's guide, 10).

| File | Hook | Purpose |
|---|---|---|
| `levels/city/traffic/citizen/guard.gc` | `pki-guard-skel-name`, `pki-guard-clips`, `pki-guard-type`, `pki-attacker-type`, `pki-guard-flags`, `pki-guard-activated`, `pki-kg?`, `pki-no-aim?` | Look, clips, weapon (no tazer), attack-controller type 13, yellow = dark guard, enemy mask, no Breath of Peace alert raised by a Krimzon Guard, no auto-aim at a Freedom League guard (Breath of Peace, and New Dawn's war) |
| `levels/city/protect/flying-turret.gc` | `pki-turret-skel-name`, `pki-unit-scale`, `pki-attacker-type`, `pki-hover-animate`, `pki-hover-nozzle!`, `pki-hover-sees?` | The jetpack guards on the turret code, and their sight of an enemy jetpack above them |
| `levels/city/common/kg-squad-member.gc` | `pki-hover-hatred` | The jetpack guards' targets: the other side's jetpacks first, then its guards; Jak for a red one |
| `levels/city/common/guard-rifle.gc`, `guard-grenade.gc`, `guard-states.gc` | `pki-melee-ok?`, `pki-reload-speed`, `pki-reload-break-ok?` | Rifle butt for Jak only, faster reload, no same-frame state loop |
| `levels/city/traffic/citizen/citizen.gc` | `pki-shuffle-rate` | Shuffle steps at the pace of the ground covered |
| `engine/ai/enemy.gc` | `pki-death-start` | The blue guard's dissolve rebuilt for a custom model (the generic renderer can't draw it) |
| `levels/city/traffic/traffic-manager.gc`, `traffic-engine.gc` | `pki-want-count`, `pki-spawn-ok?`, `pki-get-from-inactive` (`pki-wake-ok?`) | Pools, types allowed in a zone, which sleeping unit goes out where |
| `levels/wascity/cty-faction.gc` | `pki-permission`, `pki-fight-music` | Spawn permissions in a zone, fight music |
| `levels/wascity/traffic-util.gc` | `pki-cell-dist` | Guards woken from further away and kept off screen longer |
| `levels/city/traffic/vehicle/vehicle-rider.gc` | `pki-kg?` | A red ship's Krimzon Guard pilot knocked off raises no alert and vanishes |
| `levels/wascity/cty-attack-controller.gc` | none | 128 attackers instead of 64: the Krimzon Guard and the ships filled the 64, and a citizen given no slot crashed |

The faction praxis-kguard is attack-controller target type 13, free in Jak 3's table of 17 types;
`pki-hatred-set!` (`pki-city.gc`) adds its three hatred entries. A red ship registers as type 13 too,
a blue one as a rifle guard (4), each with a callback that leaves the citizens and the ships out.

## 6. Tests

The smoke tests are in the mod's [test notebook](haven_city_new_dawn_tests.md) (scenarios in
[`praxis-kg-invasion_smoke.gc`](praxis-kg-invasion_smoke.gc)), the standalone mod's results next to
the merged mod's; their GIFs and screenshots are in the mod's artifact (the mod's guide). The first
runs, before the notebook:

Run on 2026-11-04 with a debug boot, the save of slot 1, Jak invulnerable, every zone on: 80 s in
the port, then 50 s in the industrial section, a count every 10 s.

| Where | Blue guards | Red | Yellow | Red jetpacks | KG robots, Metal Heads | KG aiming at blue | Blue aiming at KG | Music |
|---|---|---|---|---|---|---|---|---|
| Port | 3 to 6 | 2 to 4 | 1 to 3 | 1 to 2 | 0 | 2 to 6 | 3 to 6 | `portattk` (the first choice) |
| Industrial section | 4 to 9 | 4 to 7 | 1 to 3 | 2 to 3 | 0 | 4 to 9 | 4 to 9 | `portattk` |

The screenshots in `docs/img/mod/` come from that run. The game never crashed. A second run with
Jak 2's music, the same way (2026-11-05): port 1 to 6 blue, 1 to 3 red, 1 to 3 yellow, 0 to 3
jetpacks; industrial section 4 to 6 blue, 3 to 5 red, 2 yellow, 2 jetpacks; music `pkidang4` at
every count, the game's log showing `Load music pkidang4` and no error; no crash.

## 7. Limits

- The Krimzon Guards have no minimap icon of their own: their blue icon is removed
  (`pki-kg-icons-off`), the minimap has no red guard class.
- They speak Jak 3's guard lines.
- Installing the mod needs Jak 2 installed in the launcher too: the models and the music come from
  its disc.
- Tested with a save whose story isn't over; a finished story's city has more guards and was not
  tested.
