---
sidebar_position: 1
title: 🧭 Adventure builder
description: The AdventuriQ assistant that guides you step by step to complete your Adventure — images, Missions, Challenges of any type and maps — and the "Next steps" card that tells you what is missing.
keywords: [adventure, builder, assistant, step by step, next steps, test as a player, sample image, maps, challenges, gamifier, adventuriq]
---

# 🧭 Adventure builder

The **Adventure builder** is an assistant that guides you until the Adventure is complete and ready to test: first its images and description, then each Mission and, inside it, each Challenge. You can stop whenever you want and carry on another day.

:::info 👑 🛠️ Who can do this
The **Game Master**, when creating the Adventure or later. The **Game Designer**, in the Adventures assigned to them.
:::

## 🚪 Opening the builder

- **When you create the Adventure**: in the last step, choose **"With the assistant, step by step"** and say how many Missions it will have (see [Creating an Adventure](./crear-aventura.md#como-construirla)).
- **When you start from a template**: it opens on its own, with every step completed, so you can change whatever you like (see [Start from a template](./crear-aventura.md#plantillas)).
- **In an Adventure you already have**: open its page and, on the [Next steps](#siguientes-pasos) card, click **"Carry on building with the assistant"**.

The builder works on the Adventure itself: what you save here appears on the usual pages, and what you change on those pages shows up here.

## 🗺️ Getting around it

On the left you have the progress bar (**"Step X of N"**) and the **"Route"** index, with what is done and what is missing.

| Button | What it does |
|---|---|
| **Next** | Saves the step and moves to the next one. |
| **Back** | Goes back to the previous step. |
| **Skip for now** | Moves on without filling in the step. It stays pending. |
| **Save and exit** | Saves and closes the builder. When you come back, you carry on where you left off. |

## 1️⃣ Your Adventure

Choose the **list image** (725 × 490 px) and the **header image** (1200 × 640 px), and write the **description**: it is the first thing Players see. If you like, add a video and an audio track.

![The Your Adventure step in the builder: header with the maps notice, the Route index and the two images labelled as Sample](/img/gamifier-constructor-tu-aventura.png)

- **Upload them** from your computer or choose them from the [Media Library](../gamifier/biblioteca-de-medios.md).
- Descriptions are written in a formatted text editor: bold, italics, lists, links and emojis.

:::note The "Sample" label
A new Adventure comes with sample images. They are fine for testing, but they count as pending until you add your own.
:::

## 2️⃣ Each Mission

Give it a name, say what the Player has to do and choose its images.

![A Mission step in the builder: name, description with the text editor and images](/img/gamifier-constructor-mision.png)

## 3️⃣ The Mission's Challenges

Use **−** and **+** to say how many Challenges of each type you want. At first you see the most common ones; click **"Show more Challenge types"** to add Question / Answer with audio or video, Exact Answer, Word Cloud, Fortune Wheel and Augmented Reality.

![The Mission Challenges step: each Challenge type with a counter to say how many to add](/img/gamifier-constructor-retos-de-la-mision.png)

![The additional Challenge types expanded, with one Fortune Wheel added](/img/gamifier-constructor-mas-tipos-de-reto.png)

Then, under **"How do you want to fill them in?"**, choose:

- **One by one, now**: the builder opens one step per Challenge.
- **With sample texts**: they are created all at once and you write them later. Until then they carry the **"Missing content"** label.

## 4️⃣ Each Challenge

Each Challenge has its own screen, with the essentials for its type: the **name**, the **introduction** (what the Player reads before playing), the images, the points and the mechanic. In a Question / Answer, for example, you write the question and 2 to 6 answers, and mark the correct one.

![Answers of a Question / Answer Challenge in the builder, with the correct one marked](/img/gamifier-constructor-reto-respuestas.png)

![Slices of a Fortune Wheel in the builder, each with its text and points](/img/gamifier-constructor-reto-ruleta.png)

Everything else (the color and icon of each Wheel slice, points per answer, attempts…) is adjusted on the Challenge's page: click **"Open its page"**.

### The question image {#imagen-de-la-pregunta}

The Player sees an image while answering. With **"Use the same header image on the question screen"** turned on (the default), it is the Challenge's header. If you turn it off, you choose another one under **"Question image"**.

![The Use the same header image switch turned off and the Question image field below it](/img/gamifier-constructor-imagen-pregunta.png)

In Call to Action it is called "Instruction image"; in the Fortune Wheel, "Wheel image"; and in Linked Questions you can set one per question. **Upload Photo** always uses the header.

## 📍 With or without maps {#mapas}

The builder's header tells you whether the Adventure uses maps and lets you change it with **"Turn maps on"** or **"Turn maps off"**.

![Builder header with This Adventure does not use maps and the Turn maps on button](/img/gamifier-constructor-activar-mapas.png)

- **When you turn them on**, each Challenge asks **"Where is this Challenge played?"** and, after each Mission's Challenges, the **"Mission map"** step appears so you can place them all at once. It is optional: you can leave it for later. See [Challenge location](../retos/ubicacion-del-reto.md).
- **When you turn them off**, those steps disappear, but nothing is deleted: the Challenges already on the map stay there.

## 🏁 Ready to test!

The last step tells you whether anything is still to be completed and lets you open the Adventure as a Player will see it.

![Final step of the builder: Your Adventure is ready to test!, what is still to complete and the Test as a Player and Go to the Adventure buttons](/img/gamifier-constructor-lista-para-probar.png)

:::tip Testing it doesn't use Tokens
**"Test as a Player"** opens the Adventure in the Webapp with your own account, even while it is a **Draft**. If you are its Game Master or its Game Designer, it doesn't use Tokens. If the Webapp doesn't have your session open, it asks you to [log in with your account](./jugar-sin-registro.md#probar-en-borrador).
:::

When you are happy with the result, [check it](./comprobar-aventura.md) and [publish it](./publicar-aventura.md).

## ✅ The "Next steps" card {#siguientes-pasos}

At the top of the Adventure page, the **"Next steps"** card tells you what is missing and gives you a button for each thing: creating Missions, adding Challenges to them, writing their content, adding the images, reviewing the dates, testing it and publishing it.

![Next steps card expanded: completed steps in green and pending ones with their button](/img/gamifier-siguientes-pasos-basico.png)

In [basic mode](../gamifier/modo-basico-y-experto.md) it is expanded while anything is pending. In **expert mode** it takes up a single line: click it to expand or collapse it.

![Next steps card collapsed in expert mode: 2 steps left, Add the images and Publish the Adventure](/img/gamifier-siguientes-pasos-plegada.png)

If you see **"Add every Challenge to a Mission"**, there are Challenges that aren't in any Mission and Players won't see them. Click **"See Challenges"**, open them and choose their Mission, or delete them if you don't need them.

![Next steps card with the Add every Challenge to a Mission step and the See Challenges button](/img/gamifier-siguientes-pasos-retos-sueltos.png)

The color tells you at a glance how the Adventure is doing:

| Color | What it means |
|---|---|
| 🟢 **Green**: "All set: the basic steps are done." | Nothing is pending. |
| 🟠 **Amber**: "N steps left" | Something is left to do, but nothing that looks wrong to Players. |
| 🔴 **Red**: "It is published and N steps are missing" | It is **published** and something essential is missing: it has no Missions or Challenges, a Mission is empty or a Challenge still has the sample text. |

![Next steps card in red on a published Adventure with a Mission that has no Challenges](/img/gamifier-siguientes-pasos-publicada-incompleta.png)

The card only sums up the basics. For a thorough review, use **"Check Adventure"**, which is on the same card.

## 📚 Keep learning

- Reviewing everything before publishing: [Check Adventure](./comprobar-aventura.md).
- The Challenge types, one by one: [Challenges — the 11 available types](../retos/index.md).
- Placing the Challenges on the map: [Challenge location](../retos/ubicacion-del-reto.md).
