---
sidebar_position: 8
title: 🏁 End Conditions
description: A Mission's End Conditions in AdventuriQ — a system of AND/OR blocks to define when a Mission counts as completed, and a countdown for Missions with a time limit.
keywords: [mission, conditions, completion, AND, OR, group, block, complete, time, countdown, timer, time limit, escape room, gamifier, adventuriq]
---

# 🏁 End Conditions

**End Conditions** determine when a Mission counts as completed for the Player. AdventuriQ includes a system of conditions you can combine through **AND/OR blocks**, which lets the Game Master define simple or complex completion rules to suit the needs of the game design.

## Default behavior

If no specific condition is set, the Mission counts as finished when the Player has completed **all the Challenges** linked to it. This is the standard behavior and by far the most common.

## AND/OR block system 👑

The conditions editor organizes the rules into **Groups**. Each Group works as an AND block: **all** the conditions within the same Group must be met for that Group to count as satisfied. Between Groups, the relationship is OR: it's enough for **one** of the Groups to be satisfied for the Mission to finish.

### Structure

This is an advanced option: it is only shown in [expert mode](../gamifier/modo-basico-y-experto.md), or also in basic mode if it is already in use.

The **Mission End Conditions** section shows:

**Group 1 — "All these conditions must be met (AND)"**: contains a table with the configured conditions. Each row shows the condition's ID, its description, its value and edit/delete buttons.

**Add a condition to the Group**: the "Select a condition to add" selector lets you choose the type of condition. The "Condition value, if applicable" field lets you enter the parameter (Challenge IDs, number of seconds, points, etc.). The **+ Add** button adds it to the Group.

**+ Add new OR group**: creates a second Group of conditions. This new Group is evaluated independently — if any of the Groups is met, the Mission finishes.

![End Conditions — AND Group with a configured condition and the button to add a new OR group](/img/gamifier-mision-finalizacion-condiciones.png)

### AND/OR logic example

Suppose you set up two Groups:

**Group 1 (AND)**: "If the following Challenges have been completed: 757, 758" **AND** "If the Player has scored 500 points or more".

**Group 2 (AND)**: "If the elapsed time is greater than the following number of seconds: 3600".

The result: the Mission finishes if the Player completes Challenges 757 and 758 **and** reaches 500 points (Group 1 satisfied), **or** if 60 minutes go by since they started (Group 2 satisfied). Whichever happens first. Because time is on its own in its Group, the Player also sees a [countdown](#cuenta-atras).

## Available condition types

They are similar to the Adventure's, but they work on Challenges instead of Missions:

| Condition | Value | When it is met |
|---|---|---|
| **If all Challenges have been completed** | — | The Player has completed all the Challenges in the Mission. This is the default behavior. |
| **If the following Challenges have been completed** | Challenge IDs (comma-separated) | The Player has completed all the specified Challenges. |
| **If the following number of Challenges have been completed** | Whole number | The Player has completed at least that number of Challenges in the Mission. |
| **If the player has achieved a total of points** (&gt;, &gt;=, &lt;=, &lt; or =) | Points | The Player's score meets the chosen comparison. There is one condition for each sign. |
| **If the Clan has achieved a total of points** (&gt;, &gt;=, &lt;=, &lt; or =) | Points | The same with the Clan's score. Only in Adventures in Team mode. |
| **If the elapsed time is greater than the following number of seconds** | Seconds | That time has passed since the Player started the Mission. The Player sees a [countdown](#cuenta-atras). |

## ⏱️ Missions with a time limit: the countdown {#cuenta-atras}

Turn a Mission into a race against the clock: the Player starts it with a button, sees the time they have left, and the Mission ends **when it reaches zero or earlier, if they complete all the Challenges**.

### Setting it up 👑

1. In **End conditions**, choose **"If the elapsed time is greater than the following number of seconds"**.
2. Enter the seconds (for example, 600 for 10 minutes). Below the field you see what they amount to.
3. Click **+ Add** and leave it as the **only condition in its Group**.
4. Optional: add another condition in **another Group**. The Mission ends with whatever happens first and the clock is still shown.

![The Mission's time condition in the Gamifier: 600 seconds, their equivalent of 10 minutes and the explanation of what the Player will see](/img/gamifier-mision-finalizacion-tiempo.png)

You do not need to add "all Challenges": a Mission with a countdown already ends when they are all completed, too.

:::warning Time has to be on its own in its Group
If it shares a Group with another condition, the Player sees neither the start notice nor the clock, and can enter the other Missions.
:::

### What the Player sees 🎮

1. Tapping the Mission brings up the notice **"You have 10 min for this Mission"**, with the **"Start"** and **"Not now"** buttons. The clock does not start until they tap **"Start"**.
2. The time left appears in the top bar, with a rocket.
3. While the clock is running they **cannot enter another Mission**.
4. When the Mission ends, the others can be opened again.

![The You have 2 min for this Mission notice, with the Start and Not now buttons](/img/webapp-cuenta-atras-mision-empezar.png)

All the details are in [Playing with a countdown](../webapp/jugar-y-moverse-por-la-aventura.md#cuenta-atras).

### Combining it with other options

| If the Mission has… | When the clock starts |
|---|---|
| **[An access code](./configuracion-general.md)** | When the code is correct. A wrong code does not use up any time. |
| **[A Digital Key](../aventuras/llaves-digitales.md)** | The Key is opened first, which uses up no time, and then the start notice appears. |

- In [Challenge by Challenge](../aventuras/mapas-poi.md#reto-a-reto) Adventures, the notice appears on reaching the timed Mission.
- **Each Player has their own clock**, and it does not stop when they leave the Mission or close the app.
- The Player needs a **connection to start** the Mission; after that they can [carry on offline](../webapp/jugar-sin-conexion.md#cuenta-atras).
- If the [Adventure has a time limit too](../aventuras/condiciones-finalizacion.md#cuenta-atras) and it runs out first, the Adventure ends.
- It does not apply to [Arena mode](../modo-arena/index.md).

## Step-by-step setup 👑

1. Open the Mission's details page and, in the side index, click **End conditions**.
2. In the **"Select a condition to add"** selector, choose the type of condition.
3. In the **"Condition value, if applicable"** field, enter the corresponding parameter (comma-separated Challenge IDs, number of seconds, points, etc.).
4. Click **+ Add** to add the condition to the current Group. It is saved right away.
5. To add more AND conditions to the same Group, repeat steps 2-4.
6. To create a new OR Group, click **+ Add new OR group**.
7. Each condition can be **edited** or **deleted** with the buttons in the table.

## Impact on the experience

When the End Conditions are met, the following sequence takes place. If it is because **time has run out**, any Challenge the Player had open is closed first, without scoring, and the notice "Time's up! The time for this Mission is over." appears:

1. The Mission is marked as **completed** for that Player.
2. The [Digital Objects](./objetos-digitales.md) associated with the Mission are awarded.
3. The [Notifications](./notificaciones.md) (calls) are triggered, if any are set up.
4. The Player can move on to the next Mission in the Adventure.

![Mission ended by time: the Time's up! notice over the Mission Completed! screen](/img/webapp-cuenta-atras-mision-agotada.png)

If the Adventure has [End Conditions](../aventuras/configuracion.md#-end-conditions) that depend on Missions being completed, completing this Mission can count towards completing the Adventure.

:::tip 👑 For the Game Master
The AND/OR system is a very powerful design tool. Use it to create flexible experiences: "complete 3 of 5 Challenges" (instead of requiring all of them), "reach 1000 points OR complete all the Challenges" (two ways to finish) or "complete the mandatory Challenges AND earn at least 200 points" (a mix of progress and performance).
:::

## Keep learning

- Objects awarded on finishing: [Digital Objects](./objetos-digitales.md).
- Notifications after finishing: [Notifications](./notificaciones.md).
- End Conditions at Adventure level: [Adventure settings](../aventuras/configuracion.md).
