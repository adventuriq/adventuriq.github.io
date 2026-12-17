---
sidebar_position: 8
title: 🗳️ Voting between Players
description: The Voting between Players system in AdventuriQ — 5 customizable Vote Types, how voting works, scoring, revoking votes and statistics in the Game Board.
keywords: [adventure, voting, votes, players, vote types, icon, scoring, ranking, gamifier, webapp, adventuriq]
---

# 🗳️ Voting between Players

The **Voting** system lets the Players of an Adventure vote for each other with different Vote Types customized by the Game Master. Each Vote Type has its own name, icon, color and associated score. The votes received are shown in the Player's [Logbook](./bitacora.md) and count toward their position in the Ranking.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Turning on Voting 👑

Voting is turned on from the Adventure's page (the **Voting among players** entry in the side index) with the **"Enable voting system"** switch. The first time you turn it on, the system automatically creates **5 default Vote Types** that the Game Master can customize. This is an advanced option: it is only shown in [expert mode](../gamifier/modo-basico-y-experto.md), or also in basic mode if it is already in use.

![The Voting section in the Gamifier — the on/off toggle and the 5 Vote Types with their icon, name, points to award, active status and Edit button](/img/gamifier-aventura-votaciones-activar.png)

If Voting is turned off, the votes already cast are kept. When it is turned back on, the votes are still there.

## Vote Types 👑

The **"Vote Types"** block shows the 5 available types. To edit one, click the **"Edit"** button next to the type. The editor lets you set:

| Field | Description |
|---|---|
| **Vote name** | The name the Player sees (e.g. "Most creative", "Kindest", "Best teammate"). Supports multilingual translations. |
| **Icon** | An icon representing the vote type, chosen from more than 60 available icons. |
| **Color** | The color of the icon and the badge, set with a color picker. |
| **Points** | Points each vote received gives the Player who was voted for. |
| **Active** | Toggle to turn this Vote Type on or off. Types that are turned off are no longer offered to Players, but votes cast earlier are kept. |

### Translations of the Vote Types

The name of each Vote Type can be translated into several languages. In the type's editor, the "Vote name" field shows flag tabs for each language. To add a language, click **"+ New Translation"** and select the flag. The Player will see the name in their language if a translation is available; if not, they will see the Adventure's default language.

:::tip 👑 For the Game Master
Customize the Vote Types to fit your Adventure's storyline. In a team building gymkhana they could be "Best team player", "Best problem-solver", "Most creative", "Most fun" and "MVP". In corporate training: "Best contribution", "Most innovative", "Best communicator", and so on.
:::

## Casting a vote 🎮

The Player gets to Voting from the **"Vote"** tile in the [Logbook](./bitacora.md#vote). The flow is:

1. Tap the **"Vote"** tile in the Logbook.
2. The **list of Players** in the Adventure appears, with a floating orange search bar to find a participant quickly.
3. Tap a Player's name. The **active Vote Types** are shown with their icon and color.
4. Tap the Vote Type you want to give them. Optionally, write a **reason** for the vote.
5. Confirm. The vote is recorded.

![The voting screen in the Webapp — alphabetical list of Players with a search field and ratings received](/img/webapp-bitacora-votar.png)

### Voting rules

| Rule | Description |
|---|---|
| **One vote per Type** | Each Player can cast only one vote of each Type for another Player. They can vote for the same Player with several different Types. |
| **No self-votes** | A Player cannot vote for themselves. |
| **Revocable** | A vote that has been cast can be revoked: tap the Vote Type that is already marked and confirm the revocation. You can then vote again with that Type or with another. |

### Player search

The voting screen includes a **floating search bar** in orange, identical to the one in the Adventure list. It lets you filter Players by name instantly. The **X** button clears the search text, and the **refresh** button updates the list of Players and votes.

## Votes received and Ranking 🎮

The votes received are shown in two places in the Logbook:

**Star block**: below the Logbook header there is a block with stars and the number of votes received. The number of stars reflects the average rating.

![The 5-star block with the count of votes received in the Player's Logbook](/img/webapp-bitacora-estrellas-votos.png)

**Ranking**: in the Ranking tab, next to the position and points, the average of the votes received is shown. The points awarded by votes (according to the GM's setup) are added to the Player's total score.

## Statistics in the Game Board 👑

The Game Master can view voting statistics from the Adventure's **Game Board**. This block shows the total votes cast per Vote Type and the most-voted Players in each category.

## Keep learning

- The "Vote" tile in the Logbook: [The Player's Logbook](./bitacora.md#vote).
- Stars for votes received: [The Player's Logbook](./bitacora.md#stars-for-votes-received).
- Turning on features: [Adventure settings](./configuracion.md).
