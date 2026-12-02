# Praxis KG Invasion — Jak 3

<p align="center">
  <img src="https://img.shields.io/badge/OpenGOAL-Mod-blue.svg" alt="OpenGOAL Mod">
  <img src="https://img.shields.io/badge/Game-Jak%203-orange.svg" alt="Target Game">
  <img src="https://img.shields.io/badge/AI--assisted-Modding-purple.svg" alt="AI Assisted">
</p>

> **Contents:** [Overview](#overview) · [Key Features](#key-features) · [How to Play](#how-to-play) · [Developer Setup](#developer-setup--local-compilation) · [Technical Documentation](#technical-documentation)

---

> [!NOTE]
> This mod moved from the `jak3/features/praxis-kg-invasion` branch of [whozghiar/jak-project](https://github.com/whozghiar/jak-project) to this repository. Earlier releases stay installable from the launcher catalog.

## Overview
Jak 2's Krimzon Guard invades Jak 3's Haven City. Red and yellow Krimzon Guards, backed by red
jetpack guards, fight the Freedom League's blue guards and blue jetpack guards street by street, in
the districts you pick.

- **Target Game:** Jak 3
- **Repository:** [`whozghiar/jak3-mod-praxis-kg-invasion`](https://github.com/whozghiar/jak3-mod-praxis-kg-invasion), created from the modding base [`whozghiar/jak-project`](https://github.com/whozghiar/jak-project)

![Krimzon Guards and Freedom League guards fighting in the port](docs/img/mod/invasion-port.jpg)

## Key Features
- **Two armies in the streets:** Jak 2's red Krimzon Guards (rifle or grenade launcher) and yellow
  dark guards against the Freedom League, which fight each other on sight.
- **Jetpack guards of both sides** fly over the conflict zones, two red and two blue, and fight
  each other in the air first.
- **One way of moving and dying for both sides:** the Krimzon Guards move with the blue guards' own
  animations, and dissolve in the same purple sparks when they die.
- **Pick the battlefield:** every district of the city by default, or only the ones you tick
  (port, industrial section, slums, Metal Head city...).
- **The citizens flee**, the Krimzon Guards shoot at Jak too, and the fights play Jak 2's music of
  the fight against Baron Praxis.
- **Off by default:** the game is unchanged until you switch the invasion on. A Jak 3 mission in the
  city keeps the city as the mission wants it; the invasion comes back when it ends.

![A yellow Krimzon Guard](docs/img/mod/invasion-yellow.jpg)

![A blue and a red jetpack guard over the port](docs/img/mod/invasion-jetpacks.jpg)

![A blue and a red jetpack guard flying over the port](docs/img/mod/invasion-jetpacks.gif)

![A Krimzon Guard and a blue guard killed side by side dissolve alike](docs/img/mod/invasion-death.gif)

## How to Play
1. Open the Mods menu: **L3 + SELECT**.
2. Go to **Praxis KG Invasion** and tick **Invasion on (Jak 3's city)**.
3. Optional: in **Conflict zones**, untick the districts you want to keep peaceful (**Whole city**
   ticks or unticks them all).
4. Walk into Haven City.

The switch is off again at every boot.

![The mod's page of the Mods menu](docs/img/mod/mods-menu.jpg)

---

## Developer Setup & Local Compilation

### 0. Get the Source
Already working in a clone of [`whozghiar/jak-project`](https://github.com/whozghiar/jak-project)? Switch to this mod there, keeping your extracted game data:
```bash
task modding-switch -- jak3-mod-praxis-kg-invasion
```
Otherwise clone it on its own; the knowledge base used by AI agents is a submodule, so clone with it:
```bash
git clone --recurse-submodules https://github.com/whozghiar/jak3-mod-praxis-kg-invasion.git
```

### 1. Select the Active Game
```bash
task set-game-jak3
```

### 2. Binary Compilation
- **Status:** not required (GOAL-only mod, standard binaries).

### 3. Models and Asset Extraction
- **Status:** required, with your Jak 2 and Jak 3 disc files in `iso_data/jak2` and
  `iso_data/jak3`. The Krimzon Guard models and the fight music are not in the repository:
  `task modding-models` makes them from your own discs (`custom_assets/jak3/models/models.jsonc`),
  then `task extract` bakes the models into Jak 3's city levels. A launcher install does both by
  itself, and needs Jak 2 installed in the launcher.
```bash
task modding-models
task extract
```

### 4. Launch the Game
```bash
task boot-game
```
*(Or launch via the OpenGOAL REPL using `task repl`, then compile and run with `(mi)` and `(r)`).*

## Technical Documentation
For the technical breakdown, architecture and developer notes, refer to:
- [`docs/modding/current_mod/praxis_kg_invasion_readme.md`](docs/modding/current_mod/praxis_kg_invasion_readme.md)

---
*(AI-assisted)*
