---
sidebar_position: 10.5
title: 🎁 Regalar Objetos Digitales
description: Permite que los Players de una Aventura se regalen Objetos Digitales y Llaves entre ellos desde la Webapp, eligiendo a quién en un buscador o escaneando su QR.
keywords: [regalar, regalo, objetos digitales, llaves digitales, baúl, llavero, mis objetos, qr, intercambio, players, gamifier, webapp, adventuriq]
---

# 🎁 Regalar Objetos Digitales

:::info 🎯 Vista combinada
El **Game Master** y el **Game Designer** deciden si se puede regalar en cada Aventura (👑). El **Player** regala desde la Webapp (🎮).
:::

Con **Permitir regalar Objetos** activado, cada Player puede regalar un Objeto Digital suyo a otro Player de la misma Aventura. Lo elige en un buscador o escaneando el QR de su perfil, y el Objeto pasa al otro al momento.

## 🎯 Para qué sirve

Regalar convierte los premios en algo que circula entre los Players:

- **Colecciones de cromos**: quien tiene un cromo repetido se lo da a quien le falta.
- **Juego en equipo sin Clanes**: un Player le pasa a otro la pista o la Llave que necesita para avanzar.
- **Eventos presenciales**: dos Players se encuentran, uno enseña su QR y el otro le regala un Objeto.

Se puede regalar cualquier Objeto Digital: imagen, audio, vídeo, premios con código único (el código viaja con el Objeto) y [Llaves Digitales](./llaves-digitales.md).

## 📍 Permitir los regalos en una Aventura 👑

El interruptor está **apagado por defecto** en todas las Aventuras, también en las que ya existían.

1. Ve a **Aventuras** y abre la ficha de la Aventura.
2. En el índice lateral, pulsa **Opciones de la Aventura**.
3. Activa **Permitir regalar Objetos** (justo antes de **Jugar sin registro (nickname)**).
4. Pulsa **Guardar Aventura**.

![Apartado Opciones de la Aventura con el interruptor Permitir regalar Objetos activado, entre Activar Nube de Palabras en la bitácora y Jugar sin registro](/img/gamifier-aventura-permitir-regalar-objetos.png)

Al pasar el ratón por el interruptor, el Gamifier te recuerda lo esencial: el Objeto deja de ser de quien lo regala, quien regala una Llave conserva lo que ya abrió con ella y los regalos se consultan en el detalle de cada Player.

## 🎮 Cómo regala el Player

### Desde el Baúl o el Llavero

1. Dentro de la Aventura, abre el **Baúl** (o el **Llavero**, si es una Llave Digital) desde la [Bitácora](./bitacora.md).
2. Pulsa el Objeto para abrir su ficha.
3. Pulsa **Regalar**, encima de **Atrás**.

![Ficha de un Objeto Digital del Baúl con los botones Regalar y Atrás](/img/webapp-regalar-ficha-objeto.png)

4. En **«¿A quién le regalas «…»?»** elige a quién:
   - **Escanear su QR**: escanea con la cámara el QR que el otro Player tiene en la pestaña **QR** de su perfil.
   - **Buscar Player…**: escribe su nombre o búscalo en la lista de Players de la Aventura y púlsalo.

![Pantalla Regalar: ¿A quién le regalas el Objeto?, el botón Escanear su QR, el buscador Buscar Player y la lista con los Players de la Aventura](/img/webapp-regalar-elegir-player.png)

5. En **«¿Regalar este Objeto?»** revisa el nombre y el avatar de quien lo va a recibir y pulsa **Sí, regalar** (o **Cancelar**).

![Confirmación ¿Regalar este Objeto?, con el Player que lo recibe y el aviso de que el Objeto dejará de estar entre tus Objetos y no se puede deshacer](/img/webapp-regalar-confirmacion.png)

6. Aparece el aviso **«Has regalado «…» a …»** y el Objeto desaparece de tu Baúl.

![Aviso Has regalado el Objeto al otro Player sobre el Baúl, que ya no tiene ese Objeto](/img/webapp-regalar-hecho.png)

Si el Objeto es una **Llave Digital**, la confirmación añade un aviso propio de las Llaves (ver [Llaves Digitales](#llaves-digitales) más abajo).

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-regalar-confirmacion-llave.png — Confirmación al regalar una Llave Digital, con su aviso -->

### Desde el perfil

La pestaña **Mis Objetos** del [perfil](../webapp/perfil.md#pestaña-mis-objetos) reúne los Objetos Digitales del Player de todas sus Aventuras, agrupados por Aventura. Al pulsar un Objeto se abre su ficha y se regala igual, desde el paso 3. El regalo siempre es para un Player de la Aventura a la que pertenece el Objeto.

### Enseñar el QR para recibir un regalo

Quien va a recibir abre su perfil, pulsa la pestaña **QR** y se lo enseña a quien regala.

## 🎁 Qué ve quien recibe

Quien recibe **no tiene que aceptar nada** ni recibe un aviso: la próxima vez que abra el Baúl (o el Llavero) verá el Objeto con la leyenda **«Te lo regaló …»**. Si el Objeto está traducido a su idioma, lo ve en su idioma.

![Ficha de un Objeto recibido como regalo, con la leyenda Te lo regaló y el nombre de quien lo regaló](/img/webapp-regalo-recibido.png)

## 📊 Consultar los regalos en el Gamifier 👑

En el [Detalle del Player](../metricas/detalle-del-player.md#regalos), pestaña **Objetos**, cada Objeto recibido lleva la etiqueta **«Regalo de …»** y el bloque **Regalos** recoge todo lo que ese Player ha regalado y recibido en la Aventura.

![Pestaña Objetos del Detalle del Player: un Objeto con la etiqueta Regalo de y, debajo, el bloque Regalos con un regalo recibido y otro hecho](/img/gamifier/metricas/detalle-player-regalos.png)

## Llaves Digitales {#llaves-digitales}

:::warning 👑 Piénsalo antes de activarlo en Aventuras con Llaves
- Quien regala una Llave **conserva lo que ya abrió** con ella, pero pierde el acceso a lo que aún no haya abierto.
- Quien la recibe puede abrir contenido y volver a regalarla, así que **una misma Llave puede ir abriendo contenido a varios Players en cadena**.

Si tu progresión depende de que cada Player consiga su propia Llave, deja los regalos desactivados en esa Aventura.
:::

## Cosas que conviene saber

:::danger Regalar no se puede deshacer
Regalar es **entregar** el Objeto, no copiarlo: deja de ser de quien lo regala y pasa a ser de quien lo recibe, en el momento. Quien lo recibió puede, si quiere, regalarlo de vuelta.
:::

- **Hace falta conexión.** Sin conexión no se puede regalar, y un Objeto ganado sin conexión no se puede regalar hasta que se haya sincronizado. Para escanear el QR, además, permiso de cámara.
- **Quien recibe tiene que estar en la Aventura** (haber entrado en ella) y tener la cuenta activa. Si no hay nadie más, la pantalla de regalo indica que todavía no hay más Players en la Aventura.
- **El botón Regalar solo está en la ficha del Objeto** abierta desde el Baúl, el Llavero o **Mis Objetos**; no en el pase de Objetos que aparece al terminar un Reto o una Misión.
- **Se puede volver a ganar.** Quien regala un Objeto puede conseguirlo otra vez si vuelve a cumplir la condición que lo entrega. Con **Volver a jugar** activado, un Player puede ganar y regalar el mismo Objeto varias veces.
- **Quien recibe un Objeto de un Reto que aún no ha jugado no gana otro** al jugarlo: ya tiene el que le regalaron.
- **El límite de unidades no cambia.** Regalar no crea unidades nuevas, así que el máximo de unidades de un Objeto Digital sigue valiendo.
- **Con la Aventura finalizada** se puede seguir regalando mientras el interruptor siga activado.
- **El historial de regalos se conserva** aunque después se reinicie la partida de un Player.

## 📚 Continúa aprendiendo

- Crear y configurar Objetos Digitales: [Objetos Digitales de la Aventura](./objetos-digitales.md).
- Bloquear Misiones y Retos con Llaves: [Llaves Digitales](./llaves-digitales.md).
- Dónde guarda el Player sus Objetos: [Bitácora](./bitacora.md) y [Perfil del Player](../webapp/perfil.md).
- Seguimiento de cada Player: [Detalle del Player](../metricas/detalle-del-player.md).
