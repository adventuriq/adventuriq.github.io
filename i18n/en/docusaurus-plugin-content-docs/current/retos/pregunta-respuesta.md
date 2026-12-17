---
sidebar_position: 1
title: ❓ Question / Answer
description: The classic trivia Challenge, where the Player picks the right answers from a set of options. The Game Master sets up the questions, options, scoring and behavior.
keywords: [challenge, question-answer, trivia, quiz, options, points, gamifier, webapp, adventuriq]
---

# ❓ Question / Answer

<img src="/img/retos-iconos/reto-icon-pregunta-respuesta.png"
     alt="Question / Answer Challenge icon"
     className="reto-icon" />

**Question / Answer** is the most versatile and widely used Challenge in AdventuriQ. The Game Master asks a question and defines a set of possible answers — one or more of them correct — and the Player picks the one they think is right. It supports a countdown, random order, multiple correct answers and configurable feedback.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: knowledge tests in training sessions, competitive trivia at events, quick assessments during corporate onboarding and group activities where you want to check what people have learned on the spot.

## How it works

The Game Master creates a Question / Answer Challenge inside a Mission. They write the question (with an optional image), add the possible answers, mark which ones are correct and set the behavior: points for a right and a wrong answer, whether the correct answer is shown after a miss, whether all correct answers must be selected and whether the options appear in random order.

When the Player opens the Challenge, they see the question with its header image and the answers as Kahoot-style colored buttons — each with its own geometric icon (triangle, square, circle…). They select their answer, tap "Continue" and get instant feedback if the Game Master has enabled it. Points are awarded automatically based on the result.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Question / Answer Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. In the type selector, they choose the **Question / Answer** card. The edit form opens with the mechanic specific to this type.

### Form fields

Like any Challenge, Question / Answer shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Points if correct** | Points the Player receives for a correct answer. Accepts positive and negative values. |
| **Points if incorrect** | Points the Player receives for a wrong answer. Accepts positive and negative values. |
| **Show the correct answer if failed** | Toggle that shows the Player what the correct answer was after a miss. Useful in educational settings. |
| **Multiple response** | Toggle that requires the Player to select ALL the correct answers for the Challenge to count as correct. |
| **Show answers in random order** | Toggle that shuffles the order of the options in every game session. |
| **Show Correct! or Incorrect! on the feedback screen** | Toggle that controls whether visual feedback is shown after answering. Turning it off is useful in narrative Adventures. |
| **Score each answer independently** | Toggle that scores each individual answer instead of evaluating the set as a whole. |
| **Header image** | A 1200×640 px image shown above the question. It can be different from the Challenge's own header image. |

![A Question / Answer Challenge — the Challenge settings section with the points, the mechanic toggles and the header image](/img/gamifier-reto-pregunta-respuesta-mecanica.png)

### Answers

Below the toggles, the Game Master sets up the possible answers:

**Translations**: each question and its answers are translated into the Adventure's active languages, with a flag tab per language, in the **Mechanic translations** section (the **Mechanic texts** entry in the index). When you add a language with **New Translation**, the answers are copied from the existing language so that all you have to do is translate them.

![The Mechanic translations section with the New Translation button, the language tab, the question and the answers marked as correct or not](/img/gamifier-reto-pregunta-respuesta-traducciones-mecanica.png)

**Question statement**: the text of the question, in rich HTML.

**Answers**: you can add as many as you need. Each answer has an **"Is correct"** toggle and a unique **#id** (handy for making the delivery of rewards depend on the ID of the chosen answer). Each answer can be deleted individually.

:::tip 👑 For the Game Master
Set **"Points if incorrect"** to a low positive value (1, for example) if you want the Player to get participation points even when they miss. This encourages people to join in when you do not want to penalize mistakes.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see the header image at the top (if the Game Master has set one), followed by the question and the answers as **colored buttons** — each with a different geometric icon (triangle, square, circle…), Kahoot-style. The **"Continue"** button sits at the bottom.

![Mobile view of the Question / Answer Challenge — a question with Kahoot-style colored options and the Continue button](/img/webapp-reto-pregunta-respuesta-mobile.png)

### Game flow

The Player selects one or more answers (depending on the setup) and taps **"Continue"**. If the Game Master has turned on the countdown, a visible timer shows the time left — when it runs out, whatever the Player has selected is evaluated automatically.

After answering, if feedback is on, the screen shows **"Correct!"** or **"Incorrect!"** along with the points earned. If "Show the correct answer" is on and the Player got it wrong, the correct option is highlighted.

If the Challenge is part of a Mission sequence, the Player moves on to the next Challenge automatically.

## When to use this Challenge 💡

Question / Answer is the natural choice in these scenarios: training sessions where you want to assess what people have learned with instant feedback, competitive trivia at events where the ranking adds excitement, and onboarding tests that check a new hire has taken in key information.

When it is **not** the best choice: if you need the Player to write their own answer, use **[Open Response](./respuesta-libre.md)** or **[Exact Answer](./respuesta-exacta.md)**; if you want to chain several questions with a speed bonus, use **[Linked Questions](./preguntas-encadenadas.md)**; if the question is posed as an audio or video clip, use **[Q/A with Audio](./pregunta-respuesta-audio.md)** or **[Q/A with Video](./pregunta-respuesta-video.md)**.

:::tip 💡 Design tip
Mix easy questions (to build confidence) with hard ones (to create a challenge). An Adventure where everything is obvious is boring; one where everything is impossible is frustrating. The balance lies in alternating difficulty.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- A variant with a speed bonus: [Linked Questions](./preguntas-encadenadas.md).
- Multimedia variants: [Q/A with Audio](./pregunta-respuesta-audio.md) · [Q/A with Video](./pregunta-respuesta-video.md).
- Validation with typed text: [Exact Answer](./respuesta-exacta.md).
