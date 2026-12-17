---
sidebar_position: 6
title: 📺 The Adventure's Live Dashboard
description: Project everything happening in your Adventure in real time on a big screen — a ranking with confetti, a points orb, live activity, Teams, Digital Objects awarded and an optional countdown with a closing gong.
keywords: [dashboard, ranking, live, projector, events, big screen, countdown, orb, teams, adventuriq]
---

# 📺 The Adventure's Live Dashboard

:::info 🌐 Who can use this
The panel is opened by the **Game Master** or the **Game Designer** from the Gamifier. **Players** do not interact with it: they play the Adventure from the Webapp as usual and see their progress reflected on the projected screen almost instantly.
:::

The **Live Dashboard** is a real-time visual panel designed to be **projected on a big screen** while the Players play your Adventure on their phones: a player ranking, activity as it happens, rankings by Mission and by Team, Digital Objects awarded and an optional **countdown** with a closing gong. It updates itself — all you have to do is project it.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-general.png — Dashboard completo proyectado: cabecera con orbe + QR + ranking + actividad + equipos -->
![The full Live Dashboard with the header, the points orb, the join QR code, the ranking and the live activity](/img/modo-arena/dashboard-live-general.png)

:::tip Not to be confused with live Arena mode games
Although the Live Dashboard lives in the same viewer (`live.adventuriq.com`), it **does not require turning on Live Mode or creating any session**: it works with **any Adventure** — published or in Draft — that is played the normal way from the Webapp. It is a scoreboard for the event, not a game mode.
:::

## 🚀 Opening the Live Dashboard

1. Go to the Gamifier's **list of Adventures** and open the Adventure.
2. Click the **"Live Dashboard"** button (panel icon, next to Ranking and Game Board). It is available on every Adventure.
3. `live.adventuriq.com/dashboard/{GamePIN}` opens in a new tab. If it is the first time on that device, sign in with your Game Master or Game Designer account (the same login as the AdventuriQ Arena viewer; you are only asked once per device).
4. Project the tab on the big screen. The panel refreshes itself (every 30 seconds by default).

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-boton-gamifier.png — Ficha de la Aventura en el Gamifier con el botón "Dashboard Live" -->
![The Adventure's page in the Gamifier with the "Live Dashboard" button](/img/modo-arena/dashboard-live-boton-gamifier.png)

The panel's background is the **Adventure's header image**, with the title large and centered. With the selector in the corner you can change the panel's **language** (ES / EN / CA / FR).

**What if the Adventure is in Draft?** The panel works just the same, but the header shows the **"DRAFT"** label instead of "LIVE" — very handy for preparing and rehearsing the projection before you publish.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-borrador.png — Cabecera de una Aventura en Borrador con la etiqueta "BORRADOR" -->
![The Live Dashboard header of an Adventure in Draft with the "DRAFT" label](/img/modo-arena/dashboard-live-borrador.png)

:::note This button replaces the old "HTML Ranking"
If you used to use the Gamifier's **"HTML Ranking"** button, it no longer exists: the Live Dashboard replaces it with much more information, in real time.
:::

## 👀 What the panel shows

Everything updates automatically with each refresh:

- **Adventure ranking**: the top players with their avatar, name, Challenges completed and points. When the number 1 spot changes, the panel celebrates with **confetti**.
- **Points orb**: a glass container filled with animated golden liquid. The liquid level is the Adventure's **overall progress**, and the **total points** of all Players are shown inside.
- **Live activity**: the latest Challenges completed — who, which Challenge, how many points and how long ago.
- **Rankings by Mission**: the top 5 of each Mission, with the same data as the general ranking.
- **Teams**: the Team ranking as a percentage (the same % Players see in the Webapp), with their points total and number of players.
- **Challenge thermometer**: the **star** Challenge (the most played) and the **toughest** Challenge (the one with the lowest success rate).
- **Digital Objects**: how many units of each Object have been awarded, with its image. By default only those already awarded are shown (you can switch to **"All"**), and you can toggle between **grid** and **list** view with the controls in its corner.
- **Players active now**: the Players with activity in the last ~10 minutes, compared with the total.
- **Join QR code + GamePIN**: so latecomers can get in from their phones by scanning the screen itself.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-orbe-puntos.png — Detalle del orbe de puntos con el líquido dorado animado -->
![Close-up of the points orb with the animated golden liquid and the total points](/img/modo-arena/dashboard-live-orbe-puntos.png)

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-misiones-objetos.png — Sección de Rankings por Misión + Objetos Digitales en cuadrícula -->
![Rankings by Mission and the Digital Objects panel in grid view](/img/modo-arena/dashboard-live-misiones-objetos.png)

## ⚙️ Configuring the panel

Click the **gear icon** (top-right corner) to adjust:

- **Players in the ranking**: from 3 to 50 (10 by default). The live activity shows the same number of entries.
- **Refresh (seconds)**: how often the panel updates, from 10 to 300 seconds (30 by default).
- An optional **countdown**: visible yes/no and duration in days, hours, minutes and seconds.

Changes apply instantly and **are remembered in that browser**: each screen or projection computer can have its own settings without affecting the others.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-ajustes.png — Rueda dentada abierta con los ajustes: ranking, refresco y cuenta atrás -->
![The Live Dashboard settings panel with players in the ranking, refresh and countdown](/img/modo-arena/dashboard-live-ajustes.png)

## ⏱️ The countdown

If you set the countdown to **Visible**, enter the duration and click **Save**, the timer appears **in large type below the header** and starts counting down. The **last minute** is shown in red, and when it reaches zero a **gong peal** sounds and the timer keeps flashing at 00:00:00.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-cuenta-atras.png — Cuenta atrás visible en grande bajo la cabecera -->
![The Live Dashboard countdown in large type below the header](/img/modo-arena/dashboard-live-cuenta-atras.png)

During the event you can **control the timer without the audience noticing**: when you hover over it, three buttons appear (invisible otherwise):

- **Pause / Resume**: freezes the remaining time (the display dims and shows a pause symbol) and resumes from where it left off. The pause even survives a page reload.
- **Restart**: starts again from the configured duration — ideal for activities played in rounds.
- **Set to zero**: cuts the time off instantly, with the gong peal and 00:00:00 in red, as if time had run out.

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-cuenta-atras-controles.png — Cuenta atrás con el ratón encima mostrando los botones pausar/reiniciar/a-cero -->
![The countdown with the pause, restart and set-to-zero controls visible on hover](/img/modo-arena/dashboard-live-cuenta-atras-controles.png)

:::note The countdown is for show
Reaching zero **does not close the Adventure or lock anything**: it is a way to liven up the event. Pausing and restarting only affect the timer on that screen. For the gong to sound, the browser must allow audio (clicking "Save" already enables it); if the browser has muted the tab, it will not sound.
:::

## 🧭 Good to know

- The Dashboard is **read-only**: it does not let you moderate or change anything in the Adventure.
- The orb level (overall progress) is the **average number of Challenges completed per player** out of the Adventure's playable Challenges.
- You can open the panel directly with `https://live.adventuriq.com/dashboard/{GamePIN}` (the same GamePIN players use to join the Adventure), and it accepts `?top=15&refresh=20` in the URL to set the settings when it opens.

## 📚 Keep learning

- The Adventure's full metrics, Player by Player: [Ranking](../metricas/clasificacion.md) and [Game Board](../metricas/game-board.md).
- If what you want is to run a **live quiz show** led by a moderator: [Arena mode](./index.md).
- How Players join with the GamePIN or the QR code: [Accessing an Adventure](../aventuras/acceder-a-una-aventura.md).
