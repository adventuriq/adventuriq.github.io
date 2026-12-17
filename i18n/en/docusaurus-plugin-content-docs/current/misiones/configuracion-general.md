---
sidebar_position: 1
title: ⚙️ Mission General Settings
description: How to create and set up a Mission in AdventuriQ — basic fields, order, color, access codes, draft status and the general options of the form in the Gamifier.
keywords: [mission, settings, create, order, color, code, access, QR, draft, gamifier, adventuriq]
---

# ⚙️ Mission General Settings

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

A Mission's general settings are the starting point of the edit form in the Gamifier. Here you define the basic fields that identify the Mission (order, color, status) and the access mechanisms (alphanumeric codes and QR codes). Everything else — visibility, images, description, map, digital objects, notifications, end conditions and linked challenges — is set up in specific sections, each documented on its own page.

## Create a Mission

To create a new Mission, open an Adventure in the Gamifier and find the **Missions** section on the Adventure page.

1. Click the **+ New Mission** button.
2. The creation form only asks for the basics: the **Title** (required: without it, the **Create Mission** button is disabled) and, if you like, the **Description**, in the Adventure's default language.
3. Click **Create Mission**.
4. The Mission's **full details page** opens, with all its sections (Details, Code Access, Digital Key Access, Options and availability, Images, Translations, End conditions, Map, Items, Notifications and Challenges), so you can finish setting it up and click **Save**.

![New Mission form: the Translations section with the default language, the Title and Description fields and the Create Mission button](/img/gamifier-mision-crear.png)

:::note What you don't see when creating
The options that don't appear in the creation form (visibility, playability, dates, codes, YouTube video…) are created with their default values, and you change them later from the details page. If the Adventure has several languages, only the default language is filled in at creation; you add the others from **Translations** on the details page.
:::

:::tip Want to reuse a Mission you already have?
Instead of creating it from scratch, you can [duplicate it](duplicar-misiones.md) with all its Challenges, Items and conditions.
:::

A Mission's details page has the same design as the Adventure's. The **header** shows the Mission's image, name and status, the **Challenges**, **Items** and **Notifications** counts and the **View Adventure** button to go back to the parent Adventure. Below it, a **side index** takes you straight to each section (on mobile, a bar of pills at the top), each section is a card, and the bar with **Save header** and **Delete Mission** stays fixed at the bottom while you edit.

![A Mission's details page — header with image, name, status and Challenges, Items and Notifications counts, side index and the Details and Code Access sections](/img/gamifier-mision-configuracion-general.png)

## General settings fields 👑

The top part of the form contains the fields that identify the Mission and control access to it:

| Field | Description |
|---|---|
| **Adventure** | Reference to the parent Adventure (read-only). Shows the name of the Adventure this Mission belongs to. |
| **Requires code** | Toggle that turns on the access code lock. When it is on, the Player must enter one of the configured codes (or scan a QR code) to access the Mission. |
| **Access Code** | Text area where you write the alphanumeric codes, one per line. Each code is valid to unlock the Mission. Emojis are supported. |
| **QR image size** | Size in pixels for downloading the QR codes generated automatically from the access codes. Default value: 150. |
| **Order** | Numeric position of the Mission in the Webapp list. Determines the order in which the Player sees the Missions within the Adventure. |
| **Background type for the listing** | Visual style of the background of the Mission's card in the Webapp list. Options: "Own color" (uses the configured color) or other available variants. |
| **Color** | Hexadecimal color assigned to the Mission. It is used as the background of the card in the list (if the background type is "Own color") and as the marker color on Geolocated Maps. |

### Access codes and QR codes

When **Requires code** is on, the Gamifier automatically generates a **QR code** for each line of the access codes field. The QR codes are shown below the field and can be downloaded one by one. The Player can unlock the Mission by typing the code manually or by scanning the QR code from the Webapp.

:::tip 👑 For the Game Master
Access codes are useful for in-person scavenger hunts where teams find the code in the real world (printed, hidden, given out by a host). Set up a different code for each team if you want each group to be able to access only with "its own" code.
:::

## Draft status

The **Mission in draft status** toggle lets you keep a Mission under construction without it being visible or playable for Players, regardless of the visibility and playability settings. While it is a draft, only the Game Master and the Game Designers can see it.

## List of Missions in the Adventure

On the Adventure page, the Missions section shows all the Missions created, with their thumbnail image, number of linked Challenges, ID, name, creation and last modified dates, and a delete button.

You can change the **order** of the Missions by dragging the rows in the list or by editing the Order field in each Mission's form. In the Webapp, the Player sees the Missions in the configured order:

![Player's view — the list of Missions in the Webapp, sorted by their order number, with images and names](/img/webapp-misiones-listado.png)

:::warning Deleting a Mission
Deleting a Mission **does not delete the Challenges** it contains — it only unlinks them. The Challenges still exist at Adventure level and can be linked to another Mission.
:::

## Form structure

A Mission's details page is organized into the following sections, which you reach from the side index (**Mission details**: Details, Code Access, Digital Key Access, Options and availability, Images and Translations; **Game content**: End conditions, Map, Items, Notifications and Challenges). Each one is documented on its own page:

1. **General settings** — basic fields, access codes (this page).
2. **[Locks and Visibility](./bloqueos-visibilidad.md)** — draft status, visibility, playability, time windows.
3. **[Content and Images](./contenido-imagenes.md)** — listing image and header image.
4. **[Description](./descripcion.md)** — multilingual translations in rich HTML, audio and video.
5. **[Maps](./mapas.md)** — geolocation or image map.
6. **[Digital Objects](./objetos-digitales.md)** — Objects awarded on completing the Mission, with AND/OR conditions.
7. **[Notifications](./notificaciones.md)** — simulated calls on completing the Mission.
8. **[End Conditions](./condiciones-finalizacion.md)** — when it counts as finished.

At the end of the form is the **Challenges** section, which shows the Challenges linked to this Mission with their order, type, name and the "Is Start" / "Is End" indicators for Geolocated Maps.

## Keep learning

- Next step: [Locks and Visibility](./bloqueos-visibilidad.md).
- How to create the parent Adventure: [Create an Adventure](../aventuras/crear-aventura.md).
- Catalog of Challenges to link: [Challenges — the 11 available types](../retos/index.md).
