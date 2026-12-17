---
sidebar_position: 9
title: 🎰 Fortune Wheel
description: A game-of-chance Challenge where the Player spins a configurable wheel and wins points or a Digital Object. The Game Master defines the slices, weights, rewards and number of spins.
keywords: [challenge, wheel, chance, points, digital-objects, slices, spins, gamifier, webapp, adventuriq]
---

# 🎰 Fortune Wheel

<img src="/img/retos-iconos/reto-icon-ruleta-de-la-fortuna.png"
     alt="Fortune Wheel Challenge icon"
     className="reto-icon" />

The **Fortune Wheel** is a game-of-chance Challenge where the Player spins a wheel and gets a random prize: points (positive or negative) or a Digital Object. The Game Master designs the wheel's slices — each with its own icon, color, text, weight and reward — and decides how many times the Player can spin.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setting up the Challenge in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

Typical use cases: group activities where roles or prizes are handed out at random, "mystery box" mechanics in gamified training, random reward systems at corporate events and team-building activities where luck adds excitement.

## How it works

The Game Master creates a Fortune Wheel Challenge inside a Mission. The Challenge starts with 4 sample slices that the Game Master customizes: icon, color, weight (relative probability), text per language and reward (points or a Digital Object). They can add or remove slices, set how many spins the Player gets and turn on single delivery of objects to avoid duplicates.

When the Player opens the Challenge, they see the wheel drawn with the configured slices. They tap the "Spin" button and the wheel spins with a slowing-down animation and a synchronized ticking sound. When it stops, the prize is revealed with a short "loot box" animation. If there are more spins left, the Player keeps spinning and the points add up. Once the spins are used up, the result is consolidated and the Player moves on to the next Challenge.

## Setting up the Challenge in the Gamifier 👑

### Opening the form

To create a Fortune Wheel Challenge, the Game Master opens an Adventure, goes into a Mission and clicks **+ New Challenge**. The Challenge type selector shows all the available types — choose the **Fortune Wheel** card (wheel icon). The Challenge is created automatically with **4 sample slices** with random icons and colors, ready to customize.

![Challenge type selector — the "Fortune Wheel" card is highlighted with the wheel icon](/img/gamifier-reto-seleccion-tipo-ruleta.png)

### Form fields

Like any Challenge, the Fortune Wheel shares the common fields (header, title, description, map, rewards). The **Mechanic** section specific to this type includes:

| Field | Description |
|---|---|
| **Slices** | Each slice of the wheel is configured individually with an icon, color, weight, text per language and reward. You can add or remove them freely. |
| **Icon** | The slice's visual icon, chosen from a floating popup with predefined icons. |
| **Color** | The slice's color on the wheel, chosen with a color picker. |
| **Weight** | A number that defines the relative probability of that slice coming up. The higher the weight relative to the total, the more likely the wheel is to stop there. |
| **Text** | The slice's descriptive text, translatable into each of the Adventure's languages. Each slice has **only one text per language**: when you click **New Translation** on a slice, the selector only offers the languages that slice does not have yet, and if you try to repeat one you get the warning «That language already exists in this slice». See [Languages and Translations](../aventuras/idiomas-traducciones.md). |
| **Reward** | What the Player gets if the wheel lands on that slice: positive points, negative points or a Digital Object. |
| **Number of spins** | How many times the Player can spin in this Challenge. |
| **Single delivery of objects** | Toggle that prevents the same Digital Object from being given twice to the same Player, even if they land on that slice again. |

![Edit form of a Fortune Wheel Challenge — slices with icon, color, weight, text and reward](/img/gamifier-reto-ruleta-edicion.png)

### Slices and rewards

Each slice defines one possible outcome of the wheel. The Game Master has three reward options per slice:

**Positive points**: the Player adds points to their score. This is the most common option for competitive activities.

**Negative points**: the Player loses points. It adds an element of risk that makes each spin more exciting.

**Digital Object**: the Player receives a Digital Object that is stored in their Chest. When you choose this option, a modal opens with a visual grid of all the Adventure's Digital Objects — with their actual images and a search box — so you can pick which one to give.

:::tip 👑 For the Game Master
Each slice's **Weight** defines its relative probability, not an absolute percentage. If you have three slices with weights 1, 1 and 2, the third one will come up about 50 % of the time. The result is calculated by the server — it cannot be manipulated from the Player's device.
:::

### Digital Objects to give

The **Digital Object** given by a slice **has to be created in the Challenge itself** (the Fortune Wheel) you are designing and, naturally, it has to exist before you assign it to a slice of the wheel.

Even so, the slice's Digital Object search looks through ALL the objects created in the Adventure and can give any of them too, regardless of their acquisition conditions.

:::warning Acquisition conditions
The **acquisition condition** of a Digital Object inside the "Fortune Wheel" Challenge itself that is **assigned to a slice** must be set to **"Never"** (never deliver), so that it is the "luck" of the wheel that gives it out and not the Challenge's own end conditions.
:::

![Gamifier view of a Fortune Wheel Challenge's Digital Object — delivery conditions](/img/gamifier-reto-ruleta-condiciones-entrega-objeto.png)

**Summary**: a slice that gives an Object can give one of the Challenge's own Objects or any Object that already exists in the Adventure.



## The Player's experience 🎮

### The Challenge screen

When the Player opens the Challenge from the Mission, they see the wheel drawn dynamically with the slices the Game Master has configured. Each slice shows at a glance what is at stake: its **icon** and, below it, the **points** it awards (with a sign: `+50`, `−20`) or a **gift icon** when that slice gives a Digital Object instead of points. This information is easy to read on both mobile and desktop. On **mobile**, the wheel takes up the top of the screen and the information panel appears below it. On **desktop**, the wheel is on the left and the panel on the right.

![Mobile view of the Fortune Wheel Challenge — each slice shows its icon and points (+100, 0★) or a gift icon, with the Spin button below](/img/webapp-reto-ruleta-porciones.png)

Below the wheel (or next to it on desktop) is the **"Spin"** button, which starts the animation.

### Game flow

The Player taps **Spin** and the wheel starts fast, then slows down along a natural deceleration curve. While it spins, a **ticking sound** plays every time it crosses the edge of a slice, synchronized with the wheel's actual speed. The wheel keeps its position between spins — it does not reset to the starting point.

When it stops, the header shows the winning slice's **descriptive text** and the prize in large type, and a **short "loot box" animation** kicks in: a mystery icon shakes harder and harder, flashes and reveals the prize.

**If the prize is a Digital Object**, the standard reward reveal animation plays, followed by the carousel of the object obtained, just as when a Digital Object is given in any other context in AdventuriQ.

**If the Player has more spins left**, they see the "Spin" button again. Points add up across spins, and the consolidated result is only recorded once all the spins have been used.

**If "Single delivery" is on**, slices whose Digital Object has already been given to the Player turn **gray** from the third second after the spin, making it clear they are no longer available. The remaining spins can only land on active slices (with points or with Objects not yet given).

:::warning Used-up slices
If "Single delivery of objects" is on and all the slices with a Digital Object have already been given to the Player, the remaining spins will only land on slices with points. The used-up slices stay visible in gray but can no longer be reached.
:::

## When to use this Challenge 💡

The Fortune Wheel shines in these scenarios: group activities where chance adds excitement and breaks the routine, "mystery box" systems that motivate the Player to take part in anticipation of the prize, and random assignment of roles or resources in team-building activities.

When it is **not** the best choice: if you need to assess knowledge, use **Question / Answer** or **[Exact Answer](./respuesta-exacta.md)**; if you need the Player to contribute creative content, use **Open Response** or **Upload Photo**; if you want to gather the group's ideas visually, use **[Word Cloud](./nube-de-palabras.md)**.

:::tip 💡 Design tip
Mix positive-point slices with a few negative-point ones or with a rare Digital Object to create tension and excitement on every spin. A wheel where everything is a prize loses its fun — the risk of "losing" makes winning more satisfying.
:::

## Keep learning

- The full catalog of types in [Challenges — the 11 available types](./index.md).
- A mechanic that assesses knowledge: [Exact Answer](./respuesta-exacta.md).
- A visual collaborative Challenge: [Word Cloud](./nube-de-palabras.md).
