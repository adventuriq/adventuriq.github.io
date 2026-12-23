---
sidebar_position: 4
title: 🪙 Tokens and Licenses
description: How Tokens and Licenses work in AdventuriQ — the Creator plan, Token packs, renewals, annual plans and frequently asked questions about the platform's business model.
keywords: [tokens, licenses, prices, creator plan, token packs, renew license, free license, luna plan, mundo plan, parking, booster, storage, notifications, email, inactive adventures, backup, adventuriq, gamification, cost, budget, pay per use, branding]
---

# 🪙 Tokens and Licenses

:::info 👑 Who needs to read this
**Game Master** — this page helps you understand AdventuriQ's business model so you can budget your Adventures.
:::

AdventuriQ works with a simple, transparent model based on two elements: **Licenses** (to create Adventures) and **Tokens** (so Players can play). Here's everything you need to know to plan your investment.

:::tip 🎁 Want to try before you pay?
With the **[Free License](licencia-gratis.md)** you create an Adventure and up to 10 Players can play it, with no card and without using Tokens.
:::

## 💡 AdventuriQ's economics in 30 seconds

AdventuriQ's business model comes down to two steps: the Game Master gets a License to activate their Adventure and buys the Tokens they need for their Players. Each Player consumes one Token when they start their game.

```mermaid
flowchart LR
    GM["👑 Game Master"]
    LIC["📄 Creator plan<br/>1 month or 1 year"]
    TOK["🎟️ Tokens<br/>1 per Player"]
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

### Creator plan {#plan-creador}

This is the License for publishing an Adventure. It covers both **individual** and **team** play.

| Creator plan | Price | Duration from publishing |
|---|---|---|
| **1 month** | €19 | 31 days |
| **1 year** | €190 (you save €38) | 12 months |

*Prices exclude taxes.* It includes **1 published Adventure** and **75 MB** of space.

:::warning Tokens are sold separately
The Creator plan **doesn't include Tokens**: each new Player uses 1, and without Tokens you can't publish the Adventure.
:::

It's a **one-time payment**, not a subscription: it doesn't renew itself.

:::note Did you buy a License before?
The monthly and annual Licenses, individual or team, that you already had **are still valid until they expire**. You'll recognize them by the **"Previous plan"** tag.
:::

There are two other Licenses: the **[Free License](licencia-gratis.md)**, to try things out with up to 10 Players, and the **[Parking License](#-parking-license-parking-an-adventure)**, which isn't for playing but for **keeping** an Adventure you're not using, at a lower cost.

### Buying from the Gamifier {#comprar}

The **"Plans and Tokens"** window shows you the prices without leaving the Gamifier.

![Plans and Tokens window: Creator plan for 1 month and 1 year, and Tokens singly and in packs, each with its Buy button](/img/gamifier-planes-y-tokens.png)

1. Open it from the **Adventure list** ("Buy Tokens" or "Buy Licenses") or from your **[Profile](gamifier/perfil-de-usuario.md#tu-plan)** ("See the Creator plan" or "Buy tokens").
2. Click **Buy** on whatever you need. The store opens in another tab.
3. Pay **with the same email as your AdventuriQ account**: that way the purchase reaches the Gamifier on its own.

Licenses bought this way stay **unused** until you put them in an Adventure ([how to do it](#usar-licencia)). The exception is the Free License: if your Adventure has it, the Creator plan is applied to it automatically.

:::tip The easiest way: buy from the Adventure
If you already know which Adventure it's for, buy it [from its page](#renovar): it is applied automatically and can be published as you pay.
:::

:::tip 🕐 Expiry starts when you publish, not when you buy
You can buy your License today and take the days or weeks you need to build your Adventure. The clock only starts ticking when you **publish the Adventure** and Players can start playing it. No rush, no time pressure while you create.

If the Adventure **is already published**, the days start counting as soon as the License is applied to it. When you [renew](#renovar) before it expires, the days you had left are added.
:::

### License statuses

| Status | What it means |
|---|---|
| **Assignable** | Bought and still without an expiry date: it isn't assigned to any Adventure, or the Adventure hasn't been published yet. |
| **Active** | Assigned to a published Adventure and with a future expiry date (1 month or 1 year depending on the type). |
| **Expired** | The expiry date has already passed. |

### What happens when a License expires?

When a License expires, Players can no longer access the Adventure: in the automatic check that runs every night, the published Adventure is **unpublished** and you receive an email explaining why. The **settings and content stay intact** — all you have to do is [renew the License](#renovar) to make it playable again.

If you won't be playing it for a while but want to keep it exactly as it is (with the Players' progress and photos), assign it a [Parking License](#-parking-license-parking-an-adventure).

:::info
AdventuriQ emails you in advance before the expiry date, so you can renew without interruptions (see [Email notifications](#-email-notifications)).
:::

The License is managed from the [Adventure settings](aventuras/configuracion.md) in the Gamifier.

:::tip How to choose your License
- **[Free License](licencia-gratis.md)** to try things out with a small group.
- **1-month Creator plan** for an event or a campaign of a few months: you only pay for what you use.
- **1-year Creator plan** if the Adventure will be active almost all year: it costs the same as 10 months.
- **[Luna or Mundo Plans](#-alternative-annual-plans)** if you need unlimited Players or several Adventures.
- **[Webapp branding](#branderizacion-del-webapp)** if you want Players to play with your visual identity: it's a separate service you can add to any License or Plan.
:::

## 🔄 Renewing an Adventure's license {#renovar}

From the Adventure page you buy everything it needs in **a single payment**: license, Boosters and Tokens. Once the payment is confirmed it is applied automatically, with nothing to assign by hand.

:::info 👑 Who can do this
The Adventure's **owner**. Game Designers don't buy. Adventures under a Luna or Mundo Plan don't need a license.
:::

1. Open the Adventure page and go to **Adventure License**.
2. Click **"Renew license and Boosters"**. If the Adventure has the Free License, the button is called **"Move to the Creator plan"**; if it has no valid license, **"See plans"**.

![Purchase window from the Adventure page: 1 year selected, one space Booster, the Tokens, Publish the Adventure after payment turned on and the total](/img/gamifier-renovar-licencia.png)

3. Under **"What do you want to buy?"**, choose **1 month** or **1 year**. Below it you see the date it will expire. If you have days left, they **are added** to the new ones.
4. Under **"Space Boosters"**, choose how many you want, 20 at most.
5. Under **"Tokens"**, add the ones you need.
6. Leave **"Publish the Adventure after payment"** on, or turn it off if you are still preparing it. It only appears if it isn't published yet.
7. Click **"Go to payment"**. The store opens with everything in the cart.
8. Pay **with the same email as your account**. In a couple of minutes it is applied automatically and you get an email with the result: how long the license is valid, the Boosters applied and whether it has been published.

:::warning Boosters don't move to the new license
If your current license has Boosters and you want to keep them, you have to buy them again. The window already adds them for you.
:::

:::note If it isn't published when you pay
With 0 Tokens, or if the files take up more than the license allows, the license **is applied anyway** but the Adventure stays a Draft. The email tells you why.
:::

### Buying only Boosters

In the same window, choose **"Boosters only"**, say how many and click **"Go to payment"**. Once the payment is confirmed, the Adventure has the new space. If your license's days haven't started counting yet, the window only offers you Boosters: there is no need to renew it.

### If you haven't paid yet

The page shows **"Purchase awaiting payment"**. Click **"Go to payment"** to return to the cart, or **"Cancel the purchase"** if you have changed your mind.

![Purchase awaiting payment notice on the Adventure page, with the Go to payment and Cancel the purchase buttons](/img/gamifier-compra-pendiente.png)

The purchase is kept for **15 days**. If you pay later than that, the license stays "unused" and you apply it as explained below.

### Using a license you have already bought {#usar-licencia}

If you bought the license directly in the store, you get an email telling you it is ready and letting you choose the Adventure and, on your Adventures' pages, the **"You have an unused license"** notice.

![You have an unused license notice on the Adventure page, with the Use it in this Adventure and publish button](/img/gamifier-licencia-sin-usar.png)

1. Click the Adventure's button in the email, or **"Use it in this Adventure and publish"** on its page.
2. Check the days and the space, and decide whether to **publish it now**.
3. Confirm. The license stays in that Adventure and is no longer available for the others.

![Use the license you bought window: 31 days, space and the Publish the Adventure now switch](/img/gamifier-usar-licencia-comprada.png)

You can also pick it by hand with [Assign license](aventuras/configuracion.md#-assigning-a-license).

## 📧 Email notifications

AdventuriQ writes to you **before** something runs out, so you can act in time and your Adventure doesn't get unpublished. You get an email when:

| Situation | When we notify you (by default) |
|---|---|
| The **License** of one of your Adventures is about to expire and there's no other License to take over | About 7 days before |
| A **Game Designer License** is about to expire | About 7 days before |
| Your **Luna or Mundo Plan** is about to expire | About 30 days before |
| You're **low on Tokens** (5 or fewer) or have **run out**, and you have published Adventures that consume them | The moment a Player spends the Token that crosses the threshold |
| A **published Adventure** (or your Plan) reaches **85%** of its storage, or **100%** | As soon as it happens. If it goes over while published, the email includes the **deadline** to fix it (see [Storage per Adventure](#-storage-per-adventure)) |
| You have **Boosters** bought more than 3 days ago that you haven't applied yet | A few days after the purchase |

- All notifications arrive **together in a single email**, in your preferred language (Spanish or English), with a button that takes you straight to the Adventure or to your Profile.
- **Each situation is notified only once.** If you resolve it (buy Tokens, renew the License…) and it happens again later, we'll notify you again.
- You don't have to turn anything on: notifications go to your Game Master account's email. The same notifications appear in your [Profile](gamifier/perfil-de-usuario.md#warnings).

<!-- 📸 CAPTURA PENDIENTE: /img/tokens-correo-avisos.png — Correo «Tienes 3 avisos sobre tu cuenta» con varios bloques (Tokens, Licencia, Booster) -->

:::tip From the email to the fix in one click
If you get, for example, "The license for *My Adventure* expires on 21/11/2026", click **Open the Adventure** in the email and [renew the License](#renovar) from the **Adventure License** section of its details page. From then on you won't get any more notifications about that License.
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

If you don't have a free one, [buy it from the Adventure page itself](#renovar): it is applied automatically.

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

The **[Free License](licencia-gratis.md#-when-it-ends)** has its own time limits: 60 days, and a ZIP copy for 90.

## 🎟️ Game Tokens

A **Token** is each Player's entry ticket to an Adventure. Every time a Player starts a new game, they consume one Token.

| Aspect | Detail |
|---|---|
| **Price** | €1 per Token, or less if you buy a [pack](#packs-de-tokens) |
| **Who consumes it** | The Player, when tapping "Go" to start the Adventure |
| **When it's consumed** | Once per new game: the first time the Player opens the Adventure and loads its Missions. Not when signing up, not when adding the Adventure by GamePIN, and not when unlocking it with a code |

### Token packs {#packs-de-tokens}

| Pack | Price | Per Token |
|---|---|---|
| **1 Token** (you choose how many) | €1 | €1 |
| **50 Tokens** | €45 | €0.90 |
| **200 Tokens** | €160 | €0.80 |
| **1,000 Tokens** | €700 | €0.70 |

*Prices exclude taxes.* You buy them in the ["Plans and Tokens"](#comprar) window or at the same time as you [renew the License](#renovar).

### A concrete example

Imagine you want to launch a team building Adventure for 30 people. Depending on the duration and use, these are the three typical setups:

**Scenario A — One-off event (1 month):**

| Item | Units | Cost |
|---|---|---|
| Creator plan, 1 month | 1 | €19 |
| Tokens for Players | 30 | €30 |
| **Total** | | **€49** |

**Scenario B — 3-month campaign:**

| Item | Units | Cost |
|---|---|---|
| Creator plan, 1 month × 3 | 3 | €57 |
| Tokens for Players | 30 | €30 |
| **Total** | | **€87** |

**Scenario C — Adventure active all year round:**

| Item | Units | Cost |
|---|---|---|
| Creator plan, 1 year | 1 | €190 |
| Tokens for Players | 30 | €30 |
| **Total** | | **€220** |

*Prices exclude taxes. Applicable taxes are calculated during checkout according to current legislation and the billing country.*

:::note What if they play in teams?
It costs the same: the Creator plan covers individual and team play.
:::

:::tip Three advantages of Tokens
- **They don't expire**: the Tokens you buy today are still valid in a year, two, or however long you need.
- **They're fungible**: a Token bought for Adventure A can be used in Adventure B. They aren't tied to a specific Adventure.
- **Cheaper in packs**: €1 if you buy them singly and from €0.70 in packs, with no hidden costs.
:::

### What happens if I run out of Tokens? {#sin-tokens}

Your published Adventures **don't close all of a sudden**:

- **Anyone already playing** carries on as normal.
- **New Players** can't join: they see that the Adventure [has reached its player limit](aventuras/acceder-a-una-aventura.md#limite-de-jugadores). As soon as you buy Tokens, they get in.
- You have **7 days** of leeway. If they go by and you still have no Tokens, the Adventures are unpublished.

Your [Profile](gamifier/perfil-de-usuario.md#warnings) tells you how many Players were left out and in which Adventure. None of this affects Adventures with a **Luna or Mundo Plan**, which don't use Tokens.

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
| ❌ | Any game in an Adventure with the **[Free License](licencia-gratis.md)** | No (the limit is 10 Players) |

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
| You want to try AdventuriQ with a small group | **[Free License](licencia-gratis.md)** |
| One-off event or a campaign of a few months | **Creator plan, 1 month** + Tokens |
| Adventure active all year round, known Players | **Creator plan, 1 year** + Tokens |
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
Yes: the [packs](#packs-de-tokens) of 50, 200 and 1,000 Tokens work out cheaper than buying them singly. If you're going to have lots of Players all year, consider the [annual plans](#-alternative-annual-plans), which include flat-rate Tokens.

**1 month or 1 year — which suits me?**
The 1-month plan gives you maximum flexibility: you only pay for the months you use. The 1-year plan costs the same as 10 months, so it pays off if the Adventure will be active almost all year, and you can forget about renewing. If you're going to have lots of Players, consider the [annual plans](#-alternative-annual-plans).

**Do I need a different License to play in teams?**
No. The Creator plan covers both modes and you choose in the Adventure itself (see [Teams](aventuras/equipos-clanes.md)). In team play, on top of the player ranking, there is a team ranking and one for each player within their team.

**Does the Creator plan renew itself?**
No. It's a one-time payment: we don't charge you anything else unless you buy it. We let you know when the date is getting close, and you can [renew it from the Adventure](#renovar) without losing the days you have left.

**What about the Licenses I bought before?**
They work the same way until they expire, and you'll recognize them by the **"Previous plan"** tag.

**What happens if my License expires?**
Players can't access the Adventure until a new License is activated. The settings and content stay intact — all you have to do is [renew it from the Adventure page](#renovar). AdventuriQ emails you in advance before this happens (see [Email notifications](#-email-notifications)).

**When does the License expiry start counting?**
The expiry kicks in when you **publish your Adventure** (the moment Players can start playing it), not when you buy the License or while you're building it. This means you can get the License in advance and work on your Adventure at your own pace — the clock only starts when you publish. If the License is applied to an Adventure that **is already published** (for example, when renewing), the clock starts at that moment; if the Adventure is in draft, it waits until you publish it.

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

:::warning If the Adventure goes over its storage, you have 3 days
This can happen, for example, with the Players' photos. The Adventure **stays published for 3 full days**: if it goes over on the 21st, until the 24th inclusive. We tell you by email and with a red warning in your [Profile](gamifier/perfil-de-usuario.md#warnings), with the deadline. As soon as it fits again, the warning goes away; otherwise, it is unpublished on the night of the last day. With a **Luna or Mundo Plan**, the storage and the deadline belong to the Plan: if it runs out, all its Adventures are unpublished.
:::

![Storage limit reached notice when trying to upload a file to the Media Library with the License's storage full](/img/gamifier-biblioteca-limite-espacio.png)

:::info Players' photos aren't cut off abruptly
So as not to interrupt a game in progress, Players can keep uploading photos and videos in [Upload Photo](retos/subir-foto.md) Challenges with a **grace margin** above the limit (by default, up to 150% of the storage). If the Adventure also goes over that margin, the Player sees the message "This Adventure has run out of storage and cannot take more photos or videos. Let the organiser know.".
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
