# Haven City: New Dawn — Jak 3

<p align="center">
  <img src="https://img.shields.io/badge/OpenGOAL-Mod-blue.svg" alt="OpenGOAL Mod">
  <img src="https://img.shields.io/badge/Game-Jak%203-orange.svg" alt="Target Game">
  <img src="https://img.shields.io/badge/AI--assisted-Modding-purple.svg" alt="AI Assisted">
</p>

> **Contents:** [Overview](#overview) · [Requirements](#requirements) · [Key Features](#key-features) · [Controls](#controls) · [Download & Play](#download--play-via-opengoal-launcher-players) · [Developer Setup](#developer-setup--local-compilation) · [Demo Video](#demonstration-video) · [Technical Documentation](#technical-documentation)

---

## Overview
Jak 2's Haven City and the places around it, playable inside Jak 3, as they are at the end of
Jak 2: the city district by district, its interiors, the palace, Dead Town, the pumping station,
the mountain, Haven Forest, the fortress and its prison, the stadium and the dig site. Everything
is rebuilt from your own copy of Jak 2. A war mode sets Jak 2's Krimzon Guards against Jak 3's
Freedom League. Two more modes change Jak 3's own city: **Breath of Peace** brings peace, Jak 2's
alert, the Freedom League's Hellcats and busier streets, and the **Praxis invasion** brings Jak 2's
Krimzon Guard into Jak 3's streets. Both were mods of their own before joining this one.

- **Target Game:** Jak 3
- **Repository:** [`whozghiar/jak3-mod-haven-city-new-dawn`](https://github.com/whozghiar/jak3-mod-haven-city-new-dawn)

## Requirements

> [!IMPORTANT]
> You need your own copy of **both Jak 2 and Jak 3** (discs, or ISOs made from them). Made and
> tested with the European Jak 2 (PAL, SCES-51608) and the American Jak 3 (NTSC-U, SCUS-97330).
> The mod contains nothing of either game: its levels, models, textures, music and voices are
> made on your machine from your games.

## Key Features
- **Jak 2's city:** its districts and the stadium, loaded district by district like in Jak 2.
- **30 places around it:** the Hip Hog, the palace, Dead Town, the pumping station, Haven Forest,
  the fortress and its prison, the dig site and more, reached through Jak 2's doors.
- **The end of Jak 2:** every level as the game leaves it, with its hazards and no enemies.
- **A living city:** citizens, guards and vehicles, Jak 2's Hellcats and guard bikes, Jak 2's alert.
- **War mode:** Jak 2's Krimzon Guards against Jak 3's Freedom League, in Jak 2's city and the
  places around it. Both sides move and die alike: the red and yellow guards play the blue guards'
  animations and die like them, in Jak 3's purple cloud. Red and blue jetpack guards, two of each
  side, fight each other in the air and the guards below; the blue ones wear Jak 3's own blue
  guard armor.

![Krimzon Guards and Freedom League guards fighting in Jak 2's slums](docs/img/mod/war-fight.gif)

![A red and a blue jetpack guard fighting over the slums](docs/img/mod/war-jetpacks-fight.gif)
- **Breath of Peace (Jak 3's city):** four switches, alone or together.
  - **Peace in Haven City:** Freedom League guards in every district, citizens in every district
    but the Metal Head zone, no Krimzon Guard robot and no Metal Head. Missions that need enemies
    still get them.
  - **Jak 2 alert system:** hurt a citizen or attack a guard and the city goes on alert: five
    levels, guards hunting you, battle music, a red-pulsing minimap. Lie low about 30 seconds and it
    ends.
  - **Freedom League Hellcats:** three gunships flown by Freedom League guards (five from alert
    level 3). Steal one with Triangle like a city car, fire its front gun with R1.
  - **Busier streets:** 16 male and 16 female citizens and 10 fat ones at once (stock: 10, 10, 3),
    and 1.7 times the guards.
- **Praxis invasion (Jak 3's city):** red and yellow Krimzon Guards and red jetpack guards fight the
  Freedom League's blue guards and blue jetpack guards in the districts you pick. Both sides move and
  die alike, the citizens flee, and the fights play Jak 2's music of the fight against Baron Praxis.
  A Jak 3 mission keeps the city as it wants it; the invasion comes back when it ends.

![Krimzon Guards and Freedom League guards fighting in the port](docs/img/mod/invasion-port.jpg)

![A Krimzon Guard and a blue guard killed side by side dissolve alike](docs/img/mod/invasion-death.gif)
- **Jak 2's sound:** its music, ambiences and voices.
- **Mini-games:** Whack-a-Metal-Head, Onin's bubble game, Vin's game.
- **Time of day** of Jak 2's levels set from the menu; the weather is the Mods menu's Misc options > Weather, with the mod off too.
- **Travelling:** warps to every place, time gates between the two games, saving anywhere.

## Controls

| Action | How |
|---|---|
| Open the mod's menu | L3 + SELECT, then Mods ▸ Haven City: New Dawn |
| Take an air train or a time gate, play a mini-game | Triangle when the prompt shows; R3 quits a game |
| Steal a Freedom League Hellcat (Breath of Peace), fire its front gun | Triangle next to it; R1 while flying it |

| Menu entry | Does |
|---|---|
| Mod enabled | Switches the mod on or off (off at each boot); off, Jak 3 is unchanged |
| KG-Guard vs Freedom Fighters | Switches the war mode on or off (off at each boot) |
| Warp to Haven City (Jak 2) | Warp to Jak 2 (the underground hideout), Warp to a district, Warp outside the city (or back to Jak 3's Freedom HQ) |
| Time of day (Jak 2's levels) | The hour in Jak 2's levels; usable with the mod off. The weather of the whole game is in the Mods menu's Misc options > Weather |
| Breath of Peace (Jak 3's city) | Peace in Haven City, Jak 2 alert system, Freedom League Hellcats, Busier streets: each on or off (off at each boot) |
| Praxis invasion (Jak 3's city) | Invasion on; Conflict zones: the whole city (default) or the districts you tick |

The war and the warps are greyed out while the mod is off; the two modes of Jak 3's city work with
it off too. Peace and the Praxis invasion exclude each other: switching one on switches the other
off.

![The mod's page of the Mods menu](docs/img/mod/mods-menu.jpg)

![Breath of Peace's four switches](docs/img/mod/menu-peace.jpg)

## Download & Play via OpenGOAL Launcher (Players)

Install Jak 2 and Jak 3 in the OpenGOAL Launcher first, each from your own ISO. While the launcher
installs the mod, it makes the mod's levels from your installed Jak 2 (a minute or two more than
a usual mod); without Jak 2 the install stops with error code 4060.

Each release also carries the mod's texture pack (`haven-city-new-dawn-textures-v*.zip`). It is
optional: the mod's models and their colors are made without it.

### Option A — Add Custom Mod Source (Recommended)
1. In the **OpenGOAL Launcher**, open **Settings ▸ Mods ▸ Add Custom Mod Source**.
2. Paste this catalog URL:
   ```text
   https://raw.githubusercontent.com/whozghiar/jak3-mod-haven-city-new-dawn/main/index.json
   ```
3. In the **Mods** tab, find **Haven City: New Dawn** and click **Install**.

### Option B — Manual Installation from GitHub Releases
1. Download the package for your system from the [Releases](https://github.com/whozghiar/jak3-mod-haven-city-new-dawn/releases) tab (`windows-haven-city-new-dawn-v*.zip` or `linux-haven-city-new-dawn-v*.zip`).
2. Extract it into `<launcher installation folder>/features/jak3/mods/_local/haven-city-new-dawn/`.
3. Run the mod's decompile and compile from the launcher, then launch the game.

---

## Developer Setup & Local Compilation

1. Copy each disc's files into `iso_data/jak2` and `iso_data/jak3`.
2. Build the tools and generate the levels (the first run extracts all of Jak 2, about 11 GB):
   ```bash
   task set-game-jak3
   task build-release-game
   task build-release-decomp
   task level-port -- custom_assets/jak3/ports/jak2-haven-city/port.jsonc
   ```
   The blue jetpack guard, the Praxis invasion's models and its fight music are made from both
   discs by `task modding-models`; `task extract` then bakes them, and Breath of Peace's Hellcat,
   into the guards' levels.
3. Build and run: `task repl`, then `(mi)`, then `task boot-game`. In the game, open the Mods menu
   and warp to Haven City.

## Demonstration Video

[![Demonstration Video](https://img.youtube.com/vi/1_B4fGxRQZ0/maxresdefault.jpg)](https://youtu.be/1_B4fGxRQZ0)

**[Watch the demonstration video on YouTube](https://youtu.be/1_B4fGxRQZ0)**

## Technical Documentation
- [`docs/modding/current_mod/haven_city_new_dawn_readme.md`](docs/modding/current_mod/haven_city_new_dawn_readme.md): the developer guide (GOAL basics, hooks, the war mode, color variants).
- [`docs/modding/current_mod/haven_city_new_dawn_reference.md`](docs/modding/current_mod/haven_city_new_dawn_reference.md): how each feature works, for a beginner.
- [`docs/modding/current_mod/haven-city-breath-of-peace_readme.md`](docs/modding/current_mod/haven-city-breath-of-peace_readme.md) and [`praxis_kg_invasion_readme.md`](docs/modding/current_mod/praxis_kg_invasion_readme.md): the two modes of Jak 3's city.

---
*(AI-assisted)*
