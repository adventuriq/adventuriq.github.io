---
sidebar_position: 4
title: Locks and Map
---
# Challenge Locks and Map

In Challenges, there are **more** lock options than in Missions. Locks are always optional.

## Lock types



- **Alphanumeric code or QR**: as in Missions.
- **Distance to a geographic point**: using the GPS of mobile devices. See [how close the Player has to be](ubicacion-del-reto.md#distancia).

## Map component options

To place a Challenge on a real map (search for the address, choose how close the Player has to be or fix it from your phone), follow [Challenge location](ubicacion-del-reto.md). The **indoor floor plan** and the **QR** options are set on the Challenge's page, in [expert mode](../gamifier/modo-basico-y-experto.md).

| Option | Description |
|---|---|
| **Geolocation** | A Google Maps map with a Lat/Long position |
| **Image map** | An image as a graphic resource |
| **Geolocation and QR** | Geolocation + automatic code lock |
| **Image map and QR** | Image + automatic code lock |

## Prize on the map {#premio-en-el-mapa}

In the **Options and availability** section of the Challenge page, below **View Location**, the **"Prize on the map"** option decides what the Player sees on this Challenge's point on the map while it is still to be played:

| Value | What the Player sees on the point |
|---|---|
| **Same as the Adventure** (default) | Whatever you chose for the whole Adventure in the ["Player's map"](../aventuras/mapas-poi.md#mapa-del-player) block. |
| **Don't show** | Nothing. |
| **Surprise cube** | A cube with a "?" that does not reveal the Object. |
| **Object on display** | A thumbnail of the Object. |

![The Prize on the map option on a Challenge page, with Same as the Adventure selected and the options Don't show, Surprise cube and Object on display](/img/gamifier-reto-premio-en-el-mapa.png)

It only affects Challenges with a location that award a Digital Object. The prize disappears from the point as soon as the Player plays the Challenge.

## Lock combinations

The "Geolocation and QR" and "Image map and QR" options create an additional **Automatic Lock** by Alphanumeric Code / QR Code.

:::tip Example
You can take a player to a geographic point, require them to be within X meters of it, and then ask them for an Alphanumeric Code (the name of a statue), or have them scan a QR Code inside a venue.
:::
