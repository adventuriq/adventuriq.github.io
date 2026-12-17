---
sidebar_position: 11
title: 🎁 Challenge Digital Objects
description: Digital Objects awarded when a Challenge is completed in AdventuriQ — how to attach Objects to a Challenge and set up their Acquisition Conditions with AND/OR logic.
keywords: [challenge, digital object, object, delivery, conditions, acquisition, AND, OR, result, gamifier, webapp, adventuriq]
---

# 🎁 Challenge Digital Objects

Each Challenge can have **Digital Objects** attached that are given to the Player when they complete the Challenge — as long as the **Acquisition Conditions** set on each Object are met. Unlike Mission or Adventure Objects, Challenge Objects let you hand out instant prizes after each individual task, with conditions that can depend on the specific result of the Challenge.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## The Objects section in the Challenge 👑

The **Objects** section is in each Challenge's edit form and lists the Digital Objects attached to it. It works just like in Missions and Adventures: you can create new Objects, edit existing ones or delete them.

| Action | Description |
|---|---|
| **+ New Item** | Creates a new Digital Object attached to the Challenge. The Object's edit form opens. |
| **Click on the name** | Opens the edit form of the existing Object. |
| **Delete** (trash icon) | Unlinks the Object from the Challenge. |

### What a Digital Object contains

Each Digital Object is set up with an image (JPG, PNG, GIF), a video (MP4), audio (MP3), multilingual translations (title and a description in rich HTML) and, optionally, a **Unique code** to keep track, offline, of how many units have been handed out. The Object editor is identical at all three levels — for a full description of every field, see [Digital Object editor](../misiones/objetos-digitales.md#digital-object-editor).

## When Objects are awarded

Whether a Digital Object is awarded at Challenge level depends on **two factors**:

1. **The Challenge must be completed** — the Player must finish interacting with the Challenge (answer the question, upload the photo, spin the wheel, etc.).
2. **The Object's Acquisition Conditions must be met** — each Digital Object has its own set of conditions that determine whether it is actually given to the Player.

This means that **completing the Challenge does not guarantee receiving all its Digital Objects**. An Object may require, for example, a specific result in the Challenge or a minimum number of points.

:::warning Key difference from Mission and Adventure
At Challenge level, the acquisition conditions can evaluate the **specific result** of the Challenge (whether the Player got it right or not), in addition to the points and time criteria that are also available at Mission and Adventure level.
:::

## Item Acquisition Conditions 👑

In the edit form of each Digital Object attached to a Challenge, you will find the **"Item Acquisition Conditions"** section. The editor uses the same AND/OR group logic as at Mission and Adventure level.

### Default behavior

If you do not add any condition, the Digital Object is **always** awarded when the Challenge is completed.

### AND/OR editor

Conditions are organized into **groups**, with AND logic within each group and OR between groups. For a detailed explanation of the AND/OR editor, how to manage conditions and practical examples, see the full documentation in [Mission Digital Objects — Acquisition Conditions](../misiones/objetos-digitales.md#item-acquisition-conditions-).

### Conditions available at Challenge level

Challenge-level conditions include the same points and time criteria as at Mission level, plus an exclusive condition based on the Challenge's result:

| Condition | Required value | Description |
|---|---|---|
| **Always** | — | The Object is always awarded when the Challenge is completed. Equivalent to having no conditions. |
| **If the points obtained are =** | Number | The Player must have earned exactly that number of points in this Challenge. |
| **If the points obtained are &lt;** | Number | The Player must have earned fewer than that number of points. |
| **If the points obtained are &lt;=** | Number | The Player must have earned that number of points or fewer. |
| **If the points obtained are &gt;** | Number | The Player must have earned more than that number of points. |
| **If the points obtained are &gt;=** | Number | The Player must have earned that number of points or more. |
| **If the time that has elapsed &gt;=** | Seconds | The Player must have taken at least that many seconds. |
| **If the time that has elapsed &lt;=** | Seconds | The Player must have taken at most that many seconds. |
| **Never** | — | The Object is never awarded. Useful for disabling it temporarily. |
| **Give up to a maximum of "n"** | Number | The Object is awarded to at most "n" Players. Useful for limited stock. |
| **Based on result** | Depends on the Challenge type | Evaluates the specific result of the Challenge (whether the Player got it right, how many correct answers they gave, etc.). This condition is **exclusive to Challenge level** and is not available at Mission or Adventure level. |

:::tip 👑 For the Game Master
The **"Based on result"** condition is very powerful for building fine-grained reward systems. For example, in a Question / Answer Challenge you can award a gold medal if the Player gets it right and a participation medal if they get it wrong — using two Digital Objects with different conditions.
:::

## How they differ from Mission and Adventure Objects

| Feature | Challenge level | Mission level | Adventure level |
|---|---|---|---|
| **When it is awarded** | When the Challenge is completed | When the Mission is completed | When the Adventure is completed |
| **Exclusive condition** | Based on the Challenge result | — | — |
| **Granularity** | Individual control per task | Aggregate of all the Challenges in the Mission | Aggregate of the whole Adventure |
| **Typical use case** | Instant clues, prizes for right answers | Stage or chapter medals | Completion certificates |
| **Notifications (calls)** | Not available | Available | Not available |

## How the Player sees it 🎮

When the Player completes a Challenge and meets a Digital Object's Acquisition Conditions, they first see the Challenge's animation (a golden gift that opens, which can be skipped by tapping the screen) and then the Object is shown in full screen with its image, title, description and a **Continue** button to move on. The Object is saved in the Player's **Chest**, which they can open from the Webapp.

When the Challenge awards **several Objects at once**, **Continue** moves to the next one and only exits after the last one: the Player sees them all.

![A Challenge's delivery animation: the golden gift opening, with the text Tap to skip](/img/webapp-entrega-objetos-reto.png)

## Keep learning

- The Object editor and AND/OR conditions in detail: [Mission Digital Objects](../misiones/objetos-digitales.md).
- Objects at Adventure level: [Adventure Digital Objects](../aventuras/objetos-digitales.md).
