---
sidebar_position: 1
title: "\U0001F3C6 Ranking"
description: The Player Ranking in AdventuriQ — the Game Master's full leaderboard with filters, export and each Player's journey, plus the Player's view in the Webapp.
keywords: [ranking, leaderboard, players, points, export, excel, filters, journey, gamifier, webapp, adventuriq]
---

# 🏆 Ranking

The **Ranking** is the Game Master's tool for viewing the full Player leaderboard of an Adventure. It shows each participant's position, score, completed Challenges, team and activity. From here the GM can filter, export the data to Excel, synchronize the ranking and open each Player's detailed journey.

:::info 🎯 Combined view
This page combines the **Game Master's view** (the Ranking in the Gamifier) and the **Player's view** (the ranking in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Opening the Ranking 👑

The Game Master opens the Ranking from the Adventure's page: in the header, among the quick-access buttons, the **"Ranking"** button opens the leaderboard view. You can also open it from the podium icon next to each Adventure in the list.

The Ranking has a header with the Adventure's image and name, the **total number of players** and the **Synchronize Ranking** button, with the filters and the table below.

## Ranking table 👑

![The Ranking in the Gamifier — header with the total number of players and Synchronize Ranking, filters shown as toggles and a table with the top three places in gold, silver and bronze](/img/gamifier-metricas-clasificacion-tabla.png)

The table shows **only the Players who have played at least one Challenge**. To see who has joined but not played, use the [quick filters](#quick-filters). The order is the same in the Gamifier and in the Webapp, also when there is a tie:

1. More **points**.
2. With the same points, less **playing time** (the sum of the time of the finished Challenges; one started and not finished counts as 0).
3. If the time is also tied, whoever joined AdventuriQ first.

The top three places stand out with a **gold**, **silver** and **bronze** medal in the **Pos** column. The available columns are:

| Column | Description |
|---|---|
| **User Id** | The Player's internal identifier in the system. |
| **Actions** | Icon that opens the Player's detailed journey. |
| **Pos** | Position in the ranking (1, 2, 3…). |
| **Avatar** | The Player's profile picture. |
| **Nickname** | The name the Player chose when joining the Adventure. |
| **Name** | The Player's real name (if they gave it when signing up). |
| **E-mail** | The Player's email address. |
| **Team ID** | Identifier of the Clan they belong to (Team mode only). |
| **Logo** | The Team's icon or logo. |
| **Team** | Name of the Clan they belong to. |
| **Last Played Date** | Date and time of the Player's last interaction with the Adventure. |
| **Challenges Completed** | Number of Challenges completed. |
| **Objects** | Number of Digital Objects the Player has earned. Click the number to open the [Player Detail](./detalle-del-player.md) straight on the Objects tab. |
| **Challenge Points** | Points earned by solving Challenges. |
| **Time Points** | Bonus points for solving quickly. |
| **Total Points** | Grand total of points (Challenge + Time + Votes). |

The table is paginated, with options of 12, 24, 48 or 76 records per page, and includes a counter of total records.

### Quick filters

Above the table there are three **toggle** filters that let you segment the view:

| Filter | What it shows |
|---|---|
| **Players Only** | Leaves Game Designers and internal test accounts out of the list, showing only real Players. |
| **Have added the Adventure** | Shows Players who have already entered the GamePIN and used a Token, even if they have not started playing. |
| **Have not played yet** | Shows Players who have added the Adventure but have not completed any Challenge — handy for spotting early drop-off. |

The table also supports per-column filtering, using the **asterisk (*)** as a wildcard in text fields.

### Synchronize Ranking

The Ranking **keeps itself up to date**: if you correct the score of a Challenge, delete a play or a Player receives [votes](../aventuras/votaciones.md) with points, the change shows straight away. The **"Synchronize Ranking"** button recalculates positions and scores, and remains as an optional check if something doesn't add up.

### Terms and Conditions consent

If the Adventure has [Terms and Conditions](../aventuras/terminos-y-condiciones.md), the table includes two extra columns at the end: **Marketing consent** and **T&C accepted on**. Scroll the table to the right to see them. They are also shown with the "Have added the Adventure" and "Have not played yet" filters, and they are exported along with the rest of the data.

![The Marketing consent and T&C accepted on columns at the end of the Ranking table](/img/gamifier-metricas-clasificacion-consentimiento.png)

- Click the "Marketing consent" **checkbox** to correct a Player's consent (it is saved instantly; it is disabled if the Player has not accepted the Terms yet).
- Click the **eraser icon** to reset their record: they will be asked to accept the Terms again the next time they log in.

The acceptance date cannot be edited by hand.

### Export to Excel

The **"Export to Excel"** button downloads a file with all the data in the table, respecting the filters active at the time. You can also export to CSV or Excel from the table menu (the three-line icon at the top right). This lets the GM work with the data outside the platform for advanced analysis, participation reports or client deliverables.

## Player Detail 👑

From the table's **Actions** column, the journey icon opens the [Player Detail](./detalle-del-player.md): a complete profile with the Player's journey through the Challenges (chronological order, time, score) and every Digital Object they have earned.

You can also open the Detail by clicking any Player's **number of Objects** — it will open straight on the Objects tab.

This view is especially useful for identifying behavior patterns, spotting possible problems with specific Challenges, checking a particular participant's activity or making sure they have received the expected Digital Objects.

### Individual Raze

Each Player has a **"Raze"** button that deletes all their game states in the Adventure. The Player can then play again from scratch. This action cannot be undone.

:::warning
An individual Raze permanently deletes all of that Player's game states, points and objects in the Adventure. There is no going back. We recommend exporting the data before you run it.
:::

## The Player's view 🎮

The Player opens the Ranking from the **"Ranking"** tile in the [Logbook](../aventuras/bitacora.md#ranking). The view shows the leaderboard of all participants with their position, avatar, name and accumulated points.

![The Ranking in the Webapp — leaderboard with each Player's position, name and points, plus a bottom bar with the current Player's data](/img/webapp-bitacora-clasificacion.png)

### Refreshing the list

**Pull the list down** to update it. If the Player opens it again within a few minutes, they see the last copy instantly while it updates: a thin bar at the top shows it.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-clasificacion-refrescar.png — Clasificación refrescándose al tirar hacia abajo -->
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-clasificacion-actualizando.png — Clasificación recién abierta con la barra fina de actualización arriba -->

### Fixed bottom bar

At the bottom of the Ranking screen there is always a fixed bar with the current Player's data (position, name and points), so they can see where they stand without having to look for their name in the list.

### Ranking tabs

The Player's Ranking has five tabs at the bottom that let you view the leaderboard from different angles:

| Tab | What it shows |
|---|---|
| **General** | Cumulative ranking of all Players, sorted by total score. |
| **Daily** | Today's ranking — useful at multi-day events to see who is leading the day. It only shows those who have played that day. |
| **Progress** | The Player's progress compared with everyone else (percentage of the Adventure completed). |
| **List** | An alternative sorted list. |
| **Global** | A global ranking that can include Players from all the GM's Adventures (if the option is turned on). |

In **Team** mode, an extra tab shows the ranking by Teams (the sum of the scores of each Clan's members).

### Ranking visibility

The Game Master can hide the Ranking from Players in the Adventure settings with the **"View Position and Ranking"** toggle. When it is off, Players do not see their position or the Ranking tile in the Logbook.

:::tip 👑 For the Game Master
Use the "Have not played yet" filter to find participants who signed up but never got started. Send them a reminder before the Adventure ends. Export to Excel regularly if you need to deliver participation reports to the client or the training department.
:::

## Keep learning

- A participant's full profile: [Player Detail](./detalle-del-player.md).
- The Player's view in the Logbook: [The Player's Logbook](../aventuras/bitacora.md#ranking).
- Monitoring panel by Challenge: [Game Board](./game-board.md).
- Visibility settings: [Adventure settings](../aventuras/configuracion.md).
