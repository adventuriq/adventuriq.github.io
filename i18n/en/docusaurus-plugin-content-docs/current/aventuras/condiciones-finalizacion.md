---
sidebar_position: 7
title: 🏁 End Conditions
description: An Adventure's End Conditions in AdventuriQ — the 6 automatic conditions that determine when an Adventure counts as completed for the Player.
keywords: [adventure, conditions, end, complete, missions, points, time, clan, gamifier, adventuriq]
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

## The 6 available conditions 👑

The Adventure can end automatically based on **six types of conditions**. You can set more than one condition at the same time.

| Condition | Value | Description |
|---|---|---|
| **If all Missions have been completed** | — | The Adventure ends when the Player completes all the Missions. This is the default behavior. |
| **If the following Missions have been completed** | Mission IDs | The Adventure ends when the Player completes the specific Missions given by their ID. This lets some Missions be optional. |
| **If the following number of Missions have been completed** | Whole number | The Adventure ends when the Player has completed at least N Missions, no matter which ones. |
| **If the following number of seconds have passed** | Seconds | The Adventure ends when the given time has passed since the Player started it. Useful for limiting its length. |
| **If the Player has obtained a total of points equal to or greater than** | Points | The Adventure ends when the Player's total score reaches the given threshold. |
| **If the team has obtained a total of points equal to or greater than** | Points | The Adventure ends when the total score of the Player's Team reaches the threshold. Only applies to Adventures in Team mode. |

:::warning OR logic between conditions
When several conditions are set at the same time, the first one to be met ends the Adventure for that Player. They do not all have to be met — one is enough.
:::

## Setup in the Gamifier 👑

The **End Conditions** section is in the Adventure's edit form. This is an advanced option: it is only shown in [expert mode](../gamifier/modo-basico-y-experto.md), or also in basic mode if it is already in use.

![The End Conditions section in the Gamifier — condition type selector, value field, add button and button to add a new OR group](/img/gamifier-aventura-condiciones-finalizacion.png)

To set them up:

1. Open the Adventure in the Gamifier and, in the side index of its page, click **End conditions**.
2. Select the **condition type** in the dropdown.
3. Enter the matching **value** (Mission IDs, number of seconds, points, etc.).
4. Click the **"+"** button to add the condition.
5. Repeat to add more conditions if you like.
6. Each condition you add can be **edited** or **deleted** with the corresponding buttons.
7. **Save** the changes.

### How this differs from Mission End Conditions

At Mission level, conditions work on **Challenges** (e.g. "if Challenges 757 and 758 have been completed"). At Adventure level, they work on **Missions** and global metrics (total points, total time, Clan points). Also, at Mission level an [AND/OR block system](../misiones/condiciones-finalizacion.md#andor-block-system-) is used, where conditions within a group are AND and between groups OR. At Adventure level the logic is simpler: all the configured conditions are evaluated with **OR** logic — the first one to be met ends the Adventure.

:::tip 👑 For the Game Master
Combine conditions to create flexible experiences. For example: "end on completing Missions 1, 2 and 3" (selected Missions) **or** "when 60 minutes have passed" (time) — the Player who finishes the missions before time runs out wins, and the one who does not still finishes when the time is up. Another combination: "on reaching 1000 points" **or** "on completing 5 of 8 Missions" — two routes to the finish that reward both performance and exploration.
:::

## What happens when the Adventure ends 🎮

When any end condition is met, the following sequence takes place for the Player:

1. The Adventure is marked as **completed** for that Player.
2. The [Adventure Digital Objects](./objetos-digitales.md) whose Acquisition Conditions are met are awarded.
3. The celebration screen is shown, with confetti and the End Message set by the GM, and the **"The End"** tile appears in the [Logbook](./bitacora.md) so they can see it again. The celebration always appears when the Adventure ends, even if that browser had already shown it before (for example, after progress was reset or with another account); it is not repeated when going back into an Adventure that has already ended.
4. If the GM has turned on the "The Player can play again" option, the **"Play again"** tile also appears, letting the Player restart the Adventure from scratch.

![The Adventure End celebration screen — trophy, message set by the GM, image and confetti](/img/webapp-bitacora-final-aventura-mensaje.png)

![The Play again screen — warning that states, points, objects and progress will be deleted, with a confirmation button](/img/webapp-bitacora-volver-jugar.png)

:::warning End Conditions ≠ Acquisition Conditions
End Conditions determine when the Adventure **ends**. [Acquisition Conditions](./objetos-digitales.md#adventure-level-acquisition-conditions-) determine whether a specific Digital Object **is awarded** to the Player. They are two independent systems.
:::

## Keep learning

- Objects awarded at the end: [Adventure Digital Objects](./objetos-digitales.md).
- The celebration screen and "Play again": [The Player's Logbook](./bitacora.md#tiles-from-the-adventure-state).
- End Conditions at Mission level: [Mission End Conditions](../misiones/condiciones-finalizacion.md).
