---
sidebar_position: 5
title: 📺 The Adventure's Live Dashboard
description: Project everything happening in your Adventure in real time on a big screen — ranking with confetti, points orb, live activity, Teams, Digital Objects awarded and an optional countdown with a final gong.
keywords: [dashboard, ranking, live, projector, events, big screen, countdown, orb, teams, adventuriq]
---

# 📺 The Adventure's Live Dashboard

:::info 🌐 Who can use this
The dashboard is opened by the **Game Master** or the **Game Designer** from the Gamifier. **Players** do not interact with it: they play the Adventure from the Webapp as usual and see their progress reflected on the projected screen almost instantly.
:::

The **Live Dashboard** is a real-time visual panel designed to be **projected on a big screen** while Players play your Adventure on their phones: player ranking, activity as it happens, rankings by Mission and by Team, Digital Objects awarded and an optional **countdown** with a final gong. It updates itself — all you have to do is project it.

![Full Live Dashboard with the header, the points orb, the join QR, the ranking and the live activity](/img/modo-arena/dashboard-live-general.png)

:::tip Not to be confused with Arena mode live games
Although the Live Dashboard lives in the same viewer (`live.adventuriq.com`), **it does not require turning on Live mode or creating any session**: it works with **any Adventure** — published or in Draft — that is played normally from the Webapp. It is a scoreboard for the event, not a game mode.
:::

## 🚀 Opening the Live Dashboard

1. Go to the Gamifier's **Adventures list** and open the Adventure.
2. Click the **"Live Dashboard"** button (panel icon, next to Ranking and Game Board). It is available in every Adventure.
3. `live.adventuriq.com/dashboard/{GamePIN}` opens in a new tab. If it is the first time on that device, log in with your Game Master or Game Designer account (the same login as the AdventuriQ Arena viewer; it is only asked once per device).
4. Project the tab on the big screen. The dashboard refreshes itself (every 30 seconds by default).

![The Adventure's card in the Gamifier with the "Live Dashboard" button](/img/modo-arena/dashboard-live-boton-gamifier.png)

The dashboard's background is the **Adventure's header image**, with the title large and centered. With the selector in the corner you can change the dashboard's **language** (ES / EN / CA / FR).

**What if the Adventure is in Draft?** The dashboard works the same, but the header shows the **"DRAFT"** label instead of "LIVE" — very handy for preparing and rehearsing the projection before publishing.

![Live Dashboard header of an Adventure in Draft with the "DRAFT" label](/img/modo-arena/dashboard-live-borrador.png)

:::note This button replaces the old "HTML Ranking"
If you used the Gamifier's **"HTML Ranking"** button, it no longer exists: the Live Dashboard replaces it with much more information, in real time.
:::

## 👀 What the dashboard shows

Everything updates automatically with each refresh:

- **Adventure ranking**: the top players with avatar, name, Challenges done and points. When the number 1 changes, the dashboard celebrates with **confetti**.
- **Points orb**: a glass vessel with animated golden liquid. The liquid level is the Adventure's **overall progress**, and inside it shows the **total points** of all Players.
- **Live activity**: the latest Challenges completed — who, which Challenge, how many points and how long ago.
- **Rankings by Mission**: the top 5 of each Mission, with the same data as the overall ranking.
- **Teams**: Team ranking as a percentage (the same % Players see in the Webapp), with their points total and number of players.
- **Challenge thermometer**: the **star** Challenge (the most played) and the **toughest** Challenge (the one with the lowest success rate).
- **Digital Objects**: how many units of each Object have been awarded, with its image. By default only those already awarded are shown (switchable to **"All"**), and you can toggle between **grid** and **list** view with the controls in its corner.
- **Players active now**: Players with activity in the last ~10 minutes, against the total.
- **Join QR + GamePIN**: so latecomers can join from their phone by scanning the screen itself.

![Close-up of the points orb with the animated golden liquid and the total points](/img/modo-arena/dashboard-live-orbe-puntos.png)

![Rankings by Mission and the Digital Objects panel in grid view](/img/modo-arena/dashboard-live-misiones-objetos.png)

## 🖼️ Content views: Gallery, Wall, Voting and Word cloud

Below the header (and below the countdown, if visible) there are buttons to open **four full-screen content views**, designed for projecting. Each button carries a counter: "📷 Gallery · 42", "💬 Wall · 12", "⭐ Voting · 9", "☁️ Word cloud · 25".

![Live Dashboard header with the Word cloud button and its counter below the points orb](/img/modo-arena/dashboard-live-secciones-botones.png)

The buttons **only appear if the Adventure has that content**:

| Button | Appears if… | What it shows |
|---|---|---|
| **📷 Gallery** | A Player has shared a photo or a video | A mosaic with the photos and videos from Upload Photo Challenges, most recent first, with the author and how long ago. New ones come in with a small animation. |
| **💬 Wall** | There are Open Response Challenges set to be posted on the Wall | Cards with the author, the Challenge they are answering and the text in large type, readable from a distance. Most recent first. |
| **⭐ Voting** | The Adventure has [Voting between Players](./votaciones.md) turned on | Two columns: the **ratings ranking** (Players sorted by their average stars, with the votes received) and the **latest votes** (who receives it, vote type and stars). |
| **☁️ Word cloud** | There is a [Word Cloud](../retos/nube-de-palabras.md) Challenge in a published Mission | The cloud in large format, with the Challenge's question as a subtitle, growing live. If there are several Clouds, tabs appear to switch between them. |

If there is none of this, the Dashboard looks exactly as before.

Each view takes up the whole screen, keeps the **LIVE** (or **DRAFT**) label, **updates itself every 10-15 seconds** and has a **← Back** button (or the Escape key) that takes you back to the main dashboard just as it was; the dashboard keeps updating underneath. The usual language selector instantly re-translates Challenge titles, vote types and questions.

### The Gallery: zooming in and Slideshow mode

- **Click a photo or a video** → it is enlarged to full screen. Videos play with their usual controls and **with sound**. Close it with the ✕, with Escape or by clicking outside.
- **▶ Slideshow** (in the Gallery header) → the photos and videos go full screen on their own, one every ~6 seconds, with the author's name underneath. Ideal for a break or the prize-giving. New photos are added to the show as they come in. Videos play **muted**. Exit with a click or Escape.

In the mosaic, videos are shown paused with the ▶ badge.

:::info Voting is projected anonymously
On the big screen, **who cast each vote and the reason they wrote are never shown**. That information is still available to you in the Gamifier's [Game Board](../metricas/game-board.md).
:::

<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-galeria.png — Galería en mosaico con varias fotos y un vídeo (requiere una Aventura de prueba con fotos compartidas) -->
<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-muro.png — Muro con varias tarjetas de respuestas -->
<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-votaciones.png — Votaciones: ranking de valoraciones y últimos votos -->
<!-- 📸 CAPTURA PENDIENTE: /img/modo-arena/dashboard-live-nube-palabras.png — Nube de palabras en grande con varias palabras -->

## ⚙️ Configuring the dashboard

Click the **gear wheel** (top right corner) to adjust:

- **Players in the ranking**: from 3 to 50 (10 by default). The live activity shows the same number of entries.
- **Refresh (seconds)**: how often the dashboard updates, from 10 to 300 seconds (30 by default).
- Optional **countdown**: visible yes/no and duration in days, hours, minutes and seconds.

Changes apply instantly and **are remembered in that browser**: each screen or projection computer can have its own settings without affecting the others.

![Live Dashboard settings panel with ranking players, refresh and countdown](/img/modo-arena/dashboard-live-ajustes.png)

## ⏱️ The countdown

If you set the countdown to **Visible**, enter the duration and click **Save**, the counter appears **in large type below the header** and starts counting down. The **last minute** is shown in red, and when it reaches zero a **gong** rings out and the counter keeps flashing at 00:00:00.

![Live Dashboard countdown in large type below the header](/img/modo-arena/dashboard-live-cuenta-atras.png)

During the event you can **control the counter without the audience noticing**: hovering the mouse over it reveals three buttons (invisible when idle):

- **Pause / Resume**: freezes the remaining time (the display is dimmed with a pause symbol) and resumes it where it was. The pause even survives a page reload.
- **Restart**: starts again from the configured duration — ideal for activities played in rounds.
- **Set to zero**: cuts the time instantly, with the gong and 00:00:00 in red, as if time had run out.

![Countdown with the pause, restart and set-to-zero controls visible on mouse hover](/img/modo-arena/dashboard-live-cuenta-atras-controles.png)

:::note The countdown is for information only
Reaching zero **does not close the Adventure or lock anything**: it is a way to liven up the event. Pausing and restarting only affect the counter on that screen. For the gong to sound, the browser must allow audio (clicking "Save" already enables it); if the tab is muted by the browser, it will not sound.
:::

## 🧭 Good to know

- The Dashboard is **read-only**: it does not let you moderate or change anything in the Adventure. Nor can you delete or moderate content from the Gallery, the Wall, Voting or the Cloud.
- In the Cloud, words are grouped regardless of capital letters or extra spaces ("Sol" and " sol " count as the same word).
- The orb's level (overall progress) is the **average number of Challenges completed per player** out of the Adventure's playable Challenges.
- You can open the dashboard directly with `https://live.adventuriq.com/dashboard/{GamePIN}` (the same join GamePIN as the Adventure), and it accepts `?top=15&refresh=20` in the URL to set the settings on opening.

## 📚 Keep learning

- The Adventure's full metrics, Player by Player: [Ranking](../metricas/clasificacion.md) and [Game Board](../metricas/game-board.md).
- If what you want is to run a **live quiz** led by a moderator: [Arena mode](../modo-arena/index.md).
- How Players join with the GamePIN or the QR: [Accessing an Adventure](./acceder-a-una-aventura.md).
