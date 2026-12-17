---
sidebar_position: 6
title: 🎁 Digital Objects
description: Digital Objects awarded on completing a Mission in AdventuriQ — how to associate Objects with a Mission and how to set up Acquisition Conditions with AND/OR logic.
keywords: [mission, digital object, object, award, conditions, acquisition, AND, OR, gamifier, webapp, adventuriq]
---

# 🎁 Digital Objects

The **Items** section of the Mission form lets you associate one or more Digital Objects that will be given to the Player when they complete the Mission — as long as the **Acquisition Conditions** set for each Object are met. A Digital Object can be a medal, a clue, a discount code, a congratulations message or any other item that can be handed out in the game.

:::info 🎯 Combined view
This page combines the **Game Master's view** (settings in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Setting it up in the Gamifier 👑

The **Items** section shows the list of Digital Objects associated with this Mission, with their image, ID and name. The subtitle reads "Items associated with this Mission".

| Action | Description |
|---|---|
| **+ New Item** | Creates a new Digital Object associated with the Mission. The Object's creation form opens, with its content, translation and media fields. |
| **Click on the name** | Opens the edit form of the existing Object. |
| **Delete** (trash icon) | Unlinks the Object from the Mission. |

![The Mission's Items section — an associated object with ID, name and image, with the new item and delete buttons](/img/gamifier-mision-recompensas.png)

### Digital Object editor

When you click a Digital Object in the list (or create a new one), its **details page** opens, with the same design as the Adventure's and the Mission's: a header with the image, the name and the Mission it belongs to, and a **side index** with three sections (**Item details**, **Item Translations** and **Item Acquisition Conditions**). The bar with **Save changes** and **Delete** stays fixed while you edit:

![A Digital Object's details page — header with image, name and Mission, side index and the Item details and Item Translations sections](/img/gamifier-editor-objeto-digital-parte-superior.png)

**General fields:**

| Field | Description |
|---|---|
| **Adventure** | Shows which Adventure the Digital Object is associated with. Informational field, not editable here. |
| **Generate unique code** | Toggle that, when on, assigns a unique code to the Player when they get the Digital Object. Useful for keeping track of physical prizes (T-shirts, tickets, discounts, etc.). Each Player receives a different, exclusive code. |
| **Type of Item** | Determines the format of the media content: **Image** (JPG / PNG / GIF), **Video** (MP4) or **Audio** (MP3). |

**Translations:** the Digital Object's content (title, description and image/video/audio) supports up to **10 languages** at once. Each translation includes a title, a description with a rich HTML editor and the media content, which can be different for each language. To add a language, click **+ New Translation**.

**Tags:** in each translation you can give the Object **Tags**, with **"Add Tag"** or **"Choose Tag"**. Each Tag is a tab in the Player's Chest. See [Labelling Objects with Tags](../aventuras/objetos-digitales.md#labelling-objects-with-tags).

![Bottom part of the editor showing the image preview, the media management buttons and the Save and Delete buttons](/img/gamifier-editor-objeto-digital-parte-inferior.png)

**Actions:** the **Save** button saves the settings and the **Delete** button permanently deletes the Digital Object together with all its translations.

:::danger Deleting can't be undone
When you delete a Digital Object, it is permanently deleted together with all its translations and settings. This action can't be undone.
:::

## When Objects are awarded

Whether a Digital Object is awarded at Mission level depends on **two independent factors**:

1. **The Mission must be completed** — that is, the [End Conditions](./condiciones-finalizacion.md) set for the Mission must be met (or, if there are no specific conditions, the Player must finish all the linked Challenges).
2. **The Object's Acquisition Conditions must be met** — each Digital Object has its own set of conditions that determine whether it is actually given to the Player.

This means that **completing the Mission doesn't guarantee getting all its Digital Objects**. An Object may require, for example, that the Player has scored a minimum number of points or completed the Mission within a time limit.

You can create **multiple Digital Objects** to award at the end of the same Mission. Each Object is evaluated independently, according to its own conditions.

:::warning End Conditions ≠ Acquisition Conditions
They are two different systems. **End Conditions** determine when the Mission counts as finished. **Acquisition Conditions** determine whether a specific Digital Object is given to the Player once the Mission is finished. A Player can complete the Mission and still not receive an Object if they don't meet its acquisition conditions.
:::

## Item Acquisition Conditions 👑

In the edit form of each Digital Object, below the content and translation fields, you'll find the **"Item Acquisition Conditions"** section. This editor lets you set up rules that control whether the Object is given to the Player on completing the Mission.

![AND/OR editor for Item Acquisition Conditions — Group 1 with AND logic and the button to add a new OR group](/img/gamifier-mision-objetos-digitales-editor-andor.png)

### Default behavior

If you don't add any conditions, the Digital Object is **always** awarded when the Mission is completed. The editor's subtitle says so explicitly: "If none are added, the Item will always be obtained."

### How the AND/OR editor works

Conditions are organized into **groups** with two levels of logic:

| Level | Logic | Meaning |
|---|---|---|
| **Within a group** | **AND** | All the conditions in the group must be met. |
| **Between groups** | **OR** | It's enough for one whole group to be met for the Digital Object to be awarded. |

Each group is shown with the heading **"Group N — all these conditions must be met (AND)"**. The **+ Add new OR group** button creates an additional group with its own independent conditions.

**Practical example:** if you set up two groups:
- **Group 1:** "If the points obtained are &gt;= 500" AND "If the time that has elapsed &lt;= 300 seconds"
- **Group 2:** "If the points obtained are &gt;= 1000"

The Player will receive the Object if they score at least 500 points and take less than 5 minutes **OR** if they score at least 1000 points, regardless of time.

### Managing conditions

To add a condition:

1. In the group you want, pick a condition from the **"Select a condition to add"** dropdown.
2. Enter the corresponding **value** in the "Condition value, if applicable" field.
3. Click **+ Add condition**.

To create alternative logic (OR), click **+ Add new OR group** and set up conditions in the new group.

### Conditions available at Mission level

![Dropdown of the conditions available at Mission level — 10 condition types](/img/gamifier-mision-objetos-digitales-condiciones-lista.png)

At Mission level, the selector offers the following conditions:

| Condition | Required value | Description |
|---|---|---|
| **Always** | — | The Object is always awarded on completing the Mission. Same as having no conditions. |
| **If the points obtained are =** | Number | The Player must have scored exactly that number of points in the Mission. |
| **If the points obtained are &lt;** | Number | The Player must have scored fewer than that number of points. |
| **If the points obtained are &lt;=** | Number | The Player must have scored that number of points or fewer. |
| **If the points obtained are &gt;** | Number | The Player must have scored more than that number of points. |
| **If the points obtained are &gt;=** | Number | The Player must have scored that number of points or more. |
| **If the time that has elapsed &gt;=** | Seconds | The Player must have taken at least that number of seconds to complete the Mission. |
| **If the time that has elapsed &lt;=** | Seconds | The Player must have taken at most that number of seconds to complete the Mission. |
| **Never** | — | The Object is never awarded. Useful to temporarily turn off awarding without deleting the Object. |
| **Give up to a maximum of "n"** | Number | The Object is awarded to at most "n" Players. Once the limit is reached, it is no longer awarded. Useful for limited stock. |

:::tip 👑 For the Game Master
Combine points and time conditions to create "premium" Objects that only the most skilled Players receive. For example: a gold medal for anyone who scores over 800 points in under 5 minutes, and a silver medal for anyone who scores over 500 points with no time limit — each one as a separate Digital Object with its own conditions.
:::

## Difference between Mission-level and Challenge-level Objects

| Feature | Mission level | Challenge level |
|---|---|---|
| **Awarding** | On completing the Mission (according to the End Conditions) | Configurable according to the Challenge's specific conditions (score, correct answers, etc.) |
| **Acquisition Conditions** | Based on the points and time for the whole Mission | Configurable individually per Challenge, with conditions specific to the Challenge type |
| **AND/OR editor** | Available, with AND/OR group logic | Available, with the same AND/OR group logic |

## What the Player sees 🎮

When the Player completes the Mission and meets a Digital Object's Acquisition Conditions, they first see the Mission's animation (a silver shield whose flag turns into a medal, which can be skipped by tapping the screen) and then the Object is shown in full screen with its image, title, description and a **Continue** button to move on. The Object is also saved in the Player's **Chest** (accessible from the Webapp). If the Mission also has a [Notification](./notificaciones.md) set up, it is shown after the Object is awarded.

When the Player gets **several Objects at once**, **Continue** moves on to the next one and only exits after the last: they see them all. If the Challenge that completes the Mission also awards an Object, the Mission's Objects are shown after the Challenge's Object.

![A Mission's delivery animation: a silver shield with a flag](/img/webapp-entrega-objetos-mision.png)

![Player's view — a Digital Object awarded on completing a Mission, with image, ID, description and the Continue button](/img/webapp-mision-objeto.png)

## Keep learning

- Conditions that determine when the Mission is completed: [End Conditions](./condiciones-finalizacion.md).
- Digital Objects at Adventure level: [Adventure Digital Objects](../aventuras/objetos-digitales.md).
- Digital Objects at Challenge level: [Challenge Digital Objects](../retos/objetos-digitales.md).
- Notifications after the award: [Notifications](./notificaciones.md).
