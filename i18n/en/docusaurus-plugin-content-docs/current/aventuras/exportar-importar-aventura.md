---
sidebar_position: 0.5
title: 📦 Exporting and importing an Adventure
description: How to download a complete copy of an Adventure as a ZIP file and recreate it later, in your account or another one, with the Gamifier's Import Adventure wizard.
keywords: [adventures, export, import, zip, backup copy, backup, another account, licenses, gamifier, adventuriq]
---

# 📦 Exporting and importing an Adventure

:::info 👑 Who can do this
**Export**: anyone who can manage the Adventure (its owner Game Master or the Game Designer assigned as creator). **Import**: you need a free Adventure License in the account, so it is usually done by the **Game Master**.
:::

With **Export** you download a complete copy of an Adventure as a ZIP file: its whole design and all its media files. With **Import** you recreate it from that file, in your account or in another Game Master's.

## 🎯 What it is for

- **A backup** kept outside AdventuriQ, on your computer or in your cloud storage.
- **Moving an Adventure to another account**: for example, handing a client the Adventure you designed for them, or passing it on to another Game Master.
- **Going back to an earlier version**: export before a big change and, if something goes wrong, import the copy.

:::note Export or Duplicate?
- **[Duplicate](crear-aventura.md#cloning-an-existing-adventure)** creates the copy instantly, within the same account.
- **Export/import** goes through a file: it works as a backup outside AdventuriQ and for moving an Adventure to another account.

In both cases the new Adventure starts clean, with no Players and no games played.
:::

## 📤 Exporting an Adventure

1. Go to the Adventure list (**Adventures** in the side menu).
2. In the Adventure's row, click the **"Export (ZIP copy)"** button: a cyan compressed-file icon, just to the right of *Duplicate*.

![Adventure list with the Import button in the header and the Export (ZIP copy) button in an Adventure's row](/img/gamifier-exportar-importar-listado.png)

3. The **"Exporting the Adventure"** waiting notice appears while the ZIP is being prepared. It may take a while if the Adventure has lots of videos.
4. When it finishes, **"Adventure exported"** appears, with the size of the ZIP and the number of files, and the download starts on its own. If it does not start, the same notice includes a **"click here"** link.

![Adventure exported notice: the ZIP is downloading, with its size, the number of files, the click here link and the 7-day validity](/img/gamifier-exportar-aventura-exito.png)

:::warning The download link expires after 7 days
The link to download the ZIP works for **7 days**. During that time you can also download it again from your Profile, under **History › [Backups](../gamifier/perfil-de-usuario.md#backups)**. After that you have to export again. Save the file as soon as you download it.
:::

### What the ZIP includes

The Adventure's whole design:

- **Missions**, with their calls and notifications.
- **Challenges of every type** with their mechanic, including Augmented Reality (with its 3D models), Fortune Wheel, Linked Questions and Word Cloud.
- **Digital Objects** and **Digital Keys**.
- **End Conditions** and Digital Object delivery conditions.
- **Maps** and location points, **Points of Interest** and **Clans** (without members).
- Tags, vote types, Arena mode options, Terms and Conditions, translations and **all media files**.

### What it does not include

| Item | Reason |
|---|---|
| **Registered Players, progress, scores and Objects earned** | The imported Adventure starts clean, just like when you duplicate. |
| **Photos uploaded by Players** | They are content from the original Adventure's participants. |
| **The License and the Tokens** | When you import, you choose a License from the destination account. |

:::danger Do not edit the ZIP by hand
The ZIP can only be imported exactly as "Export" generates it. If it is modified or any file arrives damaged, the import is rejected with the message "Some file in the ZIP is damaged or incomplete. Export the Adventure again.". ZIP files that do not come from "Export" are not accepted either.
:::

## 📥 Importing an Adventure

### Before you start

- A **ZIP file generated with "Export"** (up to **2 GB**).
- At least one **free Adventure License**: with no Adventure assigned, active and not expired.
- The files in the ZIP must **fit in the storage** of that License. Licenses with no storage limit or from a Plan always work.

### Step by step

1. Go to the Adventure list and click the green **"Import"** button in the header, next to *New Adventure*.
2. The **"Import Adventure"** wizard opens, with three steps: *Upload the ZIP*, *Review and choose license* and *Done*.

**Step 1 — Upload the ZIP.** Drag the file onto the upload area or click to choose it. You will see the upload percentage and, when it finishes, "Checking the ZIP contents…".

![Import Adventure wizard, step 1: area to drag the Adventure's ZIP or click to choose it](/img/gamifier-importar-aventura-paso1.png)

**Step 2 — Review and choose license.**

- At the top, the Adventure's title, the date it was exported and its languages.
- Four boxes with the number of **Missions**, **Challenges**, **Objects** and **Files** (with the MB they take up).
- Below, **"Choose the license for the new Adventure"**, with your free Licenses. Each one shows its number, its type, its purchase date and its storage. Licenses where the files do not fit appear disabled with the **"The files do not fit"** label.
- Choose one and click **"Import"**. **"Choose another file"** takes you back to step 1.

![Import Adventure wizard, step 2: title, export date and languages, Missions, Challenges, Objects and Files boxes, free Licenses with one selected and the Import button](/img/gamifier-importar-aventura-paso2.png)

Below the Licenses, a notice reminds you that the Adventure will be created as a draft, with a new GamePIN and no game data.

**Step 3 — Done.** The **"Adventure imported"** message appears:

- **"Open the Adventure"** takes you straight to its page.
- **"Close"** takes you back to the list, where the new Adventure now appears.

![Import Adventure wizard, step 3: Adventure imported, with the Close and Open the Adventure buttons](/img/gamifier-importar-aventura-paso3.png)

The imported Adventure is created as a **Draft** and with a **new GamePIN**. Review it and [publish it](publicar-aventura.md) when it is ready.

:::info If something fails, nothing is created
If the import does not finish, no half-made Adventure is left behind and the License you chose stays free so you can try again.
:::

## 📚 Keep learning

- [Creating an Adventure](crear-aventura.md) — includes how to clone an Adventure within your account.
- [Duplicating a Mission](../misiones/duplicar-misiones.md) and [Duplicating a Challenge](../retos/duplicar-retos.md) — copy just part of the Adventure.
- [Tokens and Licenses](../tokens.md) — which License you need to import.
