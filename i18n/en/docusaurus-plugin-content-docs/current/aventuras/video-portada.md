---
sidebar_position: 5.5
title: 🎬 Cover video
description: Upload your own video for the cover of an Adventure, a Mission or a Challenge, one per language, and decide whether it fills the Player's whole screen. No YouTube interface or branding.
keywords: [video, cover, full screen, media library, languages, youtube, adventure, mission, challenge, gamifier, webapp, adventuriq]
---

# 🎬 Cover video

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

You can upload **your own video** for an Adventure's cover, instead of linking one from YouTube, and decide whether it fills the Player's **whole screen**. It is uploaded just like the end video: one per language, or the same one for all of them. **Missions** and **Challenges** can have their own too.

## 🎯 What it is for

Until now the cover could only show a video hosted on YouTube. That meant you had to publish it outside AdventuriQ, and the Player saw YouTube's interface and branding. With your own video:

- The cover feels like **part of your Adventure**, with nothing foreign in it.
- You can create a **full-screen intro**, like the opening of a video game, in both portrait and landscape.
- Each language can have **its own version** of the video.

:::note Before you start
- The Adventure (or the Mission, or the Challenge) must **already be created and saved**: the video block does not appear while you are creating it.
- You need at least one **language** set up.
- The video must be in **MP4, WEBM, MOV or OGG** format.
- The video takes up **space from your license or contract**, like any other file. If there is no space left, the upload is rejected and you are told about the limit.
:::

## 📍 Where to set it up

The cover video has two parts in the editor:

1. **The cover options**, next to the images: the **Full-screen cover** switch and the **Use the same video for every language** button.
2. **The video for each language**, in the **Translations** block: the **Cover video** field, right above the **YouTube Video ID** field.

![Adventure cover video options: the Full-screen cover switch and the Use the same video for every language button](/img/gamifier-video-portada-opciones.png)

![The Cover video field in a language tab, with the New video and Media Library buttons, above the YouTube Video ID](/img/gamifier-video-portada-editor.png)

## ⚙️ Uploading the cover video

1. Go to **Adventures** and open the Adventure you want to edit.
2. In the side index, click **Translations** and select the language tab.
3. In the **Cover video** field, click **New video** and choose the file, or click **Media Library** to reuse a video already uploaded to this Adventure (the Media Library now lets you pick videos, not just images).
4. When the upload finishes, a confirmation message appears and, below it, a **player** so you can review the video.
5. Repeat for each language, or click **Use the same video for every language** (in the **Images and video** section, outside the tabs) to apply the same video to all of them at once.
6. Save the Adventure.

To **remove** the video, click **Delete video** in the language tab. The cover goes back to showing the YouTube video if you had one set up or, if not, the header image.

### What about the YouTube video?

It still works as before. If a language has an uploaded video, **that one takes priority**, and the editor tells you so below the YouTube field. The order used is:

1. The video uploaded in the Player's language.
2. If there is none, the video uploaded in the Adventure's default language.
3. If there is none, the YouTube video in the Player's language.
4. If there is none of those either, the header image.

## 🖥️ Full-screen cover

Turn on the **Full-screen cover** switch and save. The cover then becomes **just the video**, with no title, dates or description.

- You can turn it on **even if you have not uploaded the video yet**: the editor warns you that the option is saved but will have no effect until you upload one, and leaves a visible warning below the switch.
- If it is on but there is no video in any language, the cover is shown as usual (image or YouTube video): **it never goes black**.

:::caution Full screen hides the rest of the cover
With this option, the Player does not see the Adventure's title, dates or description before going in. If that information matters, leave the option off.
:::

## 📋 Cover video in Missions and Challenges

Missions and Challenges have the same block, with the same options: one video per language in **Translations**, the **Media Library** button, **Use the same video for every language** and **Full-screen cover**.

- **Mission**: you will find it in the Mission editor. More details in [Mission Content and Images](../misiones/contenido-imagenes.md).
- **Challenge**: you will find it in the editor of any Challenge, next to its images.

![Cover video options in a Challenge editor, with the warning about Show Challenge detail screen](/img/gamifier-reto-video-portada-opciones.png)

:::warning Challenges: it depends on «Show Challenge detail screen»
If the Mission that contains the Challenge has the **«Show Challenge detail screen»** option **turned off**, the Player goes straight into the mechanic without passing through the cover, so **they will not see the video**. The only exception is geolocated Challenges, which always go through the detail screen. The Challenge editor itself reminds you of this.
:::

![The Cover video field in a Challenge's language tab, with the uploaded video and its player](/img/gamifier-reto-video-portada-editor.png)

## 🎮 What the Player will see

With the full-screen cover, the video fills the whole screen and starts on its own, whether it is portrait or landscape. The **Go** button sits on top so the Player can go in, and the back arrow is always within reach.

![Full-screen Adventure cover in the Webapp: portrait video, sound button, controls at the bottom left and Go button](/img/webapp-video-portada-fullscreen.png)

- The video **tries to start with sound**. If the browser blocks it, it starts muted and the Player turns the sound on with the **speaker** button (top right).
- With the **controls** at the bottom left, the Player can replay, pause, stop or skip to the end.
- The video **only starts when its screen is in view**: if the Player reloads the page inside the Adventure, they will not hear the video of a cover left behind.
- The video plays **once, without looping**, and stays on the last frame. When it ends, the **Go button lights up** to show that the Player can now continue.

![Cover video finished: the Go button lit up to continue](/img/webapp-video-portada-boton-iluminado.png)

It works the same way in Missions and Challenges, with the enter button on top of the video.

- **If the shape of the video does not match the screen** (a portrait video on a landscape screen, for example), the full-screen video is shown in full, over the Adventure's image instead of black bars.

  ![Full-screen cover in landscape with a portrait video: the video is shown in full in the center, over the Adventure's image](/img/webapp-horizontal-video-pantalla-completa.png)

- **Without full screen and in landscape**, the video is shown on the left and the description on the right. See [The Webapp in landscape](../webapp/webapp-en-horizontal.md).

:::tip 🛠️ Try it yourself
Log in to the Webapp with your Game Master user and open the Adventure **from the list and from the direct link**: that way you will see how the sound starts in each case (see the note below).
:::

## ⚠️ Good to know

- **Whether it starts with sound depends on the browser.** Browsers only allow playback with sound if the Player has already interacted with the page:
  - Coming from the list of Adventures or Missions: **it usually plays with sound**.
  - Coming in **for the first time from a direct link (GamePIN)**: it starts **muted**. From the second visit on, it usually plays with sound.
  - Design the video so that it can be understood without audio too (for example, with embedded text or subtitles).
- **On an iPhone with Low Power Mode on**, the browser may block even muted autoplay. In that case a play button appears in the center so the Player can start the video.
- **Recommended format: MP4 (H.264 + AAC)**, which plays on every device. Try to keep it **under 15 seconds and under 10 MB**: the video is downloaded every time the Player opens the cover, and a heavy video takes a while to load on mobile data.
- **It counts toward your license's storage.** There can be one video per Adventure, one per Mission and one per Challenge, and they all add up.
- **Removing the video from the field does not delete the file**: it keeps taking up space until you delete it from the [Media Library](../gamifier/biblioteca-de-medios.md).
- **When you duplicate an Adventure**, the name of the configured video is kept, but the file is not copied to the new Adventure: you have to upload it again (just as with images).
- **The players' full-screen button now works** (before, the image went black). This also applies to video Digital Objects, the Gallery, the end video and the Question / Answer with Video Challenge.

## 📚 Keep learning

- The rest of the Adventure settings: [Adventure settings](./configuracion.md).
- A Mission's cover video: [Content and Images](../misiones/contenido-imagenes.md).
- Text in several languages: [Languages and Translations](./idiomas-traducciones.md).
- Managing and deleting files: [Media Library](../gamifier/biblioteca-de-medios.md).
