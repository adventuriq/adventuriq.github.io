---
sidebar_position: 1
title: "\U0001F4C1 Media Library"
description: AdventuriQ's Media Library — the Game Master's media manager for uploading, organizing and reusing images, videos and audio files in Adventures.
keywords: [library, media, multimedia, images, videos, audio, upload, files, gamifier, adventuriq]
---

# 📁 Media Library

The **Media Library** is each Adventure's media file manager. It works as a central repository, WordPress-style: the Game Master can upload images, videos and audio files, organize them, rename them, delete them and copy their URL to reuse them anywhere in the Adventure.

:::info 👑 Game Master only
The Media Library is a Gamifier-only tool. Only the Game Master and the Game Designers with access to the Adventure can use it.
:::

## Opening the Library

The **"Media Library"** button is in the header of the Adventure page, next to the Ranking and Game Board buttons. Clicking it opens a modal window that takes up 75% of the screen width.

![Media Library — modal window with the media gallery, views and properties panel](/img/gamifier-biblioteca-medios-vista-general.png)

## Uploading files

To upload files to the Library:

1. Open the Media Library from the Adventure.
2. **Drag** the files onto the dotted drop area, or click **"Select files"** and pick them from your computer.
3. You can upload several files at once.
4. The files appear in the gallery as each upload finishes.

:::warning Valid file names
Each file name can only contain **unaccented letters, numbers, hyphens (`-`), underscores (`_`) and dots**: no spaces, no accents or «ñ», no apostrophes, commas, brackets or letters from other alphabets. If a file breaks this rule, **it is not uploaded** and the **«Invalid file name»** warning appears, telling you which file it is. Rename it on your computer (for example, from `Foto portada.jpg` to `Foto_portada.jpg`) and upload it again. If you upload several at once, the valid ones upload as normal.

The check runs both in the Media Library and in the **Media Library** window that opens from image or video fields.
:::

![Invalid file name warning when trying to upload «Foto portada.jpg» to the Media Library](/img/gamifier-biblioteca-medios-nombre-no-valido.png)

Supported formats include images (JPG, PNG, GIF, WebP), videos (MP4, WebM) and audio (MP3, OGG, WAV).

## Gallery views

The Library offers two display modes, which you can switch between with the icons in the top bar:

| View | Description |
|---|---|
| **Grid** | Shows the files as thumbnails. Images are shown as previews; videos and audio files are shown as icons. |
| **List** | A file-explorer-style table with columns: icon, name, date and size. |

## Properties panel

When you select a file (click its thumbnail or row), a **side panel** opens on the right with:

- A large preview of the file.
- The file name (editable).
- The file size.
- Dimensions (images only).
- Upload date.

Close the panel by clicking the **"x"** in its top corner.

## File actions

From the properties panel or the gallery, the GM can do the following:

| Action | Description |
|---|---|
| **Rename** | Changes the file name. The new name must follow the same rule as when uploading (unaccented letters, numbers, `-`, `_` and dots, no spaces). You can also use it to **fix the names of older files** that were uploaded with spaces or special characters (for example, from `Plaza Neri web.mp3` to `Plaza_Neri_web.mp3`). |
| **Delete** | Deletes the file after asking for confirmation, to avoid accidental deletions. It works with **any file** in the Library, whatever its name, and frees up its space. If a file cannot be deleted, the warning explains why. |
| **Copy URL** | Copies the file's URL to the clipboard in one click. Handy for pasting into rich text editors (Challenge descriptions, Missions, etc.). |

## The player_images subfolder

If the Adventure has Upload Photo Challenges where Players have already uploaded images, the Library shows a link to the **`player_images/`** subfolder. From there, the GM can see the photos shared by Players. The **Back** button or the breadcrumb takes you back to the main folder.

## Storage space

The Library header shows the **total space used** by the Adventure, calculated recursively (including the `player_images/` subfolder). This indicator helps the GM keep an eye on how much of their License they are using.

Each Adventure has a storage limit tied to its License, and it **always** applies: once it reaches 100%, any attempt to upload from the Library (or from any form in the Adventure) shows the **«Storage limit reached»** warning. To keep uploading, the GM can delete old files or add space to the License with a [Booster](../aventuras/configuracion.md#-expanding-storage-with-boosters) (+100 MB each).

:::tip 👑 For the Game Master
Use the Media Library to keep all your Adventure's media assets in one place. Instead of uploading the same image several times in different Challenges, upload it once to the Library and copy its URL to reuse it. This saves space and makes things easier to manage.
:::

:::warning One Library per Adventure
The Media Library is **not shared** between Adventures. Each Adventure has its own separate file space.
:::

## Keep learning

- Storage space and limits: [Tokens and Licenses](../tokens.md).
- Challenges that generate media content: [Upload Photo](../retos/subir-foto.md).
- Monitoring panel with a gallery: [Game Board](../metricas/game-board.md).
