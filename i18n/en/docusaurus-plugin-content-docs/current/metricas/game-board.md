---
sidebar_position: 2
title: "\U0001F3AF Game Board"
description: The AdventuriQ Game Board — the Game Master's monitoring panel with real-time metrics by Challenge and by Mission, participation statistics and Player answers.
keywords: [game-board, metrics, monitoring, challenges, missions, participation, statistics, social media, links, verification, gamifier, adventuriq]
---

# 🎯 Game Board

The **Game Board** is the Game Master's monitoring panel for analyzing how an Adventure is performing from the point of view of its Challenges and Missions. While the [Ranking](./clasificacion.md) focuses on Players, the Game Board focuses on **content**: which Challenges get the most participation, what answers have been given, which Missions get completed and how long they take.

:::info 👑 Game Master-only view
The Game Board is a Gamifier-only tool. Players do not see this information — only the Game Master (and Game Designers with access to the Adventure) can view it.
:::

## Opening the Game Board 👑

The Game Master opens the Game Board from the Adventure's page: in the header, among the quick-access buttons, the **"Game Board"** button opens the monitoring panel. You can also open it from the chart icon next to each Adventure in the list.

The Game Board opens much faster than it used to, because at first it only loads the general data. During that brief moment it shows the message **"Loading game data..."** and no panels at all, so you do not see the counters at zero and think the Adventure has no activity.

![The Game Board while loading, with the Loading game data... message](/img/gamifier-metricas-gameboard-cargando.png)

## Game Board layout

The Game Board has the same design as the Gamifier's other pages: a **header** with the Adventure's image and name, the **Missions**, **Challenges** and **Players** figures and the **Export to Excel** button, and a **side index** (**Metrics for this Adventure** and **Activity Registered**, with one entry per Challenge) so you can jump straight to the Mission or Challenge you are interested in. The content is organized into three blocks:

![Game Board — header with the Missions, Challenges and Players figures and the Export to Excel button, side index by Mission and Challenge, and statistics per Mission](/img/gamifier-metricas-gameboard-vista-general.png)

### 1. Adventure metrics

The three overall figures are shown in the Game Board header:

| Metric | Description |
|---|---|
| **Missions** | Total number of Missions in the Adventure. |
| **Challenges** | Total number of Challenges in the Adventure (across all Missions). |
| **Players** | Number of Players actively taking part. |

Next to the overall metrics is the **"Export to Excel"** button, which lets you download all the Game Board information in table format.

### 2. Statistics per Mission

![Mission Statistics — participation, completion and completed-Challenge rings, with the Mission's average time and score](/img/gamifier-metricas-gameboard-estadisticas-mision.png)

The **"Mission Statistics"** block shows a card for each Mission in the Adventure with the following metrics:

| Metric | Description |
|---|---|
| **Participation** | Number and percentage of Players who have entered the Mission out of all participants. |
| **Completion** | Number and percentage of Players who have completed the Mission (met its end conditions). |
| **Challenges completed** | Percentage of the Mission's Challenges that at least one Player has completed. |

Each Mission card is marked with the flag icon and the Mission's name, so you can find it quickly.

:::tip 👑 For the Game Master
The statistics per Mission are especially useful for spotting bottlenecks: if a Mission has high participation but low completion, it probably contains a hard Challenge that is blocking Players. Look into that Challenge's details in the Activity Registered section.
:::

### 3. Activity registered (by Challenge)

![Activity details by Challenge — participation, mechanic and game states of each individual Challenge](/img/gamifier-metricas-gameboard-detalle-retos.png)

The **Activity Registered** block is the largest part of the Game Board. It shows a card for each Challenge in the Adventure with the following information:

**Challenge header**: the Challenge's name, the number of Players who have played it (e.g. "0 / 0 Players") and the participation rate.

**Mechanics Details**: an expandable section with information specific to the Challenge type. For Open Response Challenges, it shows the Players' written answers. For Upload Photo Challenges, it shows the gallery of uploaded images. For Question / Answer Challenges, it shows the options selected.

**Game States Details**: a table that logs every interaction with the Challenge, including the Player's avatar, start date, end date, nickname, action taken and score earned. Next to the title you can see how many game states the Challenge has.

This detail **only loads when you expand it**: when you click **Game States Details**, a loading indicator appears and, a moment later, the table. That way the Game Board opens quickly even when the Adventure has lots of Players.

![Game States Details just expanded, with the Loading game data indicator while the table loads](/img/gamifier-metricas-gameboard-detalle-cargando.png)

#### Photo and Video Gallery

In Challenges that accept multimedia uploads (Upload Photo, Question / Answer with Video/Audio), the Game Board shows a built-in **Photo and Video Gallery**. Clicking a photo opens it in a **full-screen viewer**. If no files have been shared yet, it shows the message "No photos or videos have been shared in this challenge yet".

#### Links published on social media

If the **Upload Photo** Challenge has the [Share on Social Media](../retos/subir-foto.md#compartir-en-redes-sociales) step turned on, the **"Links published on social media"** table appears just below the gallery, with one row per Player:

| Column | Description |
|---|---|
| **Player** | Nickname of the Player who sent the link. |
| **Link** | Clickable link to the post. It opens in a new tab. |
| **Status** | Verified, Pending review or Rejected. |

On the right of each row you have the **✓** (verify) and **✗** (reject) buttons to settle the link with one click. Once it is verified, the ✓ disappears and only the ✗ remains in case you want to discard it later. The counter next to the title tells you how many links have been received.

**X/Twitter links are verified automatically** (AdventuriQ checks that the post exists). **Instagram and Facebook** links stay *Pending review* until someone opens them and settles them by hand — this is a limitation of those platforms, not of AdventuriQ.

![The table of links published on social media in the Game Board — a Player's link already marked as Verified](/img/gamifier-metricas-gameboard-enlaces-rrss.png)

:::tip 👑 For the Game Master
If you are using social media posts as an entry requirement for a prize draw, review the links **before** you close the Adventure. A private account will show you a login screen when you open the link: decide in advance whether you will accept that and say so in the Challenge description.
:::

#### Linked Questions statistics

For **Linked Questions** Challenges, the Game Board shows additional statistics:

| Metric | Description |
|---|---|
| **Overall success rate** | Average percentage of correct answers across the set of questions. |
| **Average correct answers per Player** | Average number of questions answered correctly per participant. |
| **Hardest question** | The question with the lowest success rate. |
| **Easiest question** | The question with the highest success rate. |

It also shows a panel for each sub-question with a chart of how the answers are distributed (with the correct one highlighted in green) and a per-Player breakdown showing which option each one chose.

## Data updates

The Game Board data is updated when you **reload the page**. There is no automatic real-time (push) update, but the GM can refresh at any time to get the latest state.

## How it relates to the Ranking

The Game Board and the Ranking are complementary views of the same data:

| Ranking | Game Board |
|---|---|
| Focused on **Players** | Focused on **Challenges and Missions** |
| Who is winning? | Which Challenges work? |
| Leaderboard and positions | Participation and answers |
| Exports data per Player | Exports data per Challenge |

:::tip 👑 For the Game Master
During a live Adventure (a gymkhana, an in-person training session), keep the Game Board open to monitor progress. If you see a Challenge with 0% participation while the others are moving forward, it may point to a blocking issue, a confusing description or a badly configured geolocation. Act in real time by editing the Challenge if needed.
:::

## Keep learning

- The Player leaderboard: [Ranking](./clasificacion.md).
- The conditions that determine when Missions are completed: [Mission End Conditions](../misiones/condiciones-finalizacion.md).
- Challenge types and their mechanics: [Challenges](../retos/index.md).
