---
sidebar_position: 3
title: 📢 Publishing an Adventure
description: How to publish an Adventure in AdventuriQ so Players can play it — the Draft → Published life cycle, pre-publishing checklist, what happens when you publish and how to unpublish.
keywords: [adventure, publish, published, draft, status, license, expiry, gamepin, gamifier, adventuriq]
---

# 📢 Publishing an Adventure

:::info 👑 Who can do this
Only the **Game Master** can switch an Adventure's status between Draft and Published.
:::
<!-- REVISAR: confirmar si un Game Designer asignado también ve el campo Estado (FSD 2026-10-30 cambiar-estado-aventura-desde-listado) -->

Publishing an Adventure is the step that makes it available to Players. Until then, the Adventure stays in **Draft** and is only visible to the Game Master and the assigned Game Designers. The usual cycle is:

1. **Create** the Adventure (see [Creating an Adventure](crear-aventura.md)).
2. **Set up** its content: Missions, Challenges, rewards, maps, etc.
3. **Publish** when everything is ready — the step covered on this page.

## ✅ Before publishing — Checklist

Before changing the status to Published, make sure you have covered these points:

| Item | Where it is set up | Why it matters |
|---|---|---|
| **Dates (Starts / Ends)** | Adventure editor → General settings | They define the play window. Players can only get in within this period. |
| **At least one Mission with Challenges** | Adventure editor → Missions | With no Missions or Challenges, Players will enter an empty Adventure. |
| **Title and description** | Adventure editor → Content | It is the first thing Players see when they get in. |
| **Cover image** | Adventure editor → Images | It appears on the Adventure's start screen in the Webapp. |
| **Enough Tokens** | Summary panel / [Token Store](/tokens) | Each new Player uses 1 Token when starting the Adventure. Without Tokens you can't publish and new Players can't join. You don't need them with the [Free License](../licencia-gratis.md) or a Luna or Mundo Plan. |
| **GamePIN shared** | Adventure editor → Adventure Access | Players need the GamePIN (or the direct link / QR) to join. |

:::tip Let the Gamifier review it for you
Click **[Check Adventure](comprobar-aventura.md)** on the Adventure page: it goes through every Mission, Challenge, language and image, and takes you to fix whatever is missing. Things left undone don't stop you from publishing: only the License, the Tokens and the storage do (see [Why could it not be published?](#-why-could-it-not-be-published)).
:::

:::tip Test before publishing
While the Adventure is in Draft, you can play it with your account, if you are its Game Master or its Game Designer, without using Tokens: click **"Test as Player"** on the [Next steps](constructor-de-aventuras.md#siguientes-pasos) card. If the App doesn't have your session open, it takes you to the login screen so you can [log in with your account](jugar-sin-registro.md#probar-en-borrador). Take the chance to go through the whole experience and check that Challenges, maps and rewards work as you expect.
:::

## 🚀 How to publish an Adventure

You can change an Adventure's status from **two places**: directly in the **Adventures list** or from the Adventure's **editor**. In both cases the change **is saved instantly**, without clicking "Save Adventure", and a window confirms the result. If it is the first time or something is left to review, you will see a [confirmation window](#confirmacion) first.

### From the Adventures list

1. In the Gamifier's side menu, go to **Adventures**.
2. Find the Adventure. On the right of its row, next to the number of Players, you will see a drop-down with the current status (in green if it is published).
3. Choose **PUBLISHED**. While it saves, a small loading indicator appears next to the drop-down.

![Row of the Adventures list with the drop-down in the Status column](/img/gamifier-listado-estado-desplegable.png)

4. If the Adventure meets the conditions, the **"Status updated"** window appears: *The Adventure "[title]" is now PUBLISHED.* Click **OK**.

![Status updated window over the Adventures list after publishing an Adventure](/img/gamifier-listado-estado-publicada-ok.png)

If it does not, the **"The Adventure could not be published"** window appears with the reasons, and the drop-down goes back to **DRAFT** (see [Why could it not be published?](#-why-could-it-not-be-published)).

### From the Adventure editor

1. Go to **Adventures** and click the Adventure to open the editor.
2. Find the **Status** field (just below the dates) and choose **published**.

![Adventure editor with the Status field set to "draft" — the Adventure is not yet visible to Players](/img/gamifier-estado-draft.png)

3. **There is no need to click "Save Adventure"**: the Adventure saves itself at that moment and the **"Status updated"** window appears: *The Adventure is now PUBLISHED. The rest of the changes in the form have also been saved.*

![Status updated window in the Adventure editor, stating that the rest of the changes in the form have also been saved](/img/gamifier-editor-estado-autoguardado.png)

:::warning Changing the status saves the whole form
The automatic save stores **the whole Adventure**: if you had other unfinished changes in the editor (dates, texts…), they are saved too. And if publishing is blocked, the status goes back to **draft**, but **the rest of the changes are saved**.
:::

:::tip Publishing as you pay
If you buy the license [from the Adventure page](../tokens.md#renovar), it can be published automatically as soon as the payment is confirmed.
:::

### The confirmation before publishing {#confirmacion}

Before publishing, the Gamifier reviews the Adventure. If the License has not started counting yet or something is pending, it shows you and asks you to confirm:

![The Publish the Adventure? window: notice that the License starts counting, a Mission with no Challenges and how many things are left to review](/img/gamifier-publicar-confirmacion-avisos.png)

- **The License**: the first time, it reminds you that it starts counting and for how many days. This cannot be undone. If the license is going to expire **before the "Ends" date**, it warns you too: on that day the Adventure will no longer be published.
- **Before publishing, check this**: Missions with no Challenges, Challenges with the sample text, Challenges that are not in any Mission or dates already past.
- **"N things left to review. Check Adventure →"**: takes you to [Check Adventure](comprobar-aventura.md) without publishing.

Click **Publish** to go ahead or **Cancel** to leave it as it was. The warnings are there to help: you can publish anyway.

:::caution If there is nothing to warn about, it publishes straight away
When the License is already running and nothing is pending, the Adventure is published as soon as you change the status, and Players can see it immediately if the dates allow it.
:::

## ❓ Why could it not be published?

To go from **Draft** to **Published**, the Adventure has to meet these conditions. If any of them fails, the **"The Adventure could not be published"** window shows you **all** the ones not met (not just the first) and the Adventure stays in Draft:

| Condition | Message if not met | How to fix it |
|---|---|---|
| Having a License assigned | "It has no License assigned." | Assign a License in the editor's **Adventure License** section. |
| The License must not have expired | "Its License has expired." | [Renew the License](../tokens.md#renovar) from the Adventure page. |
| Its owner must have Tokens available (does not apply with the Luna Plan, Mundo Plan or Free License) | "Its owner has no Tokens available." | [Buy Tokens](../tokens.md#comprar). |
| Not using more storage than its License allows | "It uses more storage than its License allows." | Delete files you do not use from the [Media Library](../gamifier/biblioteca-de-medios.md) or extend the storage with a [Booster](configuracion.md#-expanding-storage-with-boosters). |
| Not being parked with a Parking | "It is parked with a Parking: assign an Adventure license to it to be able to publish it." | Assign an Adventure License (see [Parking License](../tokens.md#-parking-license-parking-an-adventure)). |

![The Adventure could not be published window with the reason Its License has expired](/img/gamifier-listado-estado-publicacion-bloqueada.png)

:::note Newly assigned Licenses
An Adventure with a newly assigned License, whose period had not started counting yet, sometimes could not be published, as if the License had expired. This has been fixed: it publishes without problems and the License period starts counting at that moment.
:::

## 📌 What happens when you publish

When you change the status to **published**, several things happen:

### The license expiry clock starts

When you publish for the first time, the license assigned to the Adventure starts its validity period. If the Adventure **is already published** when you apply the license, it starts counting at that moment; when you renew, the days you had left are added. You can see the expiry date in the editor's **Adventure License** section, where the **Expires on** field shows the exact expiry date.

| License type | Duration from publication |
|---|---|
| Creator plan, 1 year | 12 months |
| Creator plan, 1 month | 31 days |
| [Free License](../licencia-gratis.md) | 10 days |
| Previous plan, annual | 12 months |
| Previous plan, monthly | 31 days |

See the details and prices in [Tokens and Licenses](/tokens).

:::danger Expiry cannot be undone
Once you publish the Adventure, the license clock starts and **does not stop**. Even if you put the Adventure back in Draft, the expiry date keeps running. Plan the moment of the first publication carefully.
:::

### The GamePIN becomes active

The 9-digit GamePIN (generated when the Adventure was created) becomes operational. Players can enter it in the Webapp, scan the QR code or use the direct link to join the Adventure.

### Players can get in (within the date window)

If the current date is within the period set in **Starts** and **Ends**, Players can get in straight away. If the start date has not arrived yet, the Adventure will show as published but Players will not be able to play until that date is reached.

### Tokens are used

Each Player who taps **Go** on the Adventure's start screen will use **1 Token** from your balance, including those who get in with an access code, QR or single-use access Token. Make sure you have enough Tokens before sharing the GamePIN. If your Adventure is covered by a **Luna Plan or Mundo Plan**, or has the **Free License**, it does not use Tokens and the block for lack of Tokens does not affect you.

If you run out while the Adventure is published, anyone already playing carries on and new Players wait until you buy more. You have 7 days before it is unpublished (see [What happens if I run out of Tokens?](../tokens.md#sin-tokens)).

### If it later goes over its storage

Players' photos and videos take up space too. If the Adventure exceeds its License's storage, it **stays published for 3 days** so you can fix it (see [When you reach the storage limit](configuracion.md#limite-de-espacio)).

## 🔄 Unpublishing an Adventure (back to Draft)

You can return a published Adventure to **Draft** at any time, from the **Adventures list** (status drop-down in its row → **DRAFT**) or from the **editor** (**Status** field → **draft**). Going back to Draft has no conditions and, as with publishing, it is saved instantly and the "Status updated" window appears. When it goes back to Draft:

- **Players who had already joined** keep their progress, but cannot keep playing until you publish again.
- **New Players** cannot join with the GamePIN.
- Only the Game Master and the assigned Game Designers can access the Adventure.
- Players who are playing at that moment **receive no warning** — they simply can no longer move forward.

:::tip When to unpublish?
Going back to Draft is useful if you spot a mistake in the Challenges or need to make adjustments without affecting Players.
:::

:::warning Expiry does not pause
Remember that when you go back to Draft, the license expiry **keeps running**. Do not use Draft as a way to "pause" the Adventure in the long term.
:::

## 📅 Dates and play window

The **Starts** and **Ends** dates work together with the status to determine when an Adventure can be played:

| Status | Within dates | Outside dates |
|---|---|---|
| **Published** | ✅ Players can play | ❌ Players cannot get in |
| **Draft** | ❌ Game Master and Game Designers only | ❌ Game Master and Game Designers only |

For a Player to be able to play, **both conditions** must be met: the Adventure must be Published **and** the current date must be within the Starts–Ends period.

If a Player tries to get in outside the date window, they will see a message depending on the case:

- **Before the start date** → the Player sees the message **"Coming soon"**.
- **After the end date** → the Player sees the message **"Finished"**.

:::tip
Dates can be changed at any time from the editor, in both Draft and Published. If you need to extend the play period, just adjust the **Ends** date.
:::

## 🔜 Next steps

With the Adventure published, you can now:

1. **Share the GamePIN** with your Players — send them the code, the direct link or the QR from the Adventure access section in the editor.
2. **Monitor participation** in real time from the editor's indicators and the Ranking.
3. **Check the Game Board** to analyze the results by Challenge.
