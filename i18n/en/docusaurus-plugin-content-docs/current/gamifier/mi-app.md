---
sidebar_position: 3
title: "📲 My App"
description: My App in the AdventuriQ Gamifier — your own branded version of the Webapp, the ZIP of each version ready to download, what's new and the new-version email.
keywords: [my app, webapp, brand, domain, version, zip, download, hosting, whats new, game master, gamifier, adventuriq]
---

# 📲 My App

:::info 👑 Who can use it
Only a **Game Master** who has signed up for a branded Webapp and has it active. Game Designers don't see this screen.
:::

If you have a **Webapp with your own brand**, the Gamifier shows you in **My App** which version you have, the ZIP of each version ready to download and what's new in the latest versions. We also email you every time a new version comes out.

## 🎯 What it's for

- **Which version is my App on?** The current version and, if AdventuriQ hosts it, the date of the last update.
- **Do I need to do anything?** A notice tells you, depending on who hosts your App.
- **What does each version bring?** What's new in the Webapp, with the changes your App already includes marked.

:::note Before you start
- The Webapp with your brand ([Webapp branding](../tokens.md#branderizacion-del-webapp)) is a **separate service** that you can add to any License or Plan. It includes your own domain or an AdventuriQ subdomain. AdventuriQ activates it.
- Until AdventuriQ builds the first version of your App, the screen tells you so: «We have not built any version of your App yet. We will email you as soon as it is ready.».
:::

## 📍 How to open it

In the Gamifier sidebar, click **My App**. The entry only appears if you have an active branded Webapp.

![Gamifier sidebar with the My App entry, between Adventures and My Game Designers](/img/gamifier-mi-app-menu.png)

## 🪪 The header

At the top you will see your **App's name**, its **domain**, the **«Hosted by AdventuriQ»** or **«Your own hosting»** tag and **«Your version»**. Below that, a notice explains what you need to do, and the **«Versions of your App»** table lists each version with the columns **Version**, **Available since**, **Updated on your domain**, **Size** and **ZIP**.

## 🏠 Two options

The screen adapts to who hosts your App:

| | Hosted by AdventuriQ | Your own hosting |
|---|---|---|
| **Who publishes each version** | AdventuriQ, on your domain | You, on your server |
| **What you need to do** | Nothing | Download the ZIP and upload its contents to your hosting |
| **Notice in My App** | «Your App is up to date. We host it and update it every time a new version comes out: you don't need to do anything.» The date of each update appears in the **Updated on your domain** column. | «You host your App.» |
| **What the ZIP is for** | Keeping a copy, if you want | It's what you upload to your server |
| **What the notification email says** | That your App has already been updated on your domain | That you have a new version to download |

![My App for a customer hosted by AdventuriQ: header with the App's name, its domain, the Hosted by AdventuriQ tag and Your version, the Your App is up to date notice and the Versions of your App table with the Download button](/img/gamifier-mi-app-alojada.png)
<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-mi-app-alojamiento-propio.png — «Mi App» con alojamiento propio (cabecera, aviso «Tú alojas tu App» y tabla de versiones con «Descargar») -->

## ⬇️ Updating your App (your own hosting)

1. When you get the new-version email, click its button or open **My App**.
2. In **«Versions of your App»**, find the row marked **«Latest»**.
3. Click **«Download»**: a ZIP with the complete App is downloaded.
4. Unzip it and upload **all of its contents** to your hosting, replacing the files from the previous version.

:::warning Upload all the contents of the ZIP
Don't upload just some of the files: the App checks the integrity of its files for [offline](../webapp/jugar-sin-conexion.md) mode.
:::

After the update, Players get the new version the next time they open the App with a connection.

## 🗂️ Versions of your App

The ZIPs of the **last three versions** are kept. Older versions stay in the list, but are shown as **«No longer available»** and can't be downloaded.

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-mi-app-version-no-disponible.png — Tabla de versiones con una fila «Ya no disponible» -->

## 📰 What's new in each version

1. In **My App**, scroll down to **«What's new in each version»**.
2. Each Webapp version lists its changes, tagged as **New feature** or **Improvement**. The ones your App already includes carry the **«In your App»** mark.
3. **«See the full history»** opens the Webapp's version history.

![What's new in each version block: version v3.12.0 with the In your App mark, its changes tagged as New feature or Improvement and the See the full history button](/img/gamifier-mi-app-novedades.png)

## 📧 The notification email

Every time there is a new version of your App, you get an email at your Game Master account, in your language (Spanish or English). The email shows the version, the main new features and a button that opens **My App**.

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-mi-app-correo-nueva-version.png — Correo «nueva versión de tu App» (versión alojamiento propio) -->

## 🎮 What the Player sees

The Player doesn't notice any change: they keep playing in your branded Webapp, on your domain.

## 📚 Keep learning

- What the Player sees in the Webapp: [The Webapp in landscape](../webapp/webapp-en-horizontal.md).
- New-version notices inside the App: [App notices and connection problems](../webapp/avisos-y-problemas-de-conexion.md#-new-version-of-the-app).
- Your balance, your Licenses and your warnings: [User profile](./perfil-de-usuario.md).
