---
sidebar_position: 10
title: 🗺️ Maps and Points of Interest
description: Setting up the map and the Points of Interest (POI) of an Adventure in AdventuriQ — geolocation, illustrated map, image map, prizes on the map, playing from the map, "Directions" and Challenge by Challenge mode.
keywords: [adventure, map, geolocation, google maps, illustrated map, image map, poi, point of interest, directions, route, navigation, digital objects, challenge by challenge, calendar, gamifier, webapp, adventuriq]
---

# 🗺️ Maps and Points of Interest

Every Adventure can have an **Associated Map** that is shown to the Player in the Webapp, and optionally **Points of Interest (POI)** that enrich the map experience with extra information. The map can be a Google Maps map with real coordinates (geolocation) or a custom image.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Does your Adventure use maps? 👑 {#usa-mapas}

When you [create the Adventure](crear-aventura.md#como-construirla) you say whether it will use maps. You can change it whenever you want on its page, in **Adventure Options**, with the **"This Adventure uses maps and GPS"** switch (also from the header of the [builder](constructor-de-aventuras.md#mapas)).

![Adventure Options with the This Adventure uses maps and GPS switch turned on](/img/gamifier-usa-mapas-interruptor.png)

With the switch off, [basic mode](../gamifier/modo-basico-y-experto.md) hides the map and location of the Adventure, its Missions and its Challenges. Nothing is deleted, whatever is already in use stays visible and in expert mode you see everything.

## Map types 👑

When creating a map for the Adventure, the Game Master chooses between three types:

| Type | Description | Use case |
|---|---|---|
| **Image map** | A custom image (graphic) shown as a map. | A building floor plan, a fantasy map, the layout of a trade fair venue, visual clues. |
| **Google Maps map** | An interactive Google Maps map with Latitude/Longitude coordinates. | Urban treasure hunts, tourist routes, outdoor events. |
| **Inherited** | A map that builds itself, with the points of all the Adventure's geolocated Challenges plus the POIs. | Routes where every Challenge already has its location and you want to see them all together without setting anything else up. |

### Image map

The image map lets you use any graphic as the Adventure's visual map. It has no geolocation features — it is purely visual. The GM uploads the image and gives it an identifying title.

It does not have to be a literal map: it can be a clue, a diagram, an aerial photo or any visual element that guides the experience.

### Google Maps map (geolocated)

The geolocated map uses Google Maps with Latitude/Longitude coordinates. The geolocated Challenges in this Adventure's Missions can **inherit their coordinates** and be drawn as markers on the Adventure's map, bringing all the game's locations together in a single view.

Each marker uses the **Color** of the Mission the Challenge belongs to, so you can tell at a glance which Challenges belong to which Mission.

### Inherited (points of geolocated Challenges) {#mapa-heredado}

The inherited map is built **automatically** from the points of **all the Adventure's geolocated Challenges** (Challenges with a Location of type **Geolocation** or **Geolocation + QR**, from all its Missions) plus the **POIs**, and draws them all together on one map. There are no coordinates to enter: **it only needs an identifier**.

Missions can also have their own inherited map, built only from that Mission's Challenges: see [Mission maps](../misiones/mapas.md#mapa-heredado).

## Setting up the map 👑

The **Map** section is on the Adventure page (the **Map** entry in the side index; Points of Interest have their own entry, **POIs**).

![Map section in the Gamifier — map type selector, Identifier field and Create Map and Link to the Adventure button](/img/gamifier-aventura-mapa.png)

![Map type drop-down open with the three options: Geolocation, Inherited (points of geolocated Challenges) and Image map](/img/gamifier-mapa-tipo-desplegable.png)

The available fields are:

| Field | Description |
|---|---|
| **Map type** | Selector: **Geolocation** (Google Maps), **Inherited (points of geolocated Challenges)** or **Image map**. Once the map is created, its type cannot be changed: to use another one, delete the map and create it again. |
| **Identifier** | The map's title or identifying name (free text). |
| **Image map** | If the type is "Image map", the field for uploading the image. |
| **Latitude / Longitude** | If the type is "Geolocation", the coordinates of the map's center. The "Inherited" type does not need them. |

The **Save changes** and **Delete Map** buttons let you manage the setup.

:::tip 👑 If you do not assign a map
While the Adventure has no map, the Gamifier warns you that **one will be generated by default** from the Challenges' geolocated points. For that, **all** Challenges need a Location of type Geolocation or Geolocation + QR.
:::

### Restrictions

At Adventure level, maps **cannot be locked** with alphanumeric codes or QR codes. This locking feature is only available at Challenge level.

The Adventure's map can also be reached from the **Map** tab in the Webapp's bottom navigation bar, as well as from the Missions view.

## Points of Interest (POI) 👑

![POIs section in the Gamifier — list of Points of Interest created for the Adventure with the New POI button](/img/gamifier-aventura-pois.png)

A **POI** (Point of Interest) is an informational marker that appears on the Adventure's geolocated map. Unlike Challenges, POIs have **no interaction** with the Player — they are purely informational.

### Setting up a POI

Each POI is set up with the following fields:

| Field | Description |
|---|---|
| **Title** | Name of the point of interest, shown on the map. |
| **Description** | Descriptive text shown when the marker is tapped. |
| **Image** | Image associated with the POI. |
| **Location** | The point on the map. Search for the address, click on the map or paste coordinates, and click **Save location**. It works the same way as in [Challenges](../retos/ubicacion-del-reto.md#ficha), with no circle or distance. |

POIs are created and managed in the **POIs** section of the Adventure page (the **POIs** entry in the side index), with the **+ New POI** button. Each POI has its own page with a header and side index, just like the Adventure. You can create as many as you need to enrich the map experience. The **POIs** section is only shown in [expert mode](../gamifier/modo-basico-y-experto.md), or also in basic mode if you already have one.

POIs are **not required**. If you use them, [Check Adventure](comprobar-aventura.md) checks that each one has a title in every language and is placed on the map (otherwise the Player doesn't see it).

![Check Adventure on a Point of Interest: the title in English is missing and it is not placed on the map](/img/gamifier-comprobar-aventura-poi.png)

:::tip 👑 For the Game Master
Use POIs to mark landmarks, facilities (toilets, café, information point), places of cultural interest or any relevant spot the Player should know about but where there is no Challenge to complete. In an urban treasure hunt, for example, a POI can mark "There is a fountain here" or "Meeting point".
:::

## Player's map 👑 {#mapa-del-player}

On the Adventure page, inside **Adventure Options**, the **"Player's map"** block decides how the Player sees the geolocated map, what they can do from it and what they see as soon as they enter the Adventure.

![Player's map block in the Adventure Options: Map style with Illustrated, night selected, the Use the brand colours toggle on, Prizes on the map with Surprise cube selected and When entering the Adventure, open with Missions selected](/img/gamifier-aventura-mapa-del-player.png)

| Option | Values | What it does |
|---|---|---|
| **Map style** | **Illustrated, day** (default), **Illustrated, night** or **Classic** | The illustrated map is a drawn map, with a tilted camera, 3D buildings and the Challenge points as medallions with their image. The classic one is the familiar Google map. |
| **Use the brand colours** | Toggle, off by default. Only appears with an illustrated style | The ground, buildings and streets take on a shade of the brand color, and the avenues the accent color. Water and parks do not change. |
| **Prizes on the map** | **Don't show** (default), **Surprise cube** or **Object on display** | What the Player sees on the point of a Challenge that gives Digital Objects: nothing, a cube with a "?" that does not reveal the Object, or a thumbnail of the Object. Applies to the whole Adventure. |
| **When entering the Adventure, open** | **Missions** (default), **Map** or **Challenge by Challenge** | The first screen the Player sees on entering. If the Adventure has no map, **Map** opens on Missions. **Challenge by Challenge** takes the Player from one Challenge to the next with no lists: see [Challenge by Challenge](#reto-a-reto). Each Mission has its own option, independent of this one: [Opening the Mission on its map](../misiones/mapas.md#abrir-la-mision-en-su-mapa). |

:::info The illustrated day map is now the default map
Every Adventure uses the **Illustrated, day** style until you choose another one, including those you created before this option existed. If you prefer the familiar Google map, choose **Classic**.
:::

To set it up:

1. Go to **Adventures** and open the Adventure page.
2. In the index on the left, click **Adventure Options** and scroll down to the **"Player's map"** block.
3. Choose the **Map style**, the **Prizes on the map** and what opens on entering the Adventure.
4. Click **Save Adventure**.

### A different prize on one Challenge

On each Challenge's page, in the **Options and availability** section, the **"Prize on the map"** option lets that Challenge show its prize differently from the rest of the Adventure. It is covered in [Challenge locks and map](../retos/bloqueos-mapa.md#premio-en-el-mapa).

:::note What it needs
- The Adventure has a **geolocated map** with the Challenges located on it. The illustrated map and "Directions" do not apply to the **image map**.
- Prizes on the map are only shown on Challenges with a location that give **Digital Objects**.
:::

:::tip 👑 With very light brand colors
With very light brand colors (yellows, for example), the illustrated night map with the brand colors can look unnatural. In that case it is best to leave the toggle off.
:::

## ⏭️ Challenge by Challenge {#reto-a-reto}

In an Adventure with **a single Mission**, you can have the Player go straight from one Challenge to the next, without going through the Mission list, the Mission cover or the Challenge list. It is ideal for linear routes and for calendars (one Challenge a day).

### Turning it on 👑

1. Go to **Adventures** and open the Adventure page.
2. In the side index, click **Adventure Options** and scroll down to the **"Player's map"** block.
3. Under **"When entering the Adventure, open"**, choose **Challenge by Challenge**.
4. Click **Save Adventure**.

![When entering the Adventure, open block with Challenge by Challenge selected and its explanation below](/img/gamifier-aventura-abrir-reto-a-reto.png)

**Challenge by Challenge** can only be chosen if the Adventure has **a single active Mission**; Missions in draft do not count. If that is not the case, the option appears disabled with the notice "«Challenge by Challenge» can only be chosen if the Adventure has a single active Mission (not in draft). It currently has N.".

![The Challenge by Challenge option disabled in an Adventure with four active Missions, with the requirement notice](/img/gamifier-aventura-reto-a-reto-no-disponible.png)

If you choose it and the Adventure later ends up with more than one active Mission, the Gamifier warns you that, while that is the case, the Player sees the usual Mission list. The option is not lost: it works again as soon as there is only one active Mission.

### How the Player plays it 🎮

1. They enter the Adventure and tap **Go** on its cover: they go straight to the **first pending Challenge**, following the Mission's order.
2. They play the Challenge. After the result (and the Digital Objects, if any), **the next** pending Challenge opens.
3. At any time they can tap **Logbook**, on the Challenge detail or on the result screen, to see their points, the Chest, the Gallery or the Ranking. The **"Keep playing"** button takes them back to the game.
4. When they finish the last Challenge, they see the end of the Mission (its Digital Objects, if any) and, if that ends the Adventure, the **end of Adventure** screen. Then comes the Logbook with **"You have completed the Adventure!"**.

![Detail of the first Challenge in Challenge by Challenge, with the Logbook button at the top right and Go at the bottom](/img/webapp-reto-a-reto-detalle.png)

![Logbook in Challenge by Challenge mode: Challenges completed, points, Chest and Gallery, and the Keep playing button at the bottom](/img/webapp-reto-a-reto-bitacora.png)

![Logbook after finishing the Adventure in Challenge by Challenge: Challenges completed, points, position, The End pill and the text You have completed the Adventure](/img/webapp-reto-a-reto-fin.png)

- Challenges they cannot play yet (they are missing the [Digital Key](./llaves-digitales.md) or the Challenges are outside their dates) **are skipped** and the Player moves on to the next one they can play. If only Challenges like that are left, they stay on the Logbook with the notice "The Challenges you have left cannot be played yet: they need a Key you do not have yet or they are not available right now.".
- If they go back into an Adventure that has already finished, they go straight to the Logbook.

### Challenges that open later on (calendars)

With Challenge by Challenge you can build an Adventure "by days", like an Advent calendar with one Challenge a day. There is nothing new to set up: on each Challenge use the existing **visibility** and **play dates** (the Challenge's **Options and availability** section). For example, turn off **The challenge is visible** and choose the date from which it will be shown; or turn off **The challenge is playable** and choose from when until when it can be played.

![Options and availability of a Challenge with The challenge is visible turned off and the date from which it will be visible: 05/12/2026 at 12:00 AM](/img/gamifier-reto-visible-desde-fecha.png)

When the Player has played all the available Challenges and the next one opens on a future date, the Logbook tells them: **"You have played the available Challenges. The next one opens on December 2."** If the Challenge opens at a specific time, it includes it ("…on December 2 at 10:00"). The **"Keep playing"** button stays: when they come back another day, it takes them straight to the Challenge that has opened.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-reto-a-reto-siguiente-fecha.png — Bitácora del modo con «Ya has jugado los Retos disponibles. El siguiente se abre el …» y Seguir jugando -->

- The date announced is that of the pending Challenge that opens first. If a Challenge is visible from one day but cannot be played until a later one, the day it can be played is the one that counts.
- The date is shown in the language of the Player's app and in their device's time.
- If what is left will not open just by waiting (it needs a Key the Player does not have, or its play period has already ended), the general notice about Challenges that cannot be played yet is shown.

### Good to know

- **Arena mode.** In a live game the moderator is in charge: the Adventure is played as usual.
- **Challenge by Challenge takes priority over the Mission map.** Even if the Mission is set to [open on its map](../misiones/mapas.md#abrir-la-mision-en-su-mapa), it is played Challenge by Challenge.
- **Challenges that can be repeated** (Fortune Wheel, Word Cloud): they count as done as soon as they are played once, and Challenge by Challenge does not open them again.
- **Duplicating** the Adventure and **exporting/importing** the Adventure keep the option.

## How it relates to Mission maps

The Adventure's map is **independent** of the maps set up in each Mission. However, the Missions' geolocated Challenges can inherit their coordinates and be drawn as markers both on the Adventure's map (overall view) and on their own Mission's map (local view).

For more details on setting up maps at Mission level, see [Mission maps](../misiones/mapas.md).

## What the Player sees 🎮 {#como-lo-ve-el-player}

The Player opens the Adventure's map from **Map**: in the bottom navigation bar in portrait and in the side menu in landscape. If you have chosen it in the Gamifier, the Adventure opens straight on the map.

- With an **image map**, they see the map image in a full-screen viewer with zoom. There are no points or routes.
- With a **geolocated map**, they see the map you have chosen (if you have not chosen anything, the illustrated day map) with the Challenge points and the POIs.

:::note What the Player needs
**Location** permission and an **Internet connection**: the illustrated map and routes do not work offline.
:::

### Illustrated map and classic map

The button at the top right of the map, always visible, switches between **"Classic map"** and **"Illustrated map"**.

![Illustrated night map with the brand colors: the Challenge points as medallions with their image, surprise cubes on those that give a prize, the Classic map button at the top and the quality, see all points and center buttons on the right](/img/webapp-mapa-ilustrado-noche.png)

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-mapa-ilustrado.png — Mapa ilustrado de día con medallones -->

| Map | How the points look | Its own buttons |
|---|---|---|
| **Illustrated** | Medallions with the Challenge's image. | **Map quality** (gear: automatic, high, medium or low), **See all points** and **center on your position**. |
| **Classic** | Pins in the point's color with its order number inside. The tip marks the exact spot. The starting point has a star and the last one a flag. | — |

On both maps, the Player's position appears as a dot in the brand color.

![Classic map in landscape: numbered pins, the starting point with a star, surprise cubes on the Challenges that give a prize and the side menu with Missions, Map, Logbook and Info](/img/webapp-mapa-chinchetas.png)

The illustrated map's quality adjusts itself to the device's power. If the device cannot handle the illustrated map, the classic one is shown.

### What each point means

| The Player sees… | What it means |
|---|---|
| A **cube with a "?"** or an **Object thumbnail** | The Challenge gives a Digital Object and you have turned on prizes on the map. It shows on both maps and disappears as soon as the Player plays that Challenge. |
| The point **dimmed and with a check mark** | The Challenge has already been played. |
| A **flag** | The Challenge belongs to a finished Mission or Adventure. |

![Map centered on a Challenge already played: point 6 appears dimmed with a green check mark, and another pending point keeps its surprise cube](/img/webapp-mapa-premios-y-check.png)

### A point's card

Tapping a point opens its card: the Challenge's image at the top, the title, a notice if they have already done it, the prize if it is shown (for example, "There is a surprise prize here") and the description. Below are the **"Play"** and **"Directions"** buttons. If the description does not fit, a down arrow appears so they can keep reading. The card closes with the **✕** at the top right.

![Card of a map point: Challenge image, title, There is a surprise prize here notice, description and the Play and Directions buttons, with the close X at the top right](/img/webapp-mapa-ficha-jugar.png)

### Playing from the map

1. The Player taps the point of a pending Challenge: its card opens.
2. They tap **"Play"** and go straight to the Challenge. The button only appears if the Challenge can be played at that moment.
3. When they finish (result, Objects and, if the Challenge closes the Mission, its ending), the Webapp goes back to the same map, centered on that point, which now appears dimmed with its check mark.

This way the whole Adventure can be played from the map. It works from any map: the Adventure's, a Mission's or a Challenge's. If the Player started the Challenge from the list, they go back to the list, as usual.

- Maps opened from the cover of the Adventure, a Mission or a Challenge have a **"Logbook"** button.
- In landscape, the side bar has an **arrow to go back** to the Adventure's (or the Mission's) entry screen.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-mapa-bitacora.png — Mapa abierto desde una portada con el botón «Bitácora» -->

### "Directions" and navigation mode

1. On the map, the Player taps a point and then **"Directions"**: the Webapp draws the route from their position to the point, with the **Distance** and the **Time**.
2. They choose **Walk** (default), **Drive** or **Bike**.
3. They tap **"Start"**: the map follows them, facing the way they are walking, erases the stretch already covered and updates the distance and time left.
4. On arrival, **"You have arrived!"** appears and, if the Challenge can be played, the **"Play"** button.

![Walking route drawn on the map from the Player's position to the point, with the panel showing Walk, Drive and Bike, the distance, the time and the Start and Go with Google Maps buttons](/img/webapp-mapa-como-llegar.png)

![Navigation mode: the map turns towards where the Player is walking, only the remaining stretch of the route is left and the panel shows the distance and time left](/img/webapp-mapa-navegando.png)

![You have arrived panel with the name of the point and the Play button](/img/webapp-mapa-has-llegado.png)

- If the Player goes off the route, "Recalculating route…" appears and a new one is drawn from where they are.
- If they move the map with their finger, **"My position"** makes it follow them again.
- The panel's **✕** exits navigation.
- **"Go with Google Maps"** opens the route in the Google Maps app.

:::warning Where "Directions" works
The point has to be in **Spain (including the Canary Islands), Andorra or Portugal**. Outside that area, the panel says the route cannot be drawn and the "Go with Google Maps" button remains. Driving times do not take traffic into account.
:::

### Good to know

- **Which points are shown.** The Adventure's map does not show Challenges from Missions that are hidden, in draft or locked by a Key or code. Those from a Mission that is visible but not yet playable appear without "Play".
- **Battery.** Location stops being used when a Challenge covers the map or the Webapp goes into the background, and the screen stays on only while navigating.
- **When the phone is rotated** or the Player switches tabs within the Adventure, the route is kept.
- **Enlarged images.** Any image the Player enlarges (cover, Challenge, Gallery, prize) opens in the same full-screen viewer with zoom, with a notice and **Retry** if it does not load.

## Keep learning

- Placing the Challenges on the map: [Challenge location](../retos/ubicacion-del-reto.md).
- Maps at Mission level: [Mission maps](../misiones/mapas.md).
- General Adventure settings: [Adventure settings](./configuracion.md).
- The prize on the map for a specific Challenge: [Challenge locks and map](../retos/bloqueos-mapa.md#premio-en-el-mapa).
- The Player's Logbook: [Player's Logbook](./bitacora.md).
- The map with the phone held sideways: [The Webapp in landscape](../webapp/webapp-en-horizontal.md).
