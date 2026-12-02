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
| war-death | A Krimzon Guard and a blue guard killed side by side in the same frame play the same death clip and both take the mod's death cloud | 2 | debug | `SMOKE PASS the blue guard's death cloud is the mod's too` | 2026-12-02 PASS: `death timers 0 0 clouds 2 1`, `SMOKE PASS same death clip`; `docs/img/mod/war-death-alike.gif`. The run before: the clouds were counted at the same moment and one had ended (`FAIL a death cloud process for each`, both death timers 0); now counted per death |
| war-off | Non-regression, war off: no Krimzon Guard in the traffic, and a blue guard keeps Jak 3's own dissolve | 3 | debug | `SMOKE PASS the blue guard keeps Jak 3's dissolve` | 2026-12-02 PASS: `ff 238 ok 238`, no Krimzon Guard, `blue death timers 16`, `clouds 0`; `smoke-peace-death.png` |
| place-soldiers | The Krimzon Guard soldiers of Dead Town play the blue guard's clips and die in the mod's cloud | 4 | debug | `SMOKE PASS every soldier plays crimson-guard-ag clips` | 2026-12-02 PASS: `soldiers 1920 ok 1920`, `soldier death timers 0`, `clouds 1`. The run before the first-frame clip swap: `soldiers 1760 ok 1759` (FAIL), and one run where the audit's own code crashed on a channel holding 0 |
| tour | Screenshots of Jak 2's world at noon, war off: the slums, the Hip Hog's street, the palace roof, Dead Town, the pumping station, Haven Forest, the mountain top, the stadium | 5 | debug | `SMOKE PASS the tour ended` and 8 shots | 2026-12-02 PASS: 8 `smoke-tour-*.png` |

Add a row for each new feature; update **Last result** after each run, a failure included.
