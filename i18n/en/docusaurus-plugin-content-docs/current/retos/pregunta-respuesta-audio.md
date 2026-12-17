---
sidebar_position: 7
title: 🎤 Question / Answer with Audio
description: A variant of Question / Answer where the Player listens to an audio track before answering. The Game Master uploads one audio file per language and sets up the options just like in a classic Q/A.
keywords: [challenge, question-answer, audio, multilingual, player, gamifier, webapp, adventuriq]
---

# 🎤 Question / Answer with Audio

<img src="/img/retos-iconos/reto-icon-pregunta-respuesta-audio.png"
     alt="Question / Answer with Audio Challenge icon"
     className="reto-icon" />

**Question / Answer with Audio** is a variant of the classic Question / Answer Challenge that replaces the header image with an **audio player**. The Player listens to a sound clip — a snippet of a song, a recording, a sound effect — and answers the question based on what they heard.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: identifying a song or an instrument from a snippet, recognizing a language or dialect, answering questions about a podcast or a recorded interview, and orienteering activities where the Player follows sound clues from their surroundings.

## How it works

The Game Master creates a Question / Answer with Audio Challenge inside a Mission. They set up the question and the answer options exactly as in a classic Question / Answer, but instead of uploading a header image, they upload **one audio file for each language** of the Adventure. The Player automatically hears the track in their own language.

When the Player opens the Challenge, they see a large Spotify-style player in the header — a round play button, an animated equalizer and a progress bar. The question and its options appear below. The Player can play, pause and resume the audio as many times as they like before answering. If the Game Master did not upload audio for the Player's language, an "Audio not available" message appears and the Challenge is played with just the text and the options.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Question / Answer with Audio Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. The Challenge type selector shows all the available types — choose the **Question / Answer with Audio** card (headphones icon).

![Challenge type selector — the "Question / Answer with Audio" card is highlighted with the headphones icon](/img/gamifier-reto-seleccion-tipo-pr-audio.png)

### Form fields

Like any Challenge, Question / Answer with Audio shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Audio file** | The sound clip the Player will hear in the Challenge header. You upload **one for each language** of the Adventure. Recommended format: MP3. |
| **Question** | The text the Player will see below the player. It supports rich HTML and can be translated into each language. |
| **Answer options** | The answers the Player chooses from. You mark which one is correct. Set up exactly as in a classic Question / Answer. |
| **Points** | Points awarded to the Player for a correct answer. |

When you create the Challenge, the mechanic already comes with a **sample translation** in the Adventure's default language, ready for you to customize.

![A Question / Answer with Audio Challenge — the Challenge settings section with the scoring and the mechanic options](/img/gamifier-reto-pr-audio-edicion.png)

:::note Where to translate each language's audio, question and answers
In the Challenge page, each language's audio, question and answers are in the **Mechanic translations** section (the **Mechanic texts** entry in the side index), separate from the scoring and the options. To add a language, click **New Translation** in that section's header and save with **Save changes**. See [The Challenge page](./index.md#the-challenge-page).
:::

### Audio per language

The audio is managed in each language's tab of the **Mechanic translations** section, together with the question and the options. The Game Master can:

- **Upload** an audio file by dragging it in or selecting it from the file browser.
- **Preview** the track right in the editor before saving.
- **Replace** the audio for one language without affecting the other languages.
- **Delete** the audio for a specific language by clicking the delete button.

![Preview of the uploaded audio in the editor — built-in player with the play controls and the file's duration](/img/gamifier-reto-pr-audio-preview.png)

:::tip 👑 For the Game Master
Upload clips of **20 to 60 seconds**. Longer tracks drag the Challenge out and can frustrate the Player. If you use snippets of commercial songs, make sure you have the rights to share them in your Adventure.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see a layout that adapts to their device. On **mobile**, the audio player fills the header and the panel with the question and the options appears below. On **desktop**, the player sits on the left and the panel on the right.

![Mobile view of the Question / Answer with Audio Challenge — audio player in the header with play button, equalizer and progress bar, with the question and answer options below](/img/webapp-reto-pr-audio-mobile.png)

The player has a Spotify-style look: a **large round play button** in the center, an **equalizer** showing the audio waveform and a **progress bar** with the elapsed time and the total duration. When the Player taps play, the audio starts and the button shows a pulsing halo that visually reinforces playback.

The Player can **pause and resume** as many times as they like before selecting an answer.

### Answer flow

The Player listens to the audio track and selects one of the answer options. When they tap **Continue**, the answer is evaluated.

**If they get it right**: the screen shows green feedback with the points earned and moves on to the next Challenge.

**If they get it wrong**: the usual wrong-answer feedback appears and the Player continues to the next Challenge without earning points.

The answer mechanic is identical to a classic Question / Answer — the difference lies in the stimulus (audio instead of an image), not in the evaluation flow.

:::info Audio not available
If the Game Master did not upload audio for the Player's language, the header shows an **"Audio not available"** message instead of the player. The Challenge can still be played: the Player sees the question and the options and can answer as usual, just without the sound clip.
:::

## When to use this Challenge 💡

Question / Answer with Audio shines in these scenarios: identifying songs, artists or instruments from a snippet, language or dialect recognition activities, and questions based on interviews, podcasts or field recordings.

When it is **not** the best choice: if the clue is a video, use **Question / Answer with Video**; if you do not need audio and just want an image with options, use the classic **Question / Answer**; if you need the Player to type an exact answer, use **Exact Answer**.

:::tip 💡 Design tip
Choose short, recognizable audio snippets. A 10-second intro of a song works better than the full 3 minutes. If the clip is hard, leave a hint in the question: *"Listen to the snippet and identify the main instrument"*.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- The video variant: [Question / Answer with Video](./pregunta-respuesta-video.md).
- The base mechanic without audio or video: Question / Answer.
