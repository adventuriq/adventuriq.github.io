---
sidebar_position: 8
title: 🎬 Question / Answer with Video
description: A variant of Question / Answer where the Player watches a video before answering. The Game Master uploads one video file per language and sets up the options just like in a classic Q/A.
keywords: [challenge, question-answer, video, multilingual, player, countdown, gamifier, webapp, adventuriq]
---

# 🎬 Question / Answer with Video

<img src="/img/retos-iconos/reto-icon-pregunta-respuesta-video.png"
     alt="Question / Answer with Video Challenge icon"
     className="reto-icon" />

**Question / Answer with Video** is a variant of the classic Question / Answer Challenge that replaces the header image with a **video player**. The Player watches a video — a training clip, a scene, a demonstration — and answers the question based on what they saw.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: questions about scenes in a training video, analysis of situations recorded in corporate settings, spotting visual details in a clip and team-building activities based on shared audiovisual content.

## How it works

The Game Master creates a Question / Answer with Video Challenge inside a Mission. They set up the question and the answer options exactly as in a classic Question / Answer, but instead of uploading a header image, they upload **one video file for each language** of the Adventure. Optionally, they can turn on a **time-limit countdown** and the **one-time execution** option.

When the Player opens the Challenge, they see the video embedded in the header, with playback and full-screen controls. The question and its options appear below (or on the right, on desktop). The Player can answer while the video is playing or after watching it. If the Game Master turned on the countdown, an animated circular ring shows the time left.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Question / Answer with Video Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. The Challenge type selector shows all the available types — choose the **Question / Answer with Video** card (video camera icon).

![Challenge type selector — the "Question / Answer with Video" card is highlighted with the camera icon](/img/gamifier-reto-seleccion-tipo-pr-video.png)

### Form fields

Like any Challenge, Question / Answer with Video shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Video file** | The video the Player will see in the Challenge header. You upload **one for each language** of the Adventure. Supported formats: MP4, MPEG, AVI, MOV, WebM, MKV, M4V. Recommended: MP4. |
| **Question** | The text the Player will see next to the video. It supports rich HTML and can be translated into each language. |
| **Answer options** | The answers the Player chooses from. You mark which one is correct. Set up exactly as in a classic Question / Answer. |
| **Countdown** | An optional time limit for answering. If it is on, the Player sees an animated circular ring counting down. |
| **One-time execution** | If it is on, the Player can only play this Challenge once. |
| **Points** | Points awarded to the Player for a correct answer. |

When you create the Challenge, the mechanic already comes with a **sample translation** in the Adventure's default language, ready for you to customize.

![A Question / Answer with Video Challenge — the Challenge settings section with the scoring and the mechanic options](/img/gamifier-reto-pr-video-edicion.png)

:::note Where to translate each language's video, question and answers
In the Challenge page, each language's video, question and answers are in the **Mechanic translations** section (the **Mechanic texts** entry in the side index), separate from the scoring and the options. To add a language, click **New Translation** in that section's header and save with **Save changes**. See [The Challenge page](./index.md#the-challenge-page).
:::

### Video per language

The video is managed in each language's tab of the **Mechanic translations** section, together with the question and the options. The Game Master can:

- **Upload** a video file by dragging it in or selecting it from the file browser. Wait for the upload to finish before saving.
- **Preview** the video right in the editor with a built-in player.
- **Replace** the video for one language without affecting the other languages.
- **Delete** the video for a specific language by clicking the delete button.

![Video upload area per language — preview player with the uploaded video and the language selector visible](/img/gamifier-reto-pr-video-preview.png)

:::tip 👑 For the Game Master
Use **MP4** whenever you can — it is the format with the best compatibility across all devices. Videos take up your organization's storage space, so keep the resolution in check: 720p is usually enough for mobile.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see a layout that adapts to their device. On **mobile**, the video takes up the top of the screen (about a third of it) and the panel with the question and the options appears below, with scrolling. On **desktop**, the video sits on the left and the panel on the right.

![Mobile view of the Question / Answer with Video Challenge — video at the top, with the question and answer options below](/img/webapp-reto-pr-video-mobile.png)

The video player offers standard controls: **play/pause**, a **progress bar** and **full screen**. The Player can watch the whole video before answering or start answering while it plays.

If the Game Master turned on the time-limit countdown, an **animated circular ring** shows the time left. This countdown replaces the old plain-text one and also applies to other Challenges in the Question / Answer family.

### Answer flow

The Player watches the video and selects one of the answer options. When they tap **Continue**, the answer is evaluated.

**If they get it right**: the screen shows green feedback with the points earned and moves on to the next Challenge.

**If they get it wrong**: the usual wrong-answer feedback appears and the Player continues to the next Challenge without earning points.

If the countdown reaches zero before the Player answers, it is automatically recorded as a wrong answer.

The answer mechanic is identical to a classic Question / Answer — the difference lies in the stimulus (video instead of an image), not in the evaluation flow.

:::warning One-time execution
If the Game Master turned on the one-time execution option, the Player gets **only one chance** to play this Challenge. If they get it wrong or run out of time, they cannot try again.
:::

## When to use this Challenge 💡

Question / Answer with Video shines in these scenarios: questions about the content of a training or corporate video, analysis of recorded scenes or situations, and activities where moving images provide context that a still image cannot.

When it is **not** the best choice: if the clue is audio only (a song, a sound), use **[Question / Answer with Audio](./pregunta-respuesta-audio.md)**; if you do not need multimedia and just want an image with options, use the classic **Question / Answer**; if you need the Player to type an exact answer, use **[Exact Answer](./respuesta-exacta.md)**.

:::tip 💡 Design tip
Short videos (30-90 seconds) keep the Player's attention. If the video is long, phrase the question so the Player knows what to look for before pressing play: *"Watch the video and count how many times the logo appears"*.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- The audio variant: [Question / Answer with Audio](./pregunta-respuesta-audio.md).
- The base mechanic without multimedia: Question / Answer.
