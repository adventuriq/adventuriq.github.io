---
sidebar_position: 1.5
title: 📑 Duplicate a Mission
description: How to create, in a single click, a complete copy of a Mission, with all its Challenges, Objects and conditions, inside the same Adventure in the AdventuriQ Gamifier.
keywords: [missions, duplicate, copy, clone, reuse, gamifier, adventuriq]
---

# 📑 Duplicate a Mission

:::info 🛠️ Who can do this
**Game Master** and the **Game Designer** assigned to the Adventure.
:::

Have you built a Mission that works and want another one just like it with a few small changes? Instead of building it again, **duplicate it**: in one click the Gamifier creates a complete, independent copy, **with all its Challenges**, inside the same Adventure.

## 🎯 What it's for

- **Variants of the same Mission**: a morning route and an afternoon route, an easy version and a hard one.
- **Trying out changes safely**: duplicate, experiment with the copy and keep the original untouched.

The copy is **complete and independent**: everything it contains is created anew, so changing the copy doesn't change anything in the original (and vice versa).

:::tip No cost
Duplicating a Mission doesn't use up Tokens or Licenses, or any extra storage: the copy stays in the same Adventure and uses the same images and videos.
:::

## 📋 How to duplicate a Mission

1. Open the Adventure and scroll down to the **Missions** section (or click *Missions* in the side index).
2. In the Mission's row, click the orange **Duplicate Mission** button (copy icon), between *Edit* and *Delete*.

![Missions section of the Adventure details page with the Duplicate Mission button in the actions column](/img/gamifier-duplicar-mision-boton.png)

3. A window opens explaining what will be copied. Click **"Yes, duplicate"** (or *Cancel*).

![Duplicate Mission confirmation window with the Cancel and Yes, duplicate buttons](/img/gamifier-duplicar-mision-confirmacion.png)

4. While the copy is being created, the message "Duplicating Mission..." appears. When it's done, you'll see **"Duplicated!"**.

The copy appears **at the end of the list of Missions**, with the original title followed by **"(Copia)"** and set to **Draft** (the *Draft* switch is on), so Players won't see it until you publish it. The Adventure's list of Challenges is also updated with the copied Challenges.

![List of Missions after duplicating: the copy El Relicario de los Ecos (Copia) appears at the end with the Draft switch on](/img/gamifier-duplicar-mision-resultado.png)

## 📦 What gets copied

As new items: the Mission's settings, its texts and languages, images, map, POI, Notifications, the Digital Objects it awards, its End conditions and **all its Challenges**, each one with all its content (see [what gets copied from a Challenge](../retos/duplicar-retos.md#-what-gets-copied)). The copy's End conditions point to the copied Challenges.

Things to keep in mind:

- **Title**: the copy has "(Copia)" added at the end of its title in every language, always in Spanish. The Challenges inside the duplicated Mission keep their titles.
- **Position**: the copy always goes **at the end** of the list of Missions.
- **Arena mode**: a duplicated Mission is not added to the [Arena mode](../modo-arena/index.md) Missions.
- **Images and videos**: they are not duplicated as files; the copy uses the same ones from the Adventure.

## 🚫 What doesn't get copied

| Item | What happens |
|---|---|
| **Digital Key awarded by another Challenge or Mission** | If the Mission is locked with a Key awarded by **another** element of the Adventure, the copy still asks for **the same Key** (if it were copied, nothing would award the new one and the copy would stay locked forever). If the Key is awarded by a Challenge in the duplicated Mission itself, it is copied and the copy asks for the new Key. |
| **Challenges from another Mission in the End conditions** | They still point to the original Challenges. |
| **Game data** | Players' progress, answers, photos and scores are not copied. |

If duplication fails, nothing is left half-done.

:::info Just one Challenge, or the whole Adventure?
- To copy a single Challenge, use [Duplicate a Challenge](../retos/duplicar-retos.md).
- To copy the whole Adventure, use [Clone an existing Adventure](../aventuras/crear-aventura.md#cloning-an-existing-adventure), or [Export and import](../aventuras/exportar-importar-aventura.md) to save it to a file or take it to another account.
:::

## 📚 Keep learning

- [Mission General Settings](configuracion-general.md) — create a Mission from scratch.
- [Duplicate a Challenge](../retos/duplicar-retos.md) — copy a single Challenge.
- [Digital Keys](../aventuras/llaves-digitales.md) — how Key locks work.
