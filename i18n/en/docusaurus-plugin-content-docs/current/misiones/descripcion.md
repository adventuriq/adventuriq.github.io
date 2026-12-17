---
sidebar_position: 4
title: 📝 Description
description: A Mission's multilingual descriptive texts in AdventuriQ — title, description in rich HTML, audio description and YouTube video.
keywords: [mission, description, translation, language, HTML, audio, video, youtube, gamifier, adventuriq]
---

# 📝 Description

The **Translations** section of the Mission form is where the Game Master writes the descriptive texts the Player will see. Each language active in the Adventure has its own tab with separate fields for title, description, audio and video.

## Fields per language 👑

The Translations section shows one tab for each language configured in the Adventure (up to 10 languages at once). Each tab contains:

| Field | Description |
|---|---|
| **Title** | The Mission's name in this language. It's the text the Player sees in the list of Missions and in the header of the detail screen. |
| **Description** | Descriptive text in rich HTML. Supports formatting (bold, italics, colors, lists), inserted images, tables and iFrames (embedded videos). The WYSIWYG editor includes the "HTML source" option to edit the code directly. |
| **Audio description** | An MP3 file the Player can play as an audio description of the Mission. |
| **YouTube Video ID** | The YouTube video identifier (the alphanumeric code that appears after `v=` in the URL). If set, the Player sees the video embedded in the Mission's description. If a **cover video** is uploaded in that language, it takes priority over the YouTube one (see [Content and Images](./contenido-imagenes.md)). |

The **+ New Translation** button lets you add another language. Existing translations can be deleted one by one.

![Translations section — language tabs, title field, description with HTML editor, audio and YouTube video](/img/gamifier-mision-traducciones.png)

## Rich HTML editor

The Description field uses the same WYSIWYG editor as the rest of the platform: text formatting (bold, italics, underline, strikethrough), lists, alignment, fonts, sizes, colors and inserting images and tables. It also lets you edit the **HTML source code** to embed video iFrames or other embedded content.

:::tip 👑 For the Game Master
Make the most of rich HTML to create immersive descriptions: a narrative introduction to the Mission's world, a welcome video or visual step-by-step instructions with images. The description is the first thing the Player reads before starting the Challenges — it's your chance to set the scene for the experience.
:::

## What the Player sees 🎮

The Player sees the Mission's title in the list of Missions and in the header when they go in. When they tap a Mission, they reach the list of Challenges, with the Mission's name shown in the header.

![Player's view — a Mission's detail screen with the header, name and list of Challenges](/img/webapp-mision-detalle.png)

## Keep learning

- The Mission's images: [Content and Images](./contenido-imagenes.md).
- The Mission's map: [Maps](./mapas.md).
