---
sidebar_position: 1
title: "\U0001F3C6 Clasificación"
description: Clasificación de Players en AdventuriQ — ranking completo del Game Master con filtros, exportación y recorrido del Player, más la vista del Player en la Webapp.
keywords: [clasificacion, ranking, players, puntos, exportar, excel, filtros, recorrido, gamifier, webapp, adventuriq]
---

# 🏆 Clasificación

La **Clasificación** es la herramienta del Game Master para consultar el ranking completo de Players de una Aventura. Muestra la posición, puntuación, Retos realizados, equipo y actividad de cada participante. Desde aquí el GM puede filtrar, exportar datos a Excel, sincronizar el ranking y acceder al recorrido detallado de cada Player.

:::info 🎯 Vista combinada
Esta página combina la **vista del Game Master** (Clasificación en el Gamifier) y la **vista del Player** (ranking en la Webapp). Cada sección está marcada con 👑 o 🎮 según corresponda.
:::

## Acceso a la Clasificación 👑

El Game Master accede a la Clasificación desde la ficha de la Aventura: en la cabecera, entre los botones de acceso rápido, el botón **"Clasificación"** abre la vista de ranking. También puedes abrirla desde el icono de podio de cada Aventura en el listado.

La Clasificación tiene una cabecera con la imagen y el nombre de la Aventura, el **total de jugadores** y el botón **Sincronizar Clasificación**, y debajo los filtros y la tabla.

## Tabla de ranking 👑

![Clasificación en el Gamifier — cabecera con el total de jugadores y Sincronizar Clasificación, filtros como interruptores y tabla con los tres primeros puestos en oro, plata y bronce](/img/gamifier-metricas-clasificacion-tabla.png)

La tabla muestra **solo a los Players que han jugado al menos un Reto**. Para ver a quien se ha unido pero no ha jugado, usa los [filtros rápidos](#filtros-rápidos). El orden es el mismo en el Gamifier y en la Webapp, también en los empates:

1. Más **puntos**.
2. A igualdad de puntos, menos **tiempo de juego** (la suma del tiempo de los Retos terminados; uno empezado y sin terminar cuenta 0).
3. Si también empatan en tiempo, quien entró antes en AdventuriQ.

Los tres primeros puestos destacan con una medalla de **oro**, **plata** y **bronce** en la columna **Pos**. Las columnas disponibles son:

| Columna | Descripción |
|---|---|
| **User Id** | Identificador interno del Player en el sistema. |
| **Acciones** | Icono para acceder al recorrido detallado del Player. |
| **Pos** | Posición en el ranking (1, 2, 3…). |
| **Avatar** | Imagen de perfil del Player. |
| **Nickname** | Nombre elegido por el Player al unirse a la Aventura. |
| **Nombre** | Nombre real del Player (si lo proporcionó al registrarse). |
| **E-Mail** | Correo electrónico del Player. |
| **Equipo ID** | Identificador del Clan al que pertenece (solo en modo Equipo). |
| **Logo** | Icono/logo del Equipo. |
| **Equipo** | Nombre del Clan al que pertenece. |
| **Fecha Ult. Jugada** | Fecha y hora de la última interacción del Player con la Aventura. |
| **Pruebas Realizadas** | Número de Retos completados. |
| **Objetos** | Número de Objetos Digitales obtenidos por el Player. Haz clic en el número para abrir el [Detalle del Player](./detalle-del-player.md) directamente en la pestaña Objetos. |
| **Puntos Prueba** | Puntos obtenidos por resolver Retos. |
| **Puntos Tiempo** | Puntos de bonificación por velocidad de resolución. |
| **Total Puntos** | Suma total de puntos (Prueba + Tiempo + Votaciones). |

La tabla es paginable con opciones de 12, 24, 48 o 76 registros por página, e incluye un contador de registros totales.

### Filtros rápidos

Encima de la tabla aparecen tres filtros en forma de **interruptor** que permiten segmentar la vista:

| Filtro | Qué muestra |
|---|---|
| **Solo Players** | Excluye del listado a los Game Designers y cuentas internas de test, mostrando únicamente Players reales. |
| **Han añadido la Aventura** | Muestra Players que ya han introducido el GamePIN y consumido un Token, aunque no hayan empezado a jugar. |
| **No han jugado aún** | Muestra Players que han añadido la Aventura pero no han completado ningún Reto — útil para detectar abandono temprano. |

Además, la tabla admite filtrado por columna usando el **asterisco (*)** como comodín en los campos de texto.

### Sincronizar Clasificación

La Clasificación **se mantiene al día sola**: si corriges la puntuación de un Reto, borras una jugada o un Player recibe [votos](../aventuras/votaciones.md) con puntos, el cambio se ve al momento. El botón **"Sincronizar Clasificación"** recalcula posiciones y puntuaciones, y queda como comprobación opcional si algo no te cuadra.

### Consentimiento de Términos y Condiciones

Si la Aventura tiene [Términos y Condiciones](../aventuras/terminos-y-condiciones.md), la tabla incluye al final dos columnas más: **Acepta Com. Comerciales** y **Fecha Aceptación T&C**. Desplaza la tabla hacia la derecha para verlas. Se muestran también con los filtros «Han añadido la Aventura» y «No han jugado aún», y se exportan con el resto de datos.

![Columnas Acepta Com. Comerciales y Fecha Aceptación T&C al final de la tabla de la Clasificación](/img/gamifier-metricas-clasificacion-consentimiento.png)

- Pulsa la **casilla** de «Acepta Com. Comerciales» para rectificar el consentimiento de un Player (se guarda al momento; está desactivada si el Player aún no ha aceptado los Términos).
- Pulsa el **icono de la goma** para restablecer su registro: se le volverán a pedir los Términos la próxima vez que entre.

La fecha de aceptación no se puede editar a mano.

### Exportar a Excel

El botón **"Exportar a Excel"** descarga un archivo con todos los datos de la tabla, respetando los filtros activos en ese momento. También puedes exportar a CSV o Excel desde el menú de la tabla (icono de las tres líneas, arriba a la derecha). Permite al GM trabajar con los datos fuera de la plataforma para análisis avanzado, informes de participación o entregables a clientes.

## Detalle del Player 👑

Desde la columna **Acciones** de la tabla, el icono de recorrido permite acceder al [Detalle del Player](./detalle-del-player.md): una ficha completa con el recorrido por los Retos (orden cronológico, tiempo, puntuación) y todos los Objetos Digitales que ha conseguido.

También puedes acceder al Detalle haciendo clic en el **número de Objetos** de cualquier Player — se abrirá directamente en la pestaña Objetos.

Esta vista es especialmente útil para identificar patrones de comportamiento, detectar posibles problemas con Retos específicos, verificar la actividad de un participante concreto o comprobar que ha recibido los Objetos Digitales esperados.

### Raze individual

Cada Player tiene un botón **"Raze"** que permite eliminar todos sus estados de juego en la Aventura. El Player podrá volver a jugar desde cero. Esta acción es irreversible.

:::warning
El Raze individual elimina permanentemente todos los estados de juego, puntos y objetos de ese Player en la Aventura. No hay vuelta atrás. Es recomendable exportar los datos antes de ejecutarlo.
:::

## Vista del Player 🎮

El Player accede a la Clasificación desde el cuadrante **"Clasificación"** de la [Bitácora](../aventuras/bitacora.md#clasificación). La vista muestra el ranking de todos los participantes con su posición, avatar, nombre y puntos acumulados.

![Clasificación en la Webapp — ranking con posición, nombre y puntos de cada Player, más barra inferior con los datos del Player actual](/img/webapp-bitacora-clasificacion.png)

### Refrescar la lista

**Tira de la lista hacia abajo** para actualizarla. Al volver a abrirla a los pocos minutos, el Player ve al instante la última copia mientras se actualiza: lo indica una barra fina en la parte superior.

<!-- 📸 CAPTURA PENDIENTE: /img/webapp-clasificacion-refrescar.png — Clasificación refrescándose al tirar hacia abajo -->
<!-- 📸 CAPTURA PENDIENTE: /img/webapp-clasificacion-actualizando.png — Clasificación recién abierta con la barra fina de actualización arriba -->

### Barra inferior fija

En la parte inferior de la pantalla de Clasificación aparece siempre una barra fija con los datos del Player actual (posición, nombre y puntos), para que pueda ver su situación sin necesidad de buscar su nombre en el listado.

### Pestañas de la Clasificación

La Clasificación del Player cuenta con cinco pestañas en la parte inferior que permiten visualizar el ranking desde distintas perspectivas:

| Pestaña | Qué muestra |
|---|---|
| **General** | Ranking acumulado de todos los Players, ordenado por puntuación total. |
| **Diaria** | Ranking del día actual — útil en eventos de varios días para ver quién lidera la jornada. Solo aparece quien ha jugado ese día. |
| **Progreso** | Vista del avance del Player en relación con los demás (porcentaje de Aventura completado). |
| **Lista** | Listado ordenado alternativo. |
| **Global** | Ranking global que puede incluir Players de todas las Aventuras del GM (si la opción está activada). |

En modo **Equipo**, aparece una pestaña adicional con el ranking por Equipos (suma de puntuaciones de los miembros de cada Clan).

### Visibilidad de la Clasificación

El Game Master puede desactivar la Clasificación para los Players desde la configuración de la Aventura con el toggle **"Visualizar Posición y Ranking"**. Cuando está desactivado, los Players no ven su posición ni el cuadrante de Clasificación en la Bitácora.

:::tip 👑 Para el Game Master
Usa el filtro "No han jugado aún" para detectar participantes que se registraron pero no arrancaron. Envíales un recordatorio antes de que la Aventura termine. Exporta a Excel periódicamente si necesitas entregar informes de participación al cliente o al departamento de formación.
:::

## Continúa aprendiendo

- Ficha completa de un participante: [Detalle del Player](./detalle-del-player.md).
- Vista del Player en la Bitácora: [Bitácora del Player](../aventuras/bitacora.md#clasificación).
- Panel de monitorización por Retos: [Game Board](./game-board.md).
- Configuración de visibilidad: [Configuración de una Aventura](../aventuras/configuracion.md).
