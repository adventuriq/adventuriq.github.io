---
sidebar_position: 9
title: 👥 Teams (Clans)
description: Setting up Teams (Clans) in AdventuriQ — how to create teams, assign Players, manage members and how Team mode affects the Ranking and scoring.
keywords: [adventure, teams, clans, team mode, ranking, leaderboard, gamifier, webapp, adventuriq]
---

# 👥 Teams (Clans)

Adventures can be played in two modes: **Individual** or **Team-based**. In Team-based mode, Players are grouped into **Clans** and their individual scores are added to the team's score. This unlocks extra rankings and encourages collaboration among members of the same Clan.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Game mode 👑

The game mode is set on the Adventure's page, in the **Game Mode** section (the **Game Mode** entry in the side index). The two options are:

| Mode | Behavior |
|---|---|
| **Individual** | Each Player competes on their own. There is only an individual ranking. No Clans are shown. |
| **Team-based** | The individual score is added to the Clan's. Extra rankings appear: within the Team and an overall ranking by Teams. |

![The Game Mode section set to "Team" with Clans — the screenshot shows an Adventure in Team-based mode with Clans set up](/img/gamifier-modo-juego.png)

:::info
The game mode is also chosen when you [create the Adventure](./crear-aventura.md) in the initial wizard. You can change it later from the settings form.
:::

## Creating and setting up a Team (Clan) 👑

When the Adventure is in **Team-based** mode, the Clan management section appears. The Game Master can create as many Teams as they need.

### Team fields

| Field | Description |
|---|---|
| **Team Name** | The Clan's name as the Player sees it (e.g. "The Guardians", "Red Team"). |
| **Team Description** | Descriptive text. It is not shown in the Webapp — it serves as an internal reference or for the GM's storytelling. |
| **Team Icon** | An image that acts as the Clan's crest or logo. It is shown in the team selection carousel in the Webapp. |

### Managing members

The Game Master can assign Players to a Clan manually from the Gamifier. To be added, a Player **must have started playing** the Adventure (entered the GamePIN and used a Token).

Each Clan has its own **page**, with the same design as the Adventure and Mission pages (a header with the Clan's icon and name and a side index to jump to each section). From there, the GM can unlink members from the Clan or delete the Team altogether; the bar with **Save** and **Delete** stays fixed at the bottom while you edit.

:::tip 👑 For the Game Master
If you would rather let Players choose their team than assign them manually, publish the Adventure with the Clans created (with a name and icon) but with no members assigned. Players will see the team carousel in their Logbook and can join whichever one they like.
:::

## How the Player chooses their team 🎮

When the Adventure is in Team mode, the Player sees the **"+ Join a Team"** button below the header of their [Logbook](./bitacora.md#team). When they tap it, a **carousel of cards** with the available teams appears. Each card shows the team's crest, its name and its current number of members, along with a **"Join"** button.

![The team selection screen — a carousel of cards with the crest, name and number of members of each available team](/img/webapp-bitacora-equipo-unirse.png)

If the Player already belongs to a team, the button reflects that membership.

## Impact on the Ranking 🎮

Team mode adds new views to the Logbook's Ranking:

**Ranking within the Team**: a ranking of the members of the Player's own Clan, sorted by individual score. It shows how each member contributes to the collective effort.

**Overall Ranking by Teams**: a ranking of all the Clans in the Adventure, sorted by the sum of their members' scores.

![The Ranking in the Webapp — a ranking with each Player's position, name and points](/img/webapp-bitacora-clasificacion.png)

The Player's individual score is automatically added to the Clan's. Every point earned in a Challenge counts toward both the individual ranking and the team ranking.

## How it relates to Licenses

Team mode has an impact on [Licenses (Tokens)](../tokens.md). An Adventure set to Team mode uses **twice as many Tokens** per Player as an individual Adventure, since it handles both the individual ranking and the team ranking.

## Keep learning

- Team selection in the Logbook: [The Player's Logbook](./bitacora.md#team).
- The Player's Ranking: [The Player's Logbook](./bitacora.md#ranking).
- Game mode at creation: [Creating an Adventure](./crear-aventura.md).
- The Clan end condition: [End Conditions](./condiciones-finalizacion.md).
