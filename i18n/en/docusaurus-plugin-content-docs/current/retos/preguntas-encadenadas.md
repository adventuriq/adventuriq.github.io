---
sidebar_position: 2
title: ⛓️ Linked Questions
description: A Challenge that chains several Question / Answer items in a sequence, with extra points for speed and the option to randomize the order and the selection of questions.
keywords: [challenge, linked-questions, trivia, quiz, speed, chain, gamifier, webapp, adventuriq]
---

# ⛓️ Linked Questions

<img src="/img/retos-iconos/reto-icon-preguntas-encadenadas.png"
     alt="Linked Questions Challenge icon"
     className="reto-icon" />

**Linked Questions** is a Challenge that groups several Question / Answer Challenges into one continuous sequence, served to the Player one after another with no feedback in between. It is the only Challenge type that can award **extra points for speed**: the faster the Player answers, the bigger the bonus. When the sequence ends, a combined result is shown.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: competitive scavenger hunts where speed matters as much as knowledge, against-the-clock quizzes in corporate training and team trivia where you want to add time pressure to raise the excitement.

## How it works

The Game Master creates a Linked Questions Challenge inside a Mission and links one or more existing Question / Answer Challenges from the Adventure. They set the percentage of extra points for speed, how many questions to show out of the total available and whether the order is fixed or random.

When the Player opens the Challenge, the linked questions are presented one at a time in sequence. The Player answers each question and goes straight on to the next. Once they have answered them all, the total score is calculated — the base points for each question plus the speed bonus — and the combined result is shown.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Linked Questions Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. In the type selector, they choose the **Linked Questions** card. The edit form opens with the mechanic specific to this type.

### Form fields

Like any Challenge, Linked Questions shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Percentage of extra points awarded (only if correct)** | A 0 to 100 % slider that sets the speed bonus. The percentage is applied to the base points of each correctly answered question, depending on how long the Player takes to answer. If they answer instantly, they get 100 % of the bonus; if they take a long time, the bonus tends towards zero. |
| **Questions to display** | The number of questions the Player will see. If the value is 0, ALL the linked questions are shown. If it is N > 0, N questions are picked at random from the total available. |
| **Question order** | Toggle that controls whether the questions are shown in the assigned order or in a random order for each player. |

![Edit form of a Linked Questions Challenge — percentage slider, questions to display and linked Challenges](/img/gamifier-reto-preguntas-encadenadas-edicion.png)

### Related Challenges

Below the settings is the **Related Challenges** section, where the Game Master links the Question / Answer Challenges that will make up the chain. Only Q/A Challenges can be linked — no other types are accepted.

From each linked Challenge, **only the mechanic** is used (question, answers, points). The header, title and description of the individual Q/A Challenge are not shown to the Player during the linked sequence.

You can add as many Q/A Challenges as you like, reorder them or unlink them one by one.

### The questions' images {#imagenes}

You don't need to add an image to every question. When you link a Q/A Challenge that has no **list image** or **header image**, it takes the one from the Linked Questions Challenge.

- **If the question has its own image**, it keeps it.
- **If you change the Linked Questions Challenge's image** and save, the questions that were using the previous one switch to the new one.

:::warning Rewards in linked Challenges
There is no point in setting up Rewards in the Q/A Challenges you are going to use inside Linked Questions, because the Player will not play them individually. Rewards should be set up at the level of the Linked Questions Challenge or of the Mission.
:::

:::tip 👑 For the Game Master
Use the **"Questions to display"** field with a value lower than the total number of linked questions so that each Player gets a different subset. For example, if you link 10 questions and set "Questions to display: 5", each Player will answer 5 random questions — this makes it harder for teammates to copy from each other.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, the linked questions are presented one at a time. Each question shows its text and the answer options in the same visual style as a standard Question / Answer Challenge — colored buttons with geometric icons. A progress counter (e.g. "1 / 3") shows which question the Player is on.

![Mobile view of the Linked Questions Challenge — a question with colored options, header image and progress counter](/img/webapp-reto-preguntas-encadenadas-mobile.png)

### Game flow

The Player answers each question and goes straight on to the next without seeing whether they got it right or wrong (there is no feedback in between). The pace is continuous, which creates a feeling of speed and pressure.

Once all the questions in the sequence are answered, the combined result is calculated: the base points earned for right and wrong answers, plus the speed bonus if the Game Master has set one. The Player sees their total score and moves on to the next Challenge in the Mission.

## When to use this Challenge 💡

Linked Questions shines in these scenarios: competitive scavenger hunts where you want to reward not only knowledge but also speed, quick review sessions that chain many questions to cover a broad syllabus, and team-building activities where time pressure adds to the fun.

When it is **not** the best choice: if you need the Player to get feedback after each question, use individual **[Question / Answer](./pregunta-respuesta.md)** Challenges; if the assessment is not multiple choice, use **[Open Response](./respuesta-libre.md)** or **[Exact Answer](./respuesta-exacta.md)**.

:::tip 💡 Design tip
Set the bonus slider to 50 % as a starting point. A percentage that is too high (100 %) can make speed count for more than knowledge; one that is too low (10 %) makes the bonus irrelevant. Adjust it to how competitive you want the activity to be.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- The base mechanic that gets chained: [Question / Answer](./pregunta-respuesta.md).
- Assessment with typed text: [Exact Answer](./respuesta-exacta.md).
