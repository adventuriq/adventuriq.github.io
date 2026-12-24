---
sidebar_position: 8
title: 🏁 Condiciones de Finalización
description: Condiciones de Finalización de una Misión en AdventuriQ — sistema de bloques AND/OR para definir cuándo una Misión se considera completada, y cuenta atrás para las Misiones con tiempo límite.
keywords: [misión, condiciones, finalización, AND, OR, grupo, bloque, completar, tiempo, cuenta atrás, cronómetro, tiempo límite, escape room, gamifier, adventuriq]
---

# 🏁 Condiciones de Finalización

Las **Condiciones de Finalización** determinan cuándo una Misión se considera completada para el Player. AdventuriQ incluye un sistema de condiciones combinables mediante **bloques AND/OR** que permite al Game Master definir reglas de finalización simples o complejas según las necesidades del diseño del juego.

## Comportamiento por defecto

Si no se configura ninguna condición específica, la Misión se considera finalizada cuando el Player ha completado **todos los Retos** enlazados a ella. Este es el comportamiento estándar y el más habitual.

## Sistema de bloques AND/OR 👑

El editor de condiciones organiza las reglas en **Grupos**. Cada Grupo funciona como un bloque AND: **todas** las condiciones dentro de un mismo Grupo deben cumplirse para que ese Grupo se considere satisfecho. Entre Grupos, la relación es OR: basta con que **uno** de los Grupos se satisfaga para que la Misión se finalice.

### Estructura

Esta opción es avanzada: solo se ve en [modo experto](../gamifier/modo-basico-y-experto.md), o también en modo básico si ya está en uso.

La sección **Condiciones de Finalización de la Misión** muestra:

**Grupo 1 — "Todas estas condiciones deben cumplirse (AND)"**: contiene una tabla con las condiciones configuradas. Cada fila muestra el ID de la condición, su descripción, su valor y botones de editar/eliminar.

**Añadir condición al Grupo**: el selector "Selecciona una condición para añadir" permite elegir el tipo de condición. El campo "Valor de la condición, si aplica" permite introducir el parámetro (IDs de Retos, número de segundos, puntos, etc.). El botón **+ Añadir** la agrega al Grupo.

**+ Añadir nuevo grupo OR**: crea un segundo Grupo de condiciones. Este nuevo Grupo se evalúa de forma independiente — si cualquiera de los Grupos se cumple, la Misión finaliza.

![Condiciones de Finalización — Grupo AND con condición configurada y botón para añadir nuevo grupo OR](/img/gamifier-mision-finalizacion-condiciones.png)

### Ejemplo de lógica AND/OR

Supón que configuras dos Grupos:

**Grupo 1 (AND)**: "Si ha finalizado los siguientes Retos: 757, 758" **Y** "Si el Player ha conseguido 500 puntos o más".

**Grupo 2 (AND)**: "Si el tiempo transcurrido es superior al siguiente número de segundos: 3600".

El resultado: la Misión finaliza si el Player completa los Retos 757 y 758 **y** alcanza 500 puntos (Grupo 1 satisfecho), **o bien** si pasan 60 minutos desde que empezó (Grupo 2 satisfecho). Lo que ocurra primero. Como el tiempo está solo en su Grupo, el Player ve además una [cuenta atrás](#cuenta-atras).

## Tipos de condiciones disponibles

Son parecidas a las de la Aventura, pero operan sobre Retos en lugar de Misiones:

| Condición | Valor | Cuándo se cumple |
|---|---|---|
| **Si ha finalizado todos los Retos** | — | El Player ha completado todos los Retos de la Misión. Es el comportamiento por defecto. |
| **Si ha finalizado los siguientes Retos** | IDs de Retos (separados por coma) | El Player ha completado todos los Retos especificados. |
| **Si ha finalizado el siguiente número de Retos** | Número entero | El Player ha completado al menos ese número de Retos de la Misión. |
| **Si el jugador ha conseguido un total de puntos** (&gt;, &gt;=, &lt;=, &lt; o =) | Puntos | La puntuación del Player cumple la comparación elegida. Hay una condición por cada signo. |
| **Si el Clan ha conseguido un total de puntos** (&gt;, &gt;=, &lt;=, &lt; o =) | Puntos | Lo mismo con la puntuación del Clan. Solo en Aventuras en modo Equipo. |
| **Si el tiempo transcurrido es superior al siguiente número de segundos** | Segundos | Pasa ese tiempo desde que el Player empezó la Misión. El Player ve una [cuenta atrás](#cuenta-atras). |

## ⏱️ Misiones con tiempo límite: la cuenta atrás {#cuenta-atras}

Convierte una Misión en una prueba contrarreloj: el Player la empieza con un botón, ve el tiempo que le queda y la Misión termina **al llegar a cero o antes, si completa todos los Retos**.

### Ponerla en marcha 👑

1. En **Condiciones de fin**, elige **«Si el tiempo transcurrido es superior al siguiente número de segundos»**.
2. Escribe los segundos (por ejemplo, 600 para 10 minutos). Debajo aparece a cuánto equivalen.
3. Pulsa **+ Añadir** y déjala como **única condición de su Grupo**.
4. Opcional: añade otra condición en **otro Grupo**. La Misión termina con lo que ocurra antes y el reloj sigue saliendo.

![Condición de tiempo de la Misión en el Gamifier: 600 segundos, su equivalencia de 10 minutos y la explicación de lo que verá el Player](/img/gamifier-mision-finalizacion-tiempo.png)

No hace falta que añadas «todos los Retos»: una Misión con cuenta atrás ya termina también al completarlos.

:::warning El tiempo tiene que ir solo en su Grupo
Si comparte Grupo con otra condición, el Player no ve el aviso para empezar ni el reloj, y puede entrar en las demás Misiones.
:::

### Qué ve el Player 🎮

1. Al tocar la Misión sale el aviso **«Tienes 10 min para esta Misión»**, con los botones **«Empezar»** y **«Ahora no»**. El reloj no se pone en marcha hasta que pulsa **«Empezar»**.
2. El tiempo que le queda aparece en la barra superior, con un cohete.
3. Mientras corre el reloj **no puede entrar en otra Misión**.
4. Cuando la Misión termina, las demás se pueden volver a abrir.

![Aviso Tienes 2 min para esta Misión, con los botones Empezar y Ahora no](/img/webapp-cuenta-atras-mision-empezar.png)

Todo el detalle está en [Jugar con cuenta atrás](../webapp/jugar-y-moverse-por-la-aventura.md#cuenta-atras).

### Combinarla con otras opciones

| Si la Misión tiene… | Cuándo empieza el reloj |
|---|---|
| **[Código de acceso](./configuracion-general.md)** | Al acertar el código. Un código incorrecto no gasta tiempo. |
| **[Llave Digital](../aventuras/llaves-digitales.md)** | Primero se abre la Llave, que no gasta tiempo, y después sale el aviso para empezar. |

- En las Aventuras [Reto a Reto](../aventuras/mapas-poi.md#reto-a-reto), el aviso sale al llegar a la Misión con tiempo.
- **Cada Player tiene su propio reloj**, y no se detiene al salir de la Misión ni al cerrar la app.
- El Player necesita **conexión para empezar** la Misión; después puede [seguir sin conexión](../webapp/jugar-sin-conexion.md#cuenta-atras).
- Si la [Aventura también tiene tiempo límite](../aventuras/condiciones-finalizacion.md#cuenta-atras) y se acaba antes, termina la Aventura.
- No se aplica al [Modo Arena](../modo-arena/index.md).

## Configuración paso a paso 👑

1. Abre la ficha de la Misión y, en el índice lateral, pulsa **Condiciones de fin**.
2. En el selector **"Selecciona una condición para añadir"**, elige el tipo de condición.
3. En el campo **"Valor de la condición, si aplica"**, introduce el parámetro correspondiente (IDs de Retos separados por coma, número de segundos, puntos, etc.).
4. Pulsa **+ Añadir** para agregar la condición al Grupo actual. Se guarda en ese momento.
5. Para añadir más condiciones AND al mismo Grupo, repite los pasos 2-4.
6. Para crear un nuevo Grupo OR, pulsa **+ Añadir nuevo grupo OR**.
7. Cada condición se puede **editar** o **eliminar** con los botones de la tabla.

## Impacto en la experiencia

Cuando se cumplen las Condiciones de Finalización, ocurre la siguiente secuencia. Si es porque **se ha agotado el tiempo**, antes se cierra el Reto que el Player tuviera abierto, sin puntuar, y sale el aviso «¡Tiempo agotado! Se ha acabado el tiempo de la Misión.»:

1. La Misión se marca como **completada** para ese Player.
2. Se entregan los [Objetos Digitales](./objetos-digitales.md) asociados a la Misión.
3. Se disparan las [Notificaciones](./notificaciones.md) (llamadas) si están configuradas.
4. El Player puede continuar con la siguiente Misión de la Aventura.

![Final de una Misión por tiempo: el aviso ¡Tiempo agotado! sobre la pantalla ¡Misión Completada!](/img/webapp-cuenta-atras-mision-agotada.png)

Si la Aventura tiene [Condiciones de Finalización](../aventuras/configuracion.md#-condiciones-de-finalización) que dependen de la finalización de Misiones, completar esta Misión puede contribuir a la finalización de la Aventura.

:::tip 👑 Para el Game Master
El sistema AND/OR es una herramienta de diseño muy potente. Úsala para crear experiencias flexibles: "completa 3 de 5 Retos" (en vez de exigir todos), "alcanza 1000 puntos O completa todos los Retos" (doble vía de finalización) o "completa los Retos obligatorios Y acumula al menos 200 puntos" (combinación de progreso y rendimiento).
:::

## Continúa aprendiendo

- Objetos entregados al finalizar: [Objetos Digitales](./objetos-digitales.md).
- Notificaciones tras la finalización: [Notificaciones](./notificaciones.md).
- Condiciones de Finalización a nivel de Aventura: [Configuración de una Aventura](../aventuras/configuracion.md).
