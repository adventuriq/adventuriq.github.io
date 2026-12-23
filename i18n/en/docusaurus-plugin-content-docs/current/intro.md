---
slug: /
sidebar_position: 1
title: What is AdventuriQ?
description: AdventuriQ is a gamification platform for building interactive Adventures. Ideal for tourism, HR, education and corporate events.
keywords: [adventuriq, gamification, adventures, gamification platform, gamified tourism, team building, challenges, missions, webapp, gamifier]
---

# What is AdventuriQ?

:::info 🌐 Who this page is for
**All roles**: Game Master, Game Designer and Player.
:::

AdventuriQ is a **gamification** platform for building **Adventures** out of game mechanics and components. Participants play in a web browser on their phone, tablet or computer — there is nothing to install.

With AdventuriQ you can design complete interactive experiences: tourist scavenger hunts, gamified corporate training, team-building events, classroom activities and more.

## The three roles

Depending on what you need to do, you will use AdventuriQ in one of these roles:

| Icon | Role | What they do | Where |
|---|---|---|---|
| 👑 | **Game Master** | Buys licenses and tokens, creates Adventures, manages Game Designers | Gamifier |
| 🛠️ | **Game Designer** | Designs and configures Adventures under a Game Master's supervision | Gamifier |
| 🎮 | **Player** | Plays the Adventures | Webapp |

:::tip
If you have just arrived, you are most likely a **Game Master** (you create your own Adventures) or a **Player** (you play Adventures that others have created).
:::

Want to try it? With the **[Free License](licencia-gratis.md)** you create your Game Master account and an Adventure for 10 Players, with no card.

## The two parts of AdventuriQ

AdventuriQ is made up of two web applications:

| Component | URL | Who it is for | Description |
|---|---|---|---|
| **Gamifier** | [gamifier.adventuriq.com](https://gamifier.adventuriq.com) | Game Master / Game Designer | The content manager where Adventures are created and configured |
| **Webapp** | [play.adventuriq.com](https://play.adventuriq.com) | Player | The Progressive Web App where Players take part in Adventures |

### Gamifier — where Adventures are built

In the Gamifier, the Game Master and the Game Designer design the whole experience: they create Adventures, organize Missions, set up Challenges and assign rewards. It works on desktop, tablet and mobile.

![Gamifier overview — the list of Adventures](/img/gamifier-vista-general.png)

### Webapp — where Adventures are played

The Webapp is the application Players use. This is where they join Adventures, complete Challenges, collect points and check their progress in the Logbook.

![Webapp view — the Player's Logbook on a phone](/img/webapp-vista-player.png)

## The hierarchy: Adventure → Mission → Challenge

Every experience in AdventuriQ follows a three-level structure:

```mermaid
flowchart TD
    A["🎮 Adventure"]:::aventura --> M1["📋 Mission 1"]:::mision
    A --> M2["📋 Mission N"]:::mision
    M1 --> R1["⚔️ Challenge 1"]:::reto
    M1 --> R2["⚔️ Challenge N"]:::reto
    M2 --> R3["⚔️ Challenges..."]:::reto
    R1 --> P["🏆 Points"]:::objeto
    R1 --> O["🎁 Digital Object"]:::objeto
    M1 -.-> O
    A -.-> O

    classDef aventura fill:#2d324f,stroke:#2d324f,color:#fff
    classDef mision fill:#4a5078,stroke:#2d324f,color:#fff
    classDef reto fill:#fc4a27,stroke:#2d324f,color:#fff
    classDef objeto fill:#ffeedd,stroke:#fc4a27,color:#2d324f
```

- **Adventure**: the complete gamified experience. It is what the Player sees and plays.
- **Mission**: a themed group of Challenges within the Adventure. It lets you organize the content into stages or topics.
- **Challenge**: the individual task the Player has to complete. It can be a question, a photo, a QR code, an open response and more.
- By completing Challenges, the Player earns **Points** and **Digital Objects** (clues, badges, codes…). Digital Objects can also be awarded at Mission or Adventure level (the dashed arrows in the diagram).

## Use cases

AdventuriQ adapts to many settings. These are the most common:

| Use case | Example |
|---|---|
| **Tourism** | City scavenger hunts, gamified cultural routes, outdoor escape rooms |
| **Team building** | Team activities with collaborative challenges and a real-time ranking |
| **Education** | Interactive micro-learning, gamified assessments, school treasure hunts |
| **Corporate events** | Activities for conferences, trade shows and conventions with digital engagement |
| **HR and onboarding** | Gamified onboarding, interactive in-house training |

## How to use this manual

This manual walks you through everything AdventuriQ can do. A few tips to get the most out of it:

- **Keep it open** while you work in the Gamifier or play in the Webapp.
- Each page uses an icon to show **who can do what it describes** (👑 Game Master, 🛠️ Game Designer, 🎮 Player).
- If you can't see an option from here in the Gamifier, turn on **[expert mode](gamifier/modo-basico-y-experto.md)** in the top bar.
- Use the **search box** in the top bar to find any topic quickly.
- Remember to click **Save** every time you change something in the Gamifier.
- Follow the sidebar order to read it start to finish, or jump straight to the topic you need.

:::tip First time here?
We recommend starting with [Basic Concepts](conceptos-basicos) to understand how Adventures, Missions and Challenges fit together before you start building.
:::
