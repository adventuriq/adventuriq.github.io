---
sidebar_position: 7
title: 🏁 End Conditions
description: An Adventure's End Conditions in AdventuriQ — automatic conditions based on Missions, points or time, AND/OR groups and the countdown the Player sees when the Adventure has a time limit.
keywords: [adventure, conditions, end, complete, missions, points, time, countdown, timer, time limit, escape room, clan, gamifier, adventuriq]
---

# 🏁 End Conditions

**End Conditions** determine when an Adventure counts as completed for each Player. AdventuriQ offers a system of configurable conditions that lets the Game Master define completion criteria tailored to the design of their gamified experience.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Default behavior

If no specific condition is set, the Adventure ends when the Player has completed **all the Missions** in it. This is the standard and most common behavior.

:::info Draft Missions do not count
With **«all the Missions»** (including the default) and with **«a number of Missions»**, only **active** Missions count. A Mission in draft, which the Player cannot see, no longer prevents the Adventure from ending.
:::

## Available conditions 👑

The Adventure can end automatically based on these types of condition, and you can set more than one.

| Condition | Value | When it is met |
|---|---|---|
| **If all Missions have been completed** | — | The Player completes all the Missions. This is the default behavior. |
| **If the following Missions have been completed** | Mission IDs | The Player completes the Missions given by their ID. This lets the others be optional. |
| **If the following number of Missions have been completed** | Whole number | The Player has completed at least that number of Missions, no matter which ones. |
| **If the following number of seconds have passed** | Seconds | The given time has passed since the Player started the Adventure. The Player sees a [countdown](#cuenta-atras). |
| **If the player has obtained a total of points equal to or greater than** | Points | The Player's total score reaches that value. |
| **If the player has obtained a total of points less than** | Points | The Player's total score is below that value. |
| **If the player has obtained a total of points equal to** | Points | The Player's total score is exactly that value. |
| **If the team has obtained a total of points equal to or greater than** | Points | The total score of the Player's Team reaches that value. Only in Adventures in Team mode. |
| **If the player has chosen the following Answer ID(s)** | Answer IDs | The Player has chosen the answers given by their ID. |

### Groups: AND inside, OR between them

Conditions are organized into **Groups**, just as in [Missions](../misiones/condiciones-finalizacion.md#andor-block-system-):

- **Within a Group**, **all** the conditions must be met (AND).
- **Between Groups**, it is enough for **one** to be met (OR). The first one to be met ends the Adventure for that Player.

:::warning Want it to end with whatever happens first?
Put each condition in its own Group with **+ Add new OR group**. If you add them to the same Group, the Adventure does not end until all of them are met.
:::

## ⏱️ Adventures with a time limit: the countdown {#cuenta-atras}

Designed for Escape Rooms and races against the clock: the Player sees the time they have left in the Webapp and, **when it reaches zero, the Adventure ends** at that moment.

### Setting it up 👑

1. In **End conditions**, choose **"If the following number of seconds have passed"**.
2. Enter the seconds (for example, 3600 for one hour). Below the field you see what they amount to: with 3725 you will see "= 1 h 2 min 5 s.".
3. Click **+ Add** and leave it as the **only condition in its Group**.
4. If you also want it to end in another way (for example, on completing all the Missions), add that condition in **another Group**. The Adventure ends with whatever happens first and the Player still sees the clock.

![Time condition in the Gamifier: 3725 seconds, what they amount to in hours, minutes and seconds, and the explanation of what the Player will see](/img/gamifier-aventura-finalizacion-tiempo.png)

:::warning Time has to be on its own in its Group
If it shares a Group with another condition (for example, time and points), the Player **does not see the clock** and running out of time does not end the Adventure on its own.
:::

### What the Player sees 🎮

The clock appears in the top bar and stays with them throughout the Adventure. It changes color as the end approaches, and the last 5 seconds are shown in large figures.

![Mission list with the Adventure countdown in the top bar](/img/webapp-cuenta-atras-misiones.png)

All the details are in [Playing with a countdown](../webapp/jugar-y-moverse-por-la-aventura.md#cuenta-atras).

### Good to know

- **Each Player has their own clock.** It starts when they tap **"Go"** to enter the Adventure.
- **The clock does not stop** when they leave the Adventure or close the app.
- If you turn on **"The Player can play again"**, each new game starts with the full time.
- A Mission can have its own time too: see [Missions with a time limit](../misiones/condiciones-finalizacion.md#cuenta-atras). If the Adventure's time runs out first, the Adventure ends.
- It does not apply to [Arena mode](../modo-arena/index.md), which already has its own countdown.

## Setup in the Gamifier 👑

The **End Conditions** section is in the Adventure's edit form. This is an advanced option: it is only shown in [expert mode](../gamifier/modo-basico-y-experto.md), or also in basic mode if it is already in use.

![The End Conditions section in the Gamifier — condition type selector, value field, add button and button to add a new OR group](/img/gamifier-aventura-condiciones-finalizacion.png)

To set them up:

1. Open the Adventure in the Gamifier and, in the side index of its page, click **End conditions**.
2. Select the **condition type** in the dropdown.
3. Enter the matching **value** (Mission IDs, number of seconds, points, etc.).
4. Click **+ Add** to add the condition to the Group. It is saved right away.
5. To add another condition to the same Group (AND), repeat steps 2 to 4. For an alternative (OR), click **+ Add new OR group**.
6. Each condition you add can be **edited** or **deleted** with the corresponding buttons.

### How this differs from Mission End Conditions

At Mission level, conditions work on **Challenges** (e.g. "if Challenges 757 and 758 have been completed"). At Adventure level, they work on **Missions** and global metrics (total points, total time, Clan points). In both cases they are combined in AND/OR Groups.

:::tip 👑 For the Game Master
Combine conditions to create flexible experiences. For example: "end on completing Missions 1, 2 and 3" (one Group) **or** "when 60 minutes have passed" (another Group): the Player who finishes the Missions before time runs out wins, and the one who does not still finishes when the time is up. Another combination: "on reaching 1000 points" **or** "on completing 5 of 8 Missions" — two routes to the finish that reward both performance and exploration.
:::

## What happens when the Adventure ends 🎮

When any end condition is met, the following sequence takes place for the Player. If it ends because **time has run out**, any Challenge they had open is closed first, without scoring, and the notice "Time's up! The time for this Adventure is over." appears:

1. The Adventure is marked as **completed** for that Player.
2. The [Adventure Digital Objects](./objetos-digitales.md) whose Acquisition Conditions are met are awarded.
3. The celebration screen is shown, with confetti and the End Message set by the GM, and the **"The End"** tile appears in the [Logbook](./bitacora.md) so they can see it again. The celebration always appears when the Adventure ends, even if that browser had already shown it before (for example, after progress was reset or with another account); it is not repeated when going back into an Adventure that has already ended.
4. If the GM has turned on the "The Player can play again" option, the **"Play again"** tile also appears, letting the Player restart the Adventure from scratch.

![The Adventure End celebration screen — trophy, message set by the GM, image and confetti](/img/webapp-bitacora-final-aventura-mensaje.png)

![Adventure ended by time: the Time's up! notice over the celebration screen](/img/webapp-cuenta-atras-tiempo-agotado.png)

![The Play again screen — warning that states, points, objects and progress will be deleted, with a confirmation button](/img/webapp-bitacora-volver-jugar.png)

:::warning End Conditions ≠ Acquisition Conditions
End Conditions determine when the Adventure **ends**. [Acquisition Conditions](./objetos-digitales.md#adventure-level-acquisition-conditions-) determine whether a specific Digital Object **is awarded** to the Player. They are two independent systems.
:::

## Keep learning

- Objects awarded at the end: [Adventure Digital Objects](./objetos-digitales.md).
- The celebration screen and "Play again": [The Player's Logbook](./bitacora.md#tiles-from-the-adventure-state).
- End Conditions at Mission level: [Mission End Conditions](../misiones/condiciones-finalizacion.md).
