---
sidebar_position: 4
title: 🔗 Accessing an Adventure
description: The ways a Player can get into an AdventuriQ Adventure — direct link or QR, GamePIN (even without logging in) and the Adventures list.
keywords: [player, webapp, gamepin, deep-link, direct access, qr, installed app, adventure, linking, access, adventuriq]
---

# 🔗 Accessing an Adventure

:::info 🎮 Player's view
This page describes how a **Player** links and accesses an Adventure from the Webapp. It is included in the Game Master's manual so you know what to share with your Players and can answer their questions.
:::

A Player's Adventures list **only shows the Adventures they have linked to their account**. There is no global catalog where Players can browse every Adventure available on AdventuriQ. If a Player sees no Adventures in their list, it means they have not linked any yet.

There are **three ways** for an Adventure to appear in the Player's list:

| Route | How it works | When to use it |
|---|---|---|
| **Deep link** | The Player taps a link or scans a QR code the GM shares with them | Preferred route — frictionless, a single click |
| **Manual GamePIN** | The Player types the 9-digit code (or pastes the link, or scans the QR) in the Webapp, logged in or not | When a link is not practical (read out in person, shared screen) or in the App installed on a computer |
| **List** | The Player opens an Adventure they have already linked | Everyday access to Adventures they already know |

The first two routes are **linking mechanisms**: they associate a new Adventure with the Player's account. The third is simply **returning access** to an Adventure that was linked at some earlier point.

## 🔗 Linking with a deep link

The deep link is the most direct route. The Game Master shares a URL with their Players (or a QR code containing that URL) and the Player only has to click — the Webapp takes care of everything automatically.

**Link format**: `https://play.adventuriq.com/#/{GamePIN}`

:::note Old links still work
Play links now use the `play.adventuriq.com` address, which is shorter and easier to read out. If you have posters, leaflets or printed QR codes with the old address (`webapp.adventuriq.com`), **they still work** just the same: both addresses open the same Webapp and there is no retirement date for the old one.
:::

When the Player taps the link (or scans the QR):

1. The Webapp opens straight on the Adventure screen.
2. Linking happens automatically in the background — the Player does not have to do anything else.
3. The Adventure is added to their list for future visits.

:::info If the Adventure has Terms and Conditions
When they tap **Go**, the Player has to accept the Adventure's [Terms and Conditions](./terminos-y-condiciones.md) before entering. They are requested **before** the access code or the Token.
:::

![Adventure screen after tapping a deep link — linking has happened automatically and the Player already sees the Adventure's information](/img/webapp-acceder-deeplink-aterrizaje.png)

### 📲 If the Player has the App installed

If the Player has the Webapp [installed as an App](../instalar-la-app.md) on **Android** or on a **computer** (Chrome or Edge), tapping the link or scanning the QR opens **the installed App** instead of the browser, and lands straight on the Adventure. If the App was already open, no second window opens: the same window navigates to the Adventure.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-acceder-qr-app-instalada.png — App instalada en Android abierta en la Aventura tras escanear el QR (requiere un móvil Android con la App instalada) -->

:::warning When it still opens in the browser
- **iPhone and iPad**: iOS does not let a link on the web open an installed App. The link and the QR open in Safari and the Adventure works just the same.
- **App installed from the old address**: the App has to be installed from `play.adventuriq.com`. If it was installed from `webapp.adventuriq.com`, new links open in the browser; just uninstall it and install it again from `play.adventuriq.com`.
- **Android with another browser**: on Android the App must have been installed from **Chrome**. If it was added from another browser, it is just a shortcut and links open in the browser.
- **QR reader apps**: some open the link in their own viewer instead of handing it to the system. It works with the phone's **camera**.

Anyone who already had the App installed gets this change automatically (Chrome updates the App in the background, usually in less than a day): there is no need to reinstall it.
:::

:::tip 👑 For the Game Master
The deep link is the most convenient option for both you and your Players. You have it handy in two places: in the Gamifier's **Adventures list**, on the **Direct access to the Adventure** card in each row, next to the **GamePIN**, with one button to copy it and another to **download its print-ready QR** (see [Copying the link or downloading the QR](#copying-the-link-or-downloading-the-qr-from-the-adventures-list)); and in the Adventure detail, in the **Adventure Access** section. Share the URL by email, WhatsApp, intranet or any digital channel. If you are preparing an in-person experience (event, treasure hunt, escape room), use the **QR code** printed on a poster or leaflet — it works just like the link.
:::

:::note No account: join with just a nickname
If you turn on the **Play without sign-up (nickname)** option in the Adventure Options, a Player arriving through this link does not need an account: they type a nickname and start playing. See [Play without sign-up (nickname)](jugar-sin-registro.md).
:::

## 🔢 Linking with a GamePIN

The **GamePIN** is a **9-digit** numeric code that the platform assigns automatically to each Adventure when it is created. It is useful when sharing a link is not practical — for example, if the Game Master reads the code out loud during a presentation.

The same field where you type the GamePIN also accepts:

- the Adventure's full **direct link** (including one that contains a [single-use access Token](../tokens-acceso-unico.md); in that case the token is already filled in on the access code screen);
- the Adventure's **QR**, read with the camera by tapping the QR icon in the field (on a computer, with the webcam).

The GamePIN can be typed with spaces or hyphens: the Webapp ignores them.

### Without logging in

You do not need an account or to be logged in to join an Adventure. On the Webapp's **login screen**, the **"Got a GamePIN, link or QR?"** button (between "I forgot my password" and "Register") leads to its own screen for joining.

![Webapp login screen with the Got a GamePIN, link or QR? button above Register](/img/webapp-acceso-boton-unirse.png)

1. Tap **"Got a GamePIN, link or QR?"**.
2. Type the GamePIN or paste the link in the **GamePIN or link** field (or tap the QR icon and point the camera at the QR).
3. Tap **Join**. **"< Go to Login"** takes you back to the login screen.

![Got a GamePIN, link or QR? screen with the GamePIN or link field, the icon to scan the QR and the Join button](/img/webapp-acceso-unirse-gamepin.png)

What happens next depends on how the Adventure is set up:

| If the Adventure… | The Player sees… |
|---|---|
| Has [Play without sign-up (nickname)](jugar-sin-registro.md) turned on | The **nickname** screen: they type one, tap **Play** and they are in. |
| Requires logging in | The message **"This Adventure requires you to log in. Log in or create an account to play it."** and they return to the login screen. When they log in or create the account, the message closes on its own and they go **straight into that Adventure**. |
| Is still a **Draft** | The login screen, with a notice that Players cannot play it yet. Whoever designs it can [log in with their account to test it](jugar-sin-registro.md#probar-en-borrador). |
| Does not exist (wrong GamePIN) | The message **"Game PIN not valid"**. |

If what was typed contains no GamePIN, the field itself says so.

![Nickname screen after tapping Join on an Adventure with Play without sign-up: Adventure name, Nickname field and Play button](/img/webapp-acceso-unirse-nickname.png)

![Notice: This Adventure requires you to log in, at the top of the login screen](/img/webapp-aviso-requiere-login.png)

:::tip 🖥️ Essential in the App installed on a computer
The App installed on a computer has no address bar to paste a link into. If your Players use it, tell them to type the GamePIN or paste the link using the **"Got a GamePIN, link or QR?"** button on the login screen.
:::

### While logged in

The Player has **two ways** to open the **Add Adventure** dialog:

**From the side menu** (recommended): tap the menu icon (☰) and select **+ Add Adventure**.

![Webapp side menu with the "+ Add Adventure" option visible between "Adventures" and "Install the App"](/img/webapp-acceder-menu-anadir-aventura.png)

**From the search bar**: in the Adventures list, tap the **+** button to the left of the search bar.

Either way, the same dialog opens, with the **GamePIN or link** field and the icon to scan the QR:

![Add Adventure dialog with an Adventure link pasted in the GamePIN or link field, the QR icon and the Add button](/img/webapp-anadir-aventura-enlace.png)

1. Open the "Add Adventure" dialog by either route.
2. Type the GamePIN, paste the link or tap the QR icon to scan it.
3. Tap **ADD**.

The Adventure is added to your list and the Webapp **goes straight into it**. If it was already in your list, it goes into it as well.

### Messages and errors

Messages appear in a **banner at the top of the screen**, with the full text. They are closed with the **✕**.

| Message | What it means and what to do |
|---|---|
| **"There is no Adventure with this link or GamePIN. Check that it is typed correctly."** (without logging in, **"Game PIN not valid"**) | The code does not match any Adventure. Check the 9 digits and, if it persists, ask the Adventure's organizer for the code. |
| **"The Adventure in the link is still a Draft: you will be able to play it once its organiser publishes it."** | It exists, but it isn't open to Players yet. |
| **"The Adventure in the link is not available right now. Ask its organiser."** | It existed, but it can no longer be played; for example, because it has been deleted. |
| **"We could not open the Adventure from the link. Check your connection and try again."** | The connection failed. |

![Add Adventure message: There is no Adventure with this link or GamePIN, over the Adventures list](/img/webapp-anadir-aventura-gamepin-no-existe.png)

![Error message Game PIN not valid on the login screen, without logging in](/img/webapp-aviso-gamepin-no-valido.png)

### If the Adventure has reached its player limit {#limite-de-jugadores}

The Player sees **"You can't play this Adventure. It has reached its player limit. Try again later."**, with a button to retry and another to go to their Adventures. It also happens when downloading it to [play offline](../webapp/jugar-sin-conexion.md) and in [Arena mode](../modo-arena/index.md).

- The Adventure stays in their list: they can try again later.
- Anyone who had already started playing carries on as normal.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-aventura-limite-jugadores.png — «No se puede jugar a esta Aventura» (requiere una Aventura sin Tokens o una Licencia Gratis con 10 Players) -->

:::tip 👑 For the Game Master
This message means [you have run out of Tokens](../tokens.md#sin-tokens) or your [Free License](../licencia-gratis.md) already has its 10 Players. Your [Profile](../gamifier/perfil-de-usuario.md#warnings) tells you how many were left out. Once you sort it out, they retry and get in.
:::

## 📋 Accessing from the list

Once an Adventure is linked to your account (whether by deep link or by GamePIN), it appears in your **Adventures list**. This list is the Webapp's main screen after logging in.

![The Player's Adventures list with several linked Adventures — each card shows the name, cover image, language and game status](/img/webapp-acceder-listado-aventuras.png)

To play, just tap the card of the Adventure you want to open. If the Adventure is within its play dates and you have Tokens available, you will go straight into the experience.

The list includes a **search bar** at the top that lets you filter by name if you have many linked Adventures. You can also add new Adventures from here by tapping the **+** button next to the bar.

## 🎟️ Linking, playability and Tokens

Linking an Adventure, being able to play it and using up a Token are **three things that happen at different moments**. Understanding this separation avoids confusion:

| Moment | What happens | Is a Token used? |
|---|---|---|
| **Linking** | The Adventure is associated with your account and appears in your list | No |
| **First game** | You open the Adventure for the first time and start playing | Yes — 1 Token is used |
| **Later games** | You open the same Adventure again to continue or review it | No |

:::info Linking is free
You can link as many Adventures as you like without spending Tokens. The Token is only used when you **start the first game** of an Adventure. If you link an Adventure but never open it to play, no Token is deducted.
:::

For more details on how Tokens work and how to get them, see [Tokens](../tokens.md).

## 👑 For the Game Master

As Game Master, you decide which access mechanism to share with your Players. All three are available in the **Adventure Access** section of the Gamifier editor and in the Adventures list:

- **Deep link (URL)**: copy the link with the "Copy link" button and share it through whichever channel you prefer. It is the option with the least friction for the Player.
- **QR code**: download it as an image for posters, screens or printed materials for in-person experiences. The one in the Adventures list is designed for printing (see below).
- **GamePIN**: a 9-digit numeric code assigned automatically. Useful for reading out loud when you cannot share a link.

### Copying the link or downloading the QR from the Adventures list

You do not need to open each Adventure to get its link or its QR. In the **Adventures list** (the Gamifier's home screen), next to each Adventure's **GamePIN**, the **"Direct access to the Adventure"** card shows its play link with two buttons on the right: **Copy link** (orange) and **Download printable QR** (purple, QR icon).

![Direct access to the Adventure card in the Gamifier list, with the link, the copy button and the Download printable QR button](/img/gamifier-listado-acceso-directo-qr.png)

**Copying the link:**

1. Find the Adventure (you can use the search box at the top).
2. Click the copy button to the right of the link.
3. **"Link copied!"** appears for a few seconds: you can now paste it into an email, a WhatsApp message or wherever you like.

![Link copied! message next to the play link in the Adventures list](/img/gamifier-listado-enlace-copiado.png)

If you click the link itself, it opens in a new tab so you can check how the Player will see it. Remember that the Adventure has to be **Published** for the Player to be able to play.

**Downloading the printable QR:**

1. Find the Adventure and click the purple button with the **QR** icon.
2. The browser immediately downloads a PNG image of the link's QR.
3. Open it or place it in the design of your poster, leaflet or card and print it.

The image is ready for print:

- **High resolution** (about 2400 × 2400 pixels), suitable for large posters.
- **White safety margin** around it, needed for phones to read it reliably.
- **No text**: neither title nor GamePIN inside the image, so you can fit it into your own design and add whatever you need.
- **File name** with the Adventure's title and its GamePIN (e.g. `QR-Mi-Aventura-123456789.png`), to tell apart the QR codes of several Adventures.
- **High error correction**: it can still be read even if you place a small logo on top or the paper gets a little worn.

When they scan it, the Player lands straight on the Adventure, just as with the link. The QR in the **Adventure Access** section of the detail encodes the same link; the one in the list is the one designed for printing.

:::tip Recommendation
Whenever possible, share the **deep link** or the **QR** instead of the GamePIN. It is much easier for the Player to tap a link than to type 9 digits, and it avoids typing mistakes.
:::

## 📚 Keep learning

- [Resetting your password](../recuperar-la-contrasena.md) — if a Player can't remember theirs.
- [Publishing an Adventure](publicar-aventura.md) — how to make your Adventure accessible to Players.
- [The Player's Logbook](bitacora.md) — what the Player sees once inside the Adventure.
- [Tokens](../tokens.md) — the access model and how Tokens are used.
