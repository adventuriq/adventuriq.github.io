---
sidebar_position: 4
title: 🧭 Playing by Missions
description: In an Arena mode game with several Missions, the Adventure is played in rounds — each Mission's cover, its Challenges and an interim ranking before moving on.
keywords: [arena mode, missions, rounds, batches, cover, ranking, cumulative podium, moderator, player, adventuriq]
---

# 🧭 Playing by Missions (rounds)

:::info 🌐 Who sees this
It affects the **moderator** (how the game moves forward on the big screen) and the **Player** (the messages they see on their phone between rounds). No extra setup is needed.
:::

When an Adventure has **several Missions**, the live game is not played in one go: it is played **in rounds**, one **batch of Challenges per Mission**. Before each Mission its cover is shown, its Challenges are played and, at the end, the ranking for that Mission is shown before moving on to the next one.

This gives the game a "rounds" rhythm and helps the audience follow the structure of the Adventure.

:::note There is nothing new to set up
The game is split by Mission **automatically**. It uses the Adventure's **Missions** with their **header image** and **title**, which you already edit in the [Mission editor](../misiones/index.md). All you need is [Live Mode turned on](./configuracion.md) and the Adventure published.
:::

## 🔁 How the game moves forward (several Missions)

From the moderator's viewer, the flow in rounds goes like this:

1. In the lobby, with the Players in, click **"Ready"**.
2. The **cover of the first Mission** appears: its **header image**, its **title** and the caption **"Mission 1 of N"**. Click **"Start"**.
3. **That Mission's Challenges** are played one by one (question → correct answer → scoreboard → next).
4. When the Mission ends, **"Mission complete"** appears with **that Mission's ranking (Top 5)**. Click **"Continue"**.
5. The cycle repeats (**cover → Challenges → Mission complete**) for each Mission.
6. After the **last Mission**, the **final podium** is shown straight away with the **cumulative score** for the whole game. Click **"Finish"**.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/arena-portada-mision.png — Portada de una Misión: imagen de cabecera, título y "Misión X de N" -->
![A Mission's cover with its header image, its title and the caption "Mission X of N"](/img/modo-arena/arena-portada-mision.png)

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/arena-mision-finalizada.png — Pantalla "Misión finalizada" con el Top 5 de esa Misión -->
![The "Mission complete" screen with the Top 5 ranking for that Mission](/img/modo-arena/arena-mision-finalizada.png)

:::warning The interim ranking only covers that Mission
The Top 5 on the **"Mission complete"** screen only reflects the points earned **in that Mission**. The **final podium** is **cumulative**: it adds up the points from **all** the Missions in the game.
:::

:::note The last Mission goes straight to the podium
After the last Mission, "Mission complete" is **not** shown: the game jumps straight to the **final podium**.
:::

## 1️⃣ If the Adventure has only one Mission

With **a single Mission**, the game is **not split into rounds** (it behaves as before):

- When you click **"Ready"**, the **first Challenge is launched directly**, with no Mission cover.
- When the Challenges are over, it goes **straight to the podium**, without the "Mission complete" screen.

## 🎮 What the Player sees between rounds

The Player plays just as in any Arena game, but between Missions their phone guides them:

- When the moderator shows a **Mission's cover**, the phone says **"The Mission is about to start"** and prompts them to **look at the big screen**.
- When a Mission ends, the phone shows **"Mission complete"** while that Mission's ranking is shown on the big screen.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/webapp-arena-mision-empezar.png — Móvil del Player mostrando "La Misión va a empezar" -->
![The Player's phone showing the message "The Mission is about to start"](/img/modo-arena/webapp-arena-mision-empezar.png)

## 🎲 Which Missions are included in the game

Only **active Missions** (not drafts) that have **at least one Challenge compatible** with Arena mode are played. Missions with no compatible Challenges **do not appear** in the game.

If you have turned on **Select Missions**, only the ones you chose are included. This lets you set up **hybrid play**: some Missions live and the rest in normal mode. It is explained in [Setting up Arena mode](./configuracion.md#select-missions).

Each Mission's cover uses its **header image**; if the Mission does not have its own image, the **Adventure's header image** is used.

:::tip Get your covers ready
To make each round look great, give your Missions an eye-catching **header image** and a clear **title**. You edit them in the [Mission content](../misiones/contenido-imagenes.md).
:::

## 📚 Keep learning

- Go back to [Moderating the live game](./moderar-en-directo.md) for details on launching Challenges and the podium.
- Review how an Adventure's [Missions](../misiones/index.md) are structured.
- See the full experience on the phone in [Playing as a Player](./jugar-como-player.md).
