---
sidebar_position: 4.5
title: 🙋 Play without sign-up (nickname)
description: Turn on nickname access so your Players can join an Adventure from the direct link or the QR code without creating an account or giving their email.
keywords: [adventure, access, nickname, without sign-up, guest, game pin, direct link, qr, installed app, arena mode, adventuriq]
last_updated: 2026-11-18
---

# 🙋 Play without sign-up (nickname)

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

With the **Play without sign-up (nickname)** option turned on, any Player who opens your Adventure's direct link gets in to play just by typing a nickname. No email, no password and no account to create.

## 🎯 What it is for

Sign-up is where most people drop off. At an in-person event, a trade fair or a school gymkhana, asking someone to create an account and verify their email before they can start playing costs you minutes and participants.

This option removes that friction: the Player scans the QR code, types what they want to be called and they are in. It is especially useful for:

- **In-person events and trade fairs**, where attention spans are short.
- **[Arena mode](../modo-arena/index.md) games**, with the whole group joining at once from the projected QR code (a Kahoot-style dynamic).
- **Audiences without email**, such as school groups or families.
- **Adventures open to the public**, where you do not need to know who each participant is.

:::note Guests are regular Players
A Player who joins with a nickname appears on the Gameboard, in the Rankings and in the lists exactly like a registered one. They are identified by their nickname instead of their account name.
:::

## 📍 Where to set it up

In the Gamifier, open your Adventure from the list and, in the side index of its page, click **Adventure Options**. There you will find the **Play without sign-up (nickname)** switch, with an icon of a person with a "+".

![The Adventure Options section in the Gamifier with the "Play without sign-up (nickname)" switch turned on](/img/gamifier/aventuras/gamifier-jugar-sin-registro-switch.png)

### Turning it on step by step

1. Log in to the Gamifier and open the Adventure (**Adventures** menu → click the Adventure).
2. In the side index, click **Adventure Options**.
3. Turn on the **Play without sign-up (nickname)** switch.
4. Click **Save Adventure** in the fixed bar at the bottom.

From then on, anyone who opens the Adventure's direct link can get in with just a nickname.

![The switch's tooltip explaining how nickname access works](/img/gamifier/aventuras/gamifier-jugar-sin-registro-tooltip.png)

:::note Your current Adventures do not change
The option starts out **off** in every existing Adventure. Nothing changes until you turn it on, Adventure by Adventure.
:::

## ⚙️ What to keep in mind

| Aspect | How it works |
|---|---|
| **Nickname uniqueness** | Unique **within each Adventure**, not case-sensitive. Two different Adventures can each have a "Nuria". |
| **Getting back into the session** | Automatic from the **same browser and device** the Player first used. |
| **Switching devices** | Progress **is not transferred**. From another phone, that nickname will show as "in use" and the Player will have to pick another one. |
| **Platform emails** | Guests have no real email, so they **do not receive any emails** (for example, the copy of their answer in an Open Response Challenge). |
| **Code lock and access Tokens** | Fully compatible. If you have them turned on, the guest has to get past them just like a registered Player. |

:::warning If the Player clears their browsing data
The guest account lives in the browser. If the Player clears their browsing data or plays in incognito mode, they may lose access to their account and will have to start again with another nickname.

For long or multi-day Adventures, it is safer to ask Players to sign up with a regular account.
:::

:::tip When NOT to use it
If you need to know who each participant is (internal training, HR onboarding, certificates) or the Adventure lasts several days, leave the option off and ask people to sign up with an account.
:::

## 🎮 What the Player will see

The Player opens the Adventure's direct link or scans its QR code:

```
https://play.adventuriq.com/#/{GamePIN}
```

They can also get in without the link: on the Webapp's login screen, the **«Have a GamePIN, link or QR code?»** button lets them type the **GamePIN**, paste the **link** or scan the **QR** code. They tap **Join** and reach the same nickname screen. This is the way in from the **App installed on a computer**, which has no address bar to paste the link into (see [Accessing an Adventure](acceder-a-una-aventura.md#without-logging-in)).

Instead of the usual login screen, they see the Adventure's name and a single field: **Nickname**. This screen is deliberately minimal: the Adventure's image and the rest of its visual identity appear as soon as they get in.

![The Webapp's entry screen with the Adventure's name and the Nickname field](/img/webapp/acceder/jugar-sin-registro-join.png)

1. Type a nickname.
2. Tap **Play**.
3. Go straight into the Adventure and play as usual: Challenges, Points, Ranking and Prizes.

If another Player in that Adventure is already using that nickname, the Webapp says so and asks them to choose another one. Careful: this also happens to a Player who already played with that nickname but comes back **from another device**.

![Webapp message saying the nickname is already in use in that Adventure](/img/webapp/acceder/jugar-sin-registro-nickname-en-uso.png)

From that same screen, a Player who already has an AdventuriQ account can log in with it, or create a full account if they prefer.

![A guest Player already inside the Adventure after joining with their nickname](/img/webapp/acceder/jugar-sin-registro-dentro.png)

If they open the link again from the same device, they go straight in with all their progress. And if they had logged out, they get their account back by typing the same nickname on that same device.

## 🧪 Testing it while it is a Draft {#probar-en-borrador}

The nickname only works once the Adventure is **published**. While it is a Draft, only its **Game Master** and its **Game Designer** can open it, with their account.

That's why, if you click **"Test as Player"** or open the link and the App doesn't have your session open, it doesn't ask for a nickname: it takes you to the login screen with a notice. Log in with your Game Master or Game Designer account and the Adventure opens so you can test it, without using Tokens.

![Webapp login screen with the notice This Adventure is still a Draft](/img/webapp-aviso-borrador-sin-sesion.png)

A Player who opens that link while logged in will see that the Adventure is still a Draft and will stay on their list.

## 🏟️ In an Arena mode game

This is where it makes the biggest difference. With the option turned on, starting a live game is instant:

1. The moderator projects the Arena viewer with the QR code and the Game PIN.
2. Each Player scans the QR code with their phone, types their nickname and taps **Play**.
3. The nickname appears right away in the viewer's waiting room, along with the participant count.

On the big screen, the waiting room shows the **Adventure's image in the background** with its **title**, the Game PIN, the QR code and the participants as they join. On the guest's phone, the Adventure looks the same as for a registered Player: its background image, the title and their nickname.

From there on, the game runs exactly as it does with registered Players.

![The Arena mode viewer's waiting room with the Game PIN, the QR code and the nickname of a guest Player already in](/img/modo-arena/arena-lobby-invitado.png)

:::tip Try it before the event
Publish the Adventure, turn on the option, open the Adventure's link on your phone and join as a guest. In thirty seconds you will know exactly what your Players will see on the day of the event.
:::

## 📚 Keep learning

- [Accessing an Adventure](acceder-a-una-aventura.md) — the Player's ways in: direct link, GamePIN and list.
- [Adventure access](game-pin-bloqueos.md) — GamePIN, direct link, QR code and code lock.
- [Adventure settings](configuracion.md) — the rest of the editor's options.
- [Arena mode](../modo-arena/index.md) — live games with the whole group.
