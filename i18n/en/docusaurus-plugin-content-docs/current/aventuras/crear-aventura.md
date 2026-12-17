---
sidebar_position: 0
title: 🚀 Creating an Adventure
description: How to create a new Adventure in AdventuriQ with the step-by-step creation wizard — license selection, dates, language, title and initial structure.
keywords: [adventure, create, new, assistant, wizard, license, mundo plan, expiry, duplicate, gamifier, adventuriq]
---

# 🚀 Creating an Adventure

:::info 👑 Who can do this
Only the **Game Master** can create new Adventures.
:::

Creating an Adventure is the first step in building your gamified experience in AdventuriQ. You do it in the Gamifier with a guided three-step wizard that takes you from choosing the license to having your Adventure ready to design.

## 📋 Before you start

To create an Adventure you need:

- An **available License** (unassigned and not expired), or an active **Mundo Plan**, which lets you issue the License as you create the Adventure (see [With a Mundo Plan](#-with-a-mundo-plan-issuing-the-license-as-you-create-the-adventure)). If you do not have one, you can buy it from the summary panel or from the [Token Store](/tokens).
- Enough **Tokens** for Players to get in once you publish the Adventure. Tokens are not used up when you create the Adventure, only when Players start it.

:::tip No licenses?
In the Adventure list you can see how many licenses you have available on the **Available Licenses** card. It counts the Adventure Licenses that are **unassigned and not expired**: exactly the ones you will see when you create the Adventure. If the number is 0, click **Buy Licenses** to get a new one. If you have a **Mundo Plan**, there is no need to buy: issue the License from the creation dialog itself.

The **Game Designers** card works the same way: it counts the unassigned Game Designer Licenses that have not expired.
:::

## 🎯 Starting the wizard

1. In the Gamifier side menu, go to **Adventures**.
2. Click the green **+ New Adventure** button in the list header (you also have it on the **My Adventures** card in your account summary).

![Account summary cards in the Adventure list: My Adventures with the + New Adventure link, Token Balance, Available Licenses and Game Designers](/img/gamifier-listado-resumen-cuenta.png)

### Selecting a License

When you click **+ New Adventure**, a dialog opens with the list of your available licenses. Select the license you want to assign to your new Adventure and click **Create Adventure**.

![License selection dialog showing the available licenses with ID, Type, Billing Period and purchase date columns](/img/gamifier-crear-seleccionar-licencia.png)

Each license shows its type and billing period. There are four variants, depending on game mode and duration:

| Type | Duration | Game mode | Rankings available |
|---|---|---|---|
| **YEARLY Adventure License (team play)** | 12 months from publication | Team | Individual ranking + team ranking + player's ranking within their team |
| **YEARLY Adventure License (individual play)** | 12 months from publication | Individual | Individual ranking only |
| **MONTHLY Adventure License (team play)** | 30 days from publication | Team | Individual ranking + team ranking + player's ranking within their team |
| **MONTHLY Adventure License (individual play)** | 30 days from publication | Individual | Individual ranking only |

:::info Prices and pricing model
See the prices of each license type and how Tokens work in [Tokens and Licenses](/tokens).
:::

:::note
The license is linked to the Adventure the moment you create it. You can see which license each Adventure has from its page, in the **Adventure License** section. If you need to change it later, click **Assign license** there: the License picker opens with a filter by type, sort order and search (see [Assigning a License](configuracion.md#-assigning-a-license)).
:::

### 🌍 With a Mundo Plan: issuing the License as you create the Adventure

If you have an active **Mundo Plan**, you do not need to buy Licenses to create Adventures. When you click **+ New Adventure**, the dialog shows a notice at the top with your **Mundo Plan**: the plan name, the storage used against its limit and the expiry date, next to the **Issue Mundo License** button.

![Create Adventure dialog with the Mundo Plan notice (plan name, storage used against the limit and expiry) and the Issue Mundo License button above the list of licenses](/img/gamifier-crear-aventura-plan-mundo.png)

1. Click **Issue Mundo License**.
2. In the **Issue Mundo License** window (which reminds you of your Plan, its expiry and the storage used), choose the game mode, **Individual** or **Team**, and click **Issue**.

![Issue Mundo License window with the Plan details and the choice of Individual or Team game mode](/img/gamifier-emitir-licencia-mundo.png)

3. The new license appears first in the list and **already selected** (as a Yearly license in the mode you chose): click **Create Adventure** and carry on with the wizard.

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

![Wizard step 1: Adventure dates and language, with start date, end date, default language and time zone fields](/img/gamifier-wizard-paso1-fechas.png)

| Field | Required | Description |
|---|---|---|
| **Starts** | Yes | Date and time when the Adventure becomes active. Players cannot play before this date. |
| **Ends** | Yes | Date and time when the Adventure ends automatically. |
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

## 🏗️ Step 3 — Adventure structure

The last step lets you choose how to start designing your Adventure. You have two options:

![Wizard step 3: Adventure structure with two options — Blank Adventure and Generate structure](/img/gamifier-wizard-paso3-estructura.png)

### Blank Adventure

Creates an empty Adventure with no content. You design the Missions and Challenges from scratch. This is the recommended option if you already know what you want to build.

### Generate structure

Automatically generates sample Missions and Challenges so you have a base to work on. It is useful if you want to explore what the platform can do or need a quick starting point.

When you select **Generate structure**, a settings panel appears where you can say how many items to create:

| Parameter | Description |
|---|---|
| **No. of Missions** | Number of Missions to generate. |
| **No. of Q&A** | Question / Answer Challenges per Mission. |
| **No. of Call to Action** | Call to Action Challenges per Mission. |
| **No. of Upload Photo** | Upload Photo Challenges per Mission. |
| **No. of Free Response** | Open Response Challenges per Mission. |
| **No. of Linked Questions** | Linked Questions Challenges per Mission. |
| **No. of questions in each Linked Questions** | Questions inside each Linked Questions Challenge. |
| **Use geolocated maps** | If turned on, GPS maps are generated instead of image maps. |

Once you have chosen an option, click **Create Adventure** to finish.

## ✅ Result: your Adventure in Draft status

After you click **Create Adventure**, the system shows a confirmation message: **Adventure created!** The Adventure editor then opens with all the settings ready for you to start designing.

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

1. **[Settings](configuracion.md)** — Adjust the general parameters: visibility, Player controls, End Conditions, and so on.
2. **[Publishing an Adventure](publicar-aventura.md)** — When you are ready, change the status from Draft to Published so Players can get in.
3. **Creating Missions and Challenges** — Start designing the experience by adding Missions and Challenges to your Adventure.

:::tip Test your Adventure before publishing
While the Adventure is in Draft status, you can try the Challenges yourself as Game Designer. Use the **Delete my plays** and **Delete my items** buttons in the editor to reset your tests without affecting anyone else.
:::
