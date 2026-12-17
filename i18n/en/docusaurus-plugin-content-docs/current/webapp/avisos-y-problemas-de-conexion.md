---
sidebar_position: 4
title: 🔔 App notices and connection problems
description: What the AdventuriQ Webapp's notices mean (offline, server not responding, GPS, Google window blocked, new version) and what to do in each case without losing a single play.
keywords: [notices, errors, connection, server, retry, offline, google, gps, new version, update, webapp, player, adventuriq]
---

# 🔔 App notices and connection problems

When something goes wrong (you lose signal, the server is slow to respond, the GPS can't find your position…), the Webapp **tells you what's happening and what you can do**. And most importantly: **your plays aren't lost**, even if the server fails just as you send an answer.

:::info 🎮 For the Player
This page describes the Player's experience in the Webapp. The **Game Master** doesn't need to set anything up: it works in every Adventure, downloaded or not. At the end of the page there is a section with what's worth mentioning in your briefing.
:::

## 🎯 What it's for

- **Knowing what happened**: the notice gives the real reason (offline, server unavailable or no permission), not a generic error.
- **Not losing plays**: if your answer doesn't reach the server, it's saved on the device and sent automatically later.
- **Always having a way out**: retry, go back to the Missions or reload, instead of being stuck on a grey screen.

## 📣 What the notices look like

The app's notices appear **at the top, below the top bar**, in large text.

| Type of notice | How it closes |
|---|---|
| **Error or warning** (red or orange) | **It doesn't go away on its own**: it stays until you tap the **X**, so you can read it calmly. |
| **Success** (green, with ✓) | It closes on its own after a few seconds. It appears when something has gone well: the Adventure has been downloaded, you have changed your language or your details, your vote has been saved, you have joined a Clan… |
| **Informational** | It closes on its own after a few seconds. |

- **No repeated notices.** If the same notice comes up again, it's shown only once, with a counter (for example, «x3»).
- **Several notices at once.** With several notices open, «N more notices · Close all» appears.
- **An open notice doesn't block anything.** You can keep using the screen underneath.

![Red app notice below the top bar, with the x2 counter and the X to close it](/img/webapp-avisos-contador.png)

![Green success notice: Language updated](/img/webapp-aviso-exito.png)

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-varios-cerrar-todos.png — Dos avisos abiertos a la vez con «N avisos más · Cerrar todos» -->

:::note App notices ≠ Adventure notices
This page only covers the app's own notices: connection, server, GPS, files, access and new version. The Adventure's own notices (a Challenge's result, «Mission complete», «News after syncing»…) don't change.
:::

## 🔌 If something doesn't load

The notice tells you the real reason (offline, server unavailable or no permission) and the screen gives you the **Retry** button. For example, when you open the Mission list and the server isn't responding:

1. A red notice appears at the top: «The server isn't responding right now. Please try again in a moment.». The **Retry** button appears on the Missions card.
2. The notice stays visible until you tap the **X**.
3. Tap **Retry**: once the server is available again, the Missions load.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-servidor-no-responde.png — Lista de Misiones con el aviso rojo arriba y el botón Reintentar -->

### If a screen can't be shown

Instead of a grey screen, the **«Something went wrong on this screen»** panel appears with three buttons: **Retry**, **Back to Missions** and **Reload**.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-panel-recuperacion.png — Panel «Algo no ha ido bien en esta pantalla» con Reintentar, Volver a las Misiones y Recargar -->

Long waits («Checking answer…») give you **Keep waiting** or **Exit**.

## 💾 Your plays aren't lost

If the server doesn't respond or the connection hangs while you're sending an answer, the play **is saved on your device and sent automatically** as soon as possible. Before, this only happened when there was no connection.

1. You answer a Challenge and tap the send button.
2. The server fails: the play is saved on the device and you see your result with **Continue**, as usual.
3. In the top bar, the **cloud icon** shows how many plays are still waiting to be sent.
4. When the server is back, the play is sent automatically and the **«News after syncing»** window appears.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-jugada-pendiente.png — Resultado de un Reto con jugadas pendientes (icono de la nube con número) -->

For a saved play to be sent, all you have to do is open the app again with a connection. You'll find all the details in [Playing offline](./jugar-sin-conexion.md#-syncing).

### When you stay on the Challenge

If your answer couldn't be sent, or the Challenge requires a [Key](../aventuras/llaves-digitales.md) you don't have, you stay on the Challenge with a notice instead of moving on to the result screen.

## 🆕 New version of the app

When there's a new version, the **«A new version of the app is available.»** notice appears with the **Update** button. It never appears in the middle of a Challenge.

1. Tap **Update** (you need a connection).
2. **«Updating the app…»** appears while the new version downloads. It may take a few seconds, depending on your connection.
3. The app reopens on its own, already on the new version.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-version-nueva.png — Aviso «Hay una versión nueva de la app» con el botón Actualizar -->
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-actualizando.png — Aviso «Actualizando la app…» tras pulsar Actualizar -->

If the download doesn't finish (for example, the connection drops), the app reloads anyway within a minute at most, and the notice will come up again later.

:::tip If you don't see what's new after updating
Close the app and open it again.
:::

## 🔑 Signing in with Google

1. On the sign-in screen, tap **Sign in with Google**.
2. The Google window opens so you can choose your account, even if the browser didn't have a Google session open.
3. If the browser blocks the window, the notice «The Google window couldn't be opened. Allow pop-ups for this page and try again.» appears. Allow pop-ups and tap the button again.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-avisos-google-ventana-bloqueada.png — Pantalla de acceso con el aviso de ventana de Google bloqueada -->

## 📍 GPS Challenges

While the app is looking for your position, it tells you on screen. If it can't get it, it explains what to do and you can try again. If your GPS is not very accurate, go somewhere open and tap **Try again** (see [Challenge location](../retos/ubicacion-del-reto.md#como-lo-ve-el-player)). If the problem is the location permission, see [GPS & camera permissions](./recuperacion-permisos-gps-camara.md).

## 🛠️ For the Game Master

There's nothing new in the Gamifier, but it's useful to know for your Adventure's briefing:

- A play made with poor coverage **is no longer lost**: it's saved on the Player's device and sent automatically.
- If a Player shows you a red or orange notice that won't go away, they just need to tap the **X**. In the meantime they can keep playing.
- If a Challenge requires a Key the Player doesn't have, the Player stays on the Challenge with the corresponding notice. This now works the same way in every Challenge type.

## 📚 Keep learning

- Playing with no signal and syncing later: [Playing offline](./jugar-sin-conexion.md).
- Turning location or camera back on: [GPS & camera permissions](./recuperacion-permisos-gps-camara.md).
- Earning and opening Keys: [Digital Keys](../aventuras/llaves-digitales.md).
