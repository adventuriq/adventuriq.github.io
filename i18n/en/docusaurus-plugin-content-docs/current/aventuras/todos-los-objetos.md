---
sidebar_position: 12
title: 📦 All Objects
description: A consolidated view of all of an Adventure's Digital Objects — a single list to view, edit or delete any object, whether it lives in a Challenge, a Mission or the Adventure itself.
keywords: [digital objects, all, list, adventure, edit, delete, gamifier, adventuriq]
---

# 📦 All Objects

:::info 👑 Who can do this
**Game Master** (and Game Designers with access to the Adventure).
:::

The **All Objects** section gathers in a single list all the Digital Objects you have created in an Adventure, whether they are in a Challenge, in a Mission or in the Adventure itself. From here you can view, edit or delete them without having to go Challenge by Challenge or Mission by Mission.

## Where to find it

The section is on the Adventure's page, right below the **Challenges** section (the **All Objects** entry in the side index). The heading shows the title **"All Objects"** followed by the total number in brackets.

![The "All Objects" section in the Adventure's edit form — a table with thumbnail, ID, title, origin, Mission/Challenge and actions](/img/gamifier-aventura-todos-los-objetos.png)

## What the table shows

Each row in the list represents a Digital Object and shows:

| Column | Description |
|---|---|
| **Thumbnail / Icon** | A thumbnail image if the object is an image. For audio or video objects, a representative icon is shown (not a thumbnail). |
| **ID** | The object's unique identifier. |
| **Title** | The object's name in the Adventure's default language. If it has no translation in that language, the first available translation or "Object #ID" is shown. |
| **Source** | A colored label showing where the object was created: **Adventure**, **Mission #X** or **Challenge #X**. |
| **Mission / Challenge** | The header image and title of the Challenge or Mission the object belongs to. The title is a **link** that opens the Challenge or Mission in a new browser tab. For objects created at Adventure level, this column is empty. |
| **Actions** | Edit and Delete buttons. |

## Available actions

### Editing an object

Click the **pencil icon** (or click the thumbnail, the ID or the title) to open the object's edit form. It opens in a **new browser tab**, with the correct breadcrumbs (e.g. *Home › Mission #X › Challenge #X › Object*) so you can go back to the source Challenge or Mission. The Adventure's list stays open in the original tab.

### Deleting an object

Click the **trash icon** on the object's row. A confirmation window appears before going ahead. When you confirm, the object is deleted completely — it disappears from the list and from the Challenge, Mission or Adventure it was in.

:::warning
Deleting an object from this view erases it **completely**; it does not just unlink it. If the object has already been awarded to Players, they will no longer see it in their inventory.
:::

### Going to the source Challenge or Mission

In the **Mission / Challenge** column, click the title of the Challenge or Mission to open it in a **new tab**. This is handy when you need to review the setup of the Challenge that awards that object without losing the overall view.

## What it is for

The "All Objects" view is especially useful when the Adventure has many objects spread across several Challenges and Missions, when you need to find an object quickly to edit or delete it, when you want to audit at a glance which objects exist and where each one comes from, and when you work with multilingual Adventures and want to check the titles in the default language.

:::tip 👑 For the Game Master
If an object appears as "Object #ID" instead of its name, it has no translation in the Adventure's default language. Open the object's form to add the missing translation.
:::

## Keep learning

- Digital Objects by level: [Adventure](./objetos-digitales.md) · [Mission](../misiones/objetos-digitales.md) · [Challenge](../retos/objetos-digitales.md).
- Viewing a specific Player's objects: [Player detail](../metricas/detalle-del-player.md).
