---
sidebar_position: 5
title: 🔑 Single-use access Token
description: How to generate single-use access codes to monetize your Adventures — the GM buys Tokens, generates codes and sells them, and the Player redeems one to unlock the Adventure.
keywords: [token, single-use-access, monetization, code, lock, gamifier, webapp, adventuriq]
---

# 🔑 Single-use access Token

The **single-use access Token** is a one-time alphanumeric code that lets the Game Master monetize their Adventures. The GM generates individual codes from the Gamifier, sells them through whatever channel they like (their website, email, in person) and each Player uses their code to unlock the Adventure. Once redeemed, the code is tied to that Player and can't be reused by anyone else.

:::info 👑 Who needs to read this
**Game Master** — this page explains how to generate and manage single-use access Tokens for your Adventures. If you're a **Player**, all you need to know is that your Game Master will give you a code you'll have to enter to start playing.
:::

## How it works — the two keys

To access an Adventure protected with single-use access Tokens, the Player needs **two keys**:

| Key | What it does | When it's used | Is it consumed? |
|---|---|---|---|
| **GamePIN or direct link** | Links the Adventure to the Player's account | When discovering the Adventure | No — linking is free |
| **Single-use access Token** | Unlocks the Adventure so it can be played | When trying to enter for the first time | Yes — single use, it becomes invalid once redeemed |

Without the first key, the Player doesn't see the Adventure in their list. Without the second, they see it but can't get in — a lock screen appears asking them for the code.

:::warning Linking ≠ Accessing
**Linking** an Adventure (with the GamePIN or direct link) simply adds it to the Player's list. It's free and is explained in [Access an Adventure](./aventuras/acceder-a-una-aventura.md). **Accessing** (with the single-use access Token) is what unlocks the game. They are two separate steps.
:::

## Generating single-use access codes 👑

### Turning on Tokens in the Adventure

1. In the Gamifier, open the Adventure's details page.
2. In the side index (**Access** block), click **Access tokens per player** (just below "Lock access by code").
3. Turn on the toggle. The following text appears: *"Each player needs a unique token to access the Adventure."*
4. Save the Adventure.

![Access section in the Adventure editor — lock access by code (top) and access tokens per player (bottom), showing the two mutually exclusive methods](/img/gamifier-token-acceso-bloqueo-section.png)

When you turn on access Tokens, a panel opens with the **"Generate Tokens"** and **"Refresh"** buttons and the table of generated Tokens (empty at first).

![Access Tokens panel turned on — Generate Tokens and Refresh buttons, message saying no tokens have been generated](/img/gamifier-token-acceso-unico-panel.png)

:::note Tokens and the access code are mutually exclusive
You can't have "Lock access by code" (a shared code) and "Access tokens per player" (individual codes) turned on at the same time. Turning one on automatically turns the other off.
:::

### Generating the codes

1. Click **"Generate Tokens"**.
2. In the dialog that appears, enter how many Tokens you want to generate. The system shows the maximum available based on your Token balance (e.g. "max. 450").
3. Click **"Generate Tokens"** to confirm.
4. The codes appear in the table below, ready to hand out.

![Token generation dialog — numeric field with the maximum allowed based on the GM's available balance](/img/gamifier-token-acceso-unico-generar.png)

Each generated Token is an alphanumeric string of **9 uppercase characters**, unique per Adventure. The system generates the codes automatically — you can't choose them manually.

:::info Generation limit based on your balance
The maximum number of codes you can generate is limited by your balance of prepaid Tokens (the same ones you buy [singly or in packs](./tokens.md#packs-de-tokens)). Generating codes **doesn't consume** your balance — it only sets the cap. The Token is actually consumed when the Player accesses the Adventure for the first time, following the standard flow.
:::

### The Token table

Once generated, the Tokens appear in a table with the following columns:

| Column | Description |
|---|---|
| **Token** | The 9-character alphanumeric code. |
| **Status** | Active or Inactive. Only active Tokens can be redeemed by a Player. |
| **E-mail** | Email assigned to the Token (optional). If filled in, only the Player with that email can use it. |
| **Nickname** | Nickname of the Player who redeemed the Token (empty if it hasn't been used yet). |
| **Creation Date** | When the Token was generated. |
| **Joined at** | When the Player redeemed the Token (empty if it hasn't been used yet). |
| **Channel** | Where the code went out through: `gamifier` if you sent it yourself with the envelope button, or the name your store sends (`woocommerce`, `atrapalo`…). |

The table includes per-column filters and pagination. The **"Refresh"** button reloads the data so you can see in real time who has just redeemed their Token.

### Editing a Token

From the actions column of the table, you can edit an individual Token. What you can change depends on whether it has already been redeemed.

**Free Token** (not redeemed yet):

- **Change its value** — replace the code with a different one.
- **Assign an email** — tie the Token to a specific email. Only the Player whose email matches will be able to redeem it (the comparison is not case-sensitive).
- **Deactivate the Token** — change its status to Inactive without deleting it. The Player can't use it while it's inactive.

**Redeemed Token:** it stays tied to the Player who redeemed it. When you edit it you'll see the notice **"Token already redeemed by *Player*: it can only be activated or deactivated."**; the **Token** and **Player e-mail** fields are locked and you can only change the **Status**.

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-tokens-acceso-editar-canjeado.png — Ventana Editar token de un Token canjeado, con el aviso y los campos Token y E-mail bloqueados -->

To deactivate a redeemed Token: find its row in the table (it shows the Player who redeemed it), click the **edit** icon, change **Status** to "Inactive" and click **Save**.

:::warning Deactivating isn't releasing
Deactivating a redeemed Token stops anyone from entering with it, but it **doesn't release it**: it stays tied to the same Player and can't be sold again to someone else.
:::

:::note You're charged only once
Each redeemed Token costs you **1 Token only once**, even if the Player enters the code again or plays again after a Raze. If two people try to redeem the same code at the same time, only the first one succeeds.
:::

An Adventure's Tokens can be viewed and managed by its **owner**, its **creator** and the **Game Designers** belonging to the Game Master or assigned to the Adventure.

### Deleting Tokens

You can delete Tokens in two ways: one at a time with the trash icon on each row, or in bulk by selecting several rows with the checkboxes and clicking **"Delete selected"**.

## Automatic code delivery 📧

When someone buys your Adventure, AdventuriQ can **email them their code and the direct link to start playing**, without you having to look for a free code and write the email by hand. There are three ways to do it, from the most manual to the most automatic.

### Sending a code by email with one click

1. In the Adventure, in the **Access tokens per player** section, click **Refresh** to see the table.
2. On the row of a free code, click the **envelope** button (Send token by email).
3. Enter the buyer's email address and click **Send**.
4. The notice "Token sent to…" appears, the **E-mail** column is filled in with that address and the **Channel** column shows `gamifier`.

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-tokens-acceso-tabla-envio-email.png — Tabla de Tokens con el botón del sobre y la columna Canal (requiere generar Tokens en la Aventura de prueba) -->
<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-tokens-acceso-dialogo-enviar-email.png — Diálogo «Enviar token por email» con el campo de correo -->

The code is **tied to that email address**: only that person can redeem it.

### Exporting free codes to CSV

If you sell on a platform that delivers codes to the buyer automatically, click **Export CSV (free)**. A file downloads with two columns, the code and its play link, ready to upload to that platform. Only the codes that are still free at that moment (unused and with no email assigned) are exported.

### Connecting your online store

Your store (WooCommerce, Shopify, Zapier, Make…) can ask AdventuriQ to deliver a code automatically **every time a purchase is confirmed**. To do that it needs a secret key:

1. Open your [user profile](./gamifier/perfil-de-usuario.md) in the Gamifier (your avatar menu, top right → **My profile**).
2. Go to the **Account** tab: on the right is the **API Key — External Token Sales** block.
3. Click **Generate API key**. The key appears along with a sample configuration ready to copy.
4. Give that key to whoever maintains your store so they can set it up.

![The API Key — External Token Sales section of the profile, with the Generate API key button](/img/gamifier-perfil-api-key.png)

If the key leaks or you want to change it, click **Regenerate** (creates a new one and invalidates the old one) or **Revoke** (deactivates it).

:::caution The key is secret
Only share it with whoever sets up your store. Don't paste it into emails, shared documents or screenshots.
:::

If the store reports the same purchase twice (common with automatic notifications), AdventuriQ delivers the **same code** instead of spending a new one, as long as the store sends the order reference.

### What the buyer receives

- An email with the Adventure's **header image**, its title, the **code clearly displayed** and the **Start the Adventure** button.
- The email is **signed by the Adventure's creator** and carries their address: if the buyer replies, they write to you, not to the platform.
- When they click the button, they sign up or log in **with the email used for the purchase**, the Webapp opens the Adventure with the **code already filled in** and all they have to do is tap **Check code**.

<!-- 📸 CAPTURA PENDIENTE: /img/tokens-acceso-correo-entrega.png — Correo que recibe el comprador con la cabecera, el código y el botón Empezar la Aventura -->
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-token-acceso-prerelleno.png — Pantalla del código de acceso con el Token ya relleno tras abrir el enlace del correo -->

:::warning The buyer must sign in with the same email
This is an anti-fraud protection: the code can only be redeemed with the email it was sent to. Playing as a guest or with another account won't work. If the buyer wants to **give** the experience as a gift, send the code to the email of the person who's going to play.
:::

:::note When the Token is charged
The balance is deducted when the buyer **redeems** the code, not when it's generated or sent. Codes that have been generated but not yet redeemed count as reserved and reduce how many you can generate.
:::

## What the Player sees 🎮

### Adventure visible but locked

When the Player links an Adventure protected with Tokens (using the GamePIN or direct link), the Adventure appears in their list as usual. However, when they tap to enter, they're shown a **lock screen** titled "Enter your access Token" with a text field.

### Redeeming the Token

1. The Player enters the 9-character code the Game Master gave them.
2. They tap validate.
3. If the Token is valid and hasn't been used, the Player goes straight into the Adventure and the Token is permanently tied to their account.
4. On later visits, the Player goes straight in without having to enter the code again.

### Possible errors

If the Token isn't valid, the system shows a clear message depending on the case:

| Situation | Message |
|---|---|
| Token doesn't exist or is mistyped | "Invalid or not found Token." |
| Token already redeemed by another Player | "This Token has already been used by another player." |
| Email doesn't match the assigned one | "The email assigned to the Token doesn't match the player's." |

## The monetization model 💰

The single-use access Token is the tool that lets the Game Master **sell access** to their Adventures. The money flow is simple:

1. **Buy**: the GM buys standard Tokens in the [AdventuriQ store](./tokens.md) at €1 per Token.
2. **Generate**: from the Gamifier, they generate single-use access codes for the Adventure. The number of codes is limited by their Token balance, but generating them doesn't consume the balance.
3. **Sell**: they hand out the codes to their customers/students/participants through whatever channel they prefer (their own website, email, a marketplace, in person) at the price they decide.
4. **The Player redeems**: each buyer enters their code and unlocks the Adventure. At that moment 1 Token is consumed from the GM's balance (standard consumption flow).

The GM sets the profit margin. The unit cost of the Token is always €1 (consumed when the Player accesses); the GM decides the selling price of the code based on the market and the value the Adventure offers.

:::tip 👑 For the Game Master
The single-use access Token is especially useful for trainers selling gamified courses, organizers of tourist routes, creators of scavenger hunts with paid registration, or any scenario where each participant pays individually for their access.
:::

## How it relates to standard Tokens

The single-use access Token and the standard Token are two uses of the same resource (the GM's Token balance), but they work differently:

| Aspect | Standard Token (no access code) | Single-use access Token |
|---|---|---|
| **When the Token is consumed** | When the Player accesses the Adventure | When the Player accesses the Adventure (same) |
| **Who manages access** | Direct access — the Player gets in with no barrier | The GM generates a code and controls who can get in |
| **Format** | Automatic, transparent | 9-character alphanumeric code the Player enters |
| **Monetization** | Not direct | Yes — the GM sells the codes at the price they decide |
| **Lock screen** | No | Yes — the Player must enter the code before accessing |

In both cases, the Token is consumed at the same moment: when the Player accesses the Adventure for the first time. The difference is that the single-use access Token adds an **entry barrier** (the code) that the GM can sell, controlling who gets in and monetizing the experience.

## Important notes

- **Tokens don't expire.** Once generated, codes are valid indefinitely until someone redeems them or the GM deletes them.
- **Code format:** 9 uppercase alphanumeric characters, with no spaces or special characters. Unique per Adventure.
- **Email is optional but recommended.** If you assign an email to a Token, you make sure only that person can use it. If not, whoever types it first gets it.
- **Use the link in the email.** If someone who had already unlocked that Adventure before enters a code by hand (without using the link in the email), the app lets them in without redeeming it. With the link in the email —the normal purchase flow— the code is always redeemed and recorded.
- **Existing Adventures aren't affected.** Turning on Tokens in an Adventure that already has Players doesn't lock out the Players who are already playing — it only affects new access.

## Keep learning

- The overall business model: [Tokens and Licenses](./tokens.md).
- How the Player links an Adventure (key 1): [Access an Adventure](./aventuras/acceder-a-una-aventura.md).
- General Adventure settings: [Settings](./aventuras/configuracion.md).
