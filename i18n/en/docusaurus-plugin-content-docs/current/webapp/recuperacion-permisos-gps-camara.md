---
sidebar_position: 3
title: 📍 GPS & camera permissions
description: How to turn your browser's location and camera permissions back on if you denied them by mistake, straight from the Webapp without leaving the game.
keywords: [permissions, gps, location, camera, qr, browser, fix, troubleshooting, webapp, adventuriq]
---

# 📍 GPS & camera permissions

Some Adventures use **GPS location** (for geolocated Challenges and maps) or the **camera** (to scan QR codes or upload photos). Your browser asks for permission the first time, but it's very common to close the prompt without meaning to or tap "Block" by mistake. When that happens, those Webapp features stop working properly, and until now there was no easy way to fix it.

With this improvement, the Webapp includes a **permission status panel**, available from the side menu, that always shows you whether location and camera are enabled, pending or blocked, and walks you step by step through turning them back on without leaving the game.

:::info 🎮 Player view
This feature is only in the Webapp. The Game Master doesn't need to set anything up — the permissions panel is automatically available to all Players.
:::

## Opening the permissions panel

Open the Webapp's **side menu** and tap **"GPS & camera permissions"**. A panel opens with two cards — one for Location and one for Camera — each with a color-coded status indicator:

| Status | Color | Meaning |
|---|---|---|
| **Enabled** | Green | Permission has been granted and the feature works normally. |
| **Pending** | Grey | You closed the browser prompt without answering. You can turn it back on with one tap. |
| **Blocked** | Orange | You denied the permission. You need to follow a short guide to turn it back on. |

![Webapp side menu with the "GPS & camera permissions" entry](/img/webapp-permisos-menu-lateral.png)

## Turning on a pending permission

If a permission is **Pending** (grey), it means the browser prompt was closed without you answering. In this case, just tap the **"Enable"** button on that card: the browser shows the permission prompt again and, once you accept, the card turns green instantly.

## Turning on a blocked permission

If a permission is **Blocked** (orange), it means you actively denied it. In this case, tap **"How to enable it"** to see an illustrated 3-step guide for your browser:

- **Chrome / Edge**: tap the padlock icon next to the address, find the permission and change it to "Allow".
- **Safari**: tap the "aA" button in the address bar and change the site's permissions.
- **Firefox**: tap the permissions icon in the address bar.
- **App installed on iOS**: go to Settings → Apps → Safari → and enable the permission for the site.

In Chrome 144 or later, location can be granted again with a single tap thanks to a special button that appears right in the guide.

Once you've followed your browser's steps, tap **"I've enabled it"** or simply grant the permission from the padlock — the app detects it automatically, shows a confirmation and the card turns green.

## Automatic recovery while you play

You don't always need to go to the side menu. If the Webapp detects that a permission is blocked just when it needs it, it shows you the recovery panel right where an error with no way out used to appear:

**On the map of geolocated Challenges**: the location recovery panel replaces the old error message. As soon as you grant the permission, the map loads with your position, without reloading the page or losing your progress.

**When you tap GO on a Challenge with geolocation**: if your position can't be worked out, the recovery panel appears instead of a generic error.

**In the QR scanner**: if the camera is blocked when you open the scanner, the scanner closes and the camera recovery panel appears. Once you grant the permission, the scanner reopens automatically.

**In Upload Photo Challenges**: if the camera is blocked, you'll see the recovery panel with an extra option, **"Continue anyway"**, which lets you pick an image from your gallery without turning on the camera.

:::tip 💡 Instant detection
You don't need to reload the page or go back. As soon as the Player grants the permission in any way, the app detects it instantly, shows a confirmation and automatically picks up the interrupted action.
:::

## Important notes

The camera switches on briefly when its permission is checked — that's normal, and it switches off again immediately. The panel tells you so you don't worry.

Permissions are managed in the **browser's site settings** (the padlock icon or "aA" next to the address), not in the device's general Settings. The only exception is the installed app (PWA) on iOS, where permissions are managed in iOS Settings → Apps → Safari.

## Keep learning

- How to install the app to play full screen: [Installing the App](../instalar-la-app.md).
- Your personal space in the Webapp: [Player profile](./perfil.md).
