---
sidebar_position: 1
title: 🧭 Constructor de Aventuras
description: El asistente de AdventuriQ que te acompaña paso a paso para completar tu Aventura — imágenes, Misiones, Retos de cualquier tipo y mapas — y la tarjeta «Siguientes pasos» que te dice qué falta.
keywords: [aventura, constructor, asistente, paso a paso, siguientes pasos, probar como player, imagen de ejemplo, mapas, retos, gamifier, adventuriq]
---

# 🧭 Constructor de Aventuras

El **Constructor de Aventuras** es un asistente que te lleva de la mano hasta tener la Aventura completa y lista para probar: primero sus imágenes y su descripción, después cada Misión y, dentro de ella, cada Reto. Puedes parar cuando quieras y seguir otro día.

:::info 👑 🛠️ Quién puede hacer esto
El **Game Master**, al crear la Aventura o después. El **Game Designer**, en las Aventuras que tiene asignadas.
:::

## 🚪 Abrir el Constructor

- **Al crear la Aventura**: en el último paso, elige **«Con el asistente, paso a paso»** e indica cuántas Misiones tendrá (ver [Crear una Aventura](./crear-aventura.md#como-construirla)).
- **Al partir de una plantilla**: se abre solo, con todos los pasos completos, para que cambies lo que quieras (ver [Partir de una plantilla](./crear-aventura.md#plantillas)).
- **En una Aventura que ya tienes**: abre su ficha y, en la tarjeta [Siguientes pasos](#siguientes-pasos), pulsa **«Seguir construyendo con el asistente»**.

El Constructor trabaja sobre la propia Aventura: lo que guardas aquí aparece en las fichas de siempre, y lo que cambias en las fichas se ve aquí.

## 🗺️ Cómo moverte por él

A la izquierda tienes la barra de progreso (**«Paso X de N»**) y el índice **«Recorrido»**, con lo que ya está hecho y lo que falta.

| Botón | Qué hace |
|---|---|
| **Siguiente** | Guarda el paso y pasa al siguiente. |
| **Atrás** | Vuelve al paso anterior. |
| **Saltar por ahora** | Sigue sin rellenar el paso. Quedará como pendiente. |
| **Guardar y salir** | Guarda y cierra el Constructor. Al volver, sigues donde lo dejaste. |

## 1️⃣ Tu Aventura

Elige la **imagen del listado** (725 × 490 px) y la **imagen de cabecera** (1200 × 640 px), y escribe la **descripción**: es lo primero que ven los Players. Si quieres, añade un vídeo y un audio.

![Paso Tu Aventura del Constructor: cabecera con el aviso de mapas, índice Recorrido y las dos imágenes marcadas como De ejemplo](/img/gamifier-constructor-tu-aventura.png)

- **Súbelas** desde tu ordenador o elígelas de la [Biblioteca de Medios](../gamifier/biblioteca-de-medios.md).
- Las descripciones se escriben con un editor con formato: negrita, cursiva, listas, enlaces y emojis.

:::note La etiqueta «De ejemplo»
Una Aventura nueva trae imágenes de ejemplo. Sirven para probar, pero cuentan como pendientes hasta que pongas las tuyas.
:::

## 2️⃣ Cada Misión

Ponle nombre, cuenta qué tiene que hacer el Player y elige sus imágenes.

![Paso de una Misión en el Constructor: nombre, descripción con editor de formato e imágenes](/img/gamifier-constructor-mision.png)

## 3️⃣ Los Retos de la Misión

Indica con **−** y **+** cuántos Retos quieres de cada tipo. Al principio ves los más habituales; pulsa **«Ver más tipos de Reto»** para añadir Pregunta / Respuesta con audio o con vídeo, Respuesta Exacta, Nube de Palabras, Ruleta de la Fortuna y Realidad Aumentada.

![Paso Retos de la Misión: cada tipo de Reto con su contador para indicar cuántos añadir](/img/gamifier-constructor-retos-de-la-mision.png)

![Los tipos de Reto adicionales desplegados, con una Ruleta de la Fortuna añadida](/img/gamifier-constructor-mas-tipos-de-reto.png)

Después, en **«¿Cómo quieres rellenarlos?»**, elige:

- **Uno a uno, ahora**: el Constructor abre un paso por cada Reto.
- **Con textos de ejemplo**: se crean de golpe y los escribes más tarde. Hasta entonces llevan la etiqueta **«Falta contenido»**.

## 4️⃣ Cada Reto

Cada Reto tiene su pantalla, con lo esencial de su tipo: el **nombre**, la **presentación** (lo que lee el Player antes de jugar), las imágenes, los puntos y la mecánica. En una Pregunta / Respuesta, por ejemplo, escribes la pregunta y de 2 a 6 respuestas, y marcas la correcta.

![Respuestas de un Reto Pregunta / Respuesta en el Constructor, con la correcta marcada](/img/gamifier-constructor-reto-respuestas.png)

![Porciones de una Ruleta de la Fortuna en el Constructor, cada una con su texto y sus puntos](/img/gamifier-constructor-reto-ruleta.png)

Lo demás (el color y el icono de cada porción de la Ruleta, los puntos por respuesta, los intentos…) se ajusta en la ficha del Reto: pulsa **«Abrir su ficha»**.

### La imagen de la pregunta {#imagen-de-la-pregunta}

El Player ve una imagen mientras responde. Con **«Usar la misma imagen de cabecera en la pantalla de la pregunta»** activado (por defecto), es la cabecera del Reto. Si lo desactivas, eliges otra en **«Imagen de la pregunta»**.

![Interruptor Usar la misma imagen de cabecera desactivado y el campo Imagen de la pregunta debajo](/img/gamifier-constructor-imagen-pregunta.png)

En la Llamada a la Acción se llama «Imagen de la instrucción»; en la Ruleta, «Imagen de la ruleta»; y en las Preguntas Encadenadas puedes poner una por pregunta. **Subir Foto** usa siempre la cabecera.

## 📍 Con mapas o sin mapas {#mapas}

La cabecera del Constructor te dice si la Aventura usa mapas y te deja cambiarlo con **«Activar mapas»** o **«Desactivar mapas»**.

![Cabecera del Constructor con Esta Aventura no usa mapas y el botón Activar mapas](/img/gamifier-constructor-activar-mapas.png)

- **Al activarlos**, cada Reto pregunta **«¿Dónde se juega este Reto?»** y, tras los Retos de cada Misión, aparece el paso **«Mapa de la Misión»** para colocarlos todos a la vez. Es opcional: puedes dejarlo para más tarde. Ver [Ubicación del Reto](../retos/ubicacion-del-reto.md).
- **Al desactivarlos**, esos pasos desaparecen, pero no se borra nada: los Retos que ya estaban en el mapa siguen ahí.

## 🏁 ¡Lista para probar!

El último paso te dice si queda algo por completar y te deja abrir la Aventura como la verá un Player.

![Paso final del Constructor: ¡Tu Aventura está lista para probar!, lo que queda por completar y los botones Probar como Player e Ir a la Aventura](/img/gamifier-constructor-lista-para-probar.png)

:::tip Probarla no gasta Tokens
**«Probar como Player»** abre la Aventura en la Webapp con tu propia cuenta, aunque esté en **Borrador**. Si eres su Game Master o su Game Designer, no gasta Tokens. Si la Webapp no tiene tu sesión abierta, te pide que [entres con tu cuenta](./jugar-sin-registro.md#probar-en-borrador).
:::

Cuando te guste el resultado, [compruébala](./comprobar-aventura.md) y [publícala](./publicar-aventura.md).

## ✅ La tarjeta «Siguientes pasos» {#siguientes-pasos}

Arriba de la ficha de la Aventura, la tarjeta **«Siguientes pasos»** te dice qué le falta y te da un botón para cada cosa: crear Misiones, añadirles Retos, escribir su contenido, poner las imágenes, revisar las fechas, probarla y publicarla.

![Tarjeta Siguientes pasos desplegada: los pasos hechos en verde y los pendientes con su botón](/img/gamifier-siguientes-pasos-basico.png)

En [modo básico](../gamifier/modo-basico-y-experto.md) la ves desplegada mientras quede algo pendiente. En **modo experto** ocupa una sola línea: pulsa sobre ella para desplegarla o plegarla.

![Tarjeta Siguientes pasos plegada en modo experto: Faltan 2 pasos, Pon las imágenes y Publica la Aventura](/img/gamifier-siguientes-pasos-plegada.png)

Si ves **«Pon cada Reto en una Misión»**, hay Retos que no están en ninguna y los Players no los verán. Pulsa **«Ver Retos»**, ábrelos y elige su Misión, o bórralos si no los necesitas.

![Tarjeta Siguientes pasos con el paso Pon cada Reto en una Misión y el botón Ver Retos](/img/gamifier-siguientes-pasos-retos-sueltos.png)

El color te dice cómo está la Aventura de un vistazo:

| Color | Qué significa |
|---|---|
| 🟢 **Verde**: «Todo listo: los pasos básicos están hechos.» | No queda nada pendiente. |
| 🟠 **Ámbar**: «Faltan N pasos» | Queda algo por hacer, pero nada que los Players estén viendo mal. |
| 🔴 **Rojo**: «Está publicada y le faltan N pasos» | Está **publicada** y le falta algo esencial: no tiene Misiones o Retos, alguna Misión está vacía o algún Reto sigue con el texto de ejemplo. |

![Tarjeta Siguientes pasos en rojo en una Aventura publicada con una Misión sin Retos](/img/gamifier-siguientes-pasos-publicada-incompleta.png)

La tarjeta resume solo lo básico. Para una revisión a fondo, usa **«Comprobar Aventura»**, que tienes en la misma tarjeta.

## 📚 Continúa aprendiendo

- Revisar todo antes de publicar: [Comprobar Aventura](./comprobar-aventura.md).
- Los tipos de Reto, uno a uno: [Retos — los 11 tipos disponibles](../retos/index.md).
- Colocar los Retos en el mapa: [Ubicación del Reto](../retos/ubicacion-del-reto.md).
