---
sidebar_position: 5
title: 📢 Call to Action
description: A Challenge that asks the Player to do something, with no automatic validation. The Game Master writes a rich HTML message and the Player confirms they have done it.
keywords: [challenge, call-to-action, check-in, action, scavenger hunt, gamifier, webapp, adventuriq]
---

# 📢 Call to Action

<img src="/img/retos-iconos/reto-icon-llamada-a-la-accion.png"
     alt="Call to Action Challenge icon"
     className="reto-icon" />

**Call to Action** is a Challenge that asks the Player to do something in the real world — go somewhere, do something, talk to someone — with no automatic validation by the system. The Game Master writes a message in rich HTML (with formatted text, inline images or embedded videos) and the Player simply confirms they have done it by tapping "Continue".

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: scavenger hunts and gymkhanas with physical tasks ("head to the north exit and find a red balloon"), networking challenges at events ("ask someone from another team their name"), safety instructions in industrial training ("put on your helmet and take a photo of yourself") and any activity where the action cannot be checked digitally.

## How it works

The Game Master creates a Call to Action Challenge inside a Mission. They write the message the Player will see using a rich HTML editor — it can include formatted text, images and embedded videos (iFrames). They set the points the Player receives for confirming the action and can optionally add a header image.

When the Player opens the Challenge, they see the formatted message with all its multimedia content. By tapping "Continue", they confirm they have done the action, receive the points and move on to the next Challenge. There is no validation — the system trusts that the Player has done what was asked.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Call to Action Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. In the type selector, they choose the **Call to Action** card. The edit form opens with the mechanic specific to this type.

### Form fields

Like any Challenge, Call to Action shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Points if check-in is completed** | Points the Player receives when they open the Challenge and confirm the action by tapping "Continue". |
| **Header image** | A 1200×640 px image that goes with the action message. |
| **Phrase the player will read when unlocking the Challenge** | Rich HTML text, translatable into the Adventure's active languages. It supports formatting, inline images and iFrames (e.g. YouTube videos). |

![A Call to Action Challenge — the Challenge settings section with the points and the header image, and below it the Mechanic translations section with the HTML editor for the message](/img/gamifier-reto-llamada-a-la-accion-edicion.png)

:::note Where to translate the message
The message the Player will read is in the **Mechanic translations** section (the **Mechanic texts** entry in the side index). To add a language, click **New Translation** in that section's header and save with **Save changes**. See [The Challenge page](./index.md#the-challenge-page).
:::

### Rich HTML editor

The action message is edited with a full WYSIWYG editor that includes text formatting (bold, italic, underline, strikethrough), lists, alignment, fonts, sizes, colors and the insertion of images and tables. It also lets you edit the **HTML source code** directly to embed video iFrames or other embedded content.

:::tip 👑 For the Game Master
Make the most of the HTML editor to create visually rich instructions. You can embed a YouTube video explaining the action, add a reference image of what the Player has to look for, or format the text with colors and sizes to highlight what matters.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see the action message rendered with all its HTML formatting: rich text, inline images and embedded videos, if any. The **"Continue"** button sits at the bottom.

![Mobile view of the Call to Action Challenge — HTML message with formatted text, an embedded video and the Continue button](/img/webapp-reto-llamada-a-la-accion-mobile.png)

### Game flow

The Player reads the proposed action and carries it out in the real world (or not — there is no validation). When they tap **"Continue"**, the system records the check-in, awards the configured points and moves on to the next Challenge in the Mission.

If the Challenge has a **Map** set up with a geolocation or QR lock, the Player has to be at the right location or scan the code before they can access the action — this adds a layer of indirect verification.

## When to use this Challenge 💡

Call to Action is ideal in these scenarios: scavenger hunts and gymkhanas with physical tasks that cannot be validated digitally, step-by-step instructions where the Player needs to read multimedia content before continuing, and checkpoints along a route where it is enough for the Player to confirm they have arrived.

When it is **not** the best choice: if you need the Player to prove they have done something with a photo, use **[Upload Photo](./subir-foto.md)**; if you want them to write an answer, use **[Open Response](./respuesta-libre.md)**; if you need to check knowledge, use **[Question / Answer](./pregunta-respuesta.md)**.

:::tip 💡 Design tip
Combine this Challenge with a **geolocation lock** or a **QR lock** in the Challenge's Map section to add indirect verification: the Player can only confirm the action if they are in the right place or have scanned the code. This turns a simple confirmation into real proof of presence.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- An action with photo evidence: [Upload Photo](./subir-foto.md).
- An open answer from the Player: [Open Response](./respuesta-libre.md).
- Assessment with multiple-choice options: [Question / Answer](./pregunta-respuesta.md).
