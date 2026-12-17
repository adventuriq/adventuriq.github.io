---
sidebar_position: 11
title: 🌍 Languages and Translations
description: Managing an Adventure's languages and translations in AdventuriQ — how to set up multilingual content and how the Player picks their language.
keywords: [adventure, languages, translations, multilingual, flag, content, gamifier, webapp, adventuriq]
---

# 🌍 Languages and Translations

AdventuriQ lets you create Adventures with content in **up to 10 languages** at once. Languages are set up at Adventure level and apply to every element that can be translated: Missions, Challenges, Digital Objects, Vote Types and descriptive texts. The Player chooses their language from the profile menu in the Webapp.

:::info 🎯 Combined view
This page combines the **Game Master's view** (setup in the Gamifier) and the **Player's view** (the experience in the Webapp). Each section is marked with 👑 or 🎮 accordingly.
:::

## Setting up languages 👑

An Adventure's languages are managed from the Adventure's edit form in the Gamifier. The language selected when you [create the Adventure](./crear-aventura.md) is set as the **default language**.

To add more languages, click **Translations** in the side index of the Adventure's page and use the **+ New Translation** button in that section. Languages are identified by **flag icons** that appear on the tabs of every translatable content box.

![The Translations section in the Gamifier — language flag, Title, Summary, Information and Description fields and the + New Translation button](/img/gamifier-aventura-traducciones.png)

### Translatable content

Once the Adventure's languages are set up, the **"+ New Translation"** button appears in every content box that supports translation. Each translation includes:

| Element | What gets translated |
|---|---|
| **Adventure** | Title, description, Adventure end message. |
| **Missions** | Title, description and rich HTML content. |
| **Challenges** | Question, answers, supporting texts. |
| **Digital Objects** | Title, description. The multimedia content (image, video, audio) can be different for each language. |
| **Vote Types** | Name of the Vote Type. |

Text content can be formatted with **rich HTML**: bold, underline, colors, iFrames and more, independently in each language.

:::warning Images are not translated automatically
List images, header images and the like have no per-language options. Only the text and multimedia content inside the translation boxes can have per-language versions.
:::

### The language picker

Both the **+ New Translation** button and the **Default language** button (when you create the Adventure) open the same **Choose a language** window, just like the one in the User Profile: each language appears with its **flag**, its **name** and its **code** (ES, EN, CA…), and at the top there is a **search** box so you can find it by typing.

![The Choose a language window with a search box and the available languages, each with its flag, name and code](/img/gamifier-aventura-selector-idioma.png)

### Adding and removing languages

All the editors with translations —Adventure, Mission, every Challenge type (including the Fortune Wheel slices and the social media texts in Upload Photo), Digital Objects, Notifications, POIs and Vote Types— work the same way:

- When you click **+ New Translation**, the picker **only offers the languages that element does not have yet**. Once it has them all, the button disappears.
- Each element has **a single text per language**. If you try to repeat a language by any route, the message **«That language already exists»** appears instead of a duplicate tab being created.
- When you **remove a language** (the delete icon on its tab, then confirm), the tab disappears only once the deletion has actually been saved. If something goes wrong, you will see an error and nothing is lost; the language becomes available in the picker again.
- Editing one element's translations **never affects another's**.

![The language picker when clicking New Translation in a Challenge: only the languages the Challenge does not have yet are shown](/img/gamifier-traducciones-selector-idiomas.png)

:::note Translations of the Challenges' mechanic
In Challenges, the texts belonging to the mechanic (question, answers, social media text…) have their own section, **Mechanic translations**, separate from the translations of the Challenge header. You reach it from the **Mechanic texts** entry in the side index, and it has its own **New Translation** button. See [Common structure of Challenges](../retos/estructura-comun.md).
:::

### Up to 10 languages

AdventuriQ supports up to **10 different languages** per Adventure. The available languages cover the main languages used in international training and corporate settings.

## How the Player chooses the language 🎮

The Player chooses the language they want to play in from **Profile → Preferences → Adventure language** in the Webapp. When they change language, all the Adventure's translated content is shown in the chosen language. The language is saved to their account, so **it follows them to any device** they log in on.

If the Adventure is not translated into the Player's language, **all** the content (Adventure, Missions, Challenges, including their titles and descriptions) is shown consistently in the Adventure's **default language** (the one chosen when it was created).

**The map follows the Player's language too.** Each Challenge has a single point on the map (the Adventure's or a Mission's, illustrated or classic) and, when tapped, its card shows the Challenge's title and description in the Player's language. If a particular Challenge has no translation into that language, its point does not disappear: it is shown with the text of another language it does have.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-mapa-ficha-reto-idioma.png — Mapa con la ficha de un Reto abierta, con el texto en el idioma del Player -->

:::caution The language is decided per Adventure, not element by element
If the Adventure is translated into a language but a particular Mission or Challenge was left untranslated, that element may appear with no text. Complete the translations of every element before publishing, or do not offer that language in the Adventure. To find out what is missing, use **[Check Adventure](comprobar-aventura.md)** and filter by language.
:::

:::note Prizes keep their language
The Digital Objects in the Chest are still shown in the language they were earned in, even if the Player changes language later. This is deliberate: the prize is a memento of how it was won.
:::

:::tip 👑 For the Game Master
If your Adventure is aimed at an international audience, set up the languages before you start creating Missions and Challenges. That way you can add the translations as you create the content, instead of having to go back and translate everything at the end. Always check in the Webapp how the texts look in each language, since field lengths vary and text may get cut off depending on the device.
:::

## Keep learning

- Translations in Vote Types: [Voting between Players](./votaciones.md#translations-of-the-vote-types).
- Translations in Digital Objects: [Mission Digital Objects](../misiones/objetos-digitales.md#digital-object-editor).
- General Adventure settings: [Adventure settings](./configuracion.md).
