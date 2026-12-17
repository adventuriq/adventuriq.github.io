---
sidebar_position: 2.5
title: 🔍 Check Adventure
description: The "Check Adventure" button in AdventuriQ goes through the whole Adventure and shows you what is missing before you publish it — texts, languages, images, answers, Digital Objects and maps — with a shortcut to each fix.
keywords: [adventure, check, review, publish, languages, translations, missing, warnings, challenges, digital objects, poi, gamifier, adventuriq]
---

# 🔍 Check Adventure

Before you open your Adventure to Players, **Check Adventure** goes through all of it and shows you everything that is missing, with a button to go and fix each thing. It is like having someone review it Mission by Mission and Challenge by Challenge, in every language.

:::info 👑 🛠️ Who can do this
The **Game Master** and the **Game Designer** who manage the Adventure. It doesn't use Tokens, doesn't change anything and also works in **Draft**.
:::

## ▶️ How to use it

1. Open the Adventure page and click **"Check Adventure"**, below the **Status**. It is also on the [Next steps](./constructor-de-aventuras.md#siguientes-pasos) card.

![The Adventure's general data with the Check Adventure button below the Status](/img/gamifier-comprobar-aventura-boton.png)

2. The page with the result opens. At the top you see how many things are **missing**, how many **warnings** there are and the Adventure's languages; below, a tree with the Adventure, its Missions and its Challenges.

![The Check Adventure page with the counters, the languages, the filters and the tree of pending items](/img/gamifier-comprobar-aventura-arbol.png)

3. On the line you want to correct, click **"Go and fix it"**: its page opens, already at the right section.
4. Make the correction, save and go back. The Adventure is checked again automatically and the line disappears.
5. Repeat until you see **"All good!"**.

![The All good! message: nothing is pending](/img/gamifier-comprobar-aventura-todo-en-orden.png)

## 🚦 Missing or warning

| Level | What it means |
|---|---|
| 🔴 **Missing** | The Player would see it empty, broken or with sample text. Fix it. |
| 🟡 **Warning** | It is recommended, but the Adventure works without it. |

If something depends on the language, the line shows the flags of the languages affected:

![Detail of a Challenge missing its title, question text and answers in English, with the language flag and the Go and fix it button](/img/gamifier-comprobar-aventura-detalle.png)

:::tip It helps, it doesn't block
You can publish with things pending. When you do, the confirmation window reminds you how many are left and offers to bring you back here (see [Publishing an Adventure](./publicar-aventura.md#confirmacion)).
:::

## 🔎 Filtering the result

![Page filters: Everything or Only what is missing, language and Also show what is fine](/img/gamifier-comprobar-aventura-filtros.png)

- **Everything / Only what is missing**: hides the warnings so you can focus on what matters.
- **Language**: click a flag to see only what is pending in that language. It is the quickest way to find out [what you still have to translate](./idiomas-traducciones.md).
- **Also show what is fine**: shows the full tree, with what is correct in green.
- **Expand all / Collapse all**: opens or closes every branch.

## 📋 What gets checked

| Element | What is reviewed |
|---|---|
| **Adventure** | Title in each language, sample texts, images, that it has at least one Mission and that the dates make sense. |
| **Missions** | Title in each language, sample texts, images, that they have Challenges, that they are not still in draft and that their code or Key is set if they ask for one. |
| **Challenges** | Title in each language, sample texts, images, code, Key or location if they ask for them, and that they are inside a Mission. |
| **Content of each Challenge** | Whatever its type needs: question text, at least 2 answers and a correct one, question audio or video, linked questions, Wheel slices, exact answer, 3D model and marker… |
| **Digital Objects** | Title in each language and their image or file. |
| **Keys** | That something in the Adventure gives every Key that is asked for. |
| **Map and locations** | That the map doesn't still have the sample image, that Challenges are not still on the sample spot and that their distance is enough for GPS. |
| **Points of Interest** | Only if you have any: title in each language, photo (warning) and that they are placed on the map. |

:::warning The title is required in every language
A Challenge with no title in a language **doesn't appear** to a Player using that language. The description, on the other hand, is not required: if it is missing, it is only a warning.
:::

When you add a language to the Adventure, everything that doesn't have it yet shows as pending.

## 📚 Keep learning

- The next step: [Publishing an Adventure](./publicar-aventura.md).
- Completing the languages: [Languages and Translations](./idiomas-traducciones.md).
- Placing the Challenges on the map: [Challenge location](../retos/ubicacion-del-reto.md).
