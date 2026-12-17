---
sidebar_position: 4
title: 🪙 Tokens and Licenses
description: How Tokens and Licenses work in AdventuriQ — prices, annual plans, benefits and frequently asked questions about the platform's business model.
keywords: [tokens, licenses, prices, luna plan, mundo plan, parking, booster, storage, notifications, email, inactive adventures, backup, adventuriq, gamification, cost, budget, pay per use, branding]
---

# 🪙 Tokens and Licenses

:::info 👑 Who needs to read this
**Game Master** — this page helps you understand AdventuriQ's business model so you can budget your Adventures.
:::

AdventuriQ works with a simple, transparent model based on two elements: **Licenses** (to create Adventures) and **Tokens** (so Players can play). Here's everything you need to know to plan your investment.

## 💡 AdventuriQ's economics in 30 seconds

AdventuriQ's business model comes down to two steps: the Game Master gets a License to activate their Adventure and buys the Tokens they need for their Players. Each Player consumes one Token when they start their game.

```mermaid
flowchart LR
    GM["👑 Game Master"]
    LIC["📄 License<br/>Individual or Team<br/>Monthly or Annual"]
    TOK["🎟️ Tokens<br/>€1 / Player"]
    AVE["🎮 Adventure<br/>active"]
    PL["👤 Player<br/>plays"]

    GM -->|"buys"| LIC
    GM -->|"buys"| TOK
    LIC -->|"activates"| AVE
    PL -->|"consumes 1 Token"| AVE
```

*Prices exclude taxes. Applicable taxes are calculated during checkout according to current legislation and the billing country.*

## 📄 Adventure Licenses

A **License** is what activates your Adventure on the platform. Without one, the Adventure stays in Draft status and Players can't access it.

AdventuriQ offers four types of License per Adventure, depending on the **game mode** (individual or team) and the **duration** (monthly or annual):

| Type | Price | Duration | Game mode | Available rankings |
|---|---|---|---|---|
| **Monthly License (individual)** | €18 / month | 30 days from publication | Individual | Player ranking |
| **Monthly License (team)** | €36 / month | 30 days from publication | Team | Player ranking + team ranking |
| **Annual License (individual)** | €200 / year | 12 months from publication | Individual | Player ranking |
| **Annual License (team)** | €400 / year | 12 months from publication | Team | Player ranking + team ranking |

On top of these four, there is the **[Parking License](#-parking-license-parking-an-adventure)** (monthly or annual), which isn't for playing but for **keeping** an Adventure you're not using, at a lower cost.

You choose between **Individual and Team** when you [create the Adventure](aventuras/crear-aventura.md), and that determines whether Players compete only individually or also grouped into teams (Clans). With a Team License, in addition to the individual ranking, rankings are generated per team and for each player within their team.

:::tip 🕐 Expiry starts when you publish, not when you buy
You can buy your License today and take the days or weeks you need to build your Adventure. The clock only starts ticking when you **publish the Adventure** and Players can start playing it. No rush, no time pressure while you create.

If you **renew** the License of an Adventure that is already published, the new License starts counting from the moment you assign it.
:::

### License statuses

| Status | What it means |
|---|---|
| **Assignable** | Bought and still without an expiry date: it isn't assigned to any Adventure, or the Adventure hasn't been published yet. |
| **Active** | Assigned to a published Adventure and with a future expiry date (1 month or 1 year depending on the type). |
| **Expired** | The expiry date has already passed. |

### What happens when a License expires?

When a License expires, Players can no longer access the Adventure: in the automatic check that runs every night, the published Adventure is **unpublished** and you receive an email explaining why. The **settings and content stay intact** — all you have to do is activate a new License to make it playable again.

If you won't be playing it for a while but want to keep it exactly as it is (with the Players' progress and photos), assign it a [Parking License](#-parking-license-parking-an-adventure).

:::info
AdventuriQ emails you in advance before the expiry date, so you can renew without interruptions (see [Email notifications](#-email-notifications)).
:::

The License is managed from the [Adventure settings](aventuras/configuracion.md) in the Gamifier.

:::tip How to choose your License
- **Individual** if each Player competes on their own. **Team** if you want Players to play grouped into teams (Clans) with a team ranking.
- **Monthly** if your Adventure lasts 1-3 months: maximum flexibility, you only pay for what you use.
- **Annual** if your Adventure will be active for 4 months or more: you skip managing renewals and optimize cost.
- **[Luna or Mundo Plans](#-alternative-annual-plans)** if you need unlimited Players or several Adventures.
- **[Webapp branding](#branderizacion-del-webapp)** if you want Players to play with your visual identity: it's a separate service you can add to any License or Plan.
:::

## 📧 Email notifications

AdventuriQ writes to you **before** something runs out, so you can act in time and your Adventure doesn't get unpublished. You get an email when:

| Situation | When we notify you (by default) |
|---|---|
| The **License** of one of your Adventures is about to expire and there's no other License to take over | About 7 days before |
| A **Game Designer License** is about to expire | About 7 days before |
| Your **Luna or Mundo Plan** is about to expire | About 30 days before |
| You're **low on Tokens** (5 or fewer) or have **run out**, and you have published Adventures that consume them | The moment a Player spends the Token that crosses the threshold |
| A **published Adventure** (or your Plan) reaches **85%** of its storage, or **100%** | As soon as it happens |
| You have **Boosters** bought more than 3 days ago that you haven't applied yet | A few days after the purchase |

- All notifications arrive **together in a single email**, in your preferred language (Spanish or English), with a button that takes you straight to the Adventure or to your Profile.
- **Each situation is notified only once.** If you resolve it (buy Tokens, renew the License…) and it happens again later, we'll notify you again.
- You don't have to turn anything on: notifications go to your Game Master account's email. The same notifications appear in your [Profile](gamifier/perfil-de-usuario.md#warnings).

<!-- 📸 CAPTURA PENDIENTE: /img/tokens-correo-avisos.png — Correo «Tienes 3 avisos sobre tu cuenta» con varios bloques (Tokens, Licencia, Booster) -->

:::tip From the email to the fix in one click
If you get, for example, "The license for *My Adventure* expires on 21/11/2026", click **Open the Adventure** in the email and assign a new License from the **Adventure License** section of its details page. From then on you won't get any more notifications about that License.
:::

## 🚗 Parking License: parking an Adventure

The **Parking License** lets you **park** an Adventure that isn't being played and keep it whole at a lower cost than an Adventure License. While it's parked:

- **Everything** is kept: the content, the files, the Players' progress and their photos.
- The Adventure **can't be published or played**.

| Parking | Duration |
|---|---|
| **Adventure Parking (Monthly)** | 31 days from when it's assigned to the Adventure |
| **Adventure Parking (Annual)** | 12 months from when it's assigned to the Adventure |

Unlike Adventure Licenses, which start counting when you publish, Parking starts counting **as soon as you assign it**. You buy it in the Store and it arrives in your account like any other License.

### Parking an Adventure

1. Open the Adventure from the Adventure list.
2. If it's published, change its status to **Draft** and save: while the Adventure is published, Parking Licenses appear disabled in the picker with the text "Unpublish the Adventure to be able to assign a Parking to it.".

![License picker in a published Adventure: the Adventure Parking (Annual) License appears disabled with the text Unpublish the Adventure to be able to assign a Parking to it](/img/gamifier-licencia-parking-selector-publicada.png)
3. In the **Adventure License** section, click **Assign license**.
4. Choose **"Adventure Parking (Monthly)"** or **"Adventure Parking (Annual)"** (badge with a "P") and click **Select**.
5. Click **Save Adventure**.

![License picker with the type filters, the two Parking Licenses (Monthly and Annual, badge with a P) and the Monthly Parking selected](/img/gamifier-licencia-parking-selector.png)

The section shows the Parking badge and the **"Parked Adventure."** notice: its files, the Players' progress and their photos are kept, but it can't be published. The notice also shows **until what date** the Parking lasts, which also appears under **Expires on**.

![Adventure License section of a parked Adventure: Adventure Parking (Monthly) with its badge, the Parked Adventure notice with the date it's valid until, and the expiry date](/img/gamifier-licencia-parking-aparcada.png)

### If the Adventure already had an Adventure License

What happens when you save depends on whether that License has already started counting:

| The Adventure License… | What happens when you save with the Parking |
|---|---|
| **Is unused**: the Adventure has never been published (newly created, duplicated or imported) and **Expires on** is empty | The Parking becomes the Adventure's License and the previous License **becomes free again**: you'll see it in the picker again to use it in another Adventure. |
| **Is already in use**: the Adventure was published, has a date in **Expires on** and hasn't expired yet | The Parking is **neither assigned nor consumed**: it stays available and doesn't start counting. The **"The Parking has not been assigned"** window appears: "The Adventure has a valid license that is already in use. You can park it with a Parking once that license expires.". When you close it, the details page shows the Adventure License again. |

![The Parking has not been assigned window over the Adventure's details page, with the text The Adventure has a valid license that is already in use and the OK button](/img/gamifier-licencia-parking-aviso-licencia-en-uso.png)

Licenses that have already expired keep appearing in the Adventure's history, as before.

### Spotting parked Adventures in the list

In the [Adventure list](aventuras/crear-aventura.md#-license-dates-in-the-adventure-list), the License card of an Adventure parked with a valid Parking is shown in **purple**, with "Adventure Parking (Monthly)" or "Adventure Parking (Annual)" and its **Bought** and **Expires** dates. An expired Parking is shown in orange, like any expired License.

![Adventure list with two rows: at the top an Adventure with an Annual Adventure License and below it a parked Adventure, with the purple Adventure Parking (Monthly) card and its Bought and Expires dates](/img/gamifier-licencia-parking-listado.png)

### Playing a parked Adventure again

1. Open the parked Adventure and click **Assign license**.
2. Choose an **Adventure License** (monthly or annual) and save.
3. Change the status to **Published**. The new License starts counting from that moment.

If you try to publish a parked Adventure without changing its License, the reasons window tells you: "It is parked with a Parking: assign an Adventure license to it to be able to publish it." (see [Why couldn't it be published?](aventuras/publicar-aventura.md#-why-could-it-not-be-published)).

![The Adventure could not be published window with the reason It is parked with a Parking](/img/gamifier-publicar-motivo-parking.png)

:::note What you should know about Parking
- **Storage**: Parking keeps the storage limit the Adventure's last License had, Boosters included. Whatever fits within that limit is kept in full.
- **It can't be used to** publish, create a new Adventure, duplicate or import: those screens don't offer Parking Licenses.
- **When the Parking expires**, the Adventure still can't be published, just as with an expired License. To keep it, assign it another Parking or an Adventure License. If an Adventure goes a long time without a License or Parking, it ends up being deleted: see [Adventures without a License](#-adventures-without-a-license-warnings-and-deletion).
:::

## 🧹 Adventures without a License: warnings and deletion

An Adventure that is **not published**, has no valid Adventure License and no Parking, and takes up at least 1 MB, is considered **inactive**. If it stays that way for a long time, AdventuriQ deletes its files, but it warns you several times first and always keeps a **ZIP backup** you can download.

| Time without a License or Parking (by default) | What happens |
|---|---|
| **3 months** | You get the email "An Adventure without a license is going to be deleted". |
| **30 days** and **7 days** before deletion | New email reminders. |
| **6 months** | The Adventure's files are deleted (images, videos, audio files and the Players' photos) and it disappears from the list. You get the email "We have deleted the files of an inactive Adventure". |

While the countdown is running, the Adventure's details page shows the red notice **"This Adventure will be deleted on (date)."** at the top, with the days left and how to prevent it.

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-aventura-inactiva-aviso-borrado.png — Ficha de una Aventura en cuenta atrás, con el aviso rojo de borrado -->

:::tip How to prevent deletion
Assign it an **Adventure License** (to play it again) or a **[Parking](#-parking-license-parking-an-adventure)** (just to keep it) from **Assign license** and click **Save Adventure**. The countdown is cancelled immediately.
:::

### Recovering a deleted Adventure

1. Open your **Profile**, **History** tab, and scroll down to the **"[Backups](gamifier/perfil-de-usuario.md#backups)"** block: all your ZIP backups are there, the ones you exported yourself and the ones saved before an inactive Adventure was deleted ("Source" column: **"Deleted for inactivity"**). The "Available until" column shows until when you can download it.
2. Click the **Download** button (arrow icon).
3. In the Adventure list, click **Import** and follow the wizard (see [Export and import an Adventure](aventuras/exportar-importar-aventura.md)). A new Adventure is created, in Draft and with a different GamePIN.

![Backups block in the Profile with two exported backups: Adventure, Source, Date, Size, Available until and the download button](/img/gamifier-perfil-copias-de-seguridad.png)

:::warning What the backup doesn't keep
The ZIP backup keeps the whole design (Missions, Challenges, Objects, texts, maps, languages) and its files, but **not** the games, the Players' progress or their photos. If you want to keep those too, use a **Parking**. The backup is kept for **1 year**; after that it's deleted and the Adventure can no longer be recovered.
:::

Adventures in accounts with a **Luna or Mundo Plan** are not deleted. The period starts counting from when the Adventure's last License or Parking expires, but never before 16 November 2026.

## 🎟️ Game Tokens

A **Token** is each Player's entry ticket to an Adventure. Every time a Player starts a new game, they consume one Token.

| Aspect | Detail |
|---|---|
| **Price** | €1 per Token |
| **Who consumes it** | The Player, when tapping "Go" to start the Adventure |
| **When it's consumed** | Once per new game: the first time the Player opens the Adventure and loads its Missions. Not when signing up, not when adding the Adventure by GamePIN, and not when unlocking it with a code |

### A concrete example

Imagine you want to launch a team building Adventure for 30 people **in individual mode**. Depending on the duration and use, these are the three typical setups:

**Scenario A — One-off event (1 month):**

| Item | Units | Cost |
|---|---|---|
| Monthly License (individual) | 1 | €18 |
| Tokens for Players | 30 | €30 |
| **Total** | | **€48** |

**Scenario B — 3-month campaign:**

| Item | Units | Cost |
|---|---|---|
| Monthly License (individual) × 3 | 3 | €54 |
| Tokens for Players | 30 | €30 |
| **Total** | | **€84** |

**Scenario C — Adventure active all year round:**

| Item | Units | Cost |
|---|---|---|
| Annual License (individual) | 1 | €200 |
| Tokens for Players | 30 | €30 |
| **Total** | | **€230** |

*Prices exclude taxes. Applicable taxes are calculated during checkout according to current legislation and the billing country.*

:::note What if you need Team mode?
Replace the Individual License with the Team one: €36 / month or €400 / year. The cost of Tokens stays the same.
:::

:::tip Three advantages of Tokens
- **They don't expire**: the Tokens you buy today are still valid in a year, two, or however long you need.
- **They're fungible**: a Token bought for Adventure A can be used in Adventure B. They aren't tied to a specific Adventure.
- **Flat, transparent price**: €1 per Token, no tiers, no fine print, no hidden costs.
:::

### What does and doesn't consume a Token

| | Situation | Consumes a Token? |
|---|---|---|
| ✅ | A Player starts a new game in an Adventure | **Yes** |
| ✅ | A Player enters an Adventure protected with an **access code, QR code or single-use access Token** for the first time | **Yes** (1 Token, same as without a lock) |
| ✅ | A Player plays [without signing up](aventuras/jugar-sin-registro.md) | **Yes** (1 Token per Player) |
| ✅ | A Player restarts their game (if the Adventure allows replaying) and starts over | **Yes** |
| ❌ | A Player continues a game already in progress | No |
| ❌ | The Game Master does a Raze (resetting the Players' progress) | No |
| ❌ | You play with the account that **created** the Adventure (or that of the Game Designer you assigned it to) or with its **owner's** account | No |
| ❌ | Any game in an Adventure covered by an active **Luna Plan or Mundo Plan** | No (the limit is the contracted storage) |

You can track your balance and every Token added or deducted in your [Gamifier profile](./gamifier/perfil-de-usuario.md#token-movements), under the **History › Token movements** tab. On an Adventure's details page, a dash (**-**) in the Token balance means your account doesn't have any movements yet, not that the balance is zero.

:::info Each game is a separate entry ticket
If a Player wants to replay an Adventure — for example, in a second edition of a training course, to improve their score or simply to enjoy it again — they'll consume a new Token. This way you always know exactly how much each experience costs.
:::

## 📦 Alternative: Annual plans

If your case calls for volume — lots of Players, lots of Adventures or continuous use throughout the year — the annual plans give you a **flat rate for a full year, with no monthly renewals and unlimited Players**.

### Luna Plan

One Adventure, unlimited Players for a year. Ideal if you have a stable experience that you reuse with different groups.

**What's included:**

- 1 Annual Adventure License
- **Flat-rate Tokens** — unlimited Players all year
- Annual renewal

**From €750 / year** *(price excluding taxes)*

The Luna Plan fits your case if you are:

- **A city council or tourist office** with a permanent gamified route.
- **A company with gamified onboarding** that takes on new employees regularly.
- **A trainer or teacher** with a course you reuse across several editions.
- **A museum or cultural venue** with a stable interactive experience.
- **The organizer of an annual event** (conference, trade fair, conference days) that repeats every year.

:::info Interested?
**[Ask about your Luna Plan](mailto:start@adventuriq.com?subject=Consulta%20Plan%20Luna)** — we'll put together a proposal tailored to your volume and needs.
:::

### Mundo Plan

Unlimited Adventures, unlimited Players for a year. Designed for organizations that manage a catalog of gamified experiences.

**What's included:**

- **Unlimited Adventure Licenses** — create as many as you need
- **Flat-rate Tokens** — unlimited Players all year
- Annual contract

**From €3,600 / year** *(price excluding taxes)*

The Mundo Plan fits your case if you are:

- **An events or team building agency** offering gamified experiences to different clients.
- **A DMC or tourism company** with a catalog of routes and activities.
- **A training company** with multiple gamified courses.
- **An HR department** with ongoing engagement, culture or development programs.
- **A consultancy with its own methodologies** that gamifies processes for its clients.

:::info Interested?
**[Ask about your Mundo Plan](mailto:start@adventuriq.com?subject=Consulta%20Plan%20Mundo)** — we'll put together a proposal tailored to your catalog and scale.
:::

:::info Plans that adapt to you
Every organization is different. [Contact us](mailto:start@adventuriq.com) and we'll prepare a personalized proposal that fits your volume, your sector and the way you work.
:::

## ✨ Webapp branding {#branderizacion-del-webapp}

You can customize the Webapp your Players see with your **organization's colors and logo**, on your **own domain** or on an AdventuriQ subdomain. Your Players experience the Adventure with your visual identity, reinforcing your brand at every moment of the game.

Branding is **contracted and billed separately**, and it's available with **any License or Plan**, not just the annual plans. [Contact us](mailto:start@adventuriq.com?subject=Consulta%20Branderizaci%C3%B3n) when you need it. Once it's active, you can follow your App's versions from [My App](gamifier/mi-app.md).

## 📊 Which model suits me?

| Scenario | Best option |
|---|---|
| One-off event, 1-3 months, Players compete individually | **Monthly License (individual)** + Tokens |
| One-off event, 1-3 months, Players compete in teams | **Monthly License (team)** + Tokens |
| Adventure active all year round, known Players | **Annual License (individual or team)** + Tokens |
| Stable Adventure with many Players a year | **Luna Plan** |
| Multiple Adventures in a professional catalog | **Mundo Plan** |
| You want your brand in the game (colors, logo and domain) | **Webapp branding**, with any of the options above |

## ❓ Frequently asked questions

**Do Tokens expire?**
No, never. The Tokens you buy stay in your account indefinitely until they're used.

**Does testing my Adventure use Tokens?**
No, if you play it with the account that **created** it (or that of the Game Designer you assigned it to) or with its **owner's** account. You can test it even as a Draft. Any other account spends a Token like one more Player, even if it belongs to a Game Master or a Game Designer.

**Can I use Tokens in several different Adventures?**
Yes, Tokens are fungible. A Token originally bought for one Adventure can be used in any other Adventure in your account.

**What happens if I buy more Tokens than I use?**
They stay in your account with no expiry, ready for future Adventures. No penalty, nothing lost.

**Are there volume discounts on Tokens?**
No — the price is flat: €1 per Token regardless of the quantity. If you're after volume, consider the [annual plans](#-alternative-annual-plans), which include flat-rate Tokens.

**Monthly License or Annual License — which suits me?**
If your Adventure will be active for 1-3 months, the Monthly License gives you maximum flexibility. From the fourth month on, the Annual License starts to pay off and saves you managing renewals. If you're going to have lots of Players, consider the [annual plans](#-alternative-annual-plans).

**What's the difference between an Individual and a Team License?**
The Individual License only generates a player ranking. The Team License adds rankings per team and for each player within their team, and includes team (Clan) management from the Gamifier. You choose when you [create the Adventure](aventuras/crear-aventura.md), and it determines the game mode.

**What happens if my License expires?**
Players can't access the Adventure until a new License is activated. The settings and content stay intact — all you have to do is activate a new License to make it playable again. AdventuriQ emails you in advance before this happens (see [Email notifications](#-email-notifications)).

**When does the License expiry start counting?**
The expiry kicks in when you **publish your Adventure** (the moment Players can start playing it), not when you buy the License or while you're building it. This means you can get the License in advance and work on your Adventure at your own pace — the clock only starts when you publish. If you assign a new License to an Adventure that **is already published** (for example, to renew it), the clock starts at that moment; if the Adventure is in draft, it waits until you publish it.

**What is Webapp branding?**
It's a customization of the Webapp your Players see: your organization's corporate colors and logo, on your own domain or on an AdventuriQ subdomain. It reinforces your brand in every game. It's a service that is **contracted and billed separately** and that you can add to any License or Plan.

**Does a Raze consume Tokens?**
No. A Raze only resets the Adventure's progress — it neither consumes nor refunds Tokens. It's a tool to "clean up" an Adventure's state at no extra cost.

**What happens if a Player wants to replay the Adventure after a Raze?**
They'll consume a new Token when starting the new game. Each game is a separate entry ticket, which lets you budget with complete transparency. The exception is Adventures with a [single-use access Token](tokens-acceso-unico.md): the Token is spent when the code is redeemed, and playing again after a Raze doesn't spend another one.

**Can I switch from pay-per-use to an annual plan later?**
Yes, at any time. [Contact us](mailto:start@adventuriq.com?subject=Cambio%20a%20plan%20anual) and we'll help you move to the plan that best fits your case.

## 🔑 Single-use access Token

If you want to monetize your Adventure by selling individual access to your Players, see [Single-use access Token](./tokens-acceso-unico.md) — a mechanism that lets you generate one-time codes (limited by your Token balance) and sell them at the price you decide.

## 💾 Storage per Adventure

Each Adventure License includes a **storage limit** for media files (images, videos and audio). Storage is used up when you upload files from any form in the Gamifier: Adventure, Mission, Challenge, Digital Object, POI, Clan or the [Media Library](gamifier/biblioteca-de-medios.md).

If an Adventure reaches **100%** of its storage, the Game Master can no longer upload files, from any form or from the Media Library. When they try, the **"Storage limit reached"** notice appears. To keep uploading, delete files you don't use from the Media Library or expand the License's storage with a [Booster](aventuras/configuracion.md#-expanding-storage-with-boosters) (+100 MB each).

![Storage limit reached notice when trying to upload a file to the Media Library with the License's storage full](/img/gamifier-biblioteca-limite-espacio.png)

:::info Players' photos aren't cut off abruptly
So as not to interrupt a game in progress, Players can keep uploading photos and videos in [Upload Photo](retos/subir-foto.md) Challenges with a **grace margin** above the limit (by default, up to 150% of the storage). If the Adventure also goes over that margin, the Player sees the message "This Adventure has run out of space and doesn't accept any more photos or videos. Let the organizer know.".
:::

Your [profile](gamifier/perfil-de-usuario.md#warnings) notifies you when an Adventure goes over 85% of its storage.

You can check the storage used in the Media Library header and in the Adventure list, which shows the usage indicator (e.g. "127 MB / 1.46 GB").

## 📚 Keep learning

| Next step | What you'll find |
|---|---|
| [Create an Adventure](aventuras/crear-aventura.md) | How to create your first Adventure step by step |
| [Single-use access Token](tokens-acceso-unico.md) | Monetize your Adventures with individual access codes |
| [Media Library](gamifier/biblioteca-de-medios.md) | Media file manager and storage control |
| [What is AdventuriQ?](/) | Back to the manual's home page |
