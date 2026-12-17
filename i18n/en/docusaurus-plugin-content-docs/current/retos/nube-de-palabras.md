---
sidebar_position: 10
title: ☁️ Word Cloud
description: A collaborative Challenge where each Player contributes a word and they are all combined into a visual cloud in real time. Ideal for warm-ups, group polls and gathering impressions.
keywords: [challenge, word-cloud, mentimeter, real-time, collaborative, gamifier, webapp, adventuriq]
---

# ☁️ Word Cloud

<img src="/img/retos-iconos/reto-icon-nube-de-palabras.png"
     alt="Word Cloud Challenge icon"
     className="reto-icon" />

The **Word Cloud** is a collaborative Challenge type where each Player answers a question with **a single word**. All the words from all the Players are automatically combined into a visual cloud: the most repeated ones appear bigger and in stronger colors.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: warm-ups at events asking for one word that describes how participants are feeling as they arrive, gathering impressions after a training session, open polls with instant visualization and team-building activities to identify the team's shared values.

## How it works

The Game Master creates a Word Cloud Challenge inside a Mission and writes the question the Players will see. Optionally, they turn on the **"Enable Word Cloud in logbook"** toggle in the Adventure Options so that Players can see the combined cloud from their Logbook.

When the Player opens the Challenge, they type **a single word** (no spaces, up to 30 characters) and send it. Their word is automatically added to those of the other participants.

If the Game Master has turned on the visualization, the Player can open the **Word Cloud** tab in their Logbook at any time to see the cloud in real time, with the most repeated words highlighted by size and color.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Word Cloud Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. The Challenge type selector shows all the available types — choose the **Word Cloud** card (cloud icon, last position).

![Challenge type selector — the "Word Cloud" card is highlighted in the bottom right corner](/img/gamifier-reto-seleccion-tipo-nube-palabras.png)

### Form fields

Like any Challenge, the Word Cloud shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Question** | The text the Player sees when opening the Challenge. It supports rich HTML and can be translated into each of the Adventure's languages. |
| **Header image** | An image shown alongside the question. One per language. |
| **Points** | Points awarded to the Player for answering. |

When you create the Challenge, the mechanic already comes with a **sample translation** in the Adventure's default language, ready to edit.

![A Word Cloud Challenge page — the Challenge settings section with the scoring and the header image, and below it the Mechanic translations section with the question](/img/gamifier-reto-nube-palabras-edicion.png)

:::note Where to translate the question for each language
On the Challenge page, the question for each language is in the **Mechanic translations** section (the **Mechanic texts** entry in the side index), separate from the scoring and options. To add a language, click **New Translation** in that section's header and save with **Save changes**. See [The Challenge page](./index.md#the-challenge-page).
:::

### Turning on the visualization in the Player's Logbook

By default, Players can only answer the Challenge and **do not see the combined cloud**. To make the tab appear in their Logbook:

1. Go back to the Adventure.
2. In the **Adventure Options** block, turn on the **Enable Word Cloud in logbook** toggle.
3. Save.

![Adventure Options — the 9 available toggles, with "Enable Word Cloud in logbook" visible and turned on in the bottom right corner](/img/gamifier-aventura-toggle-nube-palabras.png)

From then on, Players will see the **Word Cloud** tile in their Logbook, from which they can open the clouds of all the Challenges of this type in the Adventure.

:::info Two conditions
The **Word Cloud** tab only appears in the Player's Logbook if **two conditions are met at the same time**: the Game Master has turned on the "Enable Word Cloud in logbook" toggle in the Adventure Options **and** the Adventure has at least one Word Cloud Challenge. If the toggle is on but there are no Challenges of this type, the tab does not appear.
:::

## The Player's experience 🎮

### Answering the Challenge

When the Player opens the Challenge from the Mission, they see the header image and the question. Below it is a text field in which to type **a single word**.

![Word Cloud Challenge screen — header image, the question "Write how you feel playing this Adventure", text field and the Continue button](/img/webapp-reto-nube-palabras-respuesta.png)

Field restrictions: up to 30 characters, no spaces (if the Player tries to type a space, it is ignored automatically) and one word per entry.

When they tap **Continue**, the word is sent and added to those of the other participants.

### Viewing the word cloud

If the Game Master has turned on the visualization, the Player can open the cloud from their Logbook:

1. From the Adventure, tap **Logbook** in the bottom bar.
2. Tap the **Word Cloud** tile (cloud icon).
3. The list of the Adventure's Word Cloud Challenges is shown.

![List of Word Cloud Challenges in the Logbook — "WORD CLOUD" header with one Challenge available](/img/webapp-bitacora-nube-palabras-lista.png)

4. Tap the Challenge whose cloud you want to see.

![Generated word cloud — the most repeated words, such as "incredible", "happy" or "exciting", appear larger and in stronger colors, with the "126 participants" counter in the header](/img/webapp-bitacora-nube-palabras-visual.png)

The cloud has these visual properties: **font size** proportional to how often each word appears (from 14 to 72 px), **eight different colors** by frequency (from light gray for the least repeated to bright red for the most popular), **font weight** that increases with frequency and a **participant counter** in the header.

The cloud **refreshes automatically every 8 seconds**. There may be a short delay between a word being sent and it appearing in the other participants' cloud.

## When to use this Challenge 💡

The Word Cloud shines in these scenarios: gathering group impressions live (at the start or end of a training session, asking for one word that sums up the feeling), inclusive warm-ups where everyone can take part without the pressure of a "right answer", and visualizing consensus or diversity (a cloud with concentrated words shows agreement, a scattered cloud shows variety).

When it is **not** the best choice: if you need long or reasoned answers, use **Open Response**; if you need to check knowledge with a correct answer, use **Question / Answer** or **Exact Answer**; if you want individual competition with points for speed, use **Linked Questions**.

:::tip 💡 Design tip
An open question such as *"In one word, what are you taking away from today?"* works better than a bare *"Write a word"*. The more evocative the question, the richer the resulting cloud.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- How the Player navigates the Logbook and opens the Word Cloud tab in [The Player's Logbook](../aventuras/bitacora.md).
