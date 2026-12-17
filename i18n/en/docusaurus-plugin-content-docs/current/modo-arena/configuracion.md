---
sidebar_position: 2
title: ⚙️ Setting up Arena mode
description: Turn on an Adventure's Live Mode and adjust the countdown and the points for speed in the Gamifier's 'Arena mode Adventure options' block.
keywords: [arena mode, live mode, settings, countdown, points by speed, launch in arena, gamifier, adventuriq]
---

# ⚙️ Setting up Arena mode

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

All the Arena mode settings live in the **Adventure editor**, in a block called **"Arena mode Adventure options"**. That is where you decide whether the Adventure can be played live, how long each Challenge's countdown lasts and whether you want to reward speed.

## 📍 Where to set it up

Go into the Gamifier, open the **Adventure** you want and, in the page's side index, click **Arena Live**: the page jumps to the **"Arena mode Adventure options"** block.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/modo-arena-opciones.png — Bloque "Opciones de la Aventura en modo Arena" con el interruptor Modo Live, el campo de segundos y el toggle de puntos por rapidez -->
![The "Arena mode Adventure options" block with the Live Mode switch, the countdown seconds field and the points by speed toggle](/img/modo-arena/modo-arena-opciones.png)

## ⚙️ Settings

| Option | What it does |
|---|---|
| **Live Mode (Arena)** | The main switch. When it is on, the Adventure can be launched live. |
| **Countdown seconds** | The time the group has to answer each Challenge. Set it to **0** for no countdown. |
| **Points by speed** | When it is on, each Challenge gives more points the sooner it is answered. |
| **Select Missions** | When it is on, you choose which of the Adventure's Missions are played live. When it is off, all of them are played. |

### Live Mode (Arena)

This is the switch that enables everything else. While it is off, the Adventure can only be played the classic way. When you turn it on, the button to launch it live appears (see below).

### Countdown seconds

Sets how many seconds the group has to answer each Challenge once the moderator launches it.

If you set it to **0**, there is **no countdown**: the Challenge stays open until **all** the Players who have joined **have answered** or until the moderator **closes the answers** by hand. On the big screen, an **infinity symbol** is shown instead of the timer.

:::note The Adventure's countdown rules
In Arena mode, the value you set here **takes priority** over any time limit set on an individual Challenge. A Challenge's own time limit only applies in classic play, not live.
:::

### Points by speed

When it is on, the score for each Challenge is proportional to how fast it is answered: **100%** of the points for an instant answer and **0%** just as the countdown runs out. This rewards quick thinking and breaks ties naturally.

:::tip 👑 Cheat-proof
The points for speed are calculated by the server when each answer is recorded, so they **cannot be tampered with** from the Player's phone.
:::

:::warning No countdown means no time-based scaling
If you have set the countdown to **0** (no countdown), the "Points by speed" option has no effect: since there is no time limit, every correct answer gets the **full score**.
:::

### Select Missions

By default, **all** of the Adventure's Missions are played (the block says so with the text "All Missions will be played."). If you only want to play some of them live:

1. Turn on the **Select Missions** switch.
2. Click **Choose Missions**: the list of the Adventure's active Missions opens.
3. Tick the ones you want and click **Select**.

![The Select Missions dialog with the list of the Adventure's Missions, their image, title and status](/img/gamifier-arena-elegir-misiones-modal.png)

4. The chosen Missions appear as **cards** with their image and title under the switch, so you can see at a glance what will be played in the Arena.
5. **Save the Adventure.**

![The Arena mode Adventure options block with Select Missions turned on and the cards of the three chosen Missions](/img/gamifier-arena-misiones-seleccionadas.png)

:::warning Save before you launch
The **Launch in Arena** button does not save the changes in the form. Save the Adventure after choosing the Missions; otherwise the game will use the previous selection.
:::

- The selection is applied **when the game is created**. If you change it while a game is already running, that game is not affected: you would have to finish it and launch another one.
- If the selection leaves the game without any compatible Challenge, Arena warns you when the game is created that there are no playable Challenges.

### Hybrid play: some Missions live and the rest in normal mode

With Mission selection you can build a **mixed** experience: play some Missions live, with the whole group in front of the screen, and leave the rest for each Player to play at their own pace.

1. Choose and save the Missions that will be played in the Arena.
2. Play the live game and click **Finish** when you are done.
3. In the Gamifier, **turn off Live Mode** for the Adventure and save.
4. The Players who took part open the Adventure in the Webapp: the Missions played in the Arena appear as **completed**, with their completion prizes already awarded, and the rest are played as normal.

:::note How Missions played in the Arena are closed
- A Mission played in the Arena is marked as completed **even if it had Challenges that are not compatible** with live play: those Challenges are not played and will not need to be played later.
- The **completion prizes** for those Missions are awarded to each Player **only if they meet the award conditions** (if there are no conditions, they are always awarded).
- Missions are only completed with the moderator's **Finish** button. An abandoned game, which expires on its own, does not complete any Mission.
- **Adventure completion** (the prizes for completing the whole Adventure) is not decided in the Arena: it is evaluated when the Player continues in normal mode.
:::

## 🚀 Launching the Adventure in the Arena

When the Adventure is **published** and has **Live Mode turned on**, the **"Launch in Arena"** button appears, both in this block and in the Adventure header. Clicking it opens the **AdventuriQ Arena** viewer on the big screen, ready to welcome the Players.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/modo-arena-lanzar.png — El bloque de opciones con el botón "Lanzar en Arena" visible (Aventura publicada y Modo Live activo) -->
![The Arena mode options block with the "Launch in Arena" button visible on a published Adventure](/img/modo-arena/modo-arena-lanzar.png)

:::warning You need to publish first
The "Launch in Arena" button only appears if the Adventure is **published**. If it is still a draft, save it and [publish it](../aventuras/publicar-aventura.md) first.
:::

## 📚 Keep learning

- Next step: [Moderating the live game](./moderar-en-directo.md).
- Remember which [Challenges are compatible](./index.md#-challenges-compatible-with-arena-mode) with Arena mode.
- Review how to [publish an Adventure](../aventuras/publicar-aventura.md).
