---
sidebar_position: 10.5
title: 🥽 Augmented Reality
description: A Challenge in which the Player points their phone's camera at an image in the setting and a 3D object appears with answer options; when they answer, the object comes to life. Nothing to install.
keywords: [challenge, augmented reality, ar, webar, 3d, glb, marker, mind, camera, gamifier, webapp, adventuriq]
---

# 🥽 Augmented Reality

<img src="/img/retos-iconos/reto-icon-realidad-aumentada.png"
     alt="Augmented Reality Challenge icon"
     className="reto-icon" />

In the **Augmented Reality** Challenge, the Player points their phone's camera at an **image in the setting** (a poster, a print, a printed page…) and a **3D object** appears on top of it. Below are the answer options; when the Player picks one, the object plays an **animation** and the Player gets their points, as in any other Challenge.

:::info 🎯 Combined view
This page combines the **Game Master / Game Designer's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 🛠️ or 🎮 accordingly.
:::

Typical use cases: museums and tourist routes where a poster "comes to life", escape rooms with clues hidden in the setting, technical training where the Player identifies a part in 3D, and brand events with an object that appears over a photocall.

## How it works

The Challenge relies on three pieces that you prepare:

1. **A 3D model** (a `.glb` or `.gltf` file), with animations if you want it to move when the Player answers.
2. **A marker image**: the image the camera has to recognize. It is the same one you will print or place in the setting.
3. **A question with its answers** (optional): if you leave it out, the Challenge only shows the object.

Augmented reality works **inside the Player's browser**, without installing any app. It has been tested on iPhone (Safari) and Android (Chrome).

:::note Before you start
- You need an Adventure with at least one **Mission** to add the Challenge to.
- Have the **3D Model** and the **Marker image** ready. If you want to use animations, the model must include **named animation clips** (you can check them in any glTF file viewer).
- The Player needs a phone with a **Camera** and will have to **grant camera permission** to the browser.
:::

## Setting up the Challenge in the Gamifier 🛠️

### Creating the Challenge

Inside a Mission, click **+ New Challenge** and choose the **Augmented Reality** card in the type selector.

![Augmented Reality card in the Gamifier's Challenge type selector](/img/gamifier-reto-ar-selector.png)

Fill in the title and description and save: the Challenge is created and its mechanic block appears.

### 3D Scene / Augmented Reality

In the **3D Scene / Augmented Reality** block you upload the files and adjust how the object is placed:

![The 3D Scene / Augmented Reality block: uploaded 3D model, marker image, automatically generated target and the scale and vertical offset fields](/img/gamifier-reto-ar-escena-3d.png)

| Field | Description |
|---|---|
| **3D Model (.glb)** | Click **Upload model (.glb/.gltf)**. You will see a progress bar while it uploads. |
| **Marker image** | Click **Upload marker**. When the upload finishes, the editor **automatically generates** the recognition file (you will see «Generating recognition target…» with its progress). |
| **Recognition target (.mind)** | It fills in by itself: **«Target generated automatically»** appears. If you prefer, you can **upload manually** an already compiled `.mind` file. |
| **Model scale** | Starts at a safe value (**0.01**). Raise or lower it until the object is a good size on the marker. |
| **Vertical offset (Y)** | Moves the object up or down relative to the marker (see the guide below). |
| **Auto-rotate** | Makes the object spin on its own axis. |
| **Default animation** | The clip that plays if the Challenge has no question. |

Each file has its own **«Remove»** button to delete it or replace it with another. Removing the marker image also deletes its associated target. If an upload fails, the editor lets you know.

:::tip 🛠️ Choose the marker image carefully
The quality of the marker is everything. Images **with lots of detail and good contrast** work much better. Plain, very shiny or uniform images are harder to recognize and make the object "jitter".
:::

#### How to use the vertical offset

![The Vertical offset (Y) field with its help text](/img/gamifier-reto-ar-ajuste-y.png)

Use **small values**: 0.05, 0.1, -0.1. One unit is roughly the size of the marker, so values like 1, 2 or 3 push the object out of the frame. **Positive** values move the object up and **negative** values move it down.

:::caution 3D models come in very different sizes
Each program exports models at a different scale. That is why the scale starts at 0.01: try it on your phone and adjust it little by little until the object looks right.
:::

### Mechanic: with a question or just the object

In the **Mechanic** field you choose:

- **With question (options under the object)**: the Player answers by picking an option.
- **Only show the object (no question)**: the Player sees the object and the Challenge counts as viewed.

With a question, set the **Points if correct** and **Points if incorrect**, and in the **Mechanic translations** section (the **Mechanic texts** entry in the index, which only appears if the Challenge has a question) write the **Statement** and the **Answers**, marking the correct one. In each answer's **Animation** column, type the name of the model clip that will play when that answer is chosen: for example, one animation for a correct answer and another for a wrong one, or a different one for each answer.

![The With question mechanic: points for a correct and a wrong answer, the question and the answers with the Animation column](/img/gamifier-reto-ar-respuestas.png)

Click **Save changes** when you are done. As with any other Challenge, you can link a **Digital Object** that is given when it is completed.

## 🎮 What the Player will see

1. The Player opens the Challenge and **grants camera permission** when the browser asks. The camera turns on inside the Webapp itself.
2. They point at the **Marker image**: the notice **«Image detected»** appears along with the **3D Model** on top of it, with the answer options below.
3. They tap an option: the object plays its **Animation** and the result is shown (correct or wrong, points and Mission progress).

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-reto-ar-objeto.png — Móvil apuntando al marcador, con el objeto 3D, el aviso «Imagen detectada» y las opciones de respuesta (requiere un móvil real con cámara) -->
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-reto-ar-resultado.png — Pantalla de resultado del Reto de Realidad Aumentada -->

:::tip 🛠️ Try it yourself
Print the marker (or open it on another screen) and play the Challenge on your phone before publishing the Adventure. It is the quickest way to fine-tune the scale and the vertical offset.
:::

:::warning If the Player cannot see the camera
It is almost always a denied camera permission. Send them to [GPS and camera permissions](../webapp/recuperacion-permisos-gps-camara.md), which explains how to turn it back on without leaving the game.
:::

## When to use this Challenge 💡

Augmented Reality shines when there is a **physical place or object** you want to make part of the game: a poster along a route, a print in a classroom, a stand at an event. The surprise factor is huge and the Player does not need to install anything.

When it is **not** the best choice: if the Player will be playing from home without access to the marker, or if the question does not need the 3D object to make sense. In that case, a classic [Question / Answer](./pregunta-respuesta.md) is more direct.

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- Giving a prize when the Challenge is completed: [Challenge Digital Objects](./objetos-digitales.md).
- If the Player has denied camera access: [GPS and camera permissions](../webapp/recuperacion-permisos-gps-camara.md).
