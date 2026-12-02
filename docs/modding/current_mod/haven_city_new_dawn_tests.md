# Haven City: New Dawn: test notebook

The in-game smoke tests of Haven City: New Dawn: what each one checks and its last result. The
scenarios live in [`haven_city_new_dawn_smoke.gc`](haven_city_new_dawn_smoke.gc), one numbered
scenario per test; the `smoke-tests` skill explains how to run them. Older tests of the mod ran
from temporary files and are described in the developer guide,
[8](haven_city_new_dawn_readme.md#8-building-and-testing).

## Run a test

```bash
python scripts/modding/smoke_test.py install jak3 docs/modding/current_mod/haven_city_new_dawn_smoke.gc --scenario <n>
task compile-check
python scripts/modding/smoke_test.py run jak3 <test-id> --timeout 300
python scripts/modding/smoke_test.py remove jak3
```

Each scenario boots in debug (save slot 1 loaded), switches the mod on and the war on or off
with the Mods menu's own functions, warps to a continue point of the mod, makes Jak invulnerable
for the run and saves nothing.

## Tests

| ID | Checks | Scenario | Boot | Pass when | Last result |
|---|---|---|---|---|---|
| war-clips | During the war, every Krimzon Guard on foot (traffic and transports) and every Krimzon Guard pilot plays the blue guard's clips (`crimson-guard-ag`), sampled 4 times a second for 60 s in the slums | 1 | debug | `SMOKE PASS every Krimzon Guard on foot plays crimson-guard-ag clips` | 2026-12-02 PASS: `SMOKE audit kg 1726 ok 1726 \| ff 1527 ok 1527`, `kg pilots 39 ok 39`, the same 19 clips on both sides; `smoke-war-clips.png`, `docs/img/mod/war-fight.gif`. Earlier runs the same day: the audit's own code crashed once (a channel pointing at no object) and counted clips of another level's copy of `crimson-guard-ag` as failures on both sides (1755/1683 and 1880/1805); it now checks clip names |
| war-death | A Krimzon Guard and a blue guard killed side by side in the same frame (the other guards near Jak removed) play the same death clip; the blue guard keeps Jak 3's dissolve, the Krimzon Guard gets it rebuilt by hand | 2 | debug | `SMOKE PASS the Krimzon Guard dissolves by hand (timer cleared, a death process)` and `SMOKE PASS Jak 3's dissolve seen on the blue guard` | 2026-12-02 PASS: `clips at death crimson-guard-die crimson-guard-die`, `death timers 0 16`, `death starts at recorded frames 94 81`; `docs/img/mod/war-death-compare.jpg` (each from its own start), `war-death-alike.gif`. Earlier the same day: drawing the blue guard's mesh on the Krimzon Guard for Jak 3's own dissolve crashed `gk` in the renderer at the first death of the war (run `nd-war-death-crash5`); the hand-made cloud was then tuned in 5 runs (100, 50, 30 sparks a frame over 16 frames, then 60 over the first 4), some shots hidden by grenades. Before the user's correction, the blue guards took the Krimzon Guard cloud (PASS, reverted) |
| war-off | Non-regression, war off: no Krimzon Guard and no jetpack guard in the traffic, and a blue guard keeps Jak 3's own dissolve | 3 | debug | `SMOKE PASS the blue guard keeps Jak 3's dissolve` | 2026-12-02 PASS (run again after the jetpack change): `SMOKE PASS no jetpack guard with the war off`, `blue death timers 16`, `clouds 0` |
| place-soldiers | The Krimzon Guard soldiers of Dead Town play the blue guard's clips and dissolve like a blue guard (by hand) | 4 | debug | `SMOKE PASS every soldier plays crimson-guard-ag clips` and `SMOKE PASS the soldier dissolves by hand (timer cleared, a death process)` | 2026-12-02 PASS: `soldiers 1920 ok 1920`, `clips at death crimson-guard-die`, `soldier death timers 0`, `clouds 1`. The run before the first-frame clip swap: `soldiers 1760 ok 1759` (FAIL), and one run where the audit's own code crashed on a channel holding 0 |
| jetpacks | During the war, red and blue jetpack guards are out (two of each at once at most), aim at each other, and no guard on foot or jetpack guard aims at its own side; 90 s in the slums, sampled 4 times a second | 7 | debug | `SMOKE PASS two jetpack guards of each side out at once`, `SMOKE PASS no guard on foot aims at a jetpack guard of its own side` | 2026-12-02 PASS: `jets red 547 blue 518, at once at most red 2 blue 2`, red at a blue jet 62, blue at a red jet 157, own side 0. The same day before the changes: red 1 / blue 2 at most, red at blue 54 of 316, blue at red 78 of 602 (`nd-jets-before`); with the jetpacks' hatred of each other at 0.5: 29 and 21 |
| jets-fight | A red and a blue jetpack guard brought in front of Jak, the guards near him removed, aim at each other | 8 | debug | `SMOKE PASS the red jetpack guard aims at a blue one` and the blue one's | 2026-12-02 PASS: `frames aiming at each other: red 299 blue 299 of 300`; `docs/img/mod/war-jetpacks.jpg`, `war-jetpacks-fight.gif`. Before `hj2-war-hover-sees?`: red 0, blue 300 (the red one aimed at a guard on foot: a flying turret only aims below it); one try found no pair of jetpack guards out (now waited for, 60 s at most) |
| menu | The mod's page of the Mods menu and its warps, mod on, war off, where save slot 1 is (pictures for the README and the artifact) | 6 | debug | `SMOKE PASS the mod's page is in the Mods menu` and 2 shots | 2026-12-02 PASS: `smoke-mods-menu.png` (Mod enabled, KG-Guard vs Freedom Fighters, Warp to Haven City (Jak 2), Time of day (Jak 2's levels)), `smoke-menu-warps.png` |
| tour | Screenshots of Jak 2's world at noon, war off: the slums, the Hip Hog's street, the palace roof, Dead Town, the pumping station, Haven Forest, the mountain top, the stadium | 5 | debug | `SMOKE PASS the tour ended` and 8 shots | 2026-12-02 PASS: 8 `smoke-tour-*.png` |

Add a row for each new feature; update **Last result** after each run, a failure included.
