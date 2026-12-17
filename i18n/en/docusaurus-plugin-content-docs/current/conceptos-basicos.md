---
sidebar_position: 3
title: 📚 Basic Concepts
description: The basic concepts of AdventuriQ — Adventures, Missions, Challenges, Digital Objects, GamePIN, Tokens, Licenses, Clans and game dynamics. Everything you need to know to create and play.
keywords: [adventure, mission, challenge, token, game pin, license, clans, teams, digital objects, game dynamics, gamification, concepts, adventuriq]
---

# Basic Concepts

:::info 🌐 Who should read this
**All roles**: Game Master, Game Designer and Player.
:::

Before you create or play your first Adventure, it helps to get comfortable with the concepts AdventuriQ is built on. This page is your quick reference: whenever you come across an unfamiliar term in the manual, come back here.

## 🏗️ The hierarchy: Adventure → Mission → Challenge

Every experience in AdventuriQ follows a three-level structure:

```
ADVENTURE → LIST OF MISSIONS → LIST OF CHALLENGES → POINTS + DIGITAL OBJECTS
```

- **Adventure**: the complete gamified experience. It is what the Player sees and plays.
- **Mission**: a themed group of Challenges within the Adventure.
- **Challenge**: the individual task the Player has to complete.
- By completing Challenges, the Player can earn **Points** and **Digital Objects** (clues, badges, codes…).

:::info Minimum content
The smallest thing you can build in AdventuriQ is **one Adventure** containing **one Mission** containing at least **one Challenge** of any type.
:::

```
ADVENTURE → MISSION 1 → CHALLENGE 1
```

:::tip Visual diagram
You can see the hierarchy drawn out in the [diagram on the home page](/).
:::

## 📋 Missions

Missions group an Adventure's Challenges into themed blocks. Think of them as **chapters, stages, seasons, phases or levels**, depending on how you design your experience.

![List of Missions in the Gamifier — each Mission shows its image, order, number of Challenges and status](/img/gamifier-listado-misiones.png)

Main features:

- They can be **switched on and off automatically** within a time window (a specific date and time).
- They can be **locked** with QR codes or alphanumeric codes.
- They can **deliver Digital Objects** when the Player finishes them.
- They share a position on the **map** and a **ranking table**.

## ⚔️ Challenges

A Challenge is the task the Player has to complete. AdventuriQ offers **11 Challenge types** so you can design varied experiences:

![The Choose the Challenge type catalog in the Gamifier, with a search box and a filter by family](/img/gamifier-tipos-reto.png)

| Type | Description |
|---|---|
| **Question / Answer** | Multiple-choice questions |
| **Linked Questions** | A list of questions delivered one after another, with a time factor |
| **Upload Photo** | The Player takes or uploads a photo, which is shared in the Gallery |
| **Open Response** | The Player writes a free-form answer in a text box |
| **Call to Action** | Instructions for carrying out an action (may require scanning a QR code) |
| **Exact Answer** | The Player has to type an answer that matches exactly |
| **Question / Answer with Audio** | A Question / Answer variant with a built-in audio clue |
| **Question / Answer with Video** | A Question / Answer variant with a built-in video clue |
| **Fortune Wheel** | The Player spins a wheel and wins points or objects depending on where it stops |
| **Word Cloud** | A visual aggregate of every Player's answers |
| **Augmented Reality** | The Player points the camera at an image and a 3D object appears with answer options |

:::tip
Each Challenge type is explained in detail on its own page in the [Challenges](/retos) section.
:::

In addition, all Challenges share these capabilities:

- They can be locked with **QR codes**, **alphanumeric codes** or **geolocation** (latitude/longitude on Google Maps, with a configurable minimum distance).
- There is no limit on the number of Challenges, either in an Adventure or in a Mission.
- Each Challenge can award **Points** and deliver **Digital Objects** conditionally.

## 🎁 Digital Objects

Digital Objects are items the Player receives for completing Challenges or Missions. What they mean depends on the design of the Adventure: they can stand for a **reward, a clue, a congratulation, an unlock code** for another Mission or Challenge, an external link and more.

![The Chest in the Webapp — where the Player checks the Digital Objects they have collected](/img/webapp-baul.png)

How they are set up:

- At **Challenge level**: conditional delivery (only if the Player meets certain criteria).
- At **Mission level**: delivered directly when the Mission is finished, with the option of pairing it with a **simulated phone call**.

The Player finds all their Objects in the **Chest**, which opens from the Logbook in the Webapp.

## 🔑 GamePIN — access to Adventures

Every Adventure has a **GamePIN**: a unique numeric code the Player enters in the Webapp to join the Adventure. Think of it as the "front-door key" to the game.

The Game Master finds the GamePIN in the Adventure's settings in the Gamifier, along with a **direct link** and a **QR code** that can be shared with Players.

## 🎟️ Tokens and Licenses

AdventuriQ uses two things to manage access to the platform:

- **License**: lets the Game Master **create Adventures**. Without an active license, no new Adventures can be created.
- **Token**: lets the Player **play an Adventure**. Each Player uses up **one Token for every game** they start (including replaying an Adventure after a Raze, except in those that use a [single-use access Token](tokens-acceso-unico.md)).

:::info Testing doesn't spend Tokens
Tokens are **not spent** when you play with the account of the Adventure's **owner** or of the **Game Designer** you have assigned it to. Take advantage of this to test your Adventures before publishing them. Any other account spends a Token, even if it belongs to a Game Master.
:::

## 👥 Clans (optional)

If an Adventure is set to **team** mode, Players are grouped into **Clans** (also called Teams). Clans have their own combined score and appear in the Adventure's **overall ranking**.

In **Individual** mode, Clans do not apply. This is an optional feature that depends on the design of the game.

## 🏆 Game dynamics

Depending on the experience you are designing, you can set up different dynamics by combining the visibility of Points, the Ranking and Objects:

- **Competitive Adventure**: Points and Ranking visible, with feedback when Points are earned.
- **Self-competitive Adventure**: Points, but no visible Ranking.
- **Adventure with no visible points**: Digital Objects are delivered and the Chest is visible.
- **Mixed Adventures**: different combinations of the above.

## 🖥️ Components and content areas

AdventuriQ is made up of two applications: the **Gamifier** (where Adventures are built) and the **Webapp** (where they are played). For more detail, see [What is AdventuriQ?](/).

From the Player's point of view, the Webapp is organized into these main areas:

![The Player's Logbook in the Webapp — a central panel with completed Challenges, Points and shortcuts to the Chest, Gallery and Ranking](/img/webapp-bitacora.png)

- **Missions and Challenges**: where the Player progresses by solving the tasks in each Mission.
- **Logbook**: the Player's personal panel with their progress (Challenges completed, Points) and access to the Chest, the photo Gallery, the Ranking, the Wall and the Word Cloud.
- **Map**: a geographic view of the geolocated Challenges.

From the Game Master's point of view, content is entered in four areas of the Gamifier:

| Area | What you configure |
|---|---|
| **Adventure settings** | Game type, visibility, GamePIN, language, map, dynamics |
| **Missions** | Grouping of Challenges, scheduling, locks |
| **Challenges** | Game mechanics, points, geolocation |
| **Digital Objects** | Rewards linked to Missions or Challenges |

---

All clear? Carry on to [Create an Adventure](/aventuras/crear-aventura) to learn how to build your first one.
