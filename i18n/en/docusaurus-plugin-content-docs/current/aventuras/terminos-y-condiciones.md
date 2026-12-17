---
sidebar_position: 13
title: 📜 Terms and Conditions
description: Ask Players to accept your Terms and Conditions before entering an Adventure and ask them whether they want to receive marketing communications. Their answers are recorded and exported with the Ranking.
keywords: [terms and conditions, consent, privacy, gdpr, marketing communications, ranking, export, languages, gamifier, webapp, adventuriq]
---

# 📜 Terms and Conditions

:::info 🛠️ Who can do this
**Game Master** and **Game Designer** (under the GM's supervision).
:::

Each Adventure can ask Players to **accept Terms and Conditions** before entering and ask them whether they want to **receive marketing communications**. Their answers are recorded, and you can view and export them from the Ranking.

## 🎯 What it is for

- **Meeting your legal obligations** when you run an experience for a client, a brand or an event: the Player accepts your conditions before playing.
- **Collecting consent for marketing communications**, optionally and separately from accepting the Terms.
- **Having proof of when** each Player accepted: the date is recorded and cannot be edited.

If you leave the field empty, the Adventure works **exactly as before**: no window is shown and no new columns appear in the Ranking.

## 📍 Where to set it up

On the Adventure's page, in the **Translations** section (the **Translations** entry in the side index), in each language's tab. The **Terms and Conditions** field is right below **Message upon Adventure completion**.

![The Terms and Conditions field in the Adventure's Translations block, with the text editor and the note saying it is optional](/img/gamifier-terminos-condiciones-editor.png)

## ⚙️ Writing the Terms and Conditions

1. Go to **Adventures** and open the Adventure.
2. In the side index, click **Translations** and select the language tab.
3. In the **Terms and Conditions** field, write the legal text. The editor is the usual one: bold, lists and **links**, for example to your own privacy policy.
4. Repeat in the tab of each of the Adventure's languages.
5. Click **Save Adventure**. The message «Adventure Updated» appears.

:::tip 🛠️ You add the link to your privacy policy yourself
AdventuriQ does not add any link on its own. Include it in the text itself: it will open in a new tab when the Player taps it.
:::

:::note Languages
The Player sees the text **in their language**. If there is no text in their language, the one in the Adventure's default language is used. To add languages, see [Languages and Translations](./idiomas-traducciones.md).
:::

## 📊 Viewing and exporting consent

When the Adventure has Terms and Conditions in any language, the **Ranking** shows two new columns per Player:

- **Marketing consent**: whether they have agreed to receive marketing communications.
- **T&C accepted on**: when they accepted the Terms and Conditions.

1. Go into the Adventure and open **Ranking**.
2. Scroll the table to the right until you see the two columns.
3. The switches at the top (**Players Only**, **Have added the Adventure**, **Have not played yet**) also show these columns: that way you can see who accepted but has not played yet.
4. To export, open the table menu (the three-line icon, top right) and choose the CSV or Excel export. The two columns are exported with the rest of the data.

![The Ranking with the Marketing consent and T&C accepted on columns, the consent checkbox and the eraser icon on each row](/img/gamifier-metricas-clasificacion-consentimiento.png)

### Correcting or resetting a Player's consent

- **Changing consent for marketing communications** (in case the Player changes their mind after playing): click the **checkbox** in the «Marketing consent» column. The change is saved immediately. The checkbox is disabled for Players who have not yet accepted the Terms: there is nothing to correct.
- **Resetting a Player's record**: click the **eraser icon** to the right of the checkbox and confirm. Their whole acceptance is deleted, and the next time they enter the Adventure they will be asked to accept the Terms and Conditions again.

:::info The acceptance date cannot be edited by hand
It is either the real date on which the Player accepted, or there is no record. That way it still works as proof.
:::

<!-- 📸 CAPTURA PENDIENTE: /img/gamifier-metricas-clasificacion-consentimiento-restablecer.png — Ventana de confirmación «Restablecer consentimiento» al pulsar la goma -->

## 🎮 What the Player will see

1. The Player opens the Adventure and taps **Go**.
2. A window appears with the text in their language, which they can scroll to read in full.
3. They tick **«I have read and accept the terms and conditions»**. Until they do, the **Accept** button is disabled.
4. If they want, they also tick **«I agree to receive marketing communications»** (this is optional).
5. They tap **Accept** and enter the Adventure. If the Adventure requires an access code or Token, they are asked for it afterwards, as always. With **Cancel**, they do not enter.

They are only asked **once per Adventure**.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-terminos-condiciones.png — Ventana de Términos y Condiciones en la Webapp con el texto, las dos casillas y el botón Aceptar desactivado -->
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-terminos-condiciones-aceptar.png — La misma ventana con la casilla de Términos marcada y el botón Aceptar activo -->

:::tip 🛠️ Try it yourself
Log in to the Webapp with a user who has not played the Adventure and check how the text reads on a phone before publishing.
:::

## ⚠️ Good to know

- **Acceptance is not lost when a Player's game is reset**: it is kept even if their game states are deleted or they replay. It only disappears if their account is deleted or you reset it by hand.
- **When you duplicate an Adventure**, the Terms and Conditions are copied, but not the acceptances: Players of the copy have to accept them again.
- **Players who accepted but have not played yet**: they do not appear in the Ranking's «Players Only» view, but in «Have added the Adventure» and «Have not played yet», which also show and export the columns.
- **A connection is required to accept.** If your Players are going to play [offline](../webapp/jugar-sin-conexion.md), have them enter once while they have coverage to accept the Terms before heading out.

## 📚 Keep learning

- The ranking table and its filters: [Ranking](../metricas/clasificacion.md).
- How the Player enters an Adventure: [Accessing an Adventure](./acceder-a-una-aventura.md).
- Text in several languages: [Languages and Translations](./idiomas-traducciones.md).
