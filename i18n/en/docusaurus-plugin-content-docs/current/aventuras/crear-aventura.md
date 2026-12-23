---
sidebar_position: 0
title: 🚀 Creating an Adventure
description: How to create a new Adventure in AdventuriQ with the step-by-step creation wizard — license selection, dates, language, title and starting point (template, step-by-step assistant or blank).
keywords: [adventure, create, new, assistant, wizard, template, templates, example, license, creator plan, free license, mundo plan, expiry, duplicate, gamifier, adventuriq]
---

# 🚀 Creating an Adventure

:::info 👑 Who can do this
Only the **Game Master** can create new Adventures.
:::

Creating an Adventure is the first step in building your gamified experience in AdventuriQ. You do it in the Gamifier with a guided three-step wizard that takes you from choosing the license to having your Adventure ready to design.

:::tip Can't see an option from this manual?
The Gamifier has a **basic mode**, with what you need to get going, and an **expert mode**, with everything. If an option seems to be missing, turn on the **"Expert mode"** switch in the top bar (see [Basic mode and expert mode](../gamifier/modo-basico-y-experto.md)).
:::

## 📋 Before you start

To create an Adventure you need:

- An **available License** (unassigned and not expired), or an active **Mundo Plan**, which lets you issue the License as you create the Adventure (see [With a Mundo Plan](#-with-a-mundo-plan-issuing-the-license-as-you-create-the-adventure)). If you do not have one, you can [buy it from the Gamifier](../tokens.md#comprar) or start with the [Free License](../licencia-gratis.md).
- Enough **Tokens** for Players to get in once you publish the Adventure. Tokens are not used up when you create the Adventure, only when Players start it. With the Free License you don't need any.

:::tip No licenses?
In the Adventure list you can see how many licenses you have available on the **Available Licenses** card. It counts the Adventure Licenses that are **unassigned and not expired**: exactly the ones you will see when you create the Adventure. If the number is 0, click **Buy Licenses**: the ["Plans and Tokens"](../tokens.md#comprar) window opens with the prices. If you have a **Mundo Plan**, there is no need to buy: issue the License from the creation dialog itself.

The **Game Designers** card works the same way: it counts the unassigned Game Designer Licenses that have not expired.
:::

## 🎯 Starting the wizard

1. In the Gamifier side menu, go to **Adventures**.
2. Click the green **+ New Adventure** button in the list header (you also have it on the **My Adventures** card in your account summary).

![Account summary cards in the Adventure list: My Adventures with the + New Adventure link, Token Balance, Available Licenses and Game Designers](/img/gamifier-listado-resumen-cuenta.png)

If you don't have any Adventures yet, the list welcomes you with the three steps to create your first one and a large **New Adventure** button. If you are a Game Designer, you will see that you have to wait for your Game Master to assign you one.

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-bienvenida-sin-aventuras.png — Listado de Aventuras vacío con la bienvenida (requiere una cuenta sin Aventuras) -->

### Selecting a License

When you click **+ New Adventure**, the **"Choose the licence for your Adventure"** window opens with the list of your available licenses. Select the one you want to assign to your new Adventure and click **Continue**: the **New Adventure** wizard opens, with its three steps.

![License selection dialog showing the available licenses with ID, Type, Billing Period and purchase date columns](/img/gamifier-crear-seleccionar-licencia.png)

Each license shows its type and billing period:

| Type | Duration from publication | Game mode |
|---|---|---|
| **Creator plan (monthly)** | 31 days | Individual and team |
| **Creator plan (annual)** | 12 months | Individual and team |
| **Free Adventure** ([Free License](../licencia-gratis.md)) | 10 days | Individual and team |
| **Adventure** or **Annual Adventure** (Licenses from the previous plan) | 31 days or 12 months | Individual or team, depending on the one you bought |

:::info Prices and pricing model
See the prices of each license type and how Tokens work in [Tokens and Licenses](/tokens).
:::

:::note
The license is linked to the Adventure the moment you create it. You can see which license each Adventure has from its page, in the **Adventure License** section. If you need to change it later, click **Assign license** there: the License picker opens with a filter by type, sort order and search (see [Assigning a License](configuracion.md#-assigning-a-license)).
:::

### 🌍 With a Mundo Plan: issuing the License as you create the Adventure

If you have an active **Mundo Plan**, you do not need to buy Licenses to create Adventures. When you click **+ New Adventure**, the window shows a notice at the top with your **Mundo Plan**: the plan name, the storage used against its limit and the expiry date, next to the **Issue Mundo License** button.

![Create Adventure dialog with the Mundo Plan notice (plan name, storage used against the limit and expiry) and the Issue Mundo License button above the list of licenses](/img/gamifier-crear-aventura-plan-mundo.png)

1. Click **Issue Mundo License**.
2. In the **Issue Mundo License** window (which reminds you of your Plan, its expiry and the storage used), choose the game mode, **Individual** or **Team**, and click **Issue**.

![Issue Mundo License window with the Plan details and the choice of Individual or Team game mode](/img/gamifier-emitir-licencia-mundo.png)

3. The new license appears first in the list and **already selected** (as a Yearly license in the mode you chose): click **Continue** and carry on with the wizard.

![Create Adventure dialog with the newly issued yearly license selected at the top of the list and the Create Adventure button enabled](/img/gamifier-crear-aventura-licencia-mundo-emitida.png)

The Adventure is created under your Mundo contract: unlimited Tokens, and its storage is deducted from the Plan's overall quota.

:::note Plan storage used up
If your Mundo Plan's storage is used up, the **Issue Mundo License** button appears disabled and, when you hover over it, tells you why.
:::

### 📆 License dates in the Adventure list

In the **Adventure list**, under each Adventure's image, the License card shows its **type**, the date it was **Bought** and the date it **Expires**. That way you can tell at a glance when you need to renew, without opening each Adventure.

![Adventure list row with the License card: type, purchase date and expiry date](/img/gamifier-listado-licencia-fechas.png)

If the License **has expired**, the card turns orange with the **"License expired"** notice and shows the type, the purchase date and when it expired (**"Expired"**).

![List row with the orange License expired card: type, purchase date and the date it expired](/img/gamifier-listado-licencia-caducada.png)

| What you see under "Expires" | What it means |
|---|---|
| A date | The License is running and expires on that day. |
| **No expiry** | The License does not have an expiry date yet because it has not started counting (it starts when you [publish](publicar-aventura.md) the Adventure). It does not mean it will never expire. |
| **License expired** (orange card) | The License has already expired: assign a new one to make the Adventure playable again. |

Adventures without a License show **"No license assigned"**.

## 📅 Step 1 — Dates and language

The first step of the wizard asks you to set when your Adventure will be available and which language it will be shown in by default.

![Step 1 of the New Adventure wizard: start and end dates, default language and time zone](/img/gamifier-crear-paso1-fechas.png)

| Field | Required | Description |
|---|---|---|
| **Starts** | Yes | Date and time when the Adventure becomes active. Players cannot play before this date. Times use the 24-hour format. |
| **Ends** | Yes | Date and time when the Adventure ends automatically. It is set to 30 days after the start by default and cannot be earlier than it. |
| **Default language** | Yes | The Adventure's main language. It determines which language Players see the content in. Click the **Default language** button and pick it in the language window (with flag, name, code and search). You can add more languages later from the editor. |
| **Time Zone** | No | Defaults to `Europe/Madrid (UTC+02:00)`. Change it if your Adventure is played in another part of the world. |

:::tip
You can change the dates later from the Adventure editor. Do not worry if you do not have final dates yet — you can enter rough dates and change them before publishing.
:::

Once you have filled in the fields, click **Next →**.

## ✏️ Step 2 — Title and description

In this step you set what your Adventure will be called and, optionally, a short description.

![Wizard step 2: Title and description, with the default language indicator, the title field and the description area](/img/gamifier-wizard-paso2-titulo.png)

| Field | Required | Description |
|---|---|---|
| **Title** | Yes | Your Adventure's name. It is what Players see when they get in. Choose something descriptive and appealing. |
| **Description** | No | Introductory text shown next to the title. You can use it to briefly explain what the Adventure is about. |

At the top of the form you will see an indicator with the **default language** you chose in the previous step. The title and description you write here are in that language.

:::note
If you need your Adventure to be available in several languages, you can add translations of the title and description later from the editor's [Languages and translations](idiomas-traducciones.md) section.
:::

Click **Next →** to continue.

## 🏗️ Step 3 — How to build it {#como-construirla}

The last step asks how you want to build it and, unless you start from a template, whether it uses maps.

![Wizard step 3: Start from a template, With the assistant, step by step or Blank Adventure, and below, whether the Adventure needs maps](/img/gamifier-crear-como-construirla.png)

### How do you want to build it?

| Option | What it does | When to choose it |
|---|---|---|
| **Start from a template** (the fastest way) | Copies a ready-made Adventure to your account, with its Missions, Challenges and images. | You want something playable in minutes and will change it afterwards. |
| **With the assistant, step by step** (recommended) | Opens the [Adventure builder](constructor-de-aventuras.md), which guides you Mission by Mission and Challenge by Challenge. It only asks how many Missions there will be. | It is your first Adventure or you want to be guided. |
| **Blank Adventure** | Creates an empty Adventure. You add the Missions and Challenges yourself. | You already know what you want to build. |

### Start from a template {#plantillas}

This is the fastest way to begin. Each template is a complete Adventure, in Spanish and English, that is copied in full to your account. Then you change whatever you like: the original template stays as it is.

![Template gallery: Ruta por Barcelona and Reto de equipo, with their cover, who they are for, how many Missions and Challenges they have, how long they last and how much space they take up](/img/gamifier-crear-plantillas-galeria.png)

| Template | Who it's for | What it is |
|---|---|---|
| **Barcelona city trail** | Guides, tourist offices and accommodation | A walking route with an illustrated map and directions to each stop. If yours is another city, [move the points on the map](../retos/ubicacion-del-reto.md). |
| **Team challenge** | Companies, event agencies and trainers | Icebreakers, challenges to think as a team and a wheel to finish. |
| **Pirates!** (comic) | Families, schools and camps | A pirate story in 3 Missions and 32 Challenges, illustrated like a comic. |
| **Pirates!** (3D) | Families, schools and camps | The same story, illustrated like a 3D animated film. |
| **Classroom escape** | Teachers and trainers | An escape room for class: riddles, logic and team revision. |

1. Choose **"Start from a template"**.
2. Before you decide, you can get to know it better:
   - **"Look inside"** opens a window with its Missions and Challenges.
   - **"Try it as a Player"** opens it in the Webapp so you can play it. It doesn't use Tokens.

![Look inside window of the Ruta por Barcelona template, with the cover, the summary and the Challenges in each Mission](/img/gamifier-crear-plantilla-ver-por-dentro.png)

3. Click **"Use this template"**. In a few seconds you have the Adventure as a Draft, with the title and dates you entered and in the License you chose.
4. The [Adventure builder](constructor-de-aventuras.md) opens with every step already completed. Go through them to change texts, images and Challenges.

:::tip Check this after copying it
- **The title in the other languages.** The one you type only changes the default language; the rest keep the template's title (see [Languages and translations](idiomas-traducciones.md)).
- **Sign-up.** Templates are played [without sign-up](jugar-sin-registro.md), and so is your copy. You can change this in the Adventure Options.
:::

:::note If something doesn't fit
- **It doesn't fit in your License**: the wizard tells you how much space the template takes up and how much your license allows. Pick another template or a license with more space.
- **It isn't in your language**: the card tells you which language it will be copied in.
- **You can't see the option**: it only appears when there are templates available.
:::

### Does your Adventure need maps and geolocated Challenges?

If you choose the assistant or a blank Adventure, answer this question too: **"Yes, with maps"** if Players have to go to a place to play, or **"No, without maps"** if it is played from anywhere. You have to answer, but [you can change it whenever you want](mapas-poi.md#usa-mapas).

When you are done, click **Create Adventure** to finish.

## ✅ Result: your Adventure as a draft

After you click **Create Adventure**, if you chose the assistant the [Adventure builder](constructor-de-aventuras.md) opens. With **Blank Adventure** the Adventure page opens, where the [Next steps](constructor-de-aventuras.md#siguientes-pasos) card tells you how to carry on.

![Editor of the newly created Adventure showing the Draft status, dates, language, time zone and the assigned license](/img/gamifier-aventura-creada-draft.png)

Your new Adventure is created with these characteristics:

- **Status: Draft** — The Adventure is not visible to Players until you publish it.
- **GamePIN assigned** — A 9-digit numeric code is generated automatically; Players use it to join.
- **License linked** — The license you selected appears in the editor's *Adventure License* section.
- **Counters at zero** — The player counters all start at 0 because there are no Players yet.

:::warning The GamePIN is generated when you create the Adventure
The GamePIN is assigned at creation and cannot be changed afterwards. Share it with your Players only when you are ready for them to start playing.
:::

## Cloning an existing Adventure

Besides the creation wizard, the Game Master can **duplicate** an existing Adventure to create a complete copy without starting from scratch. This is useful for reusing the structure of a previous Adventure with a new group of Players, or for creating themed variants of the same experience.

### How to clone

Only someone who can manage an Adventure (its owner Game Master or the Game Designer assigned as creator) can duplicate it.

1. In the Adventure list, find the Adventure you want to duplicate.
2. Click the **"Duplicate"** button (copy icon) in the actions column of that row.
3. The **"Duplicate Adventure"** window opens with the Licenses available in the account: each row shows the type icon, the ID, the type, the billing period and the purchase date.
4. Select the License to assign the copy to and click **"Continue"**.
5. A waiting popup appears while the system copies all the content.
6. When it finishes, the new Adventure appears in the list with the original title followed by the suffix **"(Copia)"** and in **Draft** status, even if the original was published.

![Duplicate Adventure window — list of available Licenses with icon, ID, type, billing period and purchase date, and the Continue button](/img/gamifier-aventura-clonar-modal.png)

### What gets cloned

Everything is created **anew** in the copy: every Mission, Challenge, Digital Object, Digital Key, map, Point of Interest and Clan is a new item, independent of the original. You can edit or delete anything in the copy without changing the original Adventure (or the other way round).

The copy includes **all** the design content of the original Adventure:

- **Missions**, with their calls and notifications.
- **Every Challenge type with its full mechanic**: Augmented Reality, Fortune Wheel, Exact Answer, Word Cloud, Question / Answer with Audio and with Video… including the Challenges' QR codes and the social networks set up in Upload Photo.
- **Digital Objects** at Challenge, Mission and **Adventure** level, including **Digital Keys**: the locks in the copy point to the copy's Keys. If a Fortune Wheel slice delivered an Object, in the copy it delivers the copied Object.
- Adventure and Mission **End Conditions**, and Object delivery conditions, **with their AND/OR groups** exactly as they were.
- Voting **vote types** and the Voting and Word Cloud toggles.
- **Arena mode options**: countdown, points for speed and Mission selection.
- **Points of Interest**, Clans (without members), Tags, translations, Terms and Conditions and settings.
- **All the Adventure's media files**: images, **videos (including the cover video and the ending video)**, audio, Augmented Reality models, and images of maps, Digital Objects, POIs, Clans and notifications. You do not need to upload anything again: texts with images or links to the Adventure's files point to the copy's files.
- **The copy's own maps and location points**: you can move a GPS point or tweak an indoor map in the copy without changing the original Adventure (or the other way round).

### What does NOT get cloned

| Item | Reason |
|---|---|
| **Registered Players** | The copy starts clean, with no participants. |
| **Game states** | Points, progress and results are not carried over. |
| **Player photos** (`player_images/`) | Content generated by participants of the original Adventure. |
| **Access Tokens** | The copy starts from the new License assigned to it; new ones must be generated if the Adventure uses them. |
| **Keys already opened by Players** | That is game progress: in the copy all Keys are still to be earned. |
| **Votes cast** | Vote types are copied; Players' votes are not. |
| **Single-use prize codes** | Duplicating them would hand out the same code in two Adventures. |
| **Terms and Conditions acceptances** | Players of the copy have to accept them again. |
| **Assigned Game Designers** | The copy does not inherit the Game Designers assigned to the original Adventure: you have to assign them again if they need to work on it. |

### Important notes

- Cloning **uses up a License** from the account (the one selected in the dialog). If there are no free Licenses, you cannot clone.
- The cloned Adventure gets a **new GamePIN**, generated automatically.
- The copy is **always created as a Draft**, so you can review it before opening it to Players. When it is ready, [publish it](./publicar-aventura.md).
- After cloning, we recommend **reviewing the copy's settings**: rename the title, adjust the validity dates and check any sensitive data. Open one Challenge of each type and, if you use maps, check one.
- If duplication fails, no half-made Adventure is left in the list and the License you chose stays available so you can try again.
- Adventures duplicated **before August 1, 2026** are not fixed automatically: if an old copy has empty Challenges, you have to complete it by hand or duplicate again.
- The process may take a few seconds depending on the number of Missions, Challenges and media files.

:::tip 👑 For the Game Master
If you run the same training for several groups, clone the Adventure once you have designed it. Each group gets its own copy with a different GamePIN, a separate ranking and no interference between groups.
:::

:::info Just one part, or a copy outside AdventuriQ?
- To copy just one **Mission** or **Challenge** within the same Adventure, use [Duplicating a Mission](../misiones/duplicar-misiones.md) or [Duplicating a Challenge](../retos/duplicar-retos.md).
- To keep a **backup in a file** or move the Adventure **to another account**, use [Exporting and importing an Adventure](exportar-importar-aventura.md).
:::

## 🔜 Next steps

With the Adventure created, you can start designing its content:

1. **[Adventure builder](constructor-de-aventuras.md)** — Complete the Missions and Challenges with the assistant, or create them yourself from the Adventure page.
2. **[Settings](configuracion.md)** — Adjust the general parameters: visibility, Player controls, End Conditions, and so on.
3. **[Check Adventure](comprobar-aventura.md)** — Review everything that is missing in one go.
4. **[Publishing an Adventure](publicar-aventura.md)** — When it is ready, publish it so Players can get in.

:::tip Test your Adventure before publishing
Click **"Test as Player"** on the Next steps card: you can play it even while it is a Draft and, as the Adventure's Game Master or Game Designer, you don't use Tokens. If the App doesn't have your session open, it will ask you to log in with your account. Use the **Delete my plays** and **Delete my Items** buttons on the page to reset your tests without affecting anyone else.
:::
