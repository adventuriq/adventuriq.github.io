---
sidebar_position: 7
title: 🏁 Condiciones de Finalización
description: Condiciones de Finalización de una Aventura en AdventuriQ — condiciones automáticas por Misiones, puntos o tiempo, grupos AND/OR y la cuenta atrás que ve el Player cuando la Aventura tiene tiempo límite.
keywords: [aventura, condiciones, finalización, completar, misiones, puntos, tiempo, cuenta atrás, cronómetro, tiempo límite, escape room, clan, gamifier, adventuriq]
---

# 🏁 Condiciones de Finalización

Las **Condiciones de Finalización** determinan cuándo una Aventura se considera completada para cada Player. AdventuriQ ofrece un sistema de condiciones configurables que permite al Game Master definir criterios de finalización adaptados al diseño de su experiencia gamificada.

:::info 🎯 Vista combinada
Esta página combina la **vista del Game Master** (configuración en el Gamifier) y la **vista del Player** (experiencia en la Webapp). Cada sección está marcada con 👑 o 🎮 según corresponda.
:::

## Comportamiento por defecto

Si no se configura ninguna condición específica, la Aventura finaliza cuando el Player ha completado **todas las Misiones** que la componen. Este es el comportamiento estándar y el más habitual.

:::info Las Misiones en borrador no cuentan
Con **«todas las Misiones»** (también la de por defecto) y con **«un número de Misiones»**, solo cuentan las Misiones **activas**. Una Misión en borrador, que el Player no ve, ya no impide que la Aventura termine.
:::

## Condiciones disponibles 👑

La Aventura puede finalizar automáticamente según estos tipos de condición, y se puede programar más de una.

| Condición | Valor | Cuándo se cumple |
|---|---|---|
| **Si ha finalizado todas las Misiones** | — | El Player completa todas las Misiones. Es el comportamiento por defecto. |
| **Si ha finalizado las siguientes Misiones** | IDs de Misiones | El Player completa las Misiones indicadas por su ID. Permite que las demás sean opcionales. |
| **Si ha finalizado el siguiente número de Misiones** | Número entero | El Player ha completado al menos ese número de Misiones, sin importar cuáles. |
| **Si han transcurrido el siguiente número de segundos** | Segundos | Pasa el tiempo indicado desde que el Player empezó la Aventura. El Player ve una [cuenta atrás](#cuenta-atras). |
| **Si el jugador ha conseguido un total de puntos igual o mayor a** | Puntos | La puntuación total del Player alcanza ese valor. |
| **Si el jugador ha conseguido un total de puntos menor a** | Puntos | La puntuación total del Player está por debajo de ese valor. |
| **Si el jugador ha conseguido un total de puntos igual a** | Puntos | La puntuación total del Player es exactamente ese valor. |
| **Si el Clan ha conseguido un total de puntos igual o mayor a** | Puntos | La puntuación total del Equipo del Player alcanza ese valor. Solo en Aventuras en modo Equipo. |
| **Si el jugador/a ha escogido la/s siguiente/s ID de Respuesta** | IDs de Respuesta | El Player ha elegido las respuestas indicadas por su ID. |

### Grupos: AND dentro, OR entre ellos

Las condiciones se organizan en **Grupos**, igual que en las [Misiones](../misiones/condiciones-finalizacion.md#sistema-de-bloques-andor-):

- **Dentro de un Grupo** tienen que cumplirse **todas** las condiciones (AND).
- **Entre Grupos** basta con que se cumpla **uno** (OR). El primero que se cumpla finaliza la Aventura para ese Player.

:::warning ¿Quieres que termine con lo primero que ocurra?
Pon cada condición en su propio Grupo con **+ Añadir nuevo grupo OR**. Si las añades al mismo Grupo, la Aventura no termina hasta que se cumplan todas.
:::

## ⏱️ Aventuras con tiempo límite: la cuenta atrás {#cuenta-atras}

Pensada para Escape Rooms y pruebas contrarreloj: el Player ve en la Webapp el tiempo que le queda y, **al llegar a cero, la Aventura termina** en ese momento.

### Ponerla en marcha 👑

1. En **Condiciones de fin**, elige **«Si han transcurrido el siguiente número de segundos»**.
2. Escribe los segundos (por ejemplo, 3600 para una hora). Debajo aparece a cuánto equivalen: con 3725 verás «= 1 h 2 min 5 s.».
3. Pulsa **+ Añadir** y déjala como **única condición de su Grupo**.
4. Si quieres que también termine de otra forma (por ejemplo, al completar todas las Misiones), añade esa condición en **otro Grupo**. La Aventura termina con lo que ocurra antes y el Player sigue viendo el reloj.

![Condición de tiempo en el Gamifier: 3725 segundos, su equivalencia en horas, minutos y segundos y la explicación de lo que verá el Player](/img/gamifier-aventura-finalizacion-tiempo.png)

:::warning El tiempo tiene que ir solo en su Grupo
Si comparte Grupo con otra condición (por ejemplo, tiempo y puntos), el Player **no ve el reloj** y agotar el tiempo no termina la Aventura por sí solo.
:::

### Qué ve el Player 🎮

El reloj aparece en la barra superior y le acompaña por toda la Aventura. Cambia de color cuando se acerca el final y los últimos 5 segundos salen en grande.

![Listado de Misiones con la cuenta atrás de la Aventura en la barra superior](/img/webapp-cuenta-atras-misiones.png)

Todo el detalle está en [Jugar con cuenta atrás](../webapp/jugar-y-moverse-por-la-aventura.md#cuenta-atras).

### Cosas que conviene saber

- **Cada Player tiene su propio reloj.** Empieza a contar cuando pulsa **«Adelante»** para entrar en la Aventura.
- **El reloj no se detiene** al salir de la Aventura ni al cerrar la app.
- Si activas **«El Player puede volver a jugar»**, cada partida nueva empieza con el tiempo entero.
- Una Misión también puede tener su propio tiempo: mira [Misiones con tiempo límite](../misiones/condiciones-finalizacion.md#cuenta-atras). Si se acaba antes el de la Aventura, termina la Aventura.
- No se aplica al [Modo Arena](../modo-arena/index.md), que ya tiene su propia cuenta atrás.

## Configuración en el Gamifier 👑

La sección **Condiciones de Finalización** se encuentra en el formulario de edición de la Aventura. Esta opción es avanzada: solo se ve en [modo experto](../gamifier/modo-basico-y-experto.md), o también en modo básico si ya está en uso.

![Sección Condiciones de Finalización en el Gamifier — selector de tipo de condición, campo de valor, botón para añadir y botón para añadir nuevo grupo OR](/img/gamifier-aventura-condiciones-finalizacion.png)

Para configurarlas:

1. Abre la Aventura en el Gamifier y, en el índice lateral de la ficha, pulsa **Condiciones de fin**.
2. Selecciona el **tipo de condición** en el desplegable.
3. Introduce el **valor** correspondiente (IDs de Misiones, número de segundos, puntos, etc.).
4. Pulsa **+ Añadir** para agregar la condición al Grupo. Se guarda en ese momento.
5. Para añadir otra condición al mismo Grupo (AND), repite los pasos 2 a 4. Para una alternativa (OR), pulsa **+ Añadir nuevo grupo OR**.
6. Cada condición añadida se puede **editar** o **eliminar** con los botones correspondientes.

### Diferencia con las Condiciones de Finalización de Misión

A nivel de Misión, las condiciones operan sobre **Retos** (p. ej. "si ha finalizado los Retos 757 y 758"). A nivel de Aventura, operan sobre **Misiones** y métricas globales (puntos totales, tiempo total, puntos del Clan). En los dos casos se combinan en Grupos AND/OR.

:::tip 👑 Para el Game Master
Combina condiciones para crear experiencias flexibles. Por ejemplo: "finalizar al completar las Misiones 1, 2 y 3" (un Grupo) **o** "cuando pasen 60 minutos" (otro Grupo): el Player que acabe las Misiones antes del tiempo gana, y el que no, finaliza igualmente al agotarse el plazo. Otra combinación: "al alcanzar 1000 puntos" **o** "al completar 5 de 8 Misiones" — doble vía de finalización que premia tanto el rendimiento como la exploración.
:::

## Qué ocurre al finalizar la Aventura 🎮

Cuando se cumple alguna condición de finalización, ocurre la siguiente secuencia para el Player. Si termina porque **se ha agotado el tiempo**, antes se cierra el Reto que tuviera abierto, sin puntuar, y sale el aviso «¡Tiempo agotado! Se ha acabado el tiempo de la Aventura.»:

1. La Aventura se marca como **finalizada** para ese Player.
2. Se entregan los [Objetos Digitales de Aventura](./objetos-digitales.md) cuyas Condiciones de Obtención se cumplan.
3. Se muestra la pantalla de celebración, con confeti y el Mensaje Final configurado por el GM, y en la [Bitácora](./bitacora.md) aparece el cuadrante **"Final Aventura"** para volver a verla. La celebración sale siempre al terminar la Aventura, aunque ese navegador ya la hubiera mostrado antes (por ejemplo, con el progreso reiniciado u otra cuenta); al volver a entrar en una Aventura ya terminada no se repite.
4. Si el GM ha activado la opción "El Player puede volver a jugar", aparece también el cuadrante **"Volver a Jugar"** que permite reiniciar la Aventura desde cero.

![Pantalla de celebración del Final de Aventura — trofeo, mensaje configurado por el GM, imagen y confeti](/img/webapp-bitacora-final-aventura-mensaje.png)

![Final de la Aventura por tiempo: el aviso ¡Tiempo agotado! sobre la pantalla de celebración](/img/webapp-cuenta-atras-tiempo-agotado.png)

![Pantalla de Volver a Jugar — aviso de que se eliminarán estados, puntos, objetos y progreso, con botón de confirmación](/img/webapp-bitacora-volver-jugar.png)

:::warning Condiciones de Finalización ≠ Condiciones de Obtención
Las Condiciones de Finalización determinan cuándo **termina** la Aventura. Las [Condiciones de Obtención](./objetos-digitales.md#condiciones-de-obtención-a-nivel-de-aventura-) determinan si un Objeto Digital concreto **se entrega** al Player. Son dos sistemas independientes.
:::

## Continúa aprendiendo

- Objetos entregados al finalizar: [Objetos Digitales de Aventura](./objetos-digitales.md).
- Pantalla de celebración y "Volver a Jugar": [Bitácora del Player](./bitacora.md#cuadrantes-por-estado-de-aventura).
- Condiciones de Finalización a nivel de Misión: [Condiciones de Finalización de Misión](../misiones/condiciones-finalizacion.md).
