---
sidebar_position: 3
title: '👤 Player Detail'
description: 'Look up each Player''s journey, score and Digital Objects from the Ranking in the Gamifier.'
keywords: [detail, player, journey, digital objects, ranking, metrics, gamifier, adventuriq]
---

# 👤 Player Detail

:::info 👑 Who can do this
**Game Master** (and Game Designers with access to the Adventure).
:::

The **Player Detail** lets you see all of a specific participant's activity in an Adventure: which Challenges they have completed, how many points they have earned, how long they took and which Digital Objects they have collected. You open it from the [Ranking](./clasificacion.md).

## 🎯 What it is for

From the Player Detail you can:

- See the Player's **full journey** through the Adventure's Challenges (chronological order, time, score).
- Check at a glance their **completed Challenges**, **total points**, **Digital Objects** and **completion time**.
- Browse the **Digital Objects** they have earned, grouped by Mission, Tag or Adventure.
- Search for a specific object by name, description or tag.
- Open a **preview** of any object (image, video or audio).
- **Edit** the score of a Challenge or **delete** a Challenge from the journey.

## 📍 How to open it

There are two ways to open the Player Detail from the [Ranking](./clasificacion.md):

1. **From the "View" button** (the icon in the Actions column): opens the Detail on the **Journey** tab.
2. **From the number of Objects**: click the counter in the **Objects** column to go straight to the **Objects** tab.

![The Ranking table showing the Objects column with each Player's number of Digital Objects](/img/gamifier/metricas/clasificacion-columna-objetos.png)

## Detail header

The header, with the same design as the Gamifier's other pages, shows the Player's avatar, nickname, name and email, along with four figures:

| Indicator | What it shows |
|---|---|
| **Total Challenges Completed** | Total number of Challenges finished. |
| **Total points** | Sum of the points earned. |
| **Objects** | Number of Digital Objects earned. |
| **Completion Time** | Total time spent on the Adventure. |

Below the header there are two pill-shaped tabs, **Journey** and **Objects**, and a button to reload the data.

![The Player Detail header with the avatar, nickname, email and the Challenges completed, Total points and Completion Time figures](/img/gamifier/metricas/detalle-player-cabecera.png)

:::note
The **Objects** indicator appears after you open the Objects tab for the first time. If you have not visited it yet, you will only see three indicators.
:::

## ⚙️ Journey tab

The **Journey** tab shows the chronological list of every Challenge the Player has played. For each Challenge you will see:

- **Challenge code** (e.g. MIS1-PR01): identifies the Mission and the Challenge's position.
- **Challenge name**.
- **Start and end date**.
- **Time spent** solving the Challenge.
- **Score earned**.
- **Status**: Completed, in progress, etc.
- **The Player's answer**: which option they chose and whether it was right (in Question / Answer Challenges).

![The Journey tab of the Player Detail showing the list of Challenges with dates, time and score](/img/gamifier/metricas/detalle-player-recorrido.png)

### What the Player did in each Challenge

Under each Challenge in the journey there is an always-visible **detail block**, tailored to the Challenge type, that tells the Game Master exactly what the Player did:

| Challenge type | What the detail shows |
|---|---|
| **Question / Answer** (and the Audio, Video and Linked Questions variants) | All the question's options, which one(s) the Player chose and whether they got it right or wrong (green/red marks when the Challenge shows the correction). |
| **Upload Photo / Video** | A preview of the photo or video the Player uploaded, along with their hashtags and networks. |
| **Open Response** | The full text the Player wrote. |
| **Word Cloud** | The word the Player contributed. |
| **Exact Answer** | The list of the Player's attempts (the text of each attempt and whether it was right), plus the correct answer set by the GM. |
| **Fortune Wheel** | The history of each spin (points won or lost and the object earned on each one) and the total points accumulated. |

:::note Multi-language Adventures
The detail is shown automatically in the **language the Player played in**, without mixing languages. In Challenges where the Player did not choose any option, the Adventure's default language is used.
:::

:::info Detail availability
The detail for **Exact Answer** (the text of the attempts) and **Fortune Wheel** (the spin history) is only available for games played from the June 2026 release onwards. For earlier games, the available information is shown and, for Exact Answer, a notice that the text of the attempts was not recorded.
:::

### Actions on a Challenge

Each Challenge in the journey has two action buttons:

- **Edit score** (pencil icon): lets you manually correct the score given for that Challenge.
- **Delete** (trash can icon): removes the Challenge from the Player's journey.

:::warning
Deleting a Challenge from the journey **cannot be undone** and affects the Player's total score in the Ranking.
:::

## ⚙️ Objects tab

The **Objects** tab shows every Digital Object the Player has earned during the Adventure. The total number of objects is shown next to the tab name.

![The Objects tab of the Player Detail with the search box, grouping by Mission and object cards](/img/gamifier/metricas/detalle-player-objetos-misiones.png)

### Search

The search field at the top lets you filter objects by **name**, **description** or **tag**.

### Group by

In the top-right corner you can change how objects are grouped:

| Grouping | What it does |
|---|---|
| **Mission** | Groups objects by the Mission of the Challenge that awarded them. Missions appear in the same order as in the Adventure. |
| **Tag** | Groups by the tags assigned to the Digital Objects. |
| **Adventure** | Shows all objects together, including those awarded at Adventure level (not linked to a specific Mission). |

When you choose a grouping, **sub-tabs** appear: an **"All"** tab (with the total) and one tab for each Mission, Tag or group. Click any sub-tab to see only that group's objects.

### Object card

Each Digital Object is shown as a card with:

- A preview **image** (or an icon for audio/video).
- The object's **name**.
- The **flag of the language** the Player earned it in.
- The **date and time** it was earned.
- **Source Challenge**: the Challenge that awarded this object.
- The **tags** linked to the object.
- **"Gift from …"**, if the Player received it from another Player (see [Gifts](#regalos)).

### Preview

Click any card to open the **enlarged preview**:

- **Images**: shown full size with the object's description.
- **Videos**: open in a built-in player.
- **Audio files**: open in an audio player.

The preview also shows the language it was earned in, the date, the source Challenge and the tags.

![Enlarged preview of a Digital Object showing the image, description, language, date and source Challenge](/img/gamifier/metricas/detalle-player-objeto-preview.png)

### Removing an Object from a Player

The Game Master can manually remove a Digital Object from a Player's inventory:

1. On the **Objects** tab, hover over the card of the object you want to remove.
2. A **trash can button** appears in the card's top-right corner.
3. Click it and a **confirmation window** with the object's name appears.
4. Confirm the removal. The card disappears and the Objects counter updates instantly.

The removal only deletes **that specific unit** of the Object: if the Player had earned the same Object several times (in different Challenges, for example), only the card you acted on is removed, not the others. Every removal is **logged in the system audit trail** (who did it and when).

:::warning
Removing an Object **cannot be undone** from the interface (there is no "undo"). The removal **does not change** the Player's score or the ranking — it only takes the Object out of their inventory.
:::

### Gifts {#regalos}

If **Allow giving Items away** is turned on in the Adventure, the **Gifts** block appears below the Objects, with everything that Player has given and received in the Adventure. It is shown even if the Player no longer has any Objects (for example, if they have given them all away), and it is kept even if their game is later reset.

![The Objects tab of the Player Detail: an Object with the Gift from label and, below it, the Gifts block with one gift received and one given](/img/gamifier/metricas/detalle-player-regalos.png)

| Column | What it shows |
|---|---|
| **Date** | When the gift was made. |
| **Item** | The Digital Object, with its **Code** if it is a prize with a unique code. |
| **Movement** | "Gave it to" or "Received it from". |
| **Player** | The other Player. |
| **From** | Whether it was given from the **Adventure** (Chest or Keychain) or from the **Profile** (My Items). |
| **How they were chosen** | **Search** (from the list of Players) or **QR**. |

Learn more about this feature in [Giving Digital Objects as gifts](../aventuras/regalar-objetos-digitales.md).

:::tip
Use the Objects tab to check that a Player correctly received the Digital Objects set up in your Challenges. It is especially useful if a participant reports that an object is missing.
:::

## 📚 Keep learning

- The Player leaderboard and table: [Ranking](./clasificacion.md).
- Monitoring by Challenge and Mission: [Game Board](./game-board.md).
- Setting up Digital Objects in an Adventure: [Adventure Digital Objects](../aventuras/objetos-digitales.md).
- Setting up Digital Objects per Mission: [Mission Digital Objects](../misiones/objetos-digitales.md).
- Setting up Digital Objects per Challenge: [Challenge Digital Objects](../retos/objetos-digitales.md).
- Gifts between Players: [Giving Digital Objects as gifts](../aventuras/regalar-objetos-digitales.md).
