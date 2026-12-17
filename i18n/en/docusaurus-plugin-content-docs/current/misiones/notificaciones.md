---
sidebar_position: 7
title: 📞 Notifications
description: A Mission's notification system (calls) in AdventuriQ — a simulated phone call the Player receives on completing the Mission.
keywords: [mission, notification, call, audio, character, avatar, gamifier, webapp, adventuriq]
---

# 📞 Notifications

**Notifications** (called the "Call Component" in earlier versions) are an element exclusive to the Mission level that simulates a phone call to the Player. When the Player completes the Mission, they get an "incoming call" screen with a fictional name and an avatar, and when they answer the call an audio message plays. It's a powerful narrative device for giving the Player immersive feedback after completing a block of Challenges.

:::info 🎯 Combined view
This page combines the **Game Master's view** (settings in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Setting it up in the Gamifier 👑

The **Notifications** section of the Mission's details page (the **Notifications** entry in the side index) is below the Items. The subtitle reads "Notifications (calls) the player will receive when completing this mission." The **+ New Notification** button lets you create a new one.

When you create a Notification, you set up the following fields:

| Field | Description |
|---|---|
| **Character name** | Fictional name shown on the "incoming call" screen — for example, "Alice", "The Captain", "Dr. Smith". |
| **Image** | Avatar of the "caller" that appears on the call screen. It works like the contact photo on a real phone. |
| **Audio** | Audio file (MP3) that plays when the Player "answers" the call. It's the message the fictional character "says" to the Player. |

![The Mission's Notifications section — descriptive subtitle and the + New Notification button](/img/gamifier-mision-notificaciones.png)

## When the Notification is triggered

The Notification is delivered **after** the Digital Object associated with the Mission. The full sequence when a Mission is completed is:

1. The Mission's End Conditions are met.
2. The associated Digital Objects are awarded (they appear in the Player's Chest).
3. The Notification is triggered (simulated phone call).

If the Mission has no Digital Objects, the Notification is triggered as soon as the Mission is completed.

:::warning Mission level only
Notifications (calls) only exist at Mission level. They are not available at Adventure level or at Challenge level.
:::

## The Player's experience 🎮

When the Notification is triggered, this is what the Player experiences:

**Incoming call screen**: the Player sees a screen that simulates a phone call, with the fictional character's name, their avatar, a fictional phone number and the **Hang up** and **Accept** buttons. The look imitates a phone's native call interface. While it rings, animated waves in the brand colors ripple out from the caller's photo.

![Player's view — incoming call screen with the character's avatar, name, fictional number and the Hang up/Accept buttons](/img/webapp-mision-notificacion-llamada.png)

**Answering the call**: when the Player taps the accept button, the audio message plays. The Player sees a "call in progress" screen with the character's name and image.

**End of the call**: when the audio ends (or the Player hangs up), the call closes and the Player moves on to the next Mission or screen.

:::tip 👑 For the Game Master
Notifications are perfect for giving the Player narrative feedback: "Well done, agent! You've completed the first phase of the mission. Now head to the meeting point." Record an audio with a fictional character who guides the story and turns the transition between Missions into a memorable moment.
:::

## Keep learning

- Objects awarded before the Notification: [Digital Objects](./objetos-digitales.md).
- Conditions that trigger the award: [End Conditions](./condiciones-finalizacion.md).
