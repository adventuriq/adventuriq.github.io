---
sidebar_position: 2
title: ⚠️ Warnings and recommendations
description: The few things that can really go wrong when creating or playing Adventures in AdventuriQ (saving, file names, storage and Tokens) and tips to make them work better.
keywords: [warnings, recommendations, save, file names, storage, tokens, images, formats, location, challenge order, permissions, connection, offline, back button, adventuriq]
---

# ⚠️ Warnings and recommendations

:::info 🌐 Who should read this
**All roles**: Game Master, Game Designer and Player.
:::

Few things can really go wrong. They are at the top. Below them you have tips to make your Adventure work better.

## ⚠️ Warnings

These are for the people who create Adventures in the Gamifier: the **Game Master** and the **Game Designer**.

### Save before you leave

:::warning Always save your changes
Each section of a page (Adventure, Mission, Challenge, Location…) has its own **Save** button. Click it before you leave.
:::

On almost every page, if you leave with unfinished changes, the **"You have unsaved changes"** window tells you which parts are missing and lets you **Keep editing** or **Leave without saving**. If you close or reload the tab, the browser asks you. But not every page has that notice, so don't rely on it alone.

If something couldn't be saved, you will see a **red notice** with the reason: don't leave the screen (see [If something isn't saved](aventuras/configuracion.md#si-algo-no-se-guarda)).

Some things **save themselves**: an image when you upload it, the Adventure's status when you change it and each step of the [Adventure builder](aventuras/constructor-de-aventuras.md) when you click **Next**.

### A different name for each file

- If you upload a file with the **same name** as another one in **the same Adventure**, the new one **replaces** the old one **without asking**, everywhere it was used. This doesn't happen between different Adventures.

In the [Media Library](gamifier/biblioteca-de-medios.md) you can see which names your Adventure already uses and **Rename** files.

### The Adventure's storage has a limit

Each Adventure has storage space for its images, videos and audio files, which depends on its License. Once it reaches **100%** you **can't upload anything else** and "Storage limit reached" appears.

If a **published** Adventure goes over it, for example with the Players' photos, you have **3 days** to fix it before it is unpublished. We tell you by email and in your Profile.

To carry on, delete files you don't use or expand the storage with a [Booster](aventuras/configuracion.md#-expanding-storage-with-boosters). More details in [Storage per Adventure](tokens.md#-storage-per-adventure).

### Each Player spends one Token

:::warning When it is spent
Each Player spends **one Token** the **first time** they start playing an Adventure. It comes out of the balance of the **Adventure's owner**, never the Player's. Coming back to continue the same game doesn't spend another one.
:::

- **Players without an account also spend one**: one per Player. If the same person comes back from another device, they count as a new one. See [Play without sign-up](aventuras/jugar-sin-registro.md).
- **After a Raze**, if the Player plays again, they spend a new Token. The exception is Adventures with a [single-use access Token](tokens-acceso-unico.md): the Token is spent when the code is redeemed, and playing again after a Raze doesn't spend another one.
- **With an active Luna Plan or Mundo Plan**, or with the **[Free License](licencia-gratis.md)**, no Tokens are spent.
- **If you run out of Tokens**, anyone already playing carries on, but new Players can't join. You have 7 days to buy more before your Adventures are unpublished (see [what happens without Tokens](tokens.md#sin-tokens)).

:::info Who doesn't spend Tokens when testing
Only two accounts: the Adventure's **owner** and its **creator**, that is, whoever created it or the [Game Designer](game-designer.md) you have assigned it to. They can test it even as a Draft. **Any other account spends a Token**, even if it belongs to a Game Master or a Game Designer.
:::

You will find every case in [What does and doesn't consume a Token](tokens.md#what-does-and-doesnt-consume-a-token).

## 💡 Recommendations

### When creating the Adventure

- **Use light images**, of around **100 KB**. It isn't required, but you use less storage and Players download the Adventure sooner.
- **Choose the right format.** Images in **JPEG, PNG or GIF** (the Media Library also accepts WebP), audio in **MP3** and video preferably in **MP4**, a few seconds long and under **10 MB** (see [Cover video](aventuras/video-portada.md)).
- **Place Challenges with the search box.** Search for the address, click on the map, use **"Use my location"** or paste coordinates or a long Google Maps link. You can also place all of a Mission's Challenges at once or do it with your phone on the spot. See [Challenge location](retos/ubicacion-del-reto.md).
- **You decide the order of the Challenges**, with the **Order** field of each Challenge in the Mission. The Gamifier always respects it. In the Webapp, the list shows the pending Challenges first and the solved ones at the end, each group in your order; **Next Challenge** and [Challenge by Challenge](aventuras/mapas-poi.md#reto-a-reto) follow it too.
- **Check and test before publishing.** [Check Adventure](aventuras/comprobar-aventura.md) tells you what is missing. Then play it with your own account.

### When playing

- **Allow the camera and GPS.** The Webapp asks for them when a Challenge needs them: tap **Allow**. If you said no, go to **GPS & camera permissions** in the menu. See [how to recover them](webapp/recuperacion-permisos-gps-camara.md).
- **Have a good connection the first time** you enter an Adventure, so it can be downloaded. After that you can [play offline](webapp/jugar-sin-conexion.md) and your plays are sent automatically when the Internet comes back.
- **Some things always need a connection**: Arena mode, voting, the Gallery, the Wall, maps, YouTube videos and embedded content. So do joining a Clan, redeeming an access Token and accepting the Terms and Conditions: do it before you lose signal.
- **You can use the "Back" button** of the browser or the phone. If you are halfway through a Challenge, the Webapp first asks you **"Leave the Challenge?"**; if you leave, nothing is sent and the Challenge [stays pending](webapp/jugar-y-moverse-por-la-aventura.md#-leaving-a-challenge-halfway).

:::tip If a connection notice appears
Find somewhere with better signal and tap **Retry**, or wait: the Webapp checks again by itself. **Your plays are not lost.** There is no need to reload the page and, if you do it inside a Challenge, the answer you haven't sent yet is discarded. See [App notices and connection problems](webapp/avisos-y-problemas-de-conexion.md).
:::

---

All set? Continue with [Basic concepts](conceptos-basicos.md) to understand the structure of Adventures, Missions and Challenges.
