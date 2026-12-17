---
sidebar_position: 10.5
title: 🎁 Giving Digital Objects
description: Let the Players of an Adventure give each other Digital Objects and Keys from the Webapp, picking the recipient with a search box or by scanning their QR code.
keywords: [give, gift, digital objects, digital keys, chest, keychain, my items, qr, exchange, players, gamifier, webapp, adventuriq]
---

# 🎁 Giving Digital Objects

:::info 🎯 Combined view
The **Game Master** and the **Game Designer** decide whether gifts are allowed in each Adventure (👑). The **Player** gives Objects from the Webapp (🎮).
:::

With **Allow giving Items away** turned on, each Player can give one of their Digital Objects to another Player in the same Adventure. They pick the recipient with a search box or by scanning the QR code on their profile, and the Object passes to the other Player instantly.

## 🎯 What it is for

Gifting turns prizes into something that circulates among Players:

- **Sticker collections**: whoever has a duplicate gives it to someone who is missing it.
- **Teamwork without Clans**: one Player passes another the clue or the Key they need to move forward.
- **In-person events**: two Players meet, one shows their QR code and the other gives them an Object.

Any Digital Object can be given: image, audio, video, prizes with a unique code (the code travels with the Object) and [Digital Keys](./llaves-digitales.md).

## 📍 Allowing gifts in an Adventure 👑

The switch is **off by default** in every Adventure, including the ones that already existed.

1. Go to **Adventures** and open the Adventure's page.
2. In the side index, click **Adventure Options**.
3. Turn on **Allow giving Items away** (just before **Play without sign-up (nickname)**).
4. Click **Save Adventure**.

![The Adventure Options section with the Allow giving Items away switch turned on, between Enable Word Cloud in the logbook and Play without sign-up](/img/gamifier-aventura-permitir-regalar-objetos.png)

When you hover over the switch, the Gamifier reminds you of the essentials: the Object no longer belongs to the giver, whoever gives away a Key keeps what they already unlocked with it, and gifts can be checked in each Player's detail page.

## 🎮 How the Player gives an Object

### From the Chest or the Keychain

1. Inside the Adventure, open the **Chest** (or the **Keychain**, if it is a Digital Key) from the [Logbook](./bitacora.md).
2. Tap the Object to open its card.
3. Tap **Give**, above **Back**.

![A Digital Object's card in the Chest with the Give and Back buttons](/img/webapp-regalar-ficha-objeto.png)

4. In **«Who are you giving "…" to?»** choose the recipient:
   - **Scan their QR**: use the camera to scan the QR code the other Player has in the **QR** tab of their profile.
   - **Search Player…**: type their name or find them in the list of the Adventure's Players and tap them.

![The Give screen: Who are you giving the Object to?, the Scan their QR button, the Search Player box and the list of the Adventure's Players](/img/webapp-regalar-elegir-player.png)

5. In **«Give this Item away?»** check the name and avatar of the recipient and tap **Yes, give it** (or **Cancel**).

![The Give this Item away? confirmation, with the receiving Player and the warning that the Object will no longer be among your Objects and that this cannot be undone](/img/webapp-regalar-confirmacion.png)

6. The message **«You gave "…" to …»** appears and the Object disappears from your Chest.

![The You gave the Object to the other Player message over the Chest, which no longer has that Object](/img/webapp-regalar-hecho.png)

If the Object is a **Digital Key**, the confirmation adds a warning specific to Keys (see [Digital Keys](#llaves-digitales) below).

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-regalar-confirmacion-llave.png — Confirmación al regalar una Llave Digital, con su aviso -->

### From the profile

The **My Items** tab of the [profile](../webapp/perfil.md#my-items-tab) gathers the Player's Digital Objects from all their Adventures, grouped by Adventure. Tapping an Object opens its card, and it is given in the same way, from step 3. The gift always goes to a Player in the Adventure the Object belongs to.

### Showing your QR code to receive a gift

The recipient opens their profile, taps the **QR** tab and shows it to the giver.

## 🎁 What the recipient sees

The recipient **does not have to accept anything** and does not get a notification: the next time they open the Chest (or the Keychain), they will see the Object with the caption **«Given to you by …»**. If the Object is translated into their language, they see it in their language.

![The card of an Object received as a gift, with the Given to you by caption and the name of the giver](/img/webapp-regalo-recibido.png)

## 📊 Checking gifts in the Gamifier 👑

In the [Player detail](../metricas/detalle-del-player.md#regalos), **Objects** tab, each Object received carries the **«Gift from …»** label, and the **Gifts** block lists everything that Player has given and received in the Adventure.

![The Objects tab of the Player detail: an Object with the Gift from label and, below it, the Gifts block with one gift received and one given](/img/gamifier/metricas/detalle-player-regalos.png)

## Digital Keys {#llaves-digitales}

:::warning 👑 Think it over before turning it on in Adventures with Keys
- Whoever gives away a Key **keeps what they already unlocked** with it, but loses access to anything they have not unlocked yet.
- Whoever receives it can unlock content and give it away again, so **the same Key can unlock content for several Players in a chain**.

If your progression depends on each Player getting their own Key, leave gifts turned off in that Adventure.
:::

## Good to know

:::danger Giving cannot be undone
Giving means **handing over** the Object, not copying it: it stops belonging to the giver and belongs to the recipient, instantly. The recipient can, if they want, give it back.
:::

- **A connection is required.** Gifts cannot be given offline, and an Object earned offline cannot be given until it has synced. Scanning the QR code also requires camera permission.
- **The recipient must be in the Adventure** (have entered it) and have an active account. If there is nobody else, the gift screen says there are no other Players in the Adventure yet.
- **The Give button is only on the Object's card** opened from the Chest, the Keychain or **My Items**; not on the Object carousel shown at the end of a Challenge or a Mission.
- **It can be earned again.** Whoever gives an Object away can get it again if they meet the condition that awards it once more. With **Replay** turned on, a Player can earn and give away the same Object several times.
- **Someone who receives an Object from a Challenge they have not played yet does not earn another one** when they play it: they already have the one they were given.
- **The unit limit does not change.** Giving does not create new units, so a Digital Object's maximum number of units still applies.
- **Once the Adventure has ended**, Players can keep giving Objects as long as the switch stays on.
- **The gift history is kept** even if a Player's game is reset later.

## 📚 Keep learning

- Creating and setting up Digital Objects: [Adventure Digital Objects](./objetos-digitales.md).
- Locking Missions and Challenges with Keys: [Digital Keys](./llaves-digitales.md).
- Where the Player keeps their Objects: [Logbook](./bitacora.md) and [Player profile](../webapp/perfil.md).
- Tracking each Player: [Player detail](../metricas/detalle-del-player.md).
