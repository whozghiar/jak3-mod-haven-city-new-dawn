# Praxis KG Invasion: test notebook

The in-game smoke tests of Praxis KG Invasion: what each one checks and its last result. The
scenarios live in [`praxis-kg-invasion_smoke.gc`](praxis-kg-invasion_smoke.gc), one numbered
scenario per test; the `smoke-tests` skill explains how to run them. The mod's first tests, run
before this notebook, are in the developer guide,
[6](praxis_kg_invasion_readme.md#6-tests).

## Run a test

```bash
python scripts/modding/smoke_test.py install jak3 docs/modding/current_mod/praxis-kg-invasion_smoke.gc --scenario <n>
task compile-check
python scripts/modding/smoke_test.py run jak3 <test-id> --timeout 300
python scripts/modding/smoke_test.py remove jak3
```

Each scenario boots in debug (save slot 1 loaded), switches the invasion on or off with the Mods
menu's own function (every zone on), warps to the port of Jak 3's city (`ctyport-start`), makes
Jak invulnerable for the run and saves nothing.

## Tests

| ID | Checks | Scenario | Boot | Pass when | Last result |
|---|---|---|---|---|---|
| pki-clips | Every Krimzon Guard of the invasion plays the blue guard's clips (`crimson-guard-ag`) from its first frame, sampled 4 times a second for 60 s in the port | 1 | debug | `SMOKE PASS every Krimzon Guard plays crimson-guard-ag clips` | 2026-12-02 PASS: `SMOKE audit kg 570 ok 570 \| ff 451 ok 451`; `smoke-clips.png` (a blue jetpack guard in the sky), the artifact's GIF |
| pki-death | A Krimzon Guard and a blue guard killed side by side in the same frame play the same death clip; the blue guard keeps Jak 3's dissolve, the Krimzon Guard gets it rebuilt by hand | 2 | debug | `SMOKE PASS the Krimzon Guard dissolves by hand (timer cleared, a dissolve process)` and `SMOKE PASS the blue guard keeps Jak 3's own dissolve` | 2026-12-02 PASS: `clips crimson-guard-die crimson-guard-die`, `death timers 0 16 dissolve processes 1 0`; `docs/img/mod/invasion-death.gif`. The first try found no pair of guards 25 s after the warp (the scenario now waits 60 s at most for one) |
| pki-jets | Red and blue jetpack guards are out (two of each at most), no unit aims at its own side, and a red and a blue one at the same height aim at each other | 3 | debug | `SMOKE PASS the red jetpack guard aims at the blue one` and `SMOKE PASS the blue jetpack guard aims at the red one` | 2026-12-02 PARTIAL. The census PASSES in both runs: 2 red and 2 blue jetpacks at most, no unit aiming at its own side. Over the two runs both colours aimed at each other: run 1 `blue jets aim red-jet 86`, `red jets aim blue-jet 0`; run 2 `red jets aim blue-jet 35`, `blue jets aim red-jet 3` (one blue out at a time). The 5-second fight in front of Jak FAILED twice and was stopped, as the test rules require. Run 1: no pair out at its start (it now waits 60 s). Run 2: `frames aiming at each other: red 0 blue 0 of 300`: each jetpack kept a guard on foot past the cleared 40 m as its target, the two at the same height (`heights 20.39 20.33`). `docs/img/mod/invasion-jetpacks.jpg`, `invasion-jetpacks.gif` |
| pki-off | Non-regression, invasion off: no Krimzon Guard and no jetpack guard in the city, and a blue guard keeps Jak 3's own dissolve | 4 | debug | `SMOKE PASS no Krimzon Guard with the invasion off` and `SMOKE PASS the blue guard keeps Jak 3's dissolve` | 2026-12-02 PASS: `audit kg 0 ok 0 \| ff 195 ok 195`, `jets red 0 blue 0`, `blue death timers 16`, `dissolve processes 0` |
| pki-menu | The mod's page of the Mods menu and its zones (pictures for the docs) | 5 | debug | `SMOKE PASS the mod's page is in the Mods menu` | 2026-12-02 PASS: `docs/img/mod/mods-menu.jpg`, `menu-zones.jpg` |
