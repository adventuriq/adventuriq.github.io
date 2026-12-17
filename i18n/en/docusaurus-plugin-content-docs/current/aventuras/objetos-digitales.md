---
sidebar_position: 9
title: 🎁 Digital Objects
description: Digital Objects awarded on completing an Adventure in AdventuriQ — how to link Objects to an Adventure and set up their Acquisition Conditions with AND/OR logic.
keywords: [adventure, digital object, object, delivery, conditions, acquisition, AND, OR, gamifier, webapp, adventuriq]
---

# 🎁 Adventure Digital Objects

Adventures can have linked **Digital Objects** that are awarded to the Player when they complete the Adventure — as long as the **Acquisition Conditions** set on each Object are met. At this level, Objects work as "campaign" prizes: they reward the Player for completing the whole gamified experience.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## The Objects section in the Adventure 👑

The **"Adventure Digital Objects"** section is at the bottom of the Adventure's page; you can jump straight to it with the **Adventure items** entry in the side index. It shows the list of linked Digital Objects with their image, ID and name.

| Action | Description |
|---|---|
| **+ New Item** | Creates a new Digital Object linked to the Adventure. The Object's edit form opens. |
| **Click the name** | Opens the edit form of the existing Object. |
| **Delete** (trash icon) | Unlinks the Object from the Adventure. |

![The Digital Objects section in an Adventure's view, showing the list with one Digital Object created and the button to add a new one](/img/gamifier-listado-objetos-digitales.png)

### Contents of a Digital Object

Each Digital Object is set up with an image (JPG, PNG, GIF), video (MP4), audio (MP3), multilingual translations (title, description with rich HTML) and, optionally, a **Unique code** to keep track of units handed out in the physical world. The Object editor is identical at all three levels — for a full description of every field, see [Digital Object editor](../misiones/objetos-digitales.md#digital-object-editor).

### Labelling Objects with Tags

Each Tag is a **tab in the Player's Chest**: it lets you group the Objects (Trophies, Clues, Discounts…). You set them in the **Tags** block of each of the Object's translations:

![The Tags block of an Adventure Object with two Tags set and the Add Tag and Choose Tag buttons](/img/gamifier-objeto-aventura-tags.png)

- **Create a Tag**: type its name and click **"Add Tag"**.
- **Use an existing one**: click **"Choose Tag"** and select it in the window that opens.
- **Remove it**: click the ✕ on the label.

![Window for choosing a Tag, with the Adventure's Tags](/img/gamifier-objeto-aventura-elegir-tag.png)

Tags belong to the whole Adventure: the ones you create here can also be chosen in the Objects of its Missions and Challenges. They are set **per language**, so repeat them in each translation. In a new Object, the block appears after you save it for the first time. To manage all the Tags, go to [Adventure settings](./configuracion.md).

### The Key type

The **Type of Item** field accepts the value **Key**. A Key behaves like any other Digital Object —same acquisition conditions, same delivery— but it can also **lock Missions and Challenges**: only the Player who gets it can open them. Keys are not stored in the Player's Chest but in the **Keychain**.

All the details are in [🔑 Digital Keys](./llaves-digitales.md).

## When Objects are awarded

Whether an Adventure-level Digital Object is awarded depends on **two independent factors**:

1. **The Adventure must be completed** — that is, the [End Conditions](./condiciones-finalizacion.md) set on the Adventure must be met (or, if there are no specific conditions, the Player must finish all the Missions).
2. **The Object's Acquisition Conditions must be met** — each Digital Object has its own set of conditions that determine whether it is actually awarded to the Player.

You can create **multiple Digital Objects** to award at the end of the same Adventure. Each Object is evaluated independently against its own conditions.

:::warning End Conditions ≠ Acquisition Conditions
They are two separate systems. **End Conditions** determine when the Adventure is considered finished. **Acquisition Conditions** determine whether a specific Digital Object is awarded to the Player once the Adventure is finished. A Player can complete the Adventure and still not receive an Object if they do not meet its acquisition conditions.
:::

## Adventure-Level Acquisition Conditions 👑

On each Digital Object's page, below its details and translations, you will find the **"Adventure-Level Obtaining Conditions"** section (you can jump to it from the side index of the page). This editor lets you set rules that control whether the Object is awarded to the Player on completing the Adventure.

![The Adventure-Level Obtaining Conditions section showing the setup of groups with AND/OR logic](/img/gamifier-condiciones-obtencion.png)

### Default behavior

If you do not add any condition, the Digital Object will **always** be awarded when the Adventure ends.

### The AND/OR editor

Conditions are organized into **groups** with two levels of logic, exactly as at Mission level:

| Level | Logic | Meaning |
|---|---|---|
| **Within a group** | **AND** | All the conditions in the group must be met. |
| **Between groups** | **OR** | Meeting one whole group is enough for the Digital Object to be awarded. |

For a detailed explanation of the AND/OR editor, how to manage conditions and practical examples, see the full documentation in [Mission Digital Objects — Acquisition Conditions](../misiones/objetos-digitales.md#item-acquisition-conditions-).

### Conditions available at Adventure level

The conditions available at Adventure level evaluate the Player's performance across the whole Adventure:

| Condition | Required value | Description |
|---|---|---|
| **Always** | — | The Object is always awarded on completing the Adventure. Equivalent to having no conditions. |
| **If the points obtained are =** | Number | The Player must have earned exactly that number of points across the whole Adventure. |
| **If the points obtained are &lt;** | Number | The Player must have earned fewer points than that. |
| **If the points obtained are &lt;=** | Number | The Player must have earned that number of points or fewer. |
| **If the points obtained are &gt;** | Number | The Player must have earned more points than that. |
| **If the points obtained are &gt;=** | Number | The Player must have earned that number of points or more. |
| **If the time that has elapsed &gt;=** | Seconds | The Player must have taken at least that many seconds to complete the Adventure. |
| **If the time that has elapsed &lt;=** | Seconds | The Player must have taken at most that many seconds to complete the Adventure. |
| **Never** | — | The Object is never awarded. Useful for temporarily turning off delivery. |
| **Give up to a maximum of "n"** | Number | The Object is awarded to at most "n" Players. Useful for limited stock. |

:::tip 👑 For the Game Master
Use Adventure-level Digital Objects to reward the complete experience — for example, a completion medal, a certificate of participation or a discount code that only those who pass a points threshold across the whole Adventure receive. Keep Mission-level Objects for partial prizes in each phase.
:::

## What the Player sees 🎮

When the Player completes the Adventure and meets a Digital Object's Acquisition Conditions, they first see the Adventure's animation (a golden trophy with a shower of confetti, which can be skipped by tapping the screen) and then the Object is shown full screen with its image, title, description and a **Continue** button. The Object is saved in the Player's **Chest**, which they can open from the Webapp.

![The Adventure's delivery animation: a golden trophy with rays of light](/img/webapp-entrega-objetos-aventura.png)

## Keep learning

- The Object editor and AND/OR conditions in detail: [Mission Digital Objects](../misiones/objetos-digitales.md).
- Conditions that determine when the Adventure is completed: [End Conditions](./condiciones-finalizacion.md).
