---
sidebar_position: 4.5
title: 📍 Challenge location
description: How to place a Challenge on the map in AdventuriQ — search for the address, choose how close the Player has to be, place all of a Mission's Challenges at once and fix them from your phone on the spot.
keywords: [challenge, location, map, gps, distance, address, coordinates, mission map, place from your phone, qr, player, gamifier, webapp, adventuriq]
---

# 📍 Challenge location

Placing a Challenge on the map means searching for the address, seeing the circle where the Player will have to be and saving. And if you have a lot of them, you can place all of a Mission's Challenges on a single map, or go to each place with your phone and fix them right there.

:::info 🎯 Combined view
This page combines the **Game Master's view** (Gamifier, also for the Game Designer) and the **Player's view** (Webapp). Each section is marked with 👑 or 🎮.
:::

You need an Adventure that uses maps. If you created it without them, [turn them on](../aventuras/mapas-poi.md#usa-mapas).

| You want to… | Use… |
|---|---|
| Place or correct **one** Challenge | [The Location section of its page](#ficha) |
| Place **all of a Mission's Challenges** from your computer | [The Mission map](#mapa-de-la-mision) |
| Fix the exact position **while you are at the place** | [Place from your phone](#desde-el-movil) |

## Placing a Challenge from its page 👑 {#ficha}

1. Open the Challenge and, in the side index, click **Location**. In the [Adventure builder](../aventuras/constructor-de-aventuras.md#mapas) it is the **"Where is this Challenge played?"** section.

![The Location section of a Challenge not placed yet: search box, Use my location button and map with other Challenges in blue](/img/gamifier-ubicacion-sin-colocar.png)

2. Type in **"Search for an address or a place"** and choose a suggestion. You can also click on the map, click **"Use my location"** or paste coordinates (for example `41.4036, 2.1744`).

![Address search with the suggestions expanded](/img/gamifier-ubicacion-buscador.png)

3. Drag the pin to the exact spot. The **blue circle** is the area where the Player will have to be.

![Pin placed on the map with the blue circle around it](/img/gamifier-ubicacion-colocada.png)

4. Decide whether the Player has to go there and how close (see just below).
5. Click **"Save location"**. The status changes to **"Placed on the map"**.

To move it later, change the pin and click **"Save changes"**. **"Remove location"** takes the Challenge off the map, but doesn't delete anything else.

:::note Google Maps links
You can paste a **long** Google Maps link. Short ones (`maps.app.goo.gl/…`) don't contain the coordinates: open it in the browser and copy the long link, or search for the address.
:::

### Do they have to be there? How close? {#distancia}

With **"The Player has to be here to play it"** turned on, they can only play the Challenge inside the circle. Turned off, the Challenge shows on the map but can be played from anywhere.

![Address of the point, The Player has to be here to play it switch and the Tight, Normal and Wide sizes](/img/gamifier-ubicacion-tamanos.png)

| Size | Distance | When to use it |
|---|---|---|
| **Tight** | 25 m | A very specific spot, in the open. |
| **Normal** (recommended) | 50 m | Most cases. |
| **Wide** | 100 m | Squares, parks or among tall buildings. |

In [expert mode](../gamifier/modo-basico-y-experto.md) you can enter an **"Other distance"**. Avoid going below 20 m: a phone's GPS is usually off by more than that and the Player might not be able to play.

## All the Challenges at once: the Mission map 👑 {#mapa-de-la-mision}

The **Mission map** brings its Challenges together, numbered in order, on a single map. Open it with the **"Mission map"** button on the Mission's page; in the builder, it is the step after each Mission's Challenges.

![Mission map with three Challenges placed, their circles, the walking route between them and the route total](/img/gamifier-mapa-de-la-mision.png)

1. Click **"Place"** on a Challenge and click on the map where it is played. It jumps to the next one not placed yet by itself.

![Placing a Challenge: the bar tells you to click on the map where El puente del Bisbe is played](/img/gamifier-mapa-de-la-mision-colocando.png)

2. To correct one, drag its pin or click **"Move"**.
3. Click **"Save changes"**: they are all saved at once.

Between one Challenge and the next you see the walking route, with its meters and minutes, and at the top the **route total**: very handy for knowing how long the route will take. The **"To check"** block warns you about Challenges not placed yet, overlapping areas and very long jumps.

![The To check block: one Challenge still to place and two Challenges so close that their areas overlap](/img/gamifier-mapa-de-la-mision-avisos.png)

## On the spot: place from your phone 👑 {#desde-el-movil}

This is the most accurate way to prepare a route: you go to each point and fix it there.

1. On the Mission map, click **"Place from your phone"** and scan the **QR code** with your phone (or send yourself the link with **"Copy link"**). Log in with your Gamifier account if it asks you to.

![Place from your phone panel with the QR code and the Copy link button](/img/gamifier-colocar-desde-el-movil-qr.png)

2. Tap a Challenge in the list, go to its place and press **"I am here: fix this Challenge"**. Allow location if the browser asks.

![List of the Mission's Challenges on the phone](/img/gamifier-colocar-desde-el-movil-lista.png)

3. Wait a few seconds and look at the **accuracy**: **Good** (green), **Fair** (orange) or **Poor** (red). If it isn't good, move somewhere more open and press **"Read again"**.

![GPS reading with good accuracy, the address and a small map with the circle](/img/gamifier-colocar-desde-el-movil-lectura.png)

4. Press **"Save and next Challenge"**. Repeat until you see **"All the Challenges of this Mission are placed!"**.

![Final screen: all the Mission's Challenges are placed](/img/gamifier-colocar-desde-el-movil-fin.png)

:::warning It saves where the phone is
If you try this screen from home and save, the Challenge moves to your home. You can place it again later from the Mission map.
:::

## Good to know 👑

- New Challenges start **with no location**. When you place the first one in a Mission, the Mission starts showing its Challenges on the Player's map.
- Challenges with an **indoor floor plan** or a **QR code** can't be moved from the Mission map or from the phone: they are changed on their page (see [Challenge Locks and Map](./bloqueos-mapa.md)).
- [Points of Interest](../aventuras/mapas-poi.md) are placed with the same search box and the same map, with no circle or distance.
- [Check Adventure](../aventuras/comprobar-aventura.md) warns you if a Challenge requires being at a place and isn't placed properly.

## What the Player sees 🎮 {#como-lo-ve-el-player}

The Player taps the play button: if they are inside the circle, the Challenge opens. If not, a notice tells them how far away they are, with the **"Try again"** button.

A phone's GPS is never exact, especially in narrow streets. That is why the Webapp **allows for the GPS error** (up to 30 m) and no Challenge requires being closer than 15 m. If the signal is very poor, it explains it: "Your GPS is not very accurate (±95 m). Go somewhere open, wait a few seconds and try again."

![Low GPS accuracy notice in the Webapp, with the Try again and Close buttons](/img/webapp-gps-poca-precision.png)

### Testing it from home {#estoy-probando}

If you play with the account that manages the Adventure, that same notice has one more button: **"I am testing: skip the location"**. It opens the Challenge even if you are far away. Only you can see it: Players never do.

![Notice for being far from the Challenge, with the I am testing button that only the person managing the Adventure sees](/img/webapp-fuera-de-zona-probando.png)

## Keep learning

- The map the Player sees, routes and style: [Maps and Points of Interest](../aventuras/mapas-poi.md).
- Each Mission's map: [Mission maps](../misiones/mapas.md).
- Turning on the location permission: [GPS & camera permissions](../webapp/recuperacion-permisos-gps-camara.md).
