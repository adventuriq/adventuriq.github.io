---
sidebar_position: 5
title: 🎮 The Player's Logbook
description: The Logbook is the Player's control center inside an Adventure — progress, Chest, Gallery, Ranking, Wall and social mechanics.
keywords: [player, webapp, logbook, adventure, chest, gallery, ranking, wall, vote, team, word-cloud, adventuriq]
---

# 🎮 The Player's Logbook

:::info 🎮 Player's view
This page describes what the **Player** sees in the Webapp. It is included in the Game Master's manual so you can design the experience knowing what Players will see, and answer their questions during the game.
:::

The **Logbook** is the Player's control center inside an Adventure. From here they check their progress, open the objects they have won, see the ranking, interact with other Players and manage their team membership when it applies.

The Player opens the Logbook by tapping the **Logbook** icon in the Webapp's bottom navigation bar, which is always visible during the game.

![Overview of the Logbook with every area active — header with avatar and points, team button, vote stars and the six navigation tiles](/img/webapp-bitacora-vista-general.png)

:::note In landscape
With the phone turned sideways, on a tablet or on a computer, the Logbook is reached from the side menu. The Player appears at the top, full width (avatar, name, position, Challenges done, points and Clan), and the sections sit below. See [The Webapp in landscape](../webapp/webapp-en-horizontal.md#-the-logbook-in-landscape).
:::

![Logbook in landscape: side menu on the left, Player strip at the top with avatar, name, position, Challenges done and points, and below it the Chest and Gallery sections](/img/webapp-horizontal-bitacora.png)

:::note In Adventures played Challenge by Challenge
If the Game Master has chosen [Challenge by Challenge](./mapas-poi.md#reto-a-reto), there is no navigation bar: the Player opens the Logbook with the **Logbook** button on the Challenge detail or the result screen, and goes back to the game with the big **"Keep playing"** button. When the Adventure is over, the Logbook shows **"You have completed the Adventure!"**.
:::

## Anatomy of the Logbook

The Logbook is made up of **fixed areas**, which are always there, and **conditional areas**, which appear depending on the Game Master's settings and the state of the Adventure.

### Fixed areas

Every Logbook always shows three elements: the **header** with the Player's details, the **grid of main tiles** (Chest, Gallery, Ranking and Wall) and the **bottom navigation bar** with the Missions, Map, Logbook and Info tabs.

### Conditional areas

On top of the fixed areas, up to five extra areas can appear, grouped into three categories according to what makes them appear:

| Category | Area | Appears when… |
|---|---|---|
| **Game mode** | "+ Join a Team" button | The Adventure is in Team mode |
| **GM feature** | Star block (votes received) | The GM turns on the Voting system |
| **GM feature** | "Vote" tile | The GM turns on the Voting system |
| **GM feature** | "Word Cloud" tile | The GM turns on the "Enable Word Cloud in logbook" toggle **and** the Adventure has at least one Word Cloud Challenge |
| **GM feature** | "Keychain" tile | The Adventure uses [Digital Keys](./llaves-digitales.md) to lock a Mission or Challenge |
| **Adventure state** | "The End" tile | The end conditions set by the GM are met |
| **Adventure state** | "Play again" tile | The end conditions are met **and** the GM has turned on "The Player can play again" |

The categories are independent of each other. An Adventure can show any combination: only the fixed tiles, the fixed ones plus some conditional ones, or all of them at once. Conditional tiles are added to the grid without replacing the existing ones, so the grid can grow up to a maximum of **8 tiles**.

## Header

The top of the Logbook shows the Player's information: their **avatar**, their **nickname** (the name chosen when joining the Adventure), a central circle with the **total points** earned and two counters: **Challenges done** and **Points**.

![Close-up of the Logbook header — avatar, the nickname "Dooku", total points in the central circle, and the Challenges done and Points counters](/img/webapp-bitacora-cabecera.png)

## Team

When the Adventure is set to **Team mode**, the **"+ Join a Team"** button appears below the header. Tapping it shows the Player a carousel of the available teams. Each card shows the team's crest, its name and its current number of members, with a **"Join"** button to sign up.

![Team selection screen — carousel of cards with the crest, name and number of members of each available team](/img/webapp-bitacora-equipo-unirse.png)

If the Player already belongs to a team, the button reflects that.

:::info
The game mode (Individual or Team) is set in the Adventure form in the Gamifier.
:::

## Stars for votes received

When the Game Master turns on the **Voting** system, a block with **5 stars** and the number of votes the Player has received from other participants appears below the team block (or right below the header if there is no team).

![Block of 5 stars with the counter of votes received](/img/webapp-bitacora-estrellas-votos.png)

This block is there from the start of the Adventure with "0 votes" and updates as other Players vote. The stars reflect the average rating received.

## The four main tiles

The Logbook grid always shows four fixed tiles arranged in two columns. Each tile opens a different feature of the Adventure.

### Chest

The Chest shows the **Digital Objects** the Player has earned as rewards for completing Challenges and Missions. The screen has tabs to filter by category (in this example, "All" and "Teletransport"). Each object appears with its icon and name.

![Chest screen — list of Digital Objects earned as rewards, with tabs to filter by category](/img/webapp-bitacora-baul.png)

:::note The Chest does not hold Keys
Digital Objects of the **Key** type do not go into the Chest: they have their own space, the **Keychain**. See below.
:::

If the Game Master has turned on **Allow giving Items away**, each Object's card has a **Give** button to hand it to another Player in the Adventure, and Objects received carry the caption "A gift from …". See [Giving Digital Objects](./regalar-objetos-digitales.md).

If the Player has no Digital Objects yet, the **All** tab shows "Chest Items — There are no items here.". On the tab of an empty **tag**, the message names the tag:

| The tag is… | The Player sees… |
|---|---|
| **A single word in the singular** ("Diamond", "PRIZE") | The tag in the plural: "There are no Diamonds here.", "There are no PRIZES here." |
| Anything else: already plural ("CLUES"), several words ("Final Boss"), numbers, acronyms or symbols | The tag as it is, in quotes: "There is nothing in "Final Boss" here." |

![Chest with the All, CROMO, PREMIO and PISTA tabs: on the PREMIO tab, with no Digital Objects, the message says there are no PREMIOS here](/img/webapp-bitacora-baul-vacio-etiqueta.png)
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-bitacora-baul-vacio-etiqueta-citada.png — Baúl, pestaña de una etiqueta de varias palabras («No hay nada en «Final Boss» por aquí») -->

:::tip 👑 Write tags as a singular noun
There is nothing to set up, but if you want the message to sound natural, write the tag as **a single word in the singular** ("Diamond", "Clue", "Medal"): the Webapp turns it into the plural on its own.

- The plural follows the rules of the language the tag is written in (Spanish, Catalan, English or French). The sentence is in the language of the Player's interface.
- If the tag is all in CAPITALS, so is the plural.
- A single word that is not a noun is also made plural: the tag "APRENDE" would give "No hay APRENDES por aquí." in Spanish.
:::

### Gallery

The Gallery collects the **images** produced during the Adventure, typically photos that Players upload when completing Upload Photo Challenges. The images are organized in three tabs: **All** (every image in the Adventure), **Mine** (only the Player's own) and **My Team** (those of the Player's team, if applicable).

![Gallery screen — All, Mine and My Team tabs to filter the Adventure's images](/img/webapp-bitacora-galeria.png)

:::warning
Gallery images can only be accessed inside the Adventure. Only the Game Master can download them, from the Gamifier.
:::

### Ranking

The Ranking shows the **leaderboard** of all the Players in the Adventure, sorted by score. Each entry includes the position, avatar, name and points earned. A fixed bar at the bottom shows the current Player's details so they can always see their position without having to look for it.

![Ranking by Player — leaderboard with each Player's position, name and points, plus a bottom bar with the current Player's details](/img/webapp-bitacora-clasificacion.png)

The Ranking has five tabs at the bottom to view the leaderboard from different angles: overall ranking, daily, by progress, sorted list and global ranking. In Team mode, the ranking by teams is also available.

### Wall

The Wall is the Adventure's **social feed**. It shows Players' public answers to Challenges, creating a board where participants can see what others have answered. Each entry shows the Player's name, the Challenge they answered, their answer and the date.

The Wall has three tabs to filter the content: **Public** (every post), **Mine** (only the Player's own) and **My Team** (the team's). It also includes a search field to filter messages.

![Wall screen — feed of public answers with the Public, Mine and My Team filters, and a search field](/img/webapp-bitacora-muro.png)

## Tiles from GM features

When the Game Master turns on certain features in the Adventure settings, extra tiles appear in the grid.

### Vote

When the GM turns on the **Voting system**, the "Vote" tile appears in the grid. Tapping it takes the Player to an alphabetical list of all the participants in the Adventure, with a search field to find them. From here they can vote for other Players on a scale of up to 5 levels, each with an icon customized by the GM and an associated score. The Player can optionally add a comment to their vote.

![Voting screen — alphabetical list of Players with a search field and the ratings received](/img/webapp-bitacora-votar.png)

The full details of the Voting system are in [Voting between Players](./votaciones.md).

### Word Cloud

When the Game Master turns on the **"Enable Word Cloud in logbook"** toggle in the Adventure Options and the Adventure includes at least one **Word Cloud** Challenge, the matching tile appears in the grid. Tapping it takes the Player to the combined view of the words contributed by all participants. If the Adventure has several Challenges of this type, a list is shown so they can pick which one to view.

![Word Cloud screen — initial view asking the Player to select a Challenge to see the resulting cloud](/img/webapp-bitacora-nube-palabras.png)

The Word Cloud Challenge type is documented in detail in [☁️ Word Cloud](../retos/nube-de-palabras.md).

### Keychain

When the Adventure uses [Digital Keys](./llaves-digitales.md) to lock a Mission or Challenge, the **Keychain** tile appears. This is where the keys the Player collects are kept — they do not go into the Chest.

Each key is shown with its image, the date it was obtained, an indicator of whether it shares access with the Clan and the **list of what it opens**, with the status of each door (✓ open or locked). Tapping a key opens its full card, just like an Object in the Chest, including the **Give** button if the Adventure allows it.

The Keychain does not appear in Adventures that do not use keys.

## Tiles from the Adventure state

When the Adventure reaches its **finished** state (because the conditions set by the Game Master are met), up to two extra tiles can appear in the grid. The new tiles are placed in the grid next to the existing ones, which may be rearranged to make room for them.

![Logbook in the finished state — the grid shows eight tiles: the usual six plus "The End" and "Play again"](/img/webapp-bitacora-final-aventura-pastilla.png)

### End of the Adventure

When the Adventure's **end conditions** are met, the "The End" tile appears in the grid. Tapping it shows the Player a celebration screen with the **Final Message** the Game Master has set in the Adventure form, together with a trophy icon, the chosen image and a confetti animation. This message can include rich text and be available in several languages.

![End of Adventure celebration screen — trophy, the message "Congratulations! You have finished the Adventure", the image set by the GM and confetti](/img/webapp-bitacora-final-aventura-mensaje.png)

The first time the Player opens the Adventure after the end conditions are met, this celebration screen is shown automatically in full screen. After that, the Player can view it again at any time from the "The End" tile in the Logbook.

The end conditions and the "Adventure Final Message" field are set in the Adventure form in the Gamifier.

### Play again

When the Adventure has ended **and** the Game Master has turned on the "The Player can play again" option, the "Play again" tile also appears. Tapping it takes the Player to an information screen that explains the consequences of restarting and asks for confirmation before going ahead.

![Play again screen — warning that game states, points, objects and progress will be deleted, with a confirmation button](/img/webapp-bitacora-volver-jugar.png)

The screen states that replaying will delete **all game states, points, objects and progress** of the Player in the Adventure. The restart is complete: the Player starts the Adventure from scratch as if it were the first time.

:::warning
The restart cannot be undone. Once confirmed, the Player's previous points, objects and progress in that Adventure cannot be recovered.
:::

:::info
The "Play again" tile needs two conditions at the same time: the Adventure must have reached its finished state and the GM must have explicitly turned on the option. If the Adventure ends but this option is off, the tile does not appear.
:::

## How the Game Master controls what the Player sees

:::tip 👑 For the Game Master
The Logbook adapts automatically to three factors: the **game mode** (Individual or Team), the **features turned on** by the GM (Voting, Challenge types) and the **state of the Adventure** (in progress or finished). All these settings are configured in the Adventure form in the Gamifier.
:::
