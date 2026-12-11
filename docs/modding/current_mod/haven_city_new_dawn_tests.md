# Haven City: New Dawn: test notebook

The in-game smoke tests of Haven City: New Dawn and of the two mods merged into it for Jak 3's city,
Breath of Peace and the Praxis invasion, now an option of Breath of Peace: what each test checks and its
last result. Each part has its scenario file, one numbered scenario per test; the `smoke-tests`
skill explains how to run them. Older tests of the mod ran from temporary files and are described
in the developer guide, [8](haven_city_new_dawn_readme.md#8-building-and-testing).

| Part | Scenarios |
|---|---|
| New Dawn (Jak 2's world, the war) | [`haven_city_new_dawn_smoke.gc`](haven_city_new_dawn_smoke.gc) |
| Breath of Peace | [`haven-city-breath-of-peace_smoke.gc`](haven-city-breath-of-peace_smoke.gc) |
| Praxis invasion | [`praxis-kg-invasion_smoke.gc`](praxis-kg-invasion_smoke.gc) |

## Run a test

```bash
python scripts/modding/smoke_test.py install jak3 docs/modding/current_mod/<scenario file> --scenario <n>
task compile-check
python scripts/modding/smoke_test.py run jak3 <test-id> --timeout 300
python scripts/modding/smoke_test.py remove jak3
```

Each scenario boots in debug, unless its row says retail, switches what it tests with the Mods
menu's own functions, makes Jak invulnerable for the run and saves nothing. No boot loads a save
(master-dev's since 2026-10-10, New Dawn's since 2026-12-11): every debug scenario loads save
slot 1 itself, so a standalone build compared with this one runs from the same story point. Jak 3's
city traffic depends on it: on a new game the Industrial Section has no guard and no robot. A
retail boot plays the title and the opening scene first; the scenario loads the save once Jak
comes out in the desert (run `nd-noboot-menu-9`, 2026-12-11).

The modes' scenarios name only what the standalone mod had too, so the same scenario ran in the
standalone mod (its own worktree and build) and in this one, to check that the merge changed
nothing. Each of their rows gives both results.

## Tests

## New Dawn

| ID | Checks | Scenario | Boot | Pass when | Last result |
|---|---|---|---|---|---|
| war-clips | During the war, every Krimzon Guard on foot (traffic and transports) and every Krimzon Guard pilot plays the blue guard's clips (`crimson-guard-ag`), sampled 4 times a second for 60 s in the slums | 1 | debug | `SMOKE PASS every Krimzon Guard on foot plays crimson-guard-ag clips` | 2026-12-11 PASS with the two modes of Jak 3's city merged in (run `nd-merged-war-clips`): `audit kg 2068 ok 2068 \| ff 1919 ok 1919`, `kg pilots 240 ok 240`. 2026-12-02 PASS: `audit kg 1726 ok 1726 \| ff 1527 ok 1527`, `kg pilots 39 ok 39`, the same 19 clips on both sides; `smoke-war-clips.png`, `docs/img/mod/war-fight.gif`. Earlier runs that day: the audit's own code crashed once (a channel pointing at no object) and counted clips of another level's copy of `crimson-guard-ag` as failures on both sides (1755/1683 and 1880/1805); it now checks clip names |
| war-death | A Krimzon Guard and a blue guard killed side by side in the same frame (the other guards near Jak removed) play the same death clip; the blue guard keeps Jak 3's dissolve, the Krimzon Guard gets it rebuilt by hand | 2 | debug | `SMOKE PASS the Krimzon Guard dissolves by hand (timer cleared, a death process)` and `SMOKE PASS Jak 3's dissolve seen on the blue guard` | 2026-12-02 PASS: `clips at death crimson-guard-die crimson-guard-die`, `death timers 0 16`, `death starts at recorded frames 94 81`; `docs/img/mod/war-death-compare.jpg` (each from its own start), `war-death-alike.gif`. Earlier the same day: drawing the blue guard's mesh on the Krimzon Guard for Jak 3's own dissolve crashed `gk` in the renderer at the first death of the war (run `nd-war-death-crash5`); the hand-made cloud was then tuned in 5 runs (100, 50, 30 sparks a frame over 16 frames, then 60 over the first 4), some shots hidden by grenades. Before the user's correction, the blue guards took the Krimzon Guard cloud (PASS, reverted) |
| war-off | Non-regression, war off: no Krimzon Guard and no jetpack guard in the traffic, and a blue guard keeps Jak 3's own dissolve | 3 | debug | `SMOKE PASS the blue guard keeps Jak 3's dissolve` | 2026-12-11 PASS merged (run `nd-merged-war-off`): no Krimzon Guard, no jetpack guard, `blue death timers 16`, `clouds 0`. 2026-12-02 PASS (run again after the jetpack change): `SMOKE PASS no jetpack guard with the war off`, `blue death timers 16`, `clouds 0` |
| place-soldiers | The Krimzon Guard soldiers of Dead Town play the blue guard's clips and dissolve like a blue guard (by hand) | 4 | debug | `SMOKE PASS every soldier plays crimson-guard-ag clips` and `SMOKE PASS the soldier dissolves by hand (timer cleared, a death process)` | 2026-12-02 PASS: `soldiers 1920 ok 1920`, `clips at death crimson-guard-die`, `soldier death timers 0`, `clouds 1`. The run before the first-frame clip swap: `soldiers 1760 ok 1759` (FAIL), and one run where the audit's own code crashed on a channel holding 0 |
| jetpacks | During the war, red and blue jetpack guards are out (two of each at once at most), aim at each other, and no guard on foot or jetpack guard aims at its own side; 90 s in the slums, sampled 4 times a second | 7 | debug | `SMOKE PASS two jetpack guards of each side out at once`, `SMOKE PASS no guard on foot aims at a jetpack guard of its own side` | 2026-12-02 PASS: `jets red 547 blue 518, at once at most red 2 blue 2`, red at a blue jet 62, blue at a red jet 157, own side 0. The same day before the changes: red 1 / blue 2 at most, red at blue 54 of 316, blue at red 78 of 602 (`nd-jets-before`); with the jetpacks' hatred of each other at 0.5: 29 and 21 |
| jets-fight | A red and a blue jetpack guard brought in front of Jak, the guards near him removed, aim at each other | 8 | debug | `SMOKE PASS the red jetpack guard aims at a blue one` and the blue one's | 2026-12-02 PASS: `frames aiming at each other: red 299 blue 299 of 300`; `docs/img/mod/war-jetpacks.jpg`, `war-jetpacks-fight.gif`. Before `hj2-war-hover-sees?`: red 0, blue 300 (the red one aimed at a guard on foot: a flying turret only aims below it); one try found no pair of jetpack guards out (now waited for, 60 s at most) |
| menu | The mod's page of the Mods menu and its warps, mod on, war off, where save slot 1 is (pictures for the README and the artifact) | 6 | debug | `SMOKE PASS the mod's page is in the Mods menu` and 2 shots | 2026-12-11 PASS with the three entries (run `nd-menu6`): Enabled, War between KG and FF, Warp to Haven City (Jak 2), Time of day (Jak 2); the warps Warp to Jak 2 Portal, Warp to a district, Warp outside the city; `menu-warps.jpg` (`mods-menu.jpg` now comes from `merged`). 2026-12-11 PASS merged (run `nd-merged-menu-6`): the page then listed Breath of Peace (Jak 3's city) and Praxis invasion (Jak 3's city). 2026-12-02 PASS: `smoke-mods-menu.png`, `smoke-menu-warps.png` |
| tour | Screenshots of Jak 2's world at noon, war off: the slums, the Hip Hog's street, the palace roof, Dead Town, the pumping station, Haven Forest, the mountain top, the stadium | 5 | debug | `SMOKE PASS the tour ended` and 8 shots | 2026-12-02 PASS: 8 `smoke-tour-*.png` |
| merged | Two Mods menu entries in a row (New Dawn, Breath of Peace), no Praxis Invasion entry; each entry's options greyed out while its mode is off; Breath of Peace's five entries (Enabled, Peace, Alert, Praxis Invasion, Select conflict zones); its Enabled switches Peace and the alert on, the invasion off; the zones greyed out until the invasion is on; one mode at a time; New Dawn switched off in Jak 2's world brings Jak back to Jak 3's Freedom HQ | 9 | retail | every line a `SMOKE PASS` | 2026-12-11 PASS with the two entries (run `nd-menu-merged`): `Mods menu indices: New Dawn 0, Breath of Peace 1, Praxis Invasion -1`, thirteen PASS lines; `docs/img/mod/mods-menu.jpg`, `menu-peace.jpg`, `menu-zones.jpg`, `smoke-back-to-freehq.png`. Earlier the same day, three entries (run `nd-menu4`): PASS; the run before (`nd-menu3`) FAILED the order alone: `New Dawn 2, Breath of Peace 0, Praxis Invasion 1`, with New Dawn's slug `haven-city-new-dawn`, which the menu's `string<=?` sort calls equal to the two others' (it starts them); the slug is now `haven-city-new-dawn-1` |
| bop-patrols | Breath of Peace on, at the port: Jak 2's blue Hellcats and guard bikes patrol (their art groups), three of each at most out of an alert; parked side by side in front of Jak for a picture; the mode off recalls them | 10 | debug | `SMOKE PASS Hellcats out`, `guard bikes out`, `three of each at most out of an alert`, `Breath of Peace off: no patrol left` | 2026-12-11 PASS (run `bop-patrols3`): `patrols at most: Hellcats 3, guard bikes 3`, art `bop-hellcat-blue` and `bop-guard-bike-blue`, both parked; `docs/img/mod/bop-patrols.jpg`. The runs before failed to park a Hellcat (its pool full: the patrols are now recalled first) |
| war-tour | The war on, Jak warped to seven places of Jak 2's city in turn (continues `hj2-ctyport-gungame`, `hj2-ctyinda-start`, `hj2-ctygena-start`, `hj2-ctyslumb-fort`, `hj2-ctymarka-brutter`, `hj2-ctyport-start`, `hj2-ctyfarma-start`), 15 s each: no crash as the districts unload under the war's vehicles | 11 | debug | `SMOKE PASS the war tour ends without a crash, Jak still here` | 2026-12-11 PASS (run `war-tour`): Jak 2's districts unloaded 7 times on the way, no `traffic-engine level-unlink ... forced off` line: the vehicle-on-an-unloaded-branch case of the crash fixed that day did not happen |
| war-glide | The war on, Jak carried through the same seven places by 8 m steps every 0.2 s (40 m/s, a Hellcat's pace), so the districts unload around him as when he flies | 12 | debug | `SMOKE PASS the war glide ends without a crash, Jak still here` | 2026-12-11 PASS (run `nd-war-glide`): Jak 2's districts unloaded 3 times on the way, no `forced off` line either |
| stolen-ship | Breath of Peace on (its defaults: Peace and the alert on, the invasion off), at the port: the pilot of the nearest blue ship knocked off as boarding does (`'knocked-off`); the squad's alert reaches Jak and the guards on foot turn on him | 13 | debug | `SMOKE PASS the alert is on (the red minimap pulse)`, `SMOKE PASS guards turned on Jak` | 2026-12-11 PASS (run `nd-stolen-ship4`): a blue guard bike 28 m away; `level 2, flags #x2, alarm #t` 20 s later, 9 guards on Jak at most; `docs/img/mod/bop-stolen-alert.gif`. The three runs before FAILED, each driving Jak into a parked ship: `nd-stolen-ship` boarded a parked Hellcat (its pilot already an invalid object) and no alert rose (level 0, 0 guards on Jak); `nd-stolen-ship2` did not board from 7 m; `nd-stolen-ship3` found no ship to park. The scenario then knocked the pilot off by event; boarding a flying ship is played by hand |
| red-vs-blue | Breath of Peace and the Praxis invasion on, at the port, 90 s: red Hellcats and guard bikes flown by Krimzon Guards and blue ones flown by Freedom League guards, both sides firing; a still of a red ship | 14 | debug | the five `SMOKE PASS` lines | 2026-12-11 PASS (run `nd-red-vs-blue`): `Hellcats blue 3 red 3, guard bikes blue 3 red 3; pilots red 6 blue 6`, rounds in flight on 1616 frames from blue ships and 1359 from red ones, with Jak raising no alert; `docs/img/mod/bop-red-ship.jpg`, `bop-red-vs-blue.gif`. Seen in the GIF: a red guard bike hovering over Jak, whom it hates (invulnerable in the test) |

## Breath of Peace

Scenarios 1 and 2 warp to the Industrial Section (`ctyinda-start`), the others to the port
(`ctyport-start`). Counts are the most seen at once over the scenario's watch.

| ID | Checks | Scenario | Boot | Pass when | Standalone (2026-12-11) | Merged (2026-12-11) |
|---|---|---|---|---|---|---|
| bop-peace | Peace in Haven City: guards and citizens out, no Krimzon Guard robot, no Metal Head | 1 | debug | the five `SMOKE PASS` lines | PASS: guards 6, citizens 2, robots 0, Metal Heads 0 | PASS: the same counts |
| bop-off | Non-regression, the four switches off: robots and Metal Heads stay, no Hellcat, the fat citizens' stock pool | 2 | debug | `SMOKE PASS peace not enforced`, `no Hellcat`, `the fat citizens' stock pool (3 at most)` | PASS: guards 7, robots 9, Metal Heads 6 | PASS: guards 5, robots 7, Metal Heads 4 |
| bop-hellcats | Freedom League Hellcats: three out of an alert | 3 | debug | `SMOKE PASS Hellcats out`, `three Hellcats at most out of an alert` | PASS: 3 Hellcats, the first after 500 ms | PASS: the same |
| bop-alert | Jak 2 alert system: an attack on a guard raises the alert, guards hunt Jak | 4 | debug | `SMOKE PASS the alert rose`, `guards hunt Jak` | PASS: level 1, music fight1, 4 guards hunting Jak | PASS: 5 guards hunting Jak |
| bop-crowds | Busier streets: 16 male, 16 female and 10 fat citizens at most, 1.7 times the guards | 5 | debug | `SMOKE PASS male citizens 16/15`, `fat citizens 10/9` | PASS: 16/15, 16/15, 10/9, guards 15/11 | PASS: the same |

The standalone `bop-off` first ran without the save (runs `bop-sa-off`, `bop-sa-off-2`): every
count 0, the same as stock master-dev without it. With the save loaded, both builds fill the city.

## Praxis invasion

Every scenario warps to the port (`ctyport-start`) with every zone on. The standalone mod's results
are from 2026-12-02 unless dated.

| ID | Checks | Scenario | Boot | Pass when | Standalone | Merged (2026-12-11) |
|---|---|---|---|---|---|---|
| pki-clips | Every Krimzon Guard of the invasion plays the blue guard's clips (`crimson-guard-ag`) from its first frame, sampled 4 times a second for 60 s | 1 | debug | `SMOKE PASS every Krimzon Guard plays crimson-guard-ag clips` | PASS: `audit kg 570 ok 570 \| ff 451 ok 451`; `smoke-clips.png`, the artifact's GIF | PASS: `audit kg 364 ok 364 \| ff 427 ok 427` |
| pki-death | A Krimzon Guard and a blue guard killed side by side play the same death clip; the blue guard keeps Jak 3's dissolve, the Krimzon Guard gets it rebuilt by hand | 2 | debug | `SMOKE PASS the Krimzon Guard dissolves by hand (timer cleared, a dissolve process)` and `SMOKE PASS the blue guard keeps Jak 3's own dissolve` | PASS: `clips crimson-guard-die crimson-guard-die`, `death timers 0 16 dissolve processes 1 0`; `docs/img/mod/invasion-death.gif` | PASS: the same lines |
| pki-jets | Red and blue jetpack guards out (two of each at most), no unit aims at its own side, and a red and a blue one at the same height aim at each other | 3 | debug | `SMOKE PASS the red jetpack guard aims at the blue one` and the blue one's | PARTIAL: the census passed twice (2 red and 2 blue at most, no unit aiming at its own side); the 5-second fight in front of Jak failed twice (`frames aiming at each other: red 0 blue 0 of 300`: each kept a guard on foot as its target) and was stopped. `docs/img/mod/invasion-jetpacks.jpg` | not run |
| pki-off | Non-regression, invasion off: no Krimzon Guard and no jetpack guard, a blue guard keeps Jak 3's own dissolve. The invasion, off at boot, is switched off again in the city: nothing is rebuilt | 4 | debug | `SMOKE PASS no Krimzon Guard with the invasion off` and `SMOKE PASS the blue guard keeps Jak 3's dissolve` | 2026-12-11 PASS: `audit kg 0 ok 0 \| ff 243 ok 243`, `blue death timers 16`, `dissolve processes 0` | PASS (run `nd-pki-off-fix`): `audit kg 0 ok 0 \| ff 250 ok 250`, `blue death timers 16`, `dissolve processes 0` |
| pki-inside | The invasion switched off inside Jak 3's city, where it was on: no Krimzon Guard is left, the city's own guards and citizens come back | 6 | debug | `SMOKE PASS no Krimzon Guard after the switch`, `... Freedom League guards out ...`, `... citizens out ...` | not run | PASS (run `nd-pki-inside-fix`): `audit kg 140` before, `audit kg 0 ok 0 \| ff 286 ok 286` after; civilian-male 2 out, want 10 |
| pki-menu | The invasion's entries in Breath of Peace's page and its zones (pictures for the docs) | 5 | retail | `SMOKE PASS the mod's page is in the Mods menu` | PASS: its own page | PASS (run `nd-pki-menu-merged`): Breath of Peace's page, then its zones, the ten entries |

> [!NOTE]
> Switching the invasion to the value it already had rebuilt Jak 3's city for nothing (`pki-changed!`,
> which runs ctywide's activation again). A rebuild followed in the same frame by a warp inside the
> city left it empty: the traffic's unit types lost their level, so no pool was made (run
> `nd-pki-same-7`, 2026-12-11: `active 0 inactive 0 want 7 flags #x7`, guards and citizens alike).
> Only a scenario did that (the invasion off at boot, switched off, then the warp); the standalone
> mod still does. The switch now does nothing when the value does not change.

Add a row for each new feature; update the last result after each run, a failure included.
