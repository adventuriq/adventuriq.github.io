---
sidebar_position: 3
title: Challenge Header
---
# Challenge Header

The header is **common to all Challenges**, except for the Question / Answer Mechanic, which lets you set a Time Limit.

## Header fields



| Field | Description |
|---|---|
| **Code** | A control for creating Challenges (only for designers' own coding) |
| **Unlock distance** | If the Map is geolocated, sets the player's minimum distance |
| **Countdown** | A positive number to set up a timer (only for Question / Answer) |
| **List image** | 100x100 pixels, shown in the list of Challenges |
| **Header image** | 1200x640 pixels, shown in the Challenge header |
| **Audio** | MP3 format, playable at Challenge level |
| **Cover video** | Your own video per language (MP4, WEBM, MOV or OGG), with a **Full-screen cover** option. It takes priority over the YouTube ID. See [Cover video](../aventuras/video-portada.md). |

:::warning The Challenge's cover video depends on the Mission
If the Mission has **"Show Challenge detail screen"** turned off, the Player goes straight into the mechanic and will not see the Challenge's cover video (except in geolocated Challenges).
:::

## Title and Description

- **Challenge Title**: the name shown in the Web App.
- **Challenge Description**: narrative content with HTML and iFrame support.

## How the header image looks 🎮

The **Header image** is used as a full-screen background on the Challenge's cover and on its result screen. In landscape, if the Challenge has a description, the image is shown in full in a panel next to the text, and the Player can tap it to enlarge it; while playing, it stays on one side with the question and the answers on the other. See [The Webapp in landscape](../webapp/webapp-en-horizontal.md).

### The image while answering

In Challenges with a question screen, the Player also sees an image while answering. By default it is the same header. If you want a different one, turn off **"Use the same header image on the question screen"** in the [Adventure builder](../aventuras/constructor-de-aventuras.md#imagen-de-la-pregunta) and choose the **Question image**. Upload Photo has no image of its own: it uses the header.

![Screen of a Question / Answer Challenge in the Webapp: the image at the top, the question and the answers below](/img/webapp-imagen-de-la-pregunta.png)
