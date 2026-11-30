---
sidebar_position: 3
title: 🖼️ Contenido e Imágenes
description: Imágenes de listado y cabecera y vídeo de portada de una Misión en AdventuriQ — formatos, tamaños recomendados y dónde aparece cada elemento en la Webapp.
keywords: [misión, imagen, cabecera, listado, thumbnail, fondo, vídeo, portada, pantalla completa, gamifier, webapp, adventuriq]
---

# 🖼️ Contenido e Imágenes

Cada Misión tiene dos imágenes que definen su identidad visual en la Webapp: la imagen del listado (miniatura) y la imagen de cabecera (banner). El Game Master las configura desde el formulario de edición de la Misión en el Gamifier.

## Imágenes de la Misión 👑

| Imagen | Tamaño recomendado | Dónde aparece |
|---|---|---|
| **Imagen en el listado** | 100 × 100 px | Miniatura que se muestra junto al nombre de la Misión en el listado de Misiones de la Webapp y en la pantalla de **«¡Misión Completada!»**. |
| **Imagen en la cabecera del detalle de la Misión** | 1200 × 640 px | Banner que se muestra en la parte superior cuando el Player entra en la Misión. |

Formatos permitidos: JPEG, PNG, GIF. Cada imagen se sube mediante el botón **Nueva imagen** o se selecciona desde la **Media Library** (biblioteca de medios de la Aventura). El botón **Eliminar imagen** permite retirar una imagen existente.

![Imágenes de la Misión — imagen de listado 100×100 e imagen de cabecera 1200×640 con botones de subida y eliminación](/img/gamifier-mision-visibilidad-jugabilidad.png)

## 🎬 Vídeo de portada de la Misión 👑

Además de las imágenes, cada Misión puede tener su propio **vídeo de portada**, uno por idioma, igual que la [portada de la Aventura](../aventuras/video-portada.md).

- **Subir el vídeo**: en el bloque **Traducciones**, pestaña del idioma, campo **Vídeo de portada** → **Nuevo vídeo**, o **Media Library** para reutilizar uno ya subido. Al terminar aparece un reproductor para revisarlo.
- **El mismo vídeo para todos los idiomas**: botón **Usar el mismo vídeo en todos los idiomas**, junto a los interruptores de la Misión.
- **Portada a pantalla completa**: activa el interruptor para que la portada de la Misión sea solo el vídeo. Puedes activarlo antes de subir el vídeo; el editor te avisa de que no tendrá efecto hasta que subas uno.

![Interruptores Mostrar el detalle de los Retos y Portada a pantalla completa en el editor de la Misión, con el botón Usar el mismo vídeo en todos los idiomas](/img/gamifier-mision-video-portada-opciones.png)

![Campo Vídeo de portada en la pestaña de idioma de la Misión, con el vídeo subido y su reproductor](/img/gamifier-mision-video-portada-editor.png)

Si hay un vídeo subido para un idioma, tiene **prioridad sobre el Id Video Youtube** de la [Descripción](./descripcion.md). Si falta el vídeo en el idioma del Player, se usa el del idioma por defecto de la Aventura y, si tampoco, el de cualquier otro idioma que lo tenga: un vídeo subido nunca queda invisible.

:::warning «Mostrar el detalle de los Retos» y el vídeo de los Retos
El interruptor **Mostrar el detalle de los Retos** de la Misión decide si el Player pasa por la portada de cada Reto. Si lo desactivas, el Player entra directo a la mecánica y **no verá el vídeo de portada de los Retos** de esta Misión (salvo los Retos geolocalizados, que siempre pasan por el detalle).
:::

En la Webapp, con la pantalla completa activada, el vídeo ocupa toda la pantalla y arranca solo, con el botón de entrar encima; al terminar, el botón se ilumina.

![Portada de una Misión a pantalla completa en la Webapp, con el botón de sonido, los controles del vídeo y el botón Adelante](/img/webapp-mision-video-portada-fullscreen.png)

Recomendaciones de formato, sonido y peso del vídeo: [Vídeo de portada](../aventuras/video-portada.md).

## Tipo de fondo para el listado

El campo **Tipo de Fondo para el listado** controla el estilo visual del fondo de la tarjeta de la Misión en la Webapp. La opción más habitual es "Color propio", que utiliza el color hexadecimal configurado en el campo **Color** de la configuración general.

## Cómo lo ve el Player 🎮

En la Webapp, el Player ve el **listado de Misiones** al entrar en una Aventura. Cada Misión aparece como una tarjeta con su imagen de listado (100×100), su título y el fondo del color configurado. Al pulsar sobre una Misión, se abre su detalle con la imagen de cabecera (1200×640) en la parte superior, seguida de la descripción y el listado de Retos.

Al terminar la Misión, la pantalla de **«¡Misión Completada!»** muestra la **imagen de listado** de esa Misión (con una pequeña animación de entrada), seguida del título, el texto de enhorabuena, los puntos (si la Aventura los muestra) y el botón **Continuar**. Así la celebración respeta la ambientación de cada Misión. Si la Misión no tiene imagen de listado se usa su imagen de cabecera y, si tampoco tiene, el cohete de siempre.

![Pantalla ¡Misión Completada! en la Webapp con la imagen de listado de la Misión arriba, el texto de enhorabuena, la barra de progreso con los puntos y el botón Continuar](/img/webapp-mision-completada-imagen.png)

:::tip 👑 Centra el motivo de la imagen de listado
En «¡Misión Completada!» la imagen se muestra cuadrada y recortada para llenar el hueco: conviene que el motivo principal esté centrado.
:::

La imagen de cabecera se usa además **de fondo**: en la portada de la Misión, dentro de la Misión (en el listado de Retos) y en sus pantallas de objetos y de «¡Misión Completada!». En horizontal, el listado muestra cada Misión como una tarjeta grande con su imagen de cabecera y, si la portada tiene descripción, la imagen se ve entera en un panel junto al texto. Ver [La Webapp en horizontal](../webapp/webapp-en-horizontal.md).

![Vista del Player — listado de Misiones mostrando las imágenes de listado (100×100), nombres, número de retos y fondo de color](/img/webapp-misiones-listado.png)

:::tip 👑 Para el Game Master
Usa imágenes que comuniquen el tema de cada Misión de un vistazo. En una gincana de Harry Potter, cada Misión podría tener la imagen de una "casa" diferente. La miniatura de 100×100 es pequeña — usa imágenes simples con alto contraste para que se distingan bien en el listado.
:::

## Continúa aprendiendo

- Textos descriptivos de la Misión: [Descripción](./descripcion.md).
- Configuración básica y color: [Configuración General](./configuracion-general.md).
- Todo sobre el vídeo de portada: [Vídeo de portada](../aventuras/video-portada.md).
