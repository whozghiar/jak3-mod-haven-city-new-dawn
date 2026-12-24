# Haven City: New Dawn — Jak 3

<p align="center">
  <img src="https://img.shields.io/badge/OpenGOAL-Mod-blue.svg" alt="OpenGOAL Mod">
  <img src="https://img.shields.io/badge/Game-Jak%203-orange.svg" alt="Target Game">
  <img src="https://img.shields.io/badge/AI--assisted-Modding-purple.svg" alt="AI Assisted">
</p>

> **Contents:** [Overview](#overview) · [Getting started](#getting-started) · [Mode 1: Jak 2's city](#mode-1-haven-city-new-dawn-jak-2s-city) · [Mode 2: Breath of Peace](#mode-2-breath-of-peace-jak-3s-city) · [Saves and language](#your-saves-and-your-language) · [Download & Play](#download--play-via-opengoal-launcher-players) · [Developer Setup](#developer-setup--local-compilation) · [Demo Video](#demonstration-video) · [Technical Documentation](#technical-documentation)

---

## Overview
Jak 2's Haven City and the places around it, playable in Jak 3 as Jak 2 leaves them and rebuilt from your own copy of Jak 2. The mod also changes Jak 3's own city: it gathers three mods built on the same idea, the Freedom League holding Haven City against Jak 2's Krimzon Guard, into one. **Breath of Peace** is now its second mode, and **Praxis KG Invasion** one of that mode's options.

| Mode | Where | What it does |
|---|---|---|
| **Haven City: New Dawn** | Jak 2's city, reached through a time gate or a warp | Jak 2's districts and the places around them, with an optional war between the Krimzon Guard and the Freedom League |
| **Breath of Peace** | Jak 3's city | Blue Freedom League patrols in the air, peace in every district, Jak 2's alert system, and an optional Praxis invasion |

- **Target Game:** Jak 3
- **Repository:** [`whozghiar/jak3-mod-haven-city-new-dawn`](https://github.com/whozghiar/jak3-mod-haven-city-new-dawn), created from the modding base [`whozghiar/jak-project`](https://github.com/whozghiar/jak-project)

![Krimzon Guards and Freedom League guards fighting in Jak 2's slums](docs/img/mod/war-fight.gif)

## Getting started

1. **Install the mod** from the OpenGOAL Launcher ([Download & Play](#download--play-via-opengoal-launcher-players)). You need Jak 2 and Jak 3, both installed in the launcher.
2. **Start the game.** It opens on Jak 3's title screen: start a new game or load yours from the title menu.
3. **Open the Mods menu** with <img src="docs/img/buttons/l3.svg" alt="L3" height="22"> + <img src="docs/img/buttons/select.svg" alt="SELECT" height="22"> (press the left stick, then SELECT). The mod has two entries, one per mode.

   ![The Mods menu: Haven City: New Dawn, Breath of Peace, Misc options](docs/img/mod/menu-top.jpg)

4. **Pick a mode** and choose **Enabled** on its page. One mode is on at a time: switching one on switches the other off. Both are off at each boot, so the game stays stock Jak 3 until you switch one on, and a mode's other entries are greyed out while it is off.
5. **Close the menu** with Circle and play. Switching a mode, the war or the invasion also ends a running alert at once.

## Mode 1: Haven City: New Dawn (Jak 2's city)

New Dawn's page switches the mode on and opens the war, the warps and the hour of Jak 2's world.

![New Dawn's page: Enabled, War between KG and FF, Warp to Haven City (Jak 2), Time of day (Jak 2)](docs/img/mod/mods-menu.jpg)

### Step 1: go to Jak 2's city

Two ways in, once **Enabled** is on:

- **On foot:** a time gate stands in Jak 3's Freedom HQ. Jump into it and Jak comes out of the gate in the hideout under Jak 2's city; the hideout's gate takes him back.
- **By warp:** **Warp to Haven City (Jak 2)** takes you there at once.

![The warps: Warp to Jak 2 Portal, Warp to a district, Warp outside the city](docs/img/mod/menu-warps.jpg)

| Warp | Where it goes |
|---|---|
| **Warp to Jak 2 Portal** | The hideout under Jak 2's city, where the time gate brings you |
| **Warp to a district** | 24 places in the districts: the slums, the port and the Hip Hog saloon, the bazaar, the industrial section, Main Town, the gardens, the palace plaza and roof, the stadium grounds, Keira's garage |
| **Warp outside the city** | Dead Town, the Sage's hut, the fortress and its prison, the stadium's race track, the construction site, the pumping station, the mountain top, Haven Forest, the castle pad, the dig site, and Freedom HQ (Jak 3) to come back |

| Warp to a district | Warp outside the city |
|---|---|
| ![The districts' warps](docs/img/mod/menu-districts.jpg) | ![The warps outside the city](docs/img/mod/menu-outside.jpg) |

Jak 2's city comes with its citizens, guards and vehicles (Jak 2's own Hellcats, painted Freedom League blue), and with Jak 2's music and voices.

### Step 2: pick the hour

**Time of day (Jak 2)** sets the hour the clock stays at while Jak is in Jak 2's world: morning (9:00), noon (12:00), afternoon (16:00, the default), evening (19:00) or night (23:00). **Day and night cycle (Jak 2)** lets the clock run, as in Jak 2. The weather is in the Mods menu's **Misc options**.

![Time of day (Jak 2): five hours and Jak 2's day and night cycle](docs/img/mod/menu-time.jpg)

### Step 3: start the war

**War between KG and FF** sets Jak 2's Krimzon Guard against Jak 3's Freedom League in Jak 2's city and the places around it. You fight on the Freedom League's side.

- **On foot:** red and blue guards fight in the streets, with jetpack guards on both sides. A Krimzon Guard within about 30 m of you takes you before a blue guard, up to four at once; the rest fight the Freedom League.
- **In the air:** four red and four blue Hellcats and guard bikes fly at once. Each side's ships attack the other side's guards on the ground, and the red ones hunt you.
- **Your side:** the city's turrets rise and fire at the red ships within 100 m, never at you, and your gun's auto-aim skips the blue guards and ships.
- **Busier streets:** 20 guards, 4 jetpack guards and 18 civilian vehicles at once, and up to 3 citizens fleeing the fight.

| The Hellcats, Krimzon Guard red and Freedom League blue | The guard bikes |
|---|---|
| ![Jak 2's Hellcat in red and in blue, in Jak 3's port](docs/img/mod/ships-hellcats-blue-red.jpg) | ![Jak 2's guard bike in red and in blue, in Jak 3's port](docs/img/mod/ships-bikes-blue-red.jpg) |

Hellcats and guard bikes, red or blue, here and in Breath of Peace, show their damage: their hull dents, then breaks apart.

![A blue Hellcat intact, then dented, then broken](docs/img/mod/ships-hellcat-damage.jpg)

**Try it:** switch **Enabled** on, then **War between KG and FF**, then **Warp to a district** > **Slums: the hideout's street**, and walk towards the fighting.

### Step 4: come back to Jak 3

Take the hideout's time gate, warp to **Freedom HQ (Jak 3)**, or switch **Enabled** off: switched off in Jak 2's world, it brings Jak back to Jak 3's Freedom HQ.

## Mode 2: Breath of Peace (Jak 3's city)

Breath of Peace changes Jak 3's own city. Its **Enabled** switches on the blue patrols and the busier streets, and with them **Peace in Haven City** and the **Jak 2 Alert System**; each of the other entries switches one part on or off, or opens its page.

![Breath of Peace's page: Enabled, Peace in Haven City, Jak 2 Alert System, Praxis Invasion, Select conflict zones, Music](docs/img/mod/menu-peace.jpg)

### Step 1: the blue patrols

Jak 2's Hellcats and guard bikes, painted Freedom League blue, patrol the city's air lanes: three of each, five from alert level 3. Your blows and shots hit them, and your gun's auto-aim skips them and the blue guards. The streets are busier too: 16 male, 16 female and 10 fat citizens at once, and up to 16 guards.

**Peace in Haven City** puts Freedom League guards and citizens in every district, with no Krimzon Guard robot and no Metal Head.

![A blue guard bike and a blue Hellcat flying by Jak in Jak 3's port](docs/img/mod/bop-patrols.jpg)

### Step 2: steal a ship

1. Get near a patrol ship and press Triangle: Jak hangs on its edge.
2. Press Triangle again: Jak throws the pilot off and takes the controls.
3. Press R1 to fire the ship's front gun.

Stealing a ship raises the alert straight to its maximum: the guards and the other patrols hunt you together.

| A stolen ship starts an alert: guards and ships on Jak | Jak in a stolen Hellcat at alert level 4 |
|---|---|
| ![Guards and blue Hellcats shooting at Jak after he stole a ship](docs/img/mod/bop-stolen-alert.gif) | ![Jak flying a stolen blue Hellcat, another patrol firing at him](docs/img/mod/bop-stolen-hunt.jpg) |

### Step 3: the alert

With the **Jak 2 Alert System** on, hurt a citizen or attack a guard and the city goes on alert, five levels. Lie low about 30 seconds and it ends, but the guards on your heels keep hunting you until you get away from them.

### Step 4: the Praxis invasion

**Praxis Invasion** sends Jak 2's Krimzon Guard into the districts you pick, against the Freedom League: on foot, with jetpacks, and in Jak 2's own red Hellcats and guard bikes (three of each, flown by a Krimzon Guard, in the conflict zones only). The red ships hunt you and attack the blue guards on the ground; the blue ships attack the red and yellow guards. A Krimzon Guard on foot within about 30 m of you takes you first, up to four at once. The invasion and the alert are one at a time: switching one on switches the other off.

**Select conflict zones** picks where it is fought: the whole city or any of nine districts, every one by default. With Peace on too, the districts picked are at war and the rest of the city stays at peace.

| Select conflict zones | The invasion in Jak 3's port |
|---|---|
| ![Select conflict zones: Whole city and the nine districts](docs/img/mod/menu-zones.jpg) | ![The Praxis invasion in Jak 3's port](docs/img/mod/invasion-port.jpg) |

**Try it:** switch Breath of Peace's **Enabled** on, then **Praxis Invasion**, and go to Jak 3's port: with every district picked, the fight is there.

### Step 5: the music

**Music** picks what you hear:

- **The city:** Jak 3's music (the default) or Jak 2's Haven City music.
- **The fights:** the default (Jak 3's city fight during the alert, Jak 2's fight against Praxis during the invasion), Jak 3's city fight, Jak 3's port attack, Jak 2's fight against Praxis or Jak 2's fortress.

![Music: the city's music and the fights' music](docs/img/mod/menu-music.jpg)

## Your saves and your language

- **A save made in Jak 2's world** switches New Dawn on when you load it (and Breath of Peace off), so you come back where you saved.
- **In a game without New Dawn** but with another mod of the same modding base, that save is greyed out on the load screen, marked "Mod not installed", and doesn't load. The plain OpenGOAL game shows it as any other.
- **The voices and subtitles** stay in the language of the game's options, whatever the language of the save you load.

![A save made in Jak 2's world, greyed out in a game without New Dawn](docs/img/mod/save-mod-not-installed.jpg)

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
