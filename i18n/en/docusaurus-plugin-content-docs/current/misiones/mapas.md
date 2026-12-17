---
sidebar_position: 5
title: 🗺️ Maps
description: Setting up a Mission's map in AdventuriQ — geolocation, a map inherited from the Challenges or an image map, the identifier and how to make the Mission open directly on its map.
keywords: [mission, map, geolocation, inherited map, google maps, image map, geoposition, POI, open on the map, play from the map, gamifier, webapp, adventuriq]
---

# 🗺️ Maps

Each Mission can have an **associated map** that is shown to the Player in the Webapp. The map can be a map with real coordinates (geolocation), an **inherited** map built solely from the points of the Mission's Challenges, or a custom image that serves as a visual resource (a building floor plan, a fantasy map, a venue layout). The Mission's geolocated Challenges can inherit their coordinates and be drawn as markers on the map.

:::info 🎯 Combined view
This page combines the **Game Master's view** (settings in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Setting it up in the Gamifier 👑

The **Map** section of the Mission's details page (the **Map** entry in the side index) is below the End Conditions. The available fields are:

| Field | Description |
|---|---|
| **Map type** | Selector with three options: **Geolocation** (a map with Latitude/Longitude coordinates), **Inherited (points of geolocated Challenges)** or **Image map** (a custom visual resource). Once the map has been created, its type can no longer be changed: to use a different one, delete the map and create it again. |
| **Identifier** | Title or identifying name of the map (free text). Used as an internal reference. |
| **Image map (1200×1950)** | If the type is "Image map", the field to upload the image. Recommended size: 1200 × 1950 px. You can upload it with **Change image** or pick it from the **Media Library**. |

The **Save changes** and **Delete Map** buttons let you save the settings or delete the Mission's map.

![Mission map settings — map type, identifier, image map with the change image and media library buttons](/img/gamifier-mision-mapa-configuracion.png)

## Placing the Challenges on the map 👑

With the **"Mission map"** button, in the page header and next to its list of Challenges, you place **all the Mission's Challenges on a single map**, see the walking route between them and, if you like, fix them with your phone while you are at the place. It is explained in [Challenge location](../retos/ubicacion-del-reto.md#mapa-de-la-mision).

![Mission map with three Challenges placed and the walking route between them](/img/gamifier-mapa-de-la-mision.png)

When you place the first Challenge, if the Mission has no map, it is given an [Inherited](#mapa-heredado) one and the Player starts seeing its Challenges on it.

## Map types

### Geolocation

The geolocation map uses Google Maps with Latitude/Longitude coordinates. The Challenges in this Mission that have a geographic position set appear as markers on the map, using the **color** assigned to the Mission. Challenges with the "Is Start" or "Is End" indicators are shown with special little flags.

### Inherited (points of geolocated Challenges) {#mapa-heredado}

The inherited map is built **automatically** from the points of the Mission's geolocated Challenges (Challenges with a Location of type **Geolocation** or **Geolocation + QR**) plus the **Adventure's POIs**, and draws them all together on a single map. There are no coordinates to enter and nothing to upload: **all it needs is an identifier**.

![An Inherited map on the Mission's details page: the type appears locked, the identifier and the notice explaining where the points come from, with the Delete Map and Save changes buttons](/img/gamifier-mision-mapa-heredado.png)

:::tip 👑 If you don't assign any map
As long as the Mission has no map, the Gamifier warns you that **a default one will be generated** from the Challenges' geolocated points. For that, **all** the Challenges in the Mission need to have a Location of type Geolocation or Geolocation + QR.
:::

It's the type that best suits a route: each Challenge already has its place, and the Mission's map shows them together with no extra work. It also lets you [open the Mission directly on its map](#abrir-la-mision-en-su-mapa).

### Image map

The image map is a custom visual resource shown to the Player instead of a real map. Typical use cases: a building floor plan with the rooms where the Challenges are, a fantasy map of a fictional world or the layout of a trade fair venue.

:::tip 👑 For the Game Master
The image map doesn't have to be a literal map. It can be any image that works as a clue, a visual guide or scene-setting for the Mission. An aged "treasure map", a circuit diagram or an aerial photo of the campus work just as well.
:::

## Restrictions

At Mission and Adventure level, maps **cannot be locked** with alphanumeric codes or QR codes. This map lock feature is only available at Challenge level.

The geolocated Challenges in Missions can **inherit their coordinates** and be drawn as markers on the Adventure's map (the level above), as well as on the Mission's own map.

## Open the Mission on its map {#abrir-la-mision-en-su-mapa}

You can make a Mission open **directly on its map**, instead of on the list of Challenges, so the Player plays all of it from the map: tap a point, play the Challenge and go back to the map.

### Setting it up in the Gamifier 👑

1. Go to **Adventures**, open the Adventure and, in its list of Missions, open the Mission's details page.
2. In the side index, click **Options and availability** and scroll all the way down to the **"When entering the Mission, open"** block.
3. Choose **Map**. The default option is **Challenges**.
4. Click **Save header**.

![The "When entering the Mission, open" block at the end of Options and availability, with the Challenges and Map options and Map selected](/img/gamifier-mision-abrir-en-mapa.png)

| Option | What the Player sees on entering the Mission |
|---|---|
| **Challenges** (default) | The list of Challenges, as usual. |
| **Map** | The Mission's map, with the points of its Challenges. |

:::note What it needs
- The Mission needs to have a **map** (the **Map** section of the details page) with the Challenges placed on it. If it doesn't, it opens on **Challenges** even if you chose **Map**.
- The block only appears in Missions that **have already been created**, because the map is assigned after the Mission is created.
- Missions that already existed keep opening on **Challenges** until you choose **Map**.
:::

This option is **independent** of the equivalent one for the Adventure (["When entering the Adventure, open"](../aventuras/mapas-poi.md#mapa-del-player)): an Adventure that opens on Missions can have Missions that open on their map, and vice versa. The exception is [Challenge by Challenge](../aventuras/mapas-poi.md#reto-a-reto): if the Adventure is played that way, it is played Challenge by Challenge even if the Mission is set to **Map**. **Duplicating** the Mission or the Adventure and **exporting/importing** the Adventure keep the option.

### How the Player plays it 🎮

1. The Player goes into the Mission and, after its cover, taps **Go**: the **Map** tab opens instead of the list of Challenges.
2. They tap the point of a pending Challenge and tap **"Play"**.
3. When they finish the Challenge (result, Digital Objects and, if it completes the Mission, its ending), they go back to the map, centered on that point, which now shows its check mark.

![A Mission opened directly on the Map tab: an illustrated night map with the Challenges' points and the bottom bar with Map selected](/img/webapp-mision-abre-en-mapa.png)

![Back on the map after playing a Challenge: the map centered on its point, which now shows the green check mark](/img/webapp-mision-vuelta-al-mapa.png)

The Player can switch to the **Challenges** tab whenever they like. If they play a Challenge from the list, they go back to the list when they finish, as usual. The Mission only takes them to the map **on entering**: if they switch to **Challenges**, they don't go back to the map until the next time they go into the Mission.

:::tip 👑 Challenges with no point on the map
Challenges that don't have a point on the map can only be played from the **Challenges** tab. If you choose **Map**, check that all the Challenges in the Mission are placed on it, or let Players know that some are in the list.
:::

## What the Player sees 🎮

The Player gets to the Mission's map from the **Map** tab in the Webapp interface, or lands straight on it if the Mission is set to [open on its map](#abrir-la-mision-en-su-mapa). If the Mission has a geolocation or inherited map, they see an interactive map with markers at the Challenges' locations. If it has an image map, they see the custom image in full screen.

On the geolocation map, the Player can open each point's details, play the Challenge from the map and ask for the route with "Directions", just like on the Adventure's map: see [What the Player sees](../aventuras/mapas-poi.md#como-lo-ve-el-player).

![Player's view — a Mission's image map showing a custom isometric floor plan](/img/webapp-mision-mapa.png)

## Keep learning

- Placing each Challenge where it belongs: [Challenge location](../retos/ubicacion-del-reto.md).
- Objects awarded on completing the Mission: [Digital Objects](./objetos-digitales.md).
- Description and texts: [Description](./descripcion.md).
- Map style, prizes on the map and opening the Adventure on the map: [The Player's map](../aventuras/mapas-poi.md#mapa-del-player).
- The other options in the Options and availability section: [Locks and Visibility](./bloqueos-visibilidad.md).
