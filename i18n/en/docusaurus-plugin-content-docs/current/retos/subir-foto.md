---
sidebar_position: 4
title: 📸 Upload Photo
description: A Challenge where the Player takes or uploads a photo or video that is automatically shared in the Adventure's Gallery. Optionally, they can post it on their social media and validate the link.
keywords: [challenge, upload-photo, share-photo, gallery, image, video, social media, instagram, hashtags, giveaway, gamifier, webapp, adventuriq]
---

# 📸 Upload Photo

<img src="/img/retos-iconos/reto-icon-subir-foto.png"
     alt="Upload Photo Challenge icon"
     className="reto-icon" />

**Upload Photo** is a visual Challenge where the Player takes or selects a photo (or video) from their device. The image is automatically shared in the Adventure's Gallery, visible to all participants. The process is guided in 2 steps to make it easy on any device.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: team-building activities where teams document their achievements with photos, in-person events where you want to build a shared album, creative challenges along the lines of "take a selfie with…" and group activities involving costumes, constructions or physical tasks.

## How it works

The Game Master creates an Upload Photo Challenge inside a Mission. Setup is minimal: they only define the points the Player receives for uploading the photo. There is no automatic validation of the content — any image or video the Player uploads is accepted.

When the Player opens the Challenge, they go through a 2-step guided process: select the photo or video, and upload it. The image is uploaded to the server and appears automatically in the Adventure's photo Gallery, which all Players can access.

Optionally, you can add one more step: ask the Player to post that photo on their social media and validate the link to their post. You will find it in [Share on Social Media](#compartir-en-redes-sociales).

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create an Upload Photo Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. In the type selector, they choose the **Upload Photo** card (it appears as "Share Photo" in the Gamifier). The edit form opens.

### Form fields

Like any Challenge, Upload Photo shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type is the simplest of all the Challenges:

| Field | Description |
|---|---|
| **Points if the photo is taken** | Points the Player receives for completing the upload of the photo or video. |

![Edit form of an Upload Photo Challenge — the points field for taking the photo](/img/gamifier-reto-subir-foto-edicion.png)

There are no other mechanic fields. The simplicity is deliberate: the value of this Challenge lies in the Player's action (taking and sharing the photo), not in an assessment.

:::tip 👑 For the Game Master
Pair this Challenge with a **rich HTML description** in the header to give the Player creative instructions: "Take a selfie with your team making a human pyramid", "Photograph the QR code you will find in the north room", and so on. The mechanic is simple, but the instructions make all the difference.
:::

## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see an image preview area (initially with a placeholder icon), a **2-step progress bar** and the **"Select Photo/Video"** button.

![Mobile view of the Upload Photo Challenge — image placeholder, 2-step bar and the Select Photo/Video button](/img/webapp-reto-subir-foto-2-fases-mobile.png)

### Game flow

The process is guided in **2 steps**:

**Step 1 — Select**: the Player taps "Select Photo/Video" and the device offers the options available on that platform: open the photo library, take a photo with the camera, record a video or select a file.

**Step 2 — Upload**: the image or video appears in the preview area and the Player confirms it with **"Share Photo/Video"**. A bar shows the upload percentage ("Uploading the photo… 63%") and, when it finishes, they go straight to the Challenge's result. The photo appears in the **Adventure's Gallery**, visible to all participants.

![Upload Photo Challenge while the image is being uploaded, with the percentage bar](/img/webapp-reto-subir-foto-progreso.png)

With no connection, the photo is saved on the device and sent later (see [Playing offline](../webapp/jugar-sin-conexion.md)).

:::note If the Adventure runs out of space
So as not to interrupt a game in progress, Players can keep uploading photos and videos even when the Adventure has reached its storage limit, within a **grace margin**: up to half as much again as contracted (with 75 MB, up to 112 MB). If the Adventure also exceeds that margin, the Player sees the message **«This Adventure has run out of storage and cannot take more photos or videos. Let the organiser know.»** and the Challenge is not marked as completed. Also, an Adventure that goes over its storage is unpublished after **3 days** if you don't fix it. To avoid this, keep an eye on your Adventures' storage and expand it in time with a [Booster](../aventuras/configuracion.md#-expanding-storage-with-boosters) (see [When you reach the storage limit](../aventuras/configuracion.md#limite-de-espacio)).
:::

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-reto-subir-foto-sin-espacio.png — Reto Subir Foto con el mensaje de Aventura sin espacio (requiere una Aventura de test por encima del 150 %) -->

## The Gallery view

The photos Players send through this type of Challenge are added to the **Adventure's photo Gallery**, a shared space where all participants can see the group's images. The Gallery is accessible from the Webapp.

## 📣 Share on Social Media {#compartir-en-redes-sociales}

As well as sending the photo to the Gallery, the Upload Photo Challenge can ask the Player to **post that same photo on their social media** (Instagram, X or Facebook) with a text and hashtags you prepare, and then **validate their post by pasting the link**. You see all the links and decide which ones you accept.

This is the step that turns an Adventure into a campaign: giveaways that require a post, brand activities at events or scavenger hunts where spreading the word is part of the game.

:::note It is an optional step
Upload Photo Challenges you have already created **do not change**. The social media step only appears if you turn on the toggle in the Challenge.
:::

### Setup in the Gamifier 🛠️

Go into the Adventure → Mission → the **Upload Photo** Challenge (or create a new one) and turn on the **"Share on Social Media"** toggle in the Mechanic section.

| Field | Description |
|---|---|
| **Share on Social Media** | Turns on the extra posting step. When you turn it on, the translation for the Adventure's default language is created automatically with an editable sample text. |
| **Post text** | The text (with the activity's hashtags) that the Player will copy and paste into their post. It is defined **per language** in the **Post text** section (the **Mechanic texts** entry in the side index, which only appears with **Share on Social Media** turned on): use **+ Translation** in that section's header to add the other languages if the Adventure is multilingual. |
| **Link required** | If you turn it on, the Player **cannot continue** until they submit the link to their post. Use it when posting is a condition for taking part (giveaways, validation by staff). |

When you are done, click **Save**.

![Upload Photo Challenge page in the Gamifier — the Challenge settings section with the Share on Social Media and Link required toggles, and the Post text section with its language tab](/img/gamifier-reto-subir-foto-rrss-edicion.png)

:::tip 🛠️ Write the post text with the Player in mind
The Player will paste that text as it is. Keep it short, make sure it makes sense outside the context of the game and put the hashtags at the end. If the Adventure is multilingual, check that the hashtags make sense in each language — many work better untranslated.
:::

### What the Player will see 🎮

With this step on, the Challenge's progress bar goes from 2 to **3 steps**: the usual ones (select and upload) plus publishing and validating.

After uploading their photo, the Player goes straight to the **"Post your photo on your socials and take part!"** screen with numbered instructions:

**1 — Copy the text**: they tap the text box ("Tap to copy the text") and it is copied to the clipboard.

**2 — Post**: the **"Share on my socials"** button opens the phone's native share panel with the photo attached and copies the text automatically. The Player picks their network, pastes the text and posts. There is also a **"Download photo"** button to save it and post it later.

**3 — Validate**: the Player taps **"3. I have posted it"** and reaches the *"Validate your post by pasting the link here"* screen. They paste the link with the **"Paste"** button and send it with the arrow. If they made a mistake, **"← Back to sharing"** takes them back to the previous step.

**4 — Continue**: **"4. Continue"** closes the Challenge and awards their points.

![Webapp screen where the Player posts their photo on social media — 3-step instructions, the text box and the share and download buttons](/img/webapp-reto-subir-foto-rrss-publicar.png)

![Validation screen where the Player pastes the link to their post](/img/webapp-reto-subir-foto-rrss-validar.png)

Once it is sent, the Player sees the confirmation **"Link received! Post validated."** and all the steps are completed:

![Link received confirmation with all the steps of the Challenge completed](/img/webapp-reto-subir-foto-rrss-validado.png)

### Reviewing the posted links 👑

In the **Game Board**, inside the Challenge's **Photo and Video Gallery** block, you will find the **"Links published on social media"** table: who has posted, the clickable link to their post and the verification status. You can **verify (✓)** or **reject (✗)** each link with one click right from its row.

| Status | What it means |
|---|---|
| **Verified** | The link has been accepted — automatically on X/Twitter, or manually by you. |
| **Pending review** | The link has been received but nobody has checked it yet. This is the normal status for Instagram and Facebook. |
| **Rejected** | You have discarded it (broken link, a post that does not match, private account…). |

The panel is described in detail in [Game Board](../metricas/game-board.md).

### Limitations worth knowing

:::warning Read this before running a giveaway with it
- **Only X/Twitter is verified automatically.** AdventuriQ checks that the post exists. On Instagram and Facebook this is not possible without special permissions from Meta, so those links always stay in "Pending review" until someone looks at them.
- **Instagram and Facebook do not accept pre-filled text.** That is why the Webapp copies the text to the clipboard and the Player has to paste it. X/Twitter and WhatsApp do accept it directly.
- **No network notifies AdventuriQ that something has been posted.** Validation by link is the only reliable mechanism — which is why step 3 exists.
- **Private accounts**: if the Player's account is private, only their followers can see the post and you will get a login screen when you open the link. If there is a prize involved, ask for public accounts in the Challenge instructions.
- **On a computer**, the native share panel with files is usually not available: the Player can download the photo and post it by hand.
- The photo **always** stays in the Adventure's Gallery, whether or not it is shared on social media.
:::

## When to use this Challenge 💡

Upload Photo is perfect in these scenarios: team building where teams document physical or creative tasks, in-person scavenger hunts where the photo is the proof of having completed a mission, and events where you want to create a shared album of memories that everyone can access.

When it is **not** the best choice: if you need the Player to answer a question, use **[Question / Answer](./pregunta-respuesta.md)** or **[Open Response](./respuesta-libre.md)**; if you want an action that does not involve uploading media, use **[Call to Action](./llamada-a-la-accion.md)**.

:::tip 💡 Design tip
Write very specific, fun instructions for the Challenge. "Upload a photo" is generic and boring. "Take a selfie with someone from another team while you both strike a winner's pose" gets laughs, memorable photos and a Gallery everyone will want to see.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- An action with no automatic validation: [Call to Action](./llamada-a-la-accion.md).
- Collecting free text from the Player: [Open Response](./respuesta-libre.md).
- Reviewing photos and posted links: [Game Board](../metricas/game-board.md).
- Preparing the post text in several languages: [Languages and translations](../aventuras/idiomas-traducciones.md).
