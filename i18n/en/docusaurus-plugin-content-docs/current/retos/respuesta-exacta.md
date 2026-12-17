---
sidebar_position: 9
title: ✏️ Exact Answer
description: A Challenge where the Player must type the exact word or phrase the Game Master has set. It allows retries with bonus tiers that decrease with each attempt.
keywords: [challenge, exact-answer, validation, text, retries, bonus, tiers, gamifier, webapp, adventuriq]
---

# ✏️ Exact Answer

<img src="/img/retos-iconos/reto-icon-respuesta-exacta.png"
     alt="Exact Answer Challenge icon"
     className="reto-icon" />

**Exact Answer** is a Challenge type in which the Player must type exactly the right word or phrase in a text field. The Game Master defines the valid answer, the number of retries allowed and a system of **bonus tiers** that lowers the score with each failed attempt.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: secret codes the Player has to find in a physical location, passwords hidden in earlier clues, keywords at the end of a training path and specific answers to riddles where only the exact solution counts.

## How it works

The Game Master creates an Exact Answer Challenge inside a Mission and writes the word or phrase the Player has to get right, in each of the Adventure's languages. They set how many retries are allowed and what percentage of the score is earned on each attempt using a table of **bonus tiers** (for example: 100 % on the first attempt, 80 % on the second, 50 % on the third).

When the Player opens the Challenge, they see the question and a text field with the keyboard already open. The bonus tiers appear below the field, with the one for the current attempt highlighted. If they get it right, they receive the score of the active tier and move on. If they get it wrong, the field shakes, a temporary error message appears and the focus automatically returns to the field so they can try again. If they use up all their retries without getting it right, a miss is recorded and they continue without points.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create an Exact Answer Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. The Challenge type selector shows all the available types — choose the **Exact Answer** card.

![Challenge type selector — the "Exact Answer" card is highlighted](/img/gamifier-reto-seleccion-tipo-respuesta-exacta.png)

### Form fields

Like any Challenge, Exact Answer shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Correct answer** | The exact word or phrase the Player must type to get it right. It is set for each of the Adventure's languages. |
| **Question** | The text the Player sees when opening the Challenge. It supports rich HTML and can be translated into each language. |
| **Header image** | An image shown alongside the question. One per language. |
| **Number of retries** | Number of extra attempts after the first one (2 by default → up to 3 attempts in total). |
| **Scoring Tiers by Attempt** | A dynamic table with the score percentage for each attempt. |

When you create the Challenge, the mechanic already comes with a **sample translation** in the Adventure's default language and the default tiers (100, 80, 50), ready for you to customize.

![An Exact Answer Challenge page — the Challenge settings section with points, retries, scoring tiers by attempt and the mechanic options](/img/gamifier-reto-respuesta-exacta-edicion.png)

:::note Where to translate the question and the correct answer for each language
On the Challenge page, the question and the correct answer for each language are in the **Mechanic translations** section (the **Mechanic texts** entry in the side index), separate from the scoring and options. To add a language, click **New Translation** in that section's header and save with **Save changes**. See [The Challenge page](./index.md#the-challenge-page).
:::

### Bonus tiers per attempt

The bonus tiers determine what percentage of the maximum reward the Player earns depending on which attempt they get it right on. The table is dynamic: the Game Master can add or remove rows with the **+** and **–** buttons.

![Bonus tier table with three rows — 100 %, 80 % and 50 % — and buttons to add or remove tiers](/img/gamifier-reto-respuesta-exacta-tramos.png)

The points are calculated as: **maximum reward × current tier percentage ÷ 100**. If the first tier is 100 %, a correct first answer gives the full reward.

:::tip 👑 For the Game Master
If you set a single tier with a value of **0 %**, the tiers section is hidden completely in the Webapp. This is useful when you want the Player to validate an answer without seeing percentages or any penalty per attempt.
:::

### How validation works

The answer is compared **exactly, with minimal tolerance**: upper/lower case and leading and trailing spaces are ignored, but **accents and spelling mistakes are not**. It is important for the Game Master to choose short, unambiguous answers — a very specific word or phrase — to avoid unnecessary frustration.

### Feedback options

The Exact Answer Challenge shares two feedback options with Question / Answer Challenges:

- **Show Correct / Incorrect**: controls whether the full-screen notice tells the Player if they got it right or wrong.
- **Show the correct answer if failed**: if it is on, when the Player uses up their attempts without getting it right, the correct answer is shown both in the miss notice and on the points and progress screen that follows.

:::warning Accents and spelling
If the correct answer is *"café"*, a Player who types *"cafe"* **will not get it right**. Plan answers that do not depend on special characters, or state the expected format in the question.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see a layout that adapts to their device: on **mobile**, the header image is at the top with the dark question panel below it; on **desktop**, the image is on the left and the panel on the right. The panel uses a dynamic gradient based on the Adventure's brand colors.

![Mobile view of the Exact Answer Challenge — header image, question, text field, Check button and bonus tiers (100%, 80%, 50%)](/img/webapp-reto-respuesta-exacta-pantalla.png)

![Desktop view of the Exact Answer Challenge — image on the left and the dark panel with the question and text field on the right](/img/webapp-reto-respuesta-exacta-desktop.png)

Below the text field, the Player sees the **bonus tiers** as tags showing the percentage for each attempt. The tier for the current attempt is highlighted. If there are many tiers, they wrap onto the next line automatically so they do not run off the screen.

The text field has **autofocus**: when the Challenge opens, the keyboard appears automatically so the Player can start typing without touching the screen.

### Answer flow

The Player types their answer and taps **Send**. A large, highly visible **full-screen notice** then appears and stays on screen until the Player decides to continue:

**If they get it right**: the notice shows a green success message with the score earned (reward × current tier percentage) and a **"Continue"** button that leads to the points and progress screen.

![Success feedback — full-screen green message with the score earned according to the bonus tier reached](/img/webapp-reto-respuesta-exacta-acierto.png)

**If they get it wrong and have attempts left**: the notice shows a red error message, says how many attempts are left and offers a **"Retry"** button that takes them back to the text field to try again. The bonus tier moves on to the next one, lowering the score available.

![Miss with retries left — full-screen red message with the Retry button and the next tier highlighted](/img/webapp-reto-respuesta-exacta-fallo.png)

**If they get it wrong and have used up all their attempts**: the notice shows a final miss message. If the Game Master turned on **"Show the correct answer if failed"**, the Player sees what the correct answer was both in this notice and on the points and progress screen that follows. The **"Continue"** button moves on to the next Challenge.

:::note Persistent notice
The success or miss notice **does not disappear automatically** — the Player has to tap the button to move on. This makes sure they have time to read the result without pressure.
:::

## When to use this Challenge 💡

Exact Answer shines in these scenarios: secret codes or passwords the Player finds in the physical surroundings (a poster, a QR code, a hidden clue), checking specific knowledge where only one answer is possible (a date, a proper name, a technical term) and riddles or puzzles whose solution is a specific word.

When it is **not** the best choice: if the answer allows variations or synonyms, use **Open Response** (reviewed manually); if you want to offer options to choose from, use **Question / Answer**; if you need a sequence of questions with a speed bonus, use **Linked Questions**.

:::tip 💡 Design tip
Choose short answers with no tricky accents or ambiguity. *"Rome"* works better than *"the city of Rome"*. If the answer has special characters, hint at them in the question: *"Type the name of the city (one word, no articles)"*.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- A similar mechanic with no automatic validation: [Open Response](./respuesta-libre.md).
- Validation with predefined options: [Question / Answer](./pregunta-respuesta.md).
