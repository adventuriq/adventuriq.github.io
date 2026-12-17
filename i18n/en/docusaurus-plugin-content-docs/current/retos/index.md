---
sidebar_position: 0
title: 🎯 Challenges — the 11 available types
description: Catalog of the 11 current Challenge types in AdventuriQ — from Question / Answer to Augmented Reality. Find the right type for your use case.
keywords: [challenges, mechanics, types, gamifier, webapp, adventuriq]
---

# 🎯 Challenges — the 11 available types

**Challenges** are the game mechanics AdventuriQ gives the Game Master to build the dynamics of each Adventure. Each Challenge type defines a different way of interacting with the Player: answering questions, uploading photos, writing reflections, spinning a wheel, adding words to a shared cloud or discovering a 3D object through the camera. You choose the type when you create the Challenge inside a Mission, and it cannot be changed afterwards.

## The 11 current types

| Icon | Type | Description | Typical use case | Status |
|:---:|---|---|---|:---:|
| <img src="/img/retos-iconos/reto-icon-pregunta-respuesta.png" width="48" alt="Question / Answer icon" /> | [**Question / Answer**](./pregunta-respuesta.md) | The Player picks one or more correct answers from a set of options. Supports a countdown. | Knowledge tests, trivia | ✅ |
| <img src="/img/retos-iconos/reto-icon-preguntas-encadenadas.png" width="48" alt="Linked Questions icon" /> | [**Linked Questions**](./preguntas-encadenadas.md) | A sequence of Q/A-style questions with extra points for speed. | Competitive scavenger hunts, timed quizzes | ✅ |
| <img src="/img/retos-iconos/reto-icon-respuesta-libre.png" width="48" alt="Open Response icon" /> | [**Open Response**](./respuesta-libre.md) | The Player writes an open answer in a text field, with no automatic validation. | Open surveys, brainstorming | ✅ |
| <img src="/img/retos-iconos/reto-icon-subir-foto.png" width="48" alt="Upload Photo icon" /> | [**Upload Photo**](./subir-foto.md) | The Player takes or uploads a photo that is automatically posted to the Adventure's Gallery. | Team building, in-person events | ✅ |
| <img src="/img/retos-iconos/reto-icon-llamada-a-la-accion.png" width="48" alt="Call to Action icon" /> | [**Call to Action**](./llamada-a-la-accion.md) | The Player is given a real-world action to do, which is not validated automatically. | Gymkhanas, physical challenges | ✅ |
| <img src="/img/retos-iconos/reto-icon-respuesta-exacta.png" width="48" alt="Exact Answer icon" /> | [**Exact Answer**](./respuesta-exacta.md) | The Player types an answer that is checked against one or more exact correct options. | Secret codes, passwords, keywords | ✅ |
| <img src="/img/retos-iconos/reto-icon-pregunta-respuesta-audio.png" width="48" alt="Q/A with Audio icon" /> | [**Question / Answer with Audio**](./pregunta-respuesta-audio.md) | A Question / Answer variant with an audio file attached to the question. | Name that song, languages | ✅ |
| <img src="/img/retos-iconos/reto-icon-pregunta-respuesta-video.png" width="48" alt="Q/A with Video icon" /> | [**Question / Answer with Video**](./pregunta-respuesta-video.md) | A Question / Answer variant with a video attached to the question. | Scene analysis, corporate training | ✅ |
| <img src="/img/retos-iconos/reto-icon-ruleta-de-la-fortuna.png" width="48" alt="Fortune Wheel icon" /> | [**Fortune Wheel**](./ruleta-de-la-fortuna.md) | The Player spins a configurable wheel and wins points or a Digital Object depending on the slice it lands on. | Group activities, random rewards | ✅ |
| <img src="/img/retos-iconos/reto-icon-nube-de-palabras.png" width="48" alt="Word Cloud icon" /> | [**Word Cloud**](./nube-de-palabras.md) | Each Player contributes a word; the answers are combined into a visual cloud in real time. | Warm-ups, gathering group impressions | ✅ |
| <img src="/img/retos-iconos/reto-icon-realidad-aumentada.png" width="48" alt="Augmented Reality icon" /> | [**Augmented Reality**](./realidad-aumentada.md) | The Player points the camera at an image in the setting and a 3D object appears with answer options; when they answer, the object comes to life. | Museums, tourist routes, escape rooms | ✅ |

**Legend**: ✅ Documented. All 11 types are documented.

## Choosing the Challenge type

Clicking **+ New Challenge** opens the **Choose the Challenge type** catalog: one card per type, with its icon, a short description and the **+ Create** link.

![The Choose the Challenge type catalog with a search box, a family filter (All, Questions, Participation, Experiences) and one card per Challenge type](/img/gamifier-tipos-reto.png)

1. Type in the **Search** box to find a type by its name or description.
2. Or filter by **Family**: **Questions** (Question / Answer and its audio and video variants, Linked Questions, Exact Answer and Open Response), **Participation** (Upload Photo, Call to Action and Word Cloud) or **Experiences** (Fortune Wheel and Augmented Reality). Each pill shows how many types it contains.
3. Click the card of the type you want to create the Challenge.

### Title and description

Once you have chosen the type, the Gamifier only asks for the basics: the **Title** (required) and, optionally, the **Description**, in the Adventure's default language. Click **Create Challenge**.

If you create it from a **Mission**'s page (the **+ New Challenge** button in its **Challenges** section), you choose the type in the **Create Challenge - Select type** window and enter the title and description in **Create Challenge - Basic info**, where **Back** lets you change the type:

![The Create Challenge - Basic info window: chosen type, the Adventure's default language, Challenge Title, Description and the Create Challenge button](/img/gamifier-reto-crear.png)

- **Created from a Mission**: the Challenge is linked to it and the **"Challenge created"** window appears, where you choose how to carry on: **"Write the content now"** (opens its page), **"Create another Challenge"** or **"Back to the Mission"**.
- **Created from the Adventure**: the Challenge's page opens straight away.

![The Challenge created window with the Write the content now, Create another Challenge and Back to the Mission options](/img/gamifier-reto-creado.png)

The Challenge starts with a sample text. Until you write your own, you will see it in the lists with the **"Missing content"** label.

To finish setting it up, open the Challenge (edit button in the **Challenges** section): its page shows all the sections (Details, Code, Key, Options, Images, Translations, Location, Digital Objects and the type's own settings). Anything that does not appear at creation time is saved with its default values.

If you prefer to be guided, the [Adventure builder](../aventuras/constructor-de-aventuras.md) helps you create and complete any type of Challenge.

:::tip A Challenge similar to one you already have?
[Duplicate it](duplicar-retos.md) with all its content and change only what you need.
:::

:::tip Create Challenges from the Mission
If you click **+ New Challenge** from the **Challenges** section of the Adventure's page, the Gamifier warns you that the Challenge will not be linked to any Mission (and will not be visible until you link it). To have it appear in the Adventure straight away, create it from the Mission's page.
:::

## Not sure which one to use?

A quick guide based on what you need:

- **Check knowledge with a correct answer**: Question / Answer or Exact Answer.
- **A sequence of questions with a speed bonus**: Linked Questions.
- **Collect open answers to review later**: Open Response.
- **A real-world action by the Player**: Upload Photo or Call to Action.
- **An audiovisual element in the question**: Q/A with Audio or Q/A with Video.
- **An element of chance or surprise**: Fortune Wheel.
- **Gather the group's ideas or feelings visually**: Word Cloud.
- **Bring a poster or a physical object to life with the phone's camera**: Augmented Reality.

## Locking access to a Challenge

Whatever its type, any Challenge can be locked with a **Digital Key**: the Player needs to have obtained that Key to open it. The Challenge can be shown with a padlock or stay hidden in the list until the Player gets the key.

You set it up in the **🔑 Digital Key Access** block of the Challenge editor. It is explained in [🔑 Digital Keys](../aventuras/llaves-digitales.md).

## Structure shared by all Challenges

All Challenge types share a base structure: **Header** (title, description, images, audio), **Map** (optional), **rewards** (optional) and the **specific mechanic** of each type. The mechanic is what sets one type apart from another, and you configure it in the corresponding section of the Challenge creation form in the Gamifier.

### The Challenge page

Every Challenge page is organized the same way as the Adventure and Mission pages: a **header** with the image, the name, the type and the key figures (Objects, Translations) plus the **Go to the Adventure** button, and a **side index** to jump to each section:

- **Details**: Challenge details, Code Access, Digital Key Access, Options and availability, Images and Translations (the Challenge's title and description).
- **In play**: Location, Objects, **Challenge settings** (scoring and mechanic options) and **Mechanic texts**.

To place the Challenge on the map, go to **Location**: it is covered in [Challenge location](ubicacion-del-reto.md).

Sections that do not apply do not appear in the index: for example, **Mechanic texts** only appears in Upload Photo when sharing on social media is turned on, and in Augmented Reality only if the Challenge has a question. The bar with **Save** and **Delete** stays fixed at the bottom while you edit.

### Mechanic translations

The mechanic's own texts (question, answers, social media text…) have their **own section**, **Mechanic translations**, separate from the scoring and options. To add a language to the mechanic:

1. In the Challenge index, click **Mechanic texts**.
2. In the **Mechanic translations** section, click **New Translation** (in the section header).
3. Choose the language in the language window (with search and flags).
4. A tab is created for the new language. In Question / Answer Challenges (including the audio and video ones), the answers are copied from the existing language so that all you have to do is translate them.
5. Click **Save changes**: it is the same button that saves the mechanic.

![The Mechanic translations section of a Question / Answer Challenge with the New Translation button, the language tab, the question and the answers](/img/gamifier-reto-pregunta-respuesta-traducciones-mecanica.png)

In the header, any Challenge can also have its own **Cover video** per language, even in full screen. Note: if the Mission has **«Show Challenge detail screen»** turned off, the Player goes straight into the mechanic and will not see that video (except in geolocated Challenges). All the details are in [🎬 Cover video](../aventuras/video-portada.md).
