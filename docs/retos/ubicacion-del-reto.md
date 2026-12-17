---
sidebar_position: 4.5
title: 📍 Ubicación del Reto
description: Cómo colocar un Reto en el mapa en AdventuriQ — buscar la dirección, elegir a qué distancia tiene que estar el Player, colocar todos los Retos de una Misión a la vez y fijarlos desde el móvil en el propio sitio.
keywords: [reto, ubicación, localización, mapa, gps, distancia, dirección, coordenadas, mapa de la misión, colocar desde el móvil, qr, player, gamifier, webapp, adventuriq]
---

# 📍 Ubicación del Reto

Colocar un Reto en el mapa es buscar la dirección, ver el círculo donde tendrá que estar el Player y guardar. Y si tienes muchos, puedes colocar todos los de una Misión en un solo mapa o ir a cada sitio con el móvil y fijarlos allí mismo.

:::info 🎯 Vista combinada
Esta página combina la **vista del Game Master** (Gamifier, también para el Game Designer) y la **vista del Player** (Webapp). Cada sección está marcada con 👑 o 🎮.
:::

Necesitas una Aventura que use mapas. Si la creaste sin ellos, [actívalos](../aventuras/mapas-poi.md#usa-mapas).

| Quieres… | Usa… |
|---|---|
| Colocar o corregir **un** Reto | [La Localización de su ficha](#ficha) |
| Colocar **todos los de una Misión** desde el ordenador | [El Mapa de la Misión](#mapa-de-la-mision) |
| Fijar la posición exacta **estando en el sitio** | [Colocar desde el móvil](#desde-el-movil) |

## Colocar un Reto desde su ficha 👑 {#ficha}

1. Abre el Reto y, en el índice lateral, pulsa **Localización**. En el [Constructor de Aventuras](../aventuras/constructor-de-aventuras.md#mapas) es el apartado **«¿Dónde se juega este Reto?»**.

![Apartado Localización de un Reto sin colocar todavía: buscador, botón Usar mi ubicación y mapa con otros Retos en azul](/img/gamifier-ubicacion-sin-colocar.png)

2. Escribe en **«Busca una dirección o un lugar»** y elige una sugerencia. También puedes hacer clic en el mapa, pulsar **«Usar mi ubicación»** o pegar unas coordenadas (por ejemplo `41.4036, 2.1744`).

![Buscador de direcciones con las sugerencias desplegadas](/img/gamifier-ubicacion-buscador.png)

3. Arrastra el punto hasta el sitio exacto. El **círculo azul** es la zona donde tendrá que estar el Player.

![Punto colocado en el mapa con el círculo azul alrededor](/img/gamifier-ubicacion-colocada.png)

4. Decide si el Player tiene que ir hasta allí y cómo de cerca (lo tienes justo debajo).
5. Pulsa **«Guardar ubicación»**. El estado pasa a **«Colocado en el mapa»**.

Para moverlo después, cambia el punto y pulsa **«Guardar cambios»**. **«Quitar ubicación»** saca el Reto del mapa, pero no borra nada más.

:::note Enlaces de Google Maps
Puedes pegar un enlace **largo** de Google Maps. Los cortos (`maps.app.goo.gl/…`) no traen las coordenadas: ábrelo en el navegador y copia el enlace largo, o busca la dirección.
:::

### ¿Tiene que estar allí? ¿Cómo de cerca? {#distancia}

Con **«El Player tiene que estar aquí para jugarlo»** activado, solo podrá jugar el Reto dentro del círculo. Desactivado, el Reto sale en el mapa pero se juega desde cualquier sitio.

![Dirección del punto, interruptor El Player tiene que estar aquí para jugarlo y los tamaños Justo, Normal y Amplio](/img/gamifier-ubicacion-tamanos.png)

| Tamaño | Distancia | Cuándo usarlo |
|---|---|---|
| **Justo** | 25 m | Un sitio muy concreto y a cielo abierto. |
| **Normal** (recomendado) | 50 m | La mayoría de los casos. |
| **Amplio** | 100 m | Plazas, parques o entre edificios altos. |

En [modo experto](../gamifier/modo-basico-y-experto.md) puedes escribir **«Otra distancia»**. Evita bajar de 20 m: el GPS de un móvil suele equivocarse más que eso y el Player podría no poder jugar.

## Todos los Retos a la vez: el Mapa de la Misión 👑 {#mapa-de-la-mision}

El **Mapa de la Misión** reúne sus Retos, numerados en orden, en un solo mapa. Ábrelo con el botón **«Mapa de la Misión»** de la ficha de la Misión; en el Constructor, es el paso que sigue a los Retos de cada Misión.

![Mapa de la Misión con tres Retos colocados, sus círculos, el camino a pie entre ellos y el total del recorrido](/img/gamifier-mapa-de-la-mision.png)

1. Pulsa **«Colocar»** en un Reto y haz clic en el mapa donde se juega. Salta solo al siguiente sin colocar.

![Colocando un Reto: la barra indica Haz clic en el mapa donde se juega El puente del Bisbe](/img/gamifier-mapa-de-la-mision-colocando.png)

2. Para corregir uno, arrastra su punto o pulsa **«Mover»**.
3. Pulsa **«Guardar cambios»**: se guardan todos de una vez.

Entre Reto y Reto ves el camino a pie, con sus metros y minutos, y arriba el **total del recorrido**: muy útil para saber cuánto durará la ruta. El bloque **«Para revisar»** te avisa de Retos sin colocar, de zonas que se pisan y de saltos muy largos.

![Bloque Para revisar: un Reto por colocar y dos Retos tan cerca que sus zonas se pisan](/img/gamifier-mapa-de-la-mision-avisos.png)

## En el propio sitio: colocar desde el móvil 👑 {#desde-el-movil}

Es la forma más precisa de preparar una ruta: vas a cada punto y lo fijas allí.

1. En el Mapa de la Misión, pulsa **«Colocar desde el móvil»** y escanea el **código QR** con tu móvil (o envíate el enlace con **«Copiar enlace»**). Entra con tu cuenta del Gamifier si te lo pide.

![Panel Colocar desde el móvil con el código QR y el botón Copiar enlace](/img/gamifier-colocar-desde-el-movil-qr.png)

2. Toca un Reto de la lista, ve a su sitio y pulsa **«Estoy aquí: fijar este Reto»**. Permite la ubicación si el navegador lo pide.

![Lista de Retos de la Misión en el móvil](/img/gamifier-colocar-desde-el-movil-lista.png)

3. Espera unos segundos y mira la **precisión**: **Buena** (verde), **Regular** (naranja) o **Mala** (rojo). Si no es buena, sal a un sitio más abierto y pulsa **«Repetir la lectura»**.

![Lectura del GPS con precisión buena, la dirección y un mapa pequeño con el círculo](/img/gamifier-colocar-desde-el-movil-lectura.png)

4. Pulsa **«Guardar y siguiente Reto»**. Repite hasta ver **«¡Todos los Retos de esta Misión están colocados!»**.

![Pantalla final: todos los Retos de la Misión están colocados](/img/gamifier-colocar-desde-el-movil-fin.png)

:::warning Se guarda donde está el móvil
Si pruebas esta pantalla desde casa y guardas, el Reto se mueve a tu casa. Puedes recolocarlo después desde el Mapa de la Misión.
:::

## Cosas que conviene saber 👑

- Los Retos nuevos nacen **sin ubicación**. Al colocar el primero de una Misión, la Misión empieza a enseñar sus Retos en el mapa del Player.
- Los Retos con **plano de interior** o con **código QR** no se mueven desde el Mapa de la Misión ni desde el móvil: se cambian en su ficha (ver [Bloqueos y Mapa del Reto](./bloqueos-mapa.md)).
- Los [Puntos de Interés](../aventuras/mapas-poi.md) se colocan con el mismo buscador y el mismo mapa, sin círculo ni distancia.
- [Comprobar Aventura](../aventuras/comprobar-aventura.md) te avisa si algún Reto pide estar en un sitio y no está bien colocado.

## Cómo lo ve el Player 🎮 {#como-lo-ve-el-player}

El Player pulsa el botón de jugar: si está dentro del círculo, el Reto se abre. Si no, un aviso le dice a qué distancia está, con el botón **«Volver a intentarlo»**.

El GPS de un móvil nunca es exacto, sobre todo en calles estrechas. Por eso la Webapp **descuenta la imprecisión** del GPS (hasta 30 m) y ningún Reto exige estar a menos de 15 m. Si la señal es muy mala, se lo explica: «Tu GPS tiene poca precisión (±95 m). Sal a un sitio abierto, espera unos segundos y vuelve a intentarlo.»

![Aviso de GPS con poca precisión en la Webapp, con los botones Volver a intentarlo y Cerrar](/img/webapp-gps-poca-precision.png)

### Probarlo desde casa {#estoy-probando}

Si juegas con la cuenta que gestiona la Aventura, ese mismo aviso tiene un botón más: **«Estoy probando: saltar la ubicación»**. Abre el Reto aunque estés lejos. Solo lo ves tú: los Players no lo ven nunca.

![Aviso de estar lejos del Reto, con el botón Estoy probando, que solo ve quien gestiona la Aventura](/img/webapp-fuera-de-zona-probando.png)

## Continúa aprendiendo

- El mapa que ve el Player, las rutas y el estilo: [Mapas y Puntos de Interés](../aventuras/mapas-poi.md).
- El mapa de cada Misión: [Mapas de Misión](../misiones/mapas.md).
- Activar el permiso de ubicación: [Permisos de GPS y cámara](../webapp/recuperacion-permisos-gps-camara.md).
