---
sidebar_position: 2
title: 🔒 Locks and Visibility
description: Visibility and playability controls and time windows for a Mission in AdventuriQ — when the Player can see and access each Mission.
keywords: [mission, lock, visibility, playability, date, time window, draft, gamifier, webapp, adventuriq]
---

# 🔒 Locks and Visibility

The visibility and playability controls determine **when and how** a Player can see and access a Mission inside an Adventure. The Game Master can combine statuses, dates and time windows to create narrative sequences, progressive unlocks or surprise activations.

:::info 🎯 Combined view
This page combines the **Game Master's view** (settings in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Controls available in the Gamifier 👑

The visibility controls are in the **Options and availability** section of the Mission's details page (you can jump to it from the side index). They are all switches. The visible, playable and Challenge detail ones, with their dates, are advanced: they are only shown in [expert mode](../gamifier/modo-basico-y-experto.md), or also in basic mode if they are already in use.

| Control | Type | Description |
|---|---|---|
| **Mission in draft status** | Toggle | When it is on, the Mission is neither visible nor playable for Players, regardless of the other settings. Only the GM and the GDs can see it. |
| **The Mission is visible** | Toggle | Controls whether the Mission appears in the list of Missions in the Webapp. If you turn it off, the Mission is completely hidden from the Player. |
| **Date from which it will be visible** | Date + time | If set, the Mission stays hidden until this date is reached. Useful for timed unlocks. |
| **The Mission is playable** | Toggle | Controls whether the Player can interact with the Mission. If you turn it off, the Mission appears in the list but is locked — the Player sees it but can't go in. |
| **The Mission will be playable from** | Date + time | Start date of the playability window. |
| **The Mission will be playable until** | Date + time | End date of the playability window. After this date, the Mission locks automatically. |
| **Show Challenge detail screen** | Toggle | Controls whether the Player sees the intermediate detail screen of each Challenge (image, description and "Start" button) before getting to the mechanic. If you turn it off, when the Player taps a Challenge in the list they go straight into the mechanic (question, wheel, etc.) with no intermediate screen. On by default. |

![Visibility and playability controls — toggles for visible, playable, challenge detail, and the listing and header images](/img/gamifier-mision-visibilidad-jugabilidad.png)

At the end of this section there is also the **"When entering the Mission, open"** block, which decides whether the Player lands on the list of **Challenges** (the default) or goes straight to the Mission's **Map**. It is explained in [Open the Mission on its map](./mapas.md#abrir-la-mision-en-su-mapa).

## Status combinations

The visibility and playability toggles combine to create different behaviors:

| Visible | Playable | Result for the Player |
|:---:|:---:|---|
| Yes | Yes | The Mission appears in the list and the Player can go in and play its Challenges. Normal behavior. |
| Yes | No | The Mission appears in the list but is **locked**. The Player sees it but can't access it. Useful to build anticipation. |
| No | — | The Mission **does not appear** in the list. The Player doesn't know it exists. Useful for preparing future content. |
| Draft | — | Same as "Not visible", but it also tells the GM that the Mission is under construction. |

## Time windows

Dates let you automate status changes without the GM having to step in manually during the event:

The **visibility date** controls when the Mission appears in the list. If you set "visible from June 15 at 10:00", the Mission stays hidden until then and appears automatically.

The **playability window** (from/until) defines the time slot in which the Player can play the Mission. Outside that slot, the Mission is visible but locked. This is useful for events with several phases: "Mission 1 is played from 10:00 to 11:00, Mission 2 from 11:00 to 12:00".

:::tip 👑 For the Game Master
Combine time windows with multiple Missions to create a **phased experience**. Each Mission activates at its set time, without you having to remember to activate them manually during the event.
:::

## What the Player sees 🎮

When a Mission is **visible and playable**, the Player sees it in the list of Missions with its image, title and description. They can tap it to go in and access the Challenges.

![Player's view — the list of visible and playable Missions in the Webapp, each with its image, name, number of challenges and points earned](/img/webapp-misiones-listado.png)

When a Mission is **visible but not playable** (locked), the Player sees it in the list but with a lock indicator (a red X over the card). They can't access it until the unlock condition is met (date, access code or another criterion).

![Player's view — the list of Missions with the third Mission locked (not playable), marked with a red X](/img/webapp-misiones-listado-mision-no-jugable.png)

When a Mission is **hidden** (not visible or in draft), the Player doesn't see it at all — the list of Missions only shows the visible Missions.

## Digital Key lock

Besides the controls on this page, a Mission can be locked with a **Digital Key**: a Digital Object the Player earns while playing and that gives them access. You set it up in the **🔑 Digital Key Access** block of the Mission editor, just below "Code Access".

The difference from the controls above is one of nature: visibility and time windows depend on the **clock** or on a decision by the GM, while the Key depends on **what the Player has earned inside the game**.

It supports two modes: the Mission is shown with a padlock, or it stays **hidden** until the Player gets the key. It is explained in [🔑 Digital Keys](../aventuras/llaves-digitales.md).

## When to use each combination 💡

Use **visible + not playable** when you want Players to know there is a Mission waiting for them that they can't play yet — it builds expectation and anticipation.

Use **not visible** when the Mission doesn't exist yet as far as the Player is concerned — for example, a Mission that will be revealed as a surprise halfway through an in-person event.

Use **time windows** when the event has a set schedule and you want the Missions to activate and deactivate automatically.

Use **Show Challenge detail screen = No** when you want the Player to go straight into the Challenge's mechanic when they tap it, without going through the intermediate detail screen (image + description + "Start" button). Ideal for quick trivia-style Adventures where the intermediate screen adds friction without adding value.

:::note Exception: geolocated Challenges
Challenges with GPS or GPS+QR location **always** show the detail screen, regardless of this toggle. That's because the detail screen is where the map with the Point of Interest the Player has to go to is shown. This behavior is automatic and needs no extra setup.
:::

## Keep learning

- Basic Mission settings: [General Settings](./configuracion-general.md).
- Visual assets: [Content and Images](./contenido-imagenes.md).
- Access code locks: see the "Access codes and QR codes" section in [General Settings](./configuracion-general.md).
- Lock with a Digital Object the Player has to earn: [🔑 Digital Keys](../aventuras/llaves-digitales.md).
