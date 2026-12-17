---
sidebar_position: 3
title: 🖼️ Content and Images
description: Listing and header images and the cover video of a Mission in AdventuriQ — formats, recommended sizes and where each element appears in the Webapp.
keywords: [mission, image, header, listing, thumbnail, background, video, cover, full screen, gamifier, webapp, adventuriq]
---

# 🖼️ Content and Images

Each Mission has two images that define its visual identity in the Webapp: the listing image (thumbnail) and the header image (banner). The Game Master sets them up from the Mission's edit form in the Gamifier.

## Mission images 👑

| Image | Recommended size | Where it appears |
|---|---|---|
| **List image** | 100 × 100 px | Thumbnail shown next to the Mission's name in the list of Missions in the Webapp and on the **"Mission Completed!"** screen. |
| **Header image on the Mission details** | 1200 × 640 px | Banner shown at the top when the Player goes into the Mission. |

Allowed formats: JPEG, PNG, GIF. You upload each image with the **New image** button or pick it from the **Media Library** (the Adventure's media library). The **Delete image** button lets you remove an existing image.

![Mission images — 100×100 listing image and 1200×640 header image with upload and delete buttons](/img/gamifier-mision-visibilidad-jugabilidad.png)

## 🎬 Mission cover video 👑

Besides the images, each Mission can have its own **cover video**, one per language, just like the [Adventure cover](../aventuras/video-portada.md).

- **Upload the video**: in the **Translations** block, on the language tab, **Cover video** field → **New video**, or **Media Library** to reuse one you've already uploaded. When it's done, a player appears so you can check it.
- **The same video for every language**: the **Use the same video for every language** button, next to the Mission's switches.
- **Full-screen cover**: turn on the switch so the Mission's cover is just the video. You can turn it on before uploading the video; the editor warns you that it won't take effect until you upload one.

![The Show Challenge detail screen and Full-screen cover switches in the Mission editor, with the Use the same video for every language button](/img/gamifier-mision-video-portada-opciones.png)

![The Cover video field on the Mission's language tab, with the uploaded video and its player](/img/gamifier-mision-video-portada-editor.png)

If a video is uploaded for a language, it takes **priority over the YouTube Video ID** in the [Description](./descripcion.md). If there's no video in the Player's language, the one in the Adventure's default language is used, and failing that, the one in any other language that has one: an uploaded video never goes unseen.

:::warning "Show Challenge detail screen" and the Challenges' video
The Mission's **Show Challenge detail screen** switch decides whether the Player goes through each Challenge's cover. If you turn it off, the Player goes straight into the mechanic and **won't see the cover video of the Challenges** in this Mission (except geolocated Challenges, which always go through the detail screen).
:::

In the Webapp, with full screen turned on, the video fills the whole screen and starts on its own, with the enter button on top; when it ends, the button lights up.

![A Mission's full-screen cover in the Webapp, with the sound button, the video controls and the Go button](/img/webapp-mision-video-portada-fullscreen.png)

Recommendations on the video's format, sound and file size: [Cover video](../aventuras/video-portada.md).

## Background type for the listing

The **Background type for the listing** field controls the visual style of the background of the Mission's card in the Webapp. The most common option is "Own color", which uses the hexadecimal color set in the **Color** field of the general settings.

## What the Player sees 🎮

In the Webapp, the Player sees the **list of Missions** when they go into an Adventure. Each Mission appears as a card with its listing image (100×100), its title and the background in the configured color. When they tap a Mission, its detail opens with the header image (1200×640) at the top, followed by the description and the list of Challenges.

When the Mission is finished, the **"Mission Completed!"** screen shows that Mission's **listing image** (with a small entrance animation), followed by the title, the congratulations text, the points (if the Adventure shows them) and the **Continue** button. That way the celebration matches the setting of each Mission. If the Mission has no listing image, its header image is used, and if it doesn't have one either, the usual rocket.

![The Mission Completed! screen in the Webapp with the Mission's listing image at the top, the congratulations text, the progress bar with the points and the Continue button](/img/webapp-mision-completada-imagen.png)

:::tip 👑 Center the subject of the listing image
On "Mission Completed!" the image is shown square and cropped to fill the space: it's best to keep the main subject centered.
:::

The header image is also used **as a background**: on the Mission's cover, inside the Mission (in the list of Challenges) and on its items and "Mission Completed!" screens. In landscape, the list shows each Mission as a large card with its header image and, if the cover has a description, the image is shown in full in a panel next to the text. See [The Webapp in landscape](../webapp/webapp-en-horizontal.md).

![Player's view — the list of Missions showing the listing images (100×100), names, number of challenges and colored background](/img/webapp-misiones-listado.png)

:::tip 👑 For the Game Master
Use images that get each Mission's theme across at a glance. In a Harry Potter scavenger hunt, each Mission could have the image of a different "house". The 100×100 thumbnail is small — use simple, high-contrast images so they stand out in the list.
:::

## Keep learning

- The Mission's descriptive texts: [Description](./descripcion.md).
- Basic settings and color: [General Settings](./configuracion-general.md).
- Everything about the cover video: [Cover video](../aventuras/video-portada.md).
