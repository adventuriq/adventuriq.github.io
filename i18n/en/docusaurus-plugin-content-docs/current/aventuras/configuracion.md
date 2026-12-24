---
sidebar_position: 1
title: ⚙️ Adventure settings
description: Complete guide to setting up an Adventure in AdventuriQ — status, dates, Game PIN, languages, images, visibility, maps, teams and more. All from the Gamifier.
keywords: [adventure, settings, gamifier, status, draft, published, game pin, language, time zone, license, teams, clans, visibility, maps, conditions, adventuriq]
---

# ⚙️ Adventure settings

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

An Adventure's settings are the largest area of the Gamifier. This is where you define everything your Adventure needs to work: when it is played, in which language, how Players get in, what they see in their Logbook, whether they play in teams or on their own, and much more.

This page is your **central reference**. Each section is explained briefly, with a link to its own page where it is covered in depth.

## 🎯 What it is for

The Adventure editor is the control center where the Game Master and the Game Designer set up every aspect of the gamified experience before (and while) it is published. From the Adventure's status to its End Conditions, everything is managed from this single Gamifier screen.

## 📍 Where to set it up

In the Gamifier, go to the **Adventure list** and click the Adventure you want to set up. The **Adventure page** opens: at the top, a header with the image, the name, the status and the key figures; below it, a **side index** and all the settings sections, each on its own card.

![Adventure page header in the Gamifier — image, name, status, License and GamePIN, color-coded Player figures, shortcut buttons and side index](/img/gamifier-editor-cabecera.png)

### 🧭 Getting around the page

The Adventure page is long, so there is no need to scroll through it with the mouse wheel:

1. In the **index on the left** (on mobile, a scrollable bar of pills at the top), click the section you want, for example **End conditions**.
2. The page jumps straight to that section and the index highlights it so you know where you are.
3. Edit what you need and click **Save Adventure** in the **fixed footer bar**, which stays with you as you scroll (next to **Delete Adventure**).

The index groups the sections into blocks (**General**, **Access**, **Settings**, **Content**, **Gameplay** and **Missions, Challenges and Items**). Sections that do not apply to your Adventure do not appear in the index. In [basic mode](../gamifier/modo-basico-y-experto.md) the advanced ones are not shown either.

On almost every page, if you try to leave with unfinished changes, the **"You have unsaved changes"** window tells you which sections they are in. Choose **Keep editing** to go back and save them, or **Leave without saving** to discard them.

![You have unsaved changes window with the Keep editing and Leave without saving buttons](/img/gamifier-cambios-sin-guardar.png)

### 🔴 If something isn't saved {#si-algo-no-se-guarda}

When saving, creating, deleting or uploading something fails, a **red notice** appears telling you which item it is, what happened and what to do.

![Red notice Challenge: it could not be created, because the title is too long, with the support code](/img/gamifier-aviso-error-titulo-largo.png)

1. **Don't leave the screen**: what you have written is still there.
2. Read the notice and do what it says.
3. Save again. Once it is saved, the notice goes away on its own.
4. If it happens again, send us the code starting with `AQ-` or a screenshot at [start@adventuriq.com](mailto:start@adventuriq.com).

| What happened | What to do |
|---|---|
| You are **offline** or the **server isn't responding** | Wait a few seconds, or until the connection is back, and try again. |
| Your **session is no longer valid** | Copy anything you haven't saved, sign out and sign in again. |
| A title, question or answer is **too long** | Shorten it: the maximum is about 250 characters, and accents and emojis count more. |
| The item **no longer exists** | It was deleted from another tab or by someone else. Reload the page. |

:::tip Button colors
Throughout the Gamifier, button colors have a fixed meaning: **green** to create or add, **blue** to modify or save, **orange** (and shades of violet, gray or cyan when there are several together) for other actions such as duplicating, viewing or downloading, and **red** to delete. Yes/no options are always **toggles**.
:::

:::note After a Gamifier update
If you see elements of the old and new design mixed together, force a page reload with **Ctrl+F5** (Windows) or **Cmd+Shift+R** (Mac).
:::

## 🔧 Main panel and quick actions

The editor header gives you direct access to the Adventure management tools:

| Button | Function |
|---|---|
| **Raze** | Resets the Adventure: deletes all game states and the Digital Objects delivered to Players, but does NOT remove Players from the system (they still have the Adventure linked) |
| **Delete my plays** | Deletes the current Game Designer's game states |
| **Delete my items** | Deletes the Digital Objects earned by the current Game Designer |
| **Ranking** | Access to the Adventure's metrics (list of Players) |
| **Game Board** | Access to the Challenge-based metrics |
| **Live Dashboard** | Real-time panel to project on a big screen: ranking, live activity, Teams and Digital Objects delivered (replaces the old "Ranking HTML") — see [Live Dashboard](dashboard-live.md) |
| **Download Gallery** | Downloads as a ZIP all the images Players have uploaded through "Upload Photo" Challenges |
| **Tags** | Tagging of Digital Objects. Each Tag appears as a tab in the Player's Chest, making it easier to organize Objects by type (Medals, Clues, Rewards, etc.) |
| **Media Library** | Unified manager for the Adventure's media files (images, videos, audio) with drag-and-drop, grid or list views, and storage usage control |

:::danger Raze cannot be undone
The **Raze** button deletes **all game states and the Digital Objects delivered to Players** (Players stay in the system with the Adventure linked, but will start from scratch). This action cannot be undone.

Also, every Player who starts the Adventure again after a Raze will use up **another Token**. Use it only when you need to restart the Adventure completely.
:::

### Player counters

In the header itself, five figures show participation in real time, each with its number, its percentage and its own color. The ones for Players who **have started** and who **have finished** the Adventure are highlighted:

| Counter | What it measures |
|---|---|
| **Have added the Adventure** | Players who have entered the GamePIN |
| **Have started the Adventure (Tokens)** | Players who have tapped "Go" and used up a Token |
| **Have finished the Adventure** | Players who have met the End Conditions |
| **With Ranking** | Players who have solved at least one Challenge and are still playing |
| **No Ranking** | Players who have got in but have not solved any Challenge yet |

## 📋 General settings

The first section of the page, **General details**, holds the Adventure's basic fields. **Status**, **Default language** and **Time Zone** are on the same row, and just below is the **Adventure License** section:

![General settings fields — dates, status, language, time zone and license](/img/gamifier-config-general.png)

| Field | Description |
|---|---|
| **Starts / Ends** | Dates and times that set when the Adventure can be played. Outside this window, Players cannot get in. |
| **Status** | **Published** (playable by Players) or **Draft** (playable only by Game Masters and assigned Game Designers). When you change it, the Adventure **saves itself** (along with the rest of the form) and a window confirms the result. You can also change it from the Adventure list. See [Publishing an Adventure](publicar-aventura.md). |
| **Default language** | The Adventure's main language. You can add up to 9 additional translations (10 languages in total). |
| **Time Zone** | Time zone that applies to the Adventure's dates. |
| **Adventure License** | A section of its own with the active License (type, purchase date and expiry), the remaining Tokens, the **Storage** used against the License's limit, the **Boosters** applied and the **Assign license**, **Apply booster** and purchase buttons; the last one changes depending on the Adventure (see [Buying or renewing the License](#comprar-o-renovar)). |

### 🛒 Buying or renewing the License {#comprar-o-renovar}

The orange button in the **Adventure License** section opens the purchase window. Its name depends on the Adventure:

| Button | When it appears |
|---|---|
| **See plans** | The Adventure has no valid license. |
| **Renew license and Boosters** | It already has one. |
| **Move to the Creator plan** | It has the [Free License](../licencia-gratis.md). |

What you buy there is applied to that Adventure automatically. In the same section you may see two notices: **"Purchase awaiting payment"** and **"You have an unused license"**. The whole process is in [Renewing an Adventure's license](../tokens.md#renovar).

![Adventure License section with the Assign license, Apply booster and Renew license and Boosters buttons, the unused license notice and the Storage and Boosters rows](/img/gamifier-licencia-aventura-boosters.png)

### 🎫 Assigning a License

When you click **Assign license**, the License picker opens. Each available License is shown with the **image of its type**, the **type name** (for example, "Creator plan (annual)") and the **purchase date**. The ones you bought before the Creator plan carry the **"Previous plan"** tag and work the same way until they expire.

![License picker with search, sorting by date and a type filter; one of the Licenses carries the Previous plan tag](/img/gamifier-selector-licencias-plan-anterior.png)

1. If you have many, use the **type filter** (each pill shows how many there are of that type), the **sort order** (newest, oldest or by type) or the **search** box. If the list is long, click **Show more** to load the next batch.
2. Click a License to mark it and then **Select**, or **double-click** it to choose it straight away.

:::info Parking Licenses
Your **Parking Licenses** (badge with a "P") also appear in the picker. They **park** the Adventure: they keep all its content, its files, the Players' progress and their photos, but the Adventure cannot be published or played. You can only choose them if the Adventure **is not published**: with the Adventure published they appear disabled with the text "Unpublish the Adventure to be able to assign a Parking to it.". If the Adventure had an Adventure License it had not used yet, saving with the Parking frees that License up again for another Adventure. If its License is already in use, the Parking is not assigned. More information in [Parking License](../tokens.md#-parking-license-parking-an-adventure).
:::

:::warning Do you see the red notice "This Adventure will be deleted on…"?
It appears on the page of Adventures that have gone months without a License or a Parking. Assign it an Adventure License or a Parking and save: the countdown is cancelled immediately (see [Adventures without a License: warnings and deletion](../tokens.md#-adventures-without-a-license-warnings-and-deletion)).
:::

### 🚀 Expanding storage with Boosters

Every Adventure License has a storage limit for the Adventure's images, videos and audio. If it falls short, you can expand it with a **Booster**: an expansion you buy that stays with an Adventure's License. Today there is the storage Booster, which adds **+100 MB** each time (75 MB → 175 MB → 275 MB…), and you can apply several to the same License.

In the **Adventure License** section you see:

- **Storage**: how much the Adventure takes up against its License's limit, with a bar that turns orange from 85 % and red when it reaches 100 %.
- **Boosters**: how many Boosters the License has applied, how many MB they add up to, the License's **Base limit** and the dates they were applied.

:::tip The easiest way: buy it from the Adventure page
Click **"Renew license and Boosters"**, choose **"Boosters only"** and pay: it is [applied automatically](../tokens.md#buying-only-boosters). The steps below are for Boosters you buy directly in the Store.
:::

There is a storage Booster for each License period, and each one can only be applied to a License of its type:

| Store product | For which Licenses |
|---|---|
| **Monthly Adventure storage expansion (+100MB)** | **Monthly** Licenses: the 1-month Creator plan and those from the previous plan |
| **Annual Adventure storage expansion (+100MB)** | **Yearly** Licenses: the 1-year Creator plan, those from the previous plan and the yearly Parking |

**To apply a Booster bought in the Store:**

1. Buy the Booster that matches your License in the Store. It shows up in your account as soon as the payment goes through.
2. Open the Adventure and scroll down to the **Adventure License** section.
3. Click **Apply booster**. The **License boosters** window opens, with the License, whether it is a **Monthly license** or a **Yearly license**, its current storage limit and your available Boosters (type and purchase date). The ones that work for that License appear first; those for the other period are disabled with the reason "Monthly licenses only" or "Yearly licenses only".
4. Choose a Booster and click **Apply booster**. A confirmation appears with the limit before and after (for example, "The storage limit will go from 275 MB to 375 MB").
5. Click **Confirm**. The message "Booster applied" appears and the section shows the new limit under **Storage** and the Booster under **Boosters**.

![License boosters window on a Yearly License: two yearly Boosters available (one selected) and two monthly ones disabled with the reason Monthly licenses only](/img/gamifier-boosters-de-licencia-periodo.png)

![Confirmation in the License boosters window: Add 100 MB to the license? The storage limit will go from 275 MB to 375 MB, with the Cancel and Confirm buttons](/img/gamifier-boosters-de-licencia-confirmar.png)

If you do not have any valid Booster for that License, the window tells you which one you need (for example, "This is a yearly license and your available boosters are for monthly licenses…") and offers you **Go to the Store**.

:::warning The Booster stays with the License
An applied Booster **cannot be undone** or moved to another License. If the Adventure later changes License (for example, when you renew it with a new License), the new one goes back to its base limit and you would need another Booster: when you renew from the Adventure page, the window already adds it for you. If you bought a Booster for the wrong period, contact support.
:::

**When you cannot apply a Booster.** The **Apply booster** button appears disabled (and explains why when you hover over it) if:

- you are not the **License owner** (a Game Designer sees the storage and the Boosters applied, but cannot apply them);
- the License belongs to a **Luna Plan or Mundo Plan** (its limit is set by the Plan) or has no storage limit;
- the Adventure has the [Free License](../licencia-gratis.md): you have to move to the Creator plan first;
- the License has expired or been deactivated;
- you have just chosen the License and **have not saved** the Adventure yet: save it before applying the Booster.

You can see your Boosters, available and used, in your [profile](../gamifier/perfil-de-usuario.md#license-boosters), on the **History** tab.

### 📦 When you reach the storage limit {#limite-de-espacio}

**If one of your files doesn't fit**, it isn't saved and the "Storage limit reached" notice appears. Delete files you don't use from the [Media Library](../gamifier/biblioteca-de-medios.md) or add a Booster, and upload it again.

**If the published Adventure goes over its storage**, for example with the Players' photos, you have **3 days** before it is unpublished:

1. You get an email with the deadline, and your [Profile](../gamifier/perfil-de-usuario.md#warnings) shows it in red.
2. Delete files or add a Booster.
3. As soon as the Adventure fits again, the warning goes away and it stays published.

If you don't fix it, it is unpublished on the night of the last day, and you will have to make room before you can publish it again. If it happens again later on, a new period starts.

:::note Players have their own margin
They can keep uploading photos and videos up to half as much again as you have contracted: with 75 MB, up to 112 MB (see [Upload Photo](../retos/subir-foto.md)).
:::

:::warning Draft vs Published status
While the Adventure is in **Draft**, only you and the assigned Game Designers can play it (without spending Tokens). Switch to **Published** when it is ready for Players.
:::

:::tip
Set the **Starts / Ends** dates before publishing. If you do not set dates, the Adventure will be available indefinitely once published.
:::

## 🔑 Adventure Access

Every Adventure has a unique 9-digit **GamePIN** that is generated automatically when you create it. It is the code Players enter in the Webapp to join your Adventure.

![Adventure Access section — Game PIN, direct link, QR code and alphanumeric code lock](/img/gamifier-gamepin.png)

In this section you can:

- See the **GamePIN** and copy it to share with Players.
- Get a **direct link** to the Adventure (a URL with the GamePIN included).
- Download a **QR code** Players can scan to join directly.
- Turn on an alphanumeric **Lock access by code** to restrict access.

> See the details in [Adventure Access](game-pin-bloqueos.md).

## 🖼️ Adventure images

Three images make up your Adventure's visual identity in the Webapp:

| Image | Recommended size | Where it appears |
|---|---|---|
| **List image** | 725 × 490 px | The Player's Adventure list |
| **Header image** | 1200 × 640 px | The Adventure's header |
| **Sponsor logo** | 400 × 125 px | Promotional areas |

Allowed formats: JPEG, PNG, GIF.

Next to the images is the **Cover video** block: you can upload your own video for each language (instead of linking a YouTube one) and show it full screen.

> See the details in [Adventure images](imagenes.md) and [Cover video](video-portada.md).

## 🌍 Languages and translations

AdventuriQ supports up to **10 languages at the same time** per Adventure. The default language is set in the general settings, and additional translations are managed from the editor's **Translations** section.

Translatable fields include: Title, Summary, Visible description, Extended description and the Adventure's Final message. They all support rich formatting (bold, colors, iFrames, lists).

> See the details in [Languages and translations](idiomas-traducciones.md).

## 👁️ Adventure Options

This section holds the toggles that control what the Player sees in their experience. Turn them on or off to suit your Adventure's design:

![Option toggles — visibility of Points, Ranking, Chest, Gallery, Wall and more](/img/gamifier-toggles-visibilidad.png)

| Toggle | Effect if turned off |
|---|---|
| **View Points** | The Player gets no Points feedback |
| **View Position and Ranking** | The Player does not see their position or the Ranking |
| **View Daily Ranking** | The day's ranking is hidden |
| **View Chest** | The Player has no access to the Digital Object Chest |
| **View Image Gallery** | The Gallery of shared photos is hidden |
| **View Wall** | The activity Wall is hidden ([expert mode](../gamifier/modo-basico-y-experto.md) option) |
| **Replay** | The Player cannot restart the Adventure |
| **Activate email sending** | Controls email notifications |
| **Enable Word Cloud in logbook** | Shows or hides the Word Cloud in the Logbook |
| **Allow giving Items away** | Off by default. If turned on, each Player can give their Digital Objects (Keys included) to another Player in the Adventure — see [Giving Digital Objects away](regalar-objetos-digitales.md) |
| **Play without sign-up (nickname)** | If turned on, Players who arrive through the direct link get in with just a nickname, without creating an account — see [Play without sign-up (nickname)](jugar-sin-registro.md) |

:::tip
Combine these toggles to create different [game dynamics](/conceptos-basicos#-game-dynamics): competitive (everything visible), self-competitive (Points yes, Ranking no) or exploratory (no points, Digital Objects only).
:::

This same section holds the **"Player's map"** block, where you choose the map style (illustrated day, illustrated night or classic), whether prizes are shown on the map points, and whether the Adventure opens on Missions, on the Map or [Challenge by Challenge](mapas-poi.md#reto-a-reto). It is explained in [Player's map](mapas-poi.md#mapa-del-player).

> See the details in [Adventure Options](visibilidad-controles.md).

## 🗺️ Maps and geolocation

Your Adventure can have a Map that is shown in the Webapp. There are three types:

| Type | Description |
|---|---|
| **Geolocation** | A Google Maps map with a Latitude/Longitude position |
| **Inherited** | Built only from the points of all the Adventure's geolocated Challenges plus the POIs. It only needs an identifier |
| **Image map** | A custom graphic (recommended size 1200 × 1950 px) |

The Missions' geolocated Challenges can inherit their coordinates and be drawn as markers on the Adventure's Map.

In the Webapp, the geolocated map is shown by default as an **illustrated day map**. You can change it in the **"Player's map"** block of the Adventure Options.

> See the details in [Maps and Points of Interest](mapas-poi.md).

## 🏁 End Conditions

The Adventure ends automatically for each Player when any of the configured conditions is met. These are the most common ones:

1. If they have finished **all Missions** (default).
2. If they have finished **the selected Missions** (by ID).
3. If they have finished **a given number** of Missions.
4. If **a number of seconds** has passed since the start. The Player sees a [countdown](condiciones-finalizacion.md#cuenta-atras).
5. If the Player has earned a total of **Points equal to or greater than** X.
6. If the **Clan** has earned a total of Points equal to or greater than X.

You can set **several conditions at the same time**, organized into Groups: within a Group all of them must be met; between Groups, one is enough.

> See the details in [End Conditions](condiciones-finalizacion.md).

## 👥 Game mode and Teams

Adventures can be played in two modes:

| Mode | Characteristic |
|---|---|
| **Individual** | Each Player competes on their own. There is only an individual ranking. |
| **Team** | Each individual score is added to the Team's (Clan's). Additional rankings appear: within the Team and between Teams (global Ranking). |

![Game Mode section set to "Team" with 5 Clans — the screenshot shows an Adventure in Team mode with Clans set up; if your Adventure is in Individual mode, you will not see the Clans](/img/gamifier-modo-juego.png)

:::info Optional Clans
Team mode and Clans are completely optional. They only apply if your Adventure's design calls for them. See the [Clans section in Basic Concepts](/conceptos-basicos#-clans-optional) for more context.
:::

> See the details in [Teams (Clans)](equipos-clanes.md).

## 🎮 What the Player will see

Once published, the Player gets into the Adventure from the Webapp by entering the GamePIN or scanning the QR code. They see the list of Missions with their image, name, number of Challenges and accumulated points:

![Player's view in the Webapp — the Adventure's Mission list in mobile format](/img/webapp-aventura-player.png)

Everything you set up in the Gamifier has a direct impact on this experience: the dates determine when they can play, the visibility toggles control which sections appear in their Logbook, and the images define the Adventure's visual identity.

:::tip Try it yourself
Before publishing your Adventure, play it with your own Game Master account (the Adventure's owner) or with the assigned Game Designer's. You will not spend Tokens and you can check that everything looks and works as you expect.
:::

## 📚 Keep learning

Each aspect of the settings has its own page with a detailed explanation:

| Section | What you will find |
|---|---|
| [Publishing and dates](publicacion-fechas.md) | Draft/Published status, scheduling |
| [Adventure Access](game-pin-bloqueos.md) | GamePIN, direct link, QR, code locks |
| [Play without sign-up (nickname)](jugar-sin-registro.md) | Access with a nickname, without creating an account |
| [Adventure Options](visibilidad-controles.md) | Visibility toggles for the Player's Logbook |
| [Images](imagenes.md) | List image, header and sponsor logo |
| [Cover video](video-portada.md) | Your own video per language and full-screen cover |
| [Languages and translations](idiomas-traducciones.md) | Multilingual content and translatable fields |
| [Content and description](contenido-descripcion.md) | The Adventure's rich texts |
| [End Conditions](condiciones-finalizacion.md) | The Adventure's end conditions, AND/OR Groups and the countdown |
| [Maps and POIs](mapas-poi.md) | Geolocation, image maps and Points of Interest |
| [Teams (Clans)](equipos-clanes.md) | Individual vs Team mode |
| [Adventure Challenges](retos-aventura.md) | Listing and managing Challenges |
| [Digital Objects](objetos-digitales.md) | Rewards for completing the Adventure |
| [Voting](votaciones.md) | Voting system between Players |
