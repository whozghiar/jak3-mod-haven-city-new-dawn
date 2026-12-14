# Haven City: New Dawn — Jak 3

<p align="center">
  <img src="https://img.shields.io/badge/OpenGOAL-Mod-blue.svg" alt="OpenGOAL Mod">
  <img src="https://img.shields.io/badge/Game-Jak%203-orange.svg" alt="Target Game">
  <img src="https://img.shields.io/badge/AI--assisted-Modding-purple.svg" alt="AI Assisted">
</p>

> **Contents:** [Overview](#overview) · [Key Features](#key-features) · [Download & Play](#download--play-via-opengoal-launcher-players) · [Developer Setup](#developer-setup--local-compilation) · [Demo Video](#demonstration-video) · [Technical Documentation](#technical-documentation)

---

## Overview
Jak 2's Haven City and the places around it, playable in Jak 3 as Jak 2 leaves them and rebuilt from your own copy of Jak 2. The mod also gathers two former mods that change Jak 3's own city: Breath of Peace, a mode of its own, and Praxis KG Invasion, now one of its options.

- **Target Game:** Jak 3
- **Repository:** [`whozghiar/jak3-mod-haven-city-new-dawn`](https://github.com/whozghiar/jak3-mod-haven-city-new-dawn), created from the modding base [`whozghiar/jak-project`](https://github.com/whozghiar/jak-project)

## Key Features
- **Jak 2's city:** its districts, the palace, Dead Town, Haven Forest, the fortress and the other places around it, with citizens, guards, vehicles (Jak 2's own Hellcats, painted Freedom League blue), Jak 2's music and voices.
- **War between KG and FF:** Jak 2's Krimzon Guard fights Jak 3's Freedom League in Jak 2's city, on foot, with jetpacks and in red and blue Hellcats and guard bikes (four of each): each side's ships attack the other side's guards on the ground, and the red ones hunt you. The Krimzon Guards on foot fight you too: one within about 30 m of you takes you before a blue guard, up to four at once, and the rest keep fighting the Freedom League. The city's turrets are on your side: they rise and fire at the red ships within 100 m, never at you. Your gun's auto-aim skips your side (the blue guards and ships). The streets are busier: 20 guards, 4 jetpack guards and 18 civilian vehicles at once, and a few citizens fleeing (3 at most).
- **Breath of Peace (Jak 3's city):** Jak 2's Hellcats and guard bikes, painted Freedom League blue, patrol the city's air lanes (three of each, five from alert level 3; your blows and shots hit them) and the streets are busier. Up to 16 guards walk the streets. To steal a ship, press Triangle near it: Jak hangs on its edge; Triangle again throws the pilot off and Jak takes the controls; R1 fires its front gun. Peace in the whole city and Jak 2's alert system come on with the mode: attacking a guard starts an alert, stealing a ship raises it straight to its maximum, and then the guards and the ships hunt you together; those on your heels keep hunting you until you get away from them. Your gun's auto-aim skips the blue guards and ships. A **Music** page picks Jak 2's Haven City music for the city and the fights' music.
- **Praxis invasion (an option of Breath of Peace):** Jak 2's Krimzon Guard invades the districts you pick and fights the Freedom League, on foot, with jetpacks and in Jak 2's own red Hellcats and guard bikes (three of each, flown by a Krimzon Guard, in the conflict zones only). The red ships hunt you and attack the blue guards on the ground; the blue ships attack the red and yellow guards on the ground. The Krimzon Guards on foot fight you as well as the Freedom League (one within about 30 m of you takes you first, up to four at once). The invasion and the alert are one at a time: switching one on switches the other off.
- **Travel:** warps to every place and time gates between the two games.
- **Your saves:** a save made in Jak 2's world switches New Dawn on when you load it, Breath of Peace off. In a game without New Dawn but with another mod of the same modding base, that save is greyed out on the load screen, marked "Mod not installed", and doesn't load (the plain OpenGOAL game shows it as any other).
- **Your language:** the voices and subtitles stay in the language of the game's options, whatever the language of the save you load.

![Krimzon Guards and Freedom League guards fighting in Jak 2's slums](docs/img/mod/war-fight.gif)

| The Hellcats, Krimzon Guard red and Freedom League blue | The guard bikes |
|---|---|
| ![Jak 2's Hellcat in red and in blue, in Jak 3's port](docs/img/mod/ships-hellcats-blue-red.jpg) | ![Jak 2's guard bike in red and in blue, in Jak 3's port](docs/img/mod/ships-bikes-blue-red.jpg) |

![The Praxis invasion in Jak 3's port](docs/img/mod/invasion-port.jpg)

| A stolen ship starts an alert: guards and ships on Jak | A red guard bike of the invasion, its Krimzon Guard pilot |
|---|---|
| ![Guards and blue Hellcats shooting at Jak after he stole a ship](docs/img/mod/bop-stolen-alert.gif) | ![A red guard bike flown by a Krimzon Guard over Jak 3's port](docs/img/mod/bop-red-ship.jpg) |

![Jak flying a stolen blue Hellcat at alert level 4, another patrol firing at him](docs/img/mod/bop-stolen-hunt.jpg)

![A save made in Jak 2's world, greyed out in a game without New Dawn](docs/img/mod/save-mod-not-installed.jpg)

Press <img src="docs/img/buttons/l3.svg" alt="L3" height="22"> + <img src="docs/img/buttons/select.svg" alt="SELECT" height="22"> to open the Mods menu. The mod has two entries, one per mode, and one mode is on at a time: switching one on switches the other off. Switching a mode, the war or the invasion ends a running alert at once. Both are off at each boot, and each entry's options are greyed out while its mode is off.

| Entry | Options |
|---|---|
| **Haven City: New Dawn** | **Enabled** (switched off in Jak 2's world, it brings Jak back to Jak 3's Freedom HQ), **War between KG and FF**, **Warp to Haven City (Jak 2)** (Warp to Jak 2 Portal, Warp to a district, Warp outside the city), **Time of day (Jak 2)** |
| **Breath of Peace** | **Enabled** (the patrols and busier streets; it also switches Peace and the alert on, the invasion off), **Peace in Haven City**, **Jak 2 Alert System**, **Praxis Invasion** (it and the alert exclude each other: switching one on switches the other off), **Select conflict zones** (Whole city or any of nine districts, every one by default; open while the invasion is on), **Music** (the city's: Jak 3's, the default, or Jak 2's Haven City; the fights': the default, Jak 3's city fight, Jak 3's port attack, Jak 2's fight against Praxis or Jak 2's fortress. The default fight music is Jak 3's city fight during the alert, Jak 2's fight against Praxis during the invasion) |

With both Peace and the invasion on, the districts picked as conflict zones are at war and the rest of the city stays at peace.

| Haven City: New Dawn | Breath of Peace | Conflict zones |
|---|---|---|
| ![New Dawn's entry of the Mods menu](docs/img/mod/mods-menu.jpg) | ![Breath of Peace's entry of the Mods menu](docs/img/mod/menu-peace.jpg) | ![The conflict zones of the Praxis invasion](docs/img/mod/menu-zones.jpg) |

## Download & Play via OpenGOAL Launcher (Players)

> [!TIP]
> **No developer environment required!** Players can install and play this mod directly using the official OpenGOAL Launcher:

> [!IMPORTANT]
> You need your own **Jak 2 and Jak 3**, both installed in the OpenGOAL Launcher (tested with Jak 2 PAL, SCES-51608, and Jak 3 NTSC-U, SCUS-97330). The install builds the mod's levels from your Jak 2, a minute or two longer than a usual mod; without Jak 2 it stops with error code 4060.

### Option A — Add Custom Mod Source (Recommended)
1. In the **OpenGOAL Launcher**, navigate to **Settings ▸ Mods ▸ Add Custom Mod Source**.
2. Paste this catalog URL:
   ```text
   https://raw.githubusercontent.com/whozghiar/jak3-mod-haven-city-new-dawn/main/index.json
   ```
3. Go to the **Mods** tab, locate **Haven City New Dawn**, and click **Install**.
4. Select your clean PS2 game ISO when prompted. The launcher will automatically extract assets and launch the game!

### Option B — Manual Installation from GitHub Releases
1. Download the pre-built package for your operating system from the [Releases](https://github.com/whozghiar/jak3-mod-haven-city-new-dawn/releases) tab (`windows-haven-city-new-dawn-v*.zip` or `linux-haven-city-new-dawn-v*.zip`).
2. Extract the archive into your OpenGOAL Launcher features directory:
   - **Windows:** `%APPDATA%\OpenGOAL-Launcher\features\jak3\mods\_local\haven-city-new-dawn\`
   - **Linux:** `~/.config/OpenGOAL-Launcher/features/jak3/mods/_local/haven-city-new-dawn/`
3. Run the mod's decompile and compile from the launcher, then launch the game.

---

## Developer Setup & Local Compilation

If you want to modify or compile this mod locally from source:

### 0. Get the Source
Already working in a clone of [`whozghiar/jak-project`](https://github.com/whozghiar/jak-project)? Switch to this mod there, keeping your extracted game data:
```bash
task modding-switch -- jak3-mod-haven-city-new-dawn
```
Otherwise clone it on its own; the knowledge base used by AI agents is a submodule, so clone with it:
```bash
git clone --recurse-submodules https://github.com/whozghiar/jak3-mod-haven-city-new-dawn.git
```
To pull the latest modding base into this mod later, run `task modding-sync-branch`.

### 1. Select the Active Game
Make sure your environment is targeting Jak 3:
```bash
task set-game-jak3
```

### 2. Binary Compilation
- **Status:** `task build-release-game` and `task build-release-decomp` (the mod changes the engine and the decompiler).
```bash
task build-release-game
task build-release-decomp
```

### 3. Asset Extraction
- **Status:** Required. Copy each disc's files into `iso_data/jak2` and `iso_data/jak3`, then build Jak 2's levels (the first run extracts all of Jak 2, about 11 GB) and the models made from both discs.
```bash
task level-port -- custom_assets/jak3/ports/jak2-haven-city/port.jsonc
task modding-models
task extract
```

### 4. Launch the Game
Run the game natively:
```bash
task boot-game
```
*(Or launch via the OpenGOAL REPL using `task repl`, then compile and run with `(mi)` and `(r)`).*

## Demonstration Video

[![Demonstration Video](https://img.youtube.com/vi/1_B4fGxRQZ0/maxresdefault.jpg)](https://youtu.be/1_B4fGxRQZ0)

**[Watch the demonstration video on YouTube](https://youtu.be/1_B4fGxRQZ0)**

## Technical Documentation
For the complete technical breakdown, architecture and developer notes, refer to:
- [`docs/modding/current_mod/haven_city_new_dawn_readme.md`](docs/modding/current_mod/haven_city_new_dawn_readme.md)
- [`docs/modding/current_mod/haven_city_new_dawn_reference.md`](docs/modding/current_mod/haven_city_new_dawn_reference.md)
- [`docs/modding/current_mod/haven-city-breath-of-peace_readme.md`](docs/modding/current_mod/haven-city-breath-of-peace_readme.md) and [`docs/modding/current_mod/praxis_kg_invasion_readme.md`](docs/modding/current_mod/praxis_kg_invasion_readme.md)

---
*(AI-assisted)*
