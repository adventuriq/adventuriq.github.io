---
sidebar_position: 10
title: 🔑 Digital Keys
description: Lock Missions and Challenges with a Digital Key — only the Players who get it can open them. Visible-with-padlock or hidden modes, and unlocking shared with the Clan.
keywords: [digital key, key, lock, mission, challenge, digital object, keychain, clan, hidden, padlock, gamifier, webapp, adventuriq]
---

# 🔑 Digital Keys

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

A **Digital Key** is a special kind of Digital Object used to **lock doors**: you can lock a Mission or a Challenge with a Key, and only the Players who have earned it by playing will be able to open them.

## 🎯 What it is for

Until now you could control access to a Mission with dates, with the playable status or with a code. Keys add something different: access depends on **what the Player has achieved inside the game**, not on the clock or on a code someone could whisper to them.

With this you can build real progressions — the final Mission only opens for those who found the key hidden in the first one —, maps that reveal themselves as the group moves forward, or secrets that only the most curious explorers will find.

## How it works

The mechanism has three parts:

1. **You create the Key** as a Digital Object of the Key type, with its acquisition conditions (for example, "on completing Challenge 1").
2. **You lock** a Mission or a Challenge with it.
3. The Player **gets the key** by playing and **opens** the Mission or Challenge.

The same Key can lock **several** Missions and Challenges. Each Mission or Challenge, however, accepts **only one** Key.

## 📍 Step 1 — Create the Key 🛠️

Keys are created like any other Digital Object (at Challenge, Mission or Adventure level, including the Fortune Wheel). The difference lies in the **Type of Item** field: choose **Key**.

| Field | Description |
|---|---|
| **Type of Item** | Select **Key**. From then on the Object can be used to lock Missions and Challenges. |
| **Image** | Practically mandatory: it is what the Player sees full screen when they come up against the locked door. A key without an image ruins the effect. |
| **Clan unlock** | If you turn it on, when a Player opens the Mission or Challenge with this key, their Clan mates will also get access. It only applies in **Team** Adventures. |

![Editor of a Key-type Digital Object in the Gamifier, with the Type of Item field and the Clan unlock toggle](/img/gamifier-llaves-editor-objeto.png)

The **acquisition conditions** work exactly as in any Digital Object, with their AND/OR groups. You can see them in detail in [Mission Digital Objects](../misiones/objetos-digitales.md).

:::tip 🛠️ Leave the key with unlimited stock
If you set a maximum quantity, Players who arrive late will be left without a key and unable to get in. Unless that is exactly the effect you are after, leave the Key with unlimited stock — Clan unlock is your safety valve if you fall short.
:::

## 📍 Step 2 — Lock the Mission or Challenge 🛠️

In the Mission (or Challenge) editor, look for the **🔑 Digital Key Access** block, just below **🔒 Code Access**.

Turn on the **"Access with Digital Key"** toggle and click the key button to open the **"Select a Digital Key"** dialog, where you will find all the Adventure's Keys with their ID, image and title. You can filter by any of those fields.

![Select a Digital Key dialog, with the table of available keys that can be filtered by Id and Title](/img/gamifier-llaves-selector.png)

Once chosen, you will see the Key's image and name, a notice if it shares access with the Clan and an **Edit Key** link to jump straight to its settings.

![Digital Key Access block in a Mission editor, with the selected key and the two locking modes](/img/gamifier-llaves-editor-mision.png)

In the Challenge editor the block is identical:

![Digital Key Access block in a Challenge editor](/img/gamifier-llaves-editor-reto.png)

### The two locking modes

| Mode | What the Player sees |
|---|---|
| **Visible with padlock** (default) | The Mission or Challenge **appears** in the list with a padlock icon. If they try to get in without the key, a full-page screen shows them which key they need. It builds anticipation: the Player knows there is something there. |
| **Hidden until the key is owned** | The Mission or Challenge **does not appear** in the list until the Player gets the key (or a Clan mate does, if the key shares unlocking). It works like a map that reveals itself. |

:::tip 🛠️ Which one to choose
**Visible with padlock** to build narrative tension — the Player sees the door and wants to open it. **Hidden** for surprises and secret content: the Player does not even know it exists until they unlock it.
:::

## How it looks in the Gamifier

You do not need to open each editor to know what is locked: the lists mark it with a key icon 🔑.

### Missions

In the Adventure's Missions list, the **Locked** column shows the key on locked Missions, plus a crossed-out eye if they are set as hidden.

![Missions list in the Gamifier — the second Mission shows the key icon and the hidden icon in the Locked column](/img/gamifier-llaves-badges-listado.png)

### Challenges

Locked Challenges show the key next to the title, both in the Challenges list **of the Adventure** —in the **Properties** column— and in the Challenges list **of each Mission**.

![The Adventure's Challenges list — the locked Challenge shows the key icon in the Properties column](/img/gamifier-llaves-badge-retos-aventura.png)

![Challenges list inside a Mission — the second Challenge shows the key icon next to the title](/img/gamifier-llaves-badge-retos-mision.png)

## 👥 Clan unlock

With **Clan unlock** turned on in the Key, the first Player in the Clan to open the door opens it **for all their teammates**.

It is worth understanding the nuance: what is shared is the **opening**, not the key. A Clan mate sees the hidden Mission appear as soon as someone on the team picks up the key, but **cannot get in until that Player explicitly opens it**.

:::warning Only in Team Adventures
In Individual mode Adventures, Clan unlock **is ignored**, even if you leave it turned on in the Key. Also, anyone who joins the Clan later does not inherit earlier openings — they do, however, see the hidden Missions the Clan has already revealed.
:::

## 🎮 What the Player will see

### The locked door

A Mission or Challenge in **visible with padlock** mode appears in the list with a golden key icon and the **"Locked"** label.

![Challenges list in the Webapp — the second Challenge shows the key icon and the Locked label](/img/webapp-llaves-card-candado.png)

When they tap it without having the key, the Player finds the full-page lock screen: the image of the key they need, its name and the message **"You need this digital key to enter"**. This is where you notice whether you have taken care over the Key's image.

![Lock screen in the Webapp — image of the key, padlock and the message You need this digital key to enter](/img/webapp-llaves-bloqueo.png)

### Getting the key

The Key is awarded like any other prize, but it stands out: it carries the **"Digital Key"** badge on the image and a key icon next to the title, so the Player understands that it is not just another object.

![Prize carousel showing a Key obtained, with the Digital Key badge on the image](/img/webapp-llaves-premio.png)

### The hidden appears

This is the effect of **hidden** mode. Before getting the key, the Player sees the list with a gap — here Mission 2 and its number are missing:

![Missions list before getting the key — Mission 2 does not appear](/img/webapp-llaves-listado-oculta.png)

As soon as they get the key, the Mission appears in the list with its key icon:

![Missions list after getting the key — Mission 2 now appears with its key icon](/img/webapp-llaves-listado-revelada.png)

### Opening

With the key in their pocket, when they tap the Mission the Player sees the opening screen: **"You have the key! Open it to get in"** and the **Open** button. If the Key shares unlocking with the Clan, they are told so here.

Opening is an **explicit act**: the Player does not get in until they tap the button, and it is at that moment that access is shared with the Clan.

![Opening screen in the Webapp — You have the key, open it to get in, with the Open button](/img/webapp-llaves-abrir.png)

### The Keychain

Keys are not kept in the Chest but in the **Keychain**, a tile in the [Logbook](./bitacora.md) that only appears in Adventures that use keys.

Each key shows its image, when it was obtained, whether it shares access with the Clan and —most useful of all— the **"Opens"** list with every door that key opens and the status of each one.

![Keychain in the Logbook — a key with its date, Clan badge and the list of what it opens](/img/webapp-llaves-llavero.png)

## Things worth knowing before you set it up

:::warning Read this before designing the progression
- **Keys do not work in Arena mode.** They are ignored in Live sessions; do not combine the two.
- **Watch out for impossible chains.** End conditions such as "complete all Challenges" also count hidden Challenges. Make sure every key is reachable — the classic mistake is hiding a key inside the very Mission it opens.
- **If you delete a Key**, the Missions and Challenges it locked are automatically unlocked. A door is never left locked without an existing key.
- **When you duplicate an Adventure**, the locks are copied pointing to the copy's Keys, including when the Key is an Adventure-level Digital Object.
- **The lock is validated on the server**: the Player cannot bypass it by tampering with the app.
- Guests using [Play without sign-up](./jugar-sin-registro.md) work just like registered Players.
- **Keys can be given away** if you turn on **Allow giving Items away** in the Adventure. Whoever gives a Key away keeps what they have already opened with it, and whoever receives it can open content and give it away again: the same Key can open doors for several Players in a chain. See [Giving Digital Objects](./regalar-objetos-digitales.md#llaves-digitales).
- **Keys also work offline.** A Player playing a downloaded Adventure gets the Key, sees what was hidden appear and opens it with no signal; the opening is sent when syncing. More in [Playing offline](../webapp/jugar-sin-conexion.md).
:::

:::tip 🛠️ How to test it without creating a Player account
Go into the **Webapp** yourself: as a Game Master or Game Designer you will see the Adventure **exactly as a Player does**, with hidden Missions and Challenges kept out of sight until you get the key. In the Gamifier, on the other hand, you still see all the content so you can manage it.
:::

## 📚 Keep learning

- Creating and configuring Digital Objects: [Mission Digital Objects](../misiones/objetos-digitales.md).
- Other access controls for a Mission: [Locks and Visibility](../misiones/bloqueos-visibilidad.md).
- Teams and Clans: [Teams and Clans](./equipos-clanes.md).
- Where the Player checks their objects and keys: [Logbook](./bitacora.md).
