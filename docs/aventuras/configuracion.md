---
sidebar_position: 1
title: ⚙️ Configuración de una Aventura
description: Guía completa de configuración de una Aventura en AdventuriQ — estado, fechas, Game PIN, idiomas, imágenes, visibilidad, mapas, equipos y más. Todo desde el Gamifier.
keywords: [aventura, configuración, gamifier, estado, draft, published, game pin, idioma, zona horaria, licencia, equipos, clanes, visibilidad, mapas, condiciones, adventuriq]
---

# ⚙️ Configuración de una Aventura

:::info 🛠️ Quién puede hacer esto
**Game Master** y **Game Designer** (bajo supervisión del GM).
:::

La configuración de una Aventura es la zona más extensa del Gamifier. Desde aquí defines todo lo que necesita tu Aventura para funcionar: cuándo se juega, en qué idioma, cómo acceden los Players, qué ven en su Bitácora, si juegan en equipo o en solitario, y mucho más.

Esta página es tu **referencia centralizada**. Encontrarás cada apartado explicado brevemente con un enlace a su página específica donde se profundiza.

## 🎯 Para qué sirve

El editor de Aventura es el centro de control donde el Game Master y el Game Designer configuran todos los aspectos de la experiencia gamificada antes (y durante) su publicación. Desde el estado de la Aventura hasta las condiciones de finalización, todo se gestiona desde esta única pantalla del Gamifier.

## 📍 Dónde se configura

Desde el Gamifier, accede al **listado de Aventuras** y haz clic en la Aventura que quieras configurar. Se abrirá la **ficha de la Aventura**: arriba, una cabecera con la imagen, el nombre, el estado y las cifras principales; debajo, un **índice lateral** y todos los apartados de configuración, cada uno en su propia tarjeta.

![Cabecera de la ficha de Aventura en el Gamifier — imagen, nombre, estado, Licencia y GamePIN, cifras de Players con color propio, botones de acceso rápido e índice lateral](/img/gamifier-editor-cabecera.png)

### 🧭 Cómo moverte por la ficha

La ficha de la Aventura es larga, así que no hace falta recorrerla con la rueda del ratón:

1. En el **índice de la izquierda** (en el móvil, una barra de pastillas desplazable en la parte superior), pulsa el apartado que quieras, por ejemplo **Condiciones de fin**.
2. La página salta directamente a ese apartado y el índice lo marca para que sepas dónde estás.
3. Edita lo que necesites y pulsa **Guardar Aventura** en la **barra fija del pie**, que te acompaña mientras te desplazas (junto a **Eliminar Aventura**).

El índice agrupa los apartados en bloques (**General**, **Acceso**, **Configuración**, **Contenido**, **Juego** y **Misiones, Retos y Objetos**). Los apartados que no aplican a tu Aventura no aparecen en el índice. En [modo básico](../gamifier/modo-basico-y-experto.md) tampoco se ven los avanzados.

En casi todas las fichas, si intentas salir con cambios a medias, la ventana **«Tienes cambios sin guardar»** te dice en qué apartados los hay. Elige **Seguir editando** para volver y guardarlos, o **Salir sin guardar** para descartarlos.

![Ventana Tienes cambios sin guardar con los botones Seguir editando y Salir sin guardar](/img/gamifier-cambios-sin-guardar.png)

### 🔴 Si algo no se guarda {#si-algo-no-se-guarda}

Cuando falla un guardado, una creación, una eliminación o una subida, aparece un **aviso rojo** que te dice qué elemento es, qué ha pasado y qué hacer.

![Aviso rojo Reto: no se ha podido crear, porque el título es demasiado largo, con el código para soporte](/img/gamifier-aviso-error-titulo-largo.png)

1. **No salgas de la pantalla**: lo que has escrito sigue ahí.
2. Lee el aviso y haz lo que indica.
3. Vuelve a guardar. Cuando se guarda, el aviso desaparece solo.
4. Si se repite, envíanos el código que empieza por `AQ-` o una captura a [start@adventuriq.com](mailto:start@adventuriq.com).

| Qué ha pasado | Qué hacer |
|---|---|
| Te has quedado **sin internet** o el **servidor no responde** | Espera unos segundos, o a que vuelva la conexión, e inténtalo de nuevo. |
| Tu **sesión ya no es válida** | Copia lo que tengas sin guardar, sal y vuelve a entrar. |
| Un título, pregunta o respuesta es **demasiado largo** | Acórtalo: el máximo son unos 250 caracteres, y las tildes y los emojis cuentan más. |
| El elemento **ya no existe** | Se ha eliminado desde otra pestaña o lo ha hecho otra persona. Recarga la página. |

:::tip Colores de los botones
En todo el Gamifier los botones tienen un color con significado fijo: **verde** para crear o añadir, **azul** para modificar o guardar, **naranja** (y tonos violeta, gris o cian cuando hay varios juntos) para otras acciones como duplicar, ver o descargar, y **rojo** para eliminar. Las opciones de sí/no son siempre **interruptores**.
:::

:::note Tras una actualización del Gamifier
Si ves mezclados elementos del diseño anterior y del nuevo, fuerza la recarga de la página con **Ctrl+F5** (Windows) o **Cmd+Shift+R** (Mac).
:::

## 🔧 Panel principal y acciones rápidas

La cabecera del editor ofrece acceso directo a las herramientas de gestión de la Aventura:

| Botón | Función |
|---|---|
| **Raze** | Resetea la Aventura: elimina todos los estados de juego y los Objetos Digitales entregados a los Players, pero NO elimina a los Players del sistema (siguen teniendo la Aventura asociada) |
| **Eliminar mis jugadas** | Borrado de los estados de juego del Game Designer actual |
| **Eliminar mis objetos** | Borrado de los Objetos Digitales obtenidos por el Game Designer actual |
| **Clasificación** | Acceso a las métricas de la Aventura (listado de Players) |
| **Game Board** | Acceso a las métricas basadas en los Retos |
| **Dashboard Live** | Panel en tiempo real para proyectar en pantalla grande: ranking, actividad en directo, Equipos y Objetos Digitales entregados (sustituye al antiguo "Ranking HTML") — ver [Dashboard Live](dashboard-live.md) |
| **Descargar Galería** | Descarga en ZIP todas las imágenes que los Players han subido mediante Retos de tipo "Compartir Foto" |
| **Tags** | Etiquetado de Objetos Digitales. Cada Tag se muestra como una pestaña en el Baúl del Player, facilitando organizar los Objetos por tipo (Medallas, Pistas, Recompensas, etc.) |
| **Biblioteca de Medios** | Gestor unificado de archivos multimedia (imágenes, vídeos, audios) de la Aventura con arrastrar-soltar, vistas en cuadrícula o lista, y control de espacio ocupado |

:::danger Raze es irreversible
El botón **Raze** elimina **todos los estados de juego y los Objetos Digitales entregados a los Players** (los Players siguen en el sistema con la Aventura asociada, pero empezarán desde cero). Esta acción no se puede deshacer.

Además, cada Player que vuelva a iniciar la Aventura tras un Raze consumirá **otro Token**. Úsalo solo cuando necesites reiniciar la Aventura por completo.
:::

### Indicadores de jugadores

Dentro de la propia cabecera, cinco cifras muestran el estado de participación en tiempo real, cada una con su número, su porcentaje y un color propio. Las de los Players que **han iniciado** y los que **han finalizado** la Aventura aparecen destacadas:

| Indicador | Qué mide |
|---|---|
| **Han añadido la Aventura** | Players que han introducido el GamePIN |
| **Han iniciado Aventura (Tokens)** | Players que han pulsado "Adelante" y consumido un Token |
| **Han finalizado la Aventura** | Players que han cumplido las condiciones de finalización |
| **Con Ranking** | Players que han resuelto al menos un Reto y siguen jugando |
| **Sin Ranking** | Players que han accedido pero aún no han resuelto ningún Reto |

## 📋 Configuración general

El primer apartado de la ficha, **Datos generales**, recoge los campos básicos de la Aventura. **Estado**, **Idioma por defecto** y **Zona Horaria** aparecen en la misma fila, y justo debajo tienes el apartado **Licencia de Aventura**:

![Campos de configuración general — fechas, estado, idioma, zona horaria y licencia](/img/gamifier-config-general.png)

| Campo | Descripción |
|---|---|
| **Empieza / Acaba** | Fechas y horas que delimitan cuándo la Aventura es jugable. Fuera de este intervalo, los Players no pueden acceder. |
| **Estado** | **Publicada** (jugable por Players) o **Borrador** (solo jugable por Game Masters y Game Designers asignados). Al cambiarlo, la Aventura **se guarda sola** (con el resto del formulario) y una ventana confirma el resultado. También se puede cambiar desde el listado de Aventuras. Ver [Publicar una Aventura](publicar-aventura.md). |
| **Idioma por defecto** | Idioma principal de la Aventura. Se pueden añadir hasta 9 traducciones adicionales (10 idiomas en total). |
| **Zona Horaria** | Zona horaria que aplica a las fechas de la Aventura. |
| **Licencia de Aventura** | Apartado propio con la Licencia activa (tipo, fecha de compra y caducidad), los Tokens restantes, el **Espacio** ocupado frente al límite de la Licencia, los **Boosters** aplicados y los botones **Asignar licencia**, **Aplicar booster** y el de compra, que cambia según la Aventura (ver [Comprar o renovar la Licencia](#comprar-o-renovar)). |

### 🛒 Comprar o renovar la Licencia {#comprar-o-renovar}

El botón naranja del apartado **Licencia de Aventura** abre la ventana de compra. Su nombre depende de la Aventura:

| Botón | Cuándo aparece |
|---|---|
| **Ver planes** | La Aventura no tiene una licencia en vigor. |
| **Renovar licencia y Boosters** | Ya tiene una. |
| **Pasar al plan Creador** | Tiene la [Licencia Gratis](../licencia-gratis.md). |

Lo que compras ahí se aplica solo a esa Aventura. En el mismo apartado puedes ver dos avisos: **«Compra pendiente de pago»** y **«Tienes una licencia sin usar»**. Todo el proceso está en [Renovar la licencia de una Aventura](../tokens.md#renovar).

![Apartado Licencia de Aventura con los botones Asignar licencia, Aplicar booster y Renovar licencia y Boosters, el aviso de una licencia sin usar y las filas Espacio y Boosters](/img/gamifier-licencia-aventura-boosters.png)

### 🎫 Asignar una Licencia

Al pulsar **Asignar licencia** se abre el selector de Licencias. Cada Licencia disponible se muestra con la **imagen de su tipo**, el **nombre del tipo** (por ejemplo, «Plan Creador (anual)») y la **fecha de compra**. Las que compraste antes del plan Creador llevan la etiqueta **«Plan anterior»** y funcionan igual hasta que caduquen.

![Selector de Licencia con buscador, orden por fecha y filtro por tipo; una de las Licencias lleva la etiqueta Plan anterior](/img/gamifier-selector-licencias-plan-anterior.png)

1. Si tienes muchas, usa el **filtro por tipo** (cada pastilla indica cuántas hay de ese tipo), el **orden** (más recientes, más antiguas o por tipo) o el **buscador**. Si la lista es larga, pulsa **Mostrar más** para cargar la siguiente tanda.
2. Pulsa una Licencia para marcarla y después **Seleccionar**, o haz **doble clic** sobre ella para elegirla directamente.

:::info Licencias Parking
En el selector también aparecen tus **Licencias Parking** (insignia con una «P»), que **aparcan** la Aventura: conservan todo su contenido, sus archivos, el progreso de los Players y sus fotos, pero la Aventura no se puede publicar ni jugar. Solo se pueden elegir si la Aventura **no está publicada**: con la Aventura publicada aparecen desactivadas con el texto «Despublica la Aventura para poder asignarle un Parking.». Si la Aventura tenía una Licencia de Aventura que todavía no ha usado, al guardar con el Parking esa Licencia vuelve a quedar libre para otra Aventura. Si su Licencia ya está en uso, el Parking no se asigna. Más información en [Licencia Parking](../tokens.md#-licencia-parking-aparcar-una-aventura).
:::

:::warning ¿Ves el aviso rojo «Esta Aventura se borrará el…»?
Aparece en la ficha de las Aventuras que llevan meses sin Licencia ni Parking. Asígnale una Licencia de Aventura o un Parking y guarda: la cuenta atrás se cancela en el acto (ver [Aventuras sin Licencia: avisos y borrado](../tokens.md#-aventuras-sin-licencia-avisos-y-borrado)).
:::

### 🚀 Ampliar el espacio con Boosters

Cada Licencia de Aventura tiene un límite de espacio para las imágenes, vídeos y audios de la Aventura. Si se te queda corto, puedes ampliarlo con un **Booster**: una ampliación que compras y se queda en la Licencia de una Aventura. Hoy existe el Booster de espacio, que suma **+100 MB** cada vez (75 MB → 175 MB → 275 MB…), y se pueden aplicar varios a la misma Licencia.

En el apartado **Licencia de Aventura** ves:

- **Espacio**: lo que ocupa la Aventura frente al límite de su Licencia, con una barra que se vuelve naranja a partir del 85 % y roja al llegar al 100 %.
- **Boosters**: cuántos Boosters tiene aplicados la Licencia, cuántos MB suman, el **límite base** de la Licencia y en qué fechas se aplicaron.

:::tip Lo más cómodo: comprarlo desde la ficha
Pulsa **«Renovar licencia y Boosters»**, elige **«Solo Boosters»** y paga: se [aplica solo](../tokens.md#comprar-solo-boosters). Los pasos de abajo son para los Boosters que compras directamente en la Tienda.
:::

Hay un Booster de espacio para cada periodo de Licencia, y cada uno solo se aplica a una Licencia de su tipo:

| Producto de la Tienda | Para qué Licencias |
|---|---|
| **Ampliación espacio Aventura Mensual (+100MB)** | Licencias **mensuales**: plan Creador de 1 mes y las del plan anterior |
| **Ampliación espacio Aventura Anual (+100MB)** | Licencias **anuales**: plan Creador de 1 año, las del plan anterior y el Parking anual |

**Para aplicar un Booster comprado en la Tienda:**

1. Compra el Booster que corresponde a tu Licencia en la Tienda. Aparece en tu cuenta nada más completarse el pago.
2. Abre la Aventura y baja al apartado **Licencia de Aventura**.
3. Pulsa **Aplicar booster**. Se abre la ventana **Boosters de licencia**, con la Licencia, si es **Licencia mensual** o **Licencia anual**, su límite de espacio actual y tus Boosters disponibles (tipo y fecha de compra). Los que sirven para esa Licencia aparecen primero; los del otro periodo, desactivados con el motivo «Solo para licencias mensuales» o «Solo para licencias anuales».
4. Elige un Booster y pulsa **Aplicar booster**. Aparece la confirmación con el límite antes y después (por ejemplo, «El límite de espacio pasará de 275 MB a 375 MB»).
5. Pulsa **Confirmar**. Aparece el mensaje «Booster aplicado» y el apartado muestra el nuevo límite en **Espacio** y el Booster en **Boosters**.

![Ventana Boosters de licencia sobre una Licencia anual: dos Boosters anuales disponibles (uno seleccionado) y dos mensuales desactivados con el motivo Solo para licencias mensuales](/img/gamifier-boosters-de-licencia-periodo.png)

![Confirmación en la ventana Boosters de licencia: ¿Sumar 100 MB a la licencia? El límite de espacio pasará de 275 MB a 375 MB, con los botones Cancelar y Confirmar](/img/gamifier-boosters-de-licencia-confirmar.png)

Si no tienes ningún Booster válido para esa Licencia, la ventana te indica cuál necesitas (por ejemplo, «Esta licencia es anual y tus boosters disponibles son para licencias mensuales…») y te ofrece **Ir a la Tienda**.

:::warning El Booster se queda en la Licencia
Un Booster aplicado **no se puede deshacer** ni pasar a otra Licencia. Si más adelante la Aventura cambia de Licencia (por ejemplo, al renovarla con una Licencia nueva), la nueva vuelve a su límite base y haría falta otro Booster: al renovar desde la ficha, la ventana ya te lo deja añadido. Si compraste un Booster del periodo equivocado, contacta con soporte.
:::

**Cuándo no se puede aplicar un Booster.** El botón **Aplicar booster** aparece desactivado (y explica el motivo al pasar el ratón por encima) si:

- no eres el **propietario de la Licencia** (un Game Designer ve el espacio y los Boosters aplicados, pero no puede aplicarlos);
- la Licencia es de un **Plan Luna o Plan Mundo** (su límite lo marca el Plan) o no tiene límite de espacio;
- la Aventura tiene la [Licencia Gratis](../licencia-gratis.md): hay que pasar antes al plan Creador;
- la Licencia está caducada o desactivada;
- acabas de elegir la Licencia y todavía **no has guardado** la Aventura: guárdala antes de aplicar el Booster.

Tus Boosters, disponibles y usados, se consultan en tu [perfil](../gamifier/perfil-de-usuario.md#boosters-de-licencia), pestaña **Historial**.

### 📦 Al llegar al límite de espacio {#limite-de-espacio}

**Si un archivo tuyo no cabe**, no se guarda y aparece el aviso «Límite de espacio alcanzado». Borra archivos que no uses desde la [Biblioteca de Medios](../gamifier/biblioteca-de-medios.md) o añade un Booster, y vuelve a subirlo.

**Si la Aventura publicada supera su espacio**, por ejemplo con las fotos de los Players, tienes **3 días** antes de que se despublique:

1. Recibes un correo con la fecha límite, y tu [Perfil](../gamifier/perfil-de-usuario.md#avisos) la muestra en rojo.
2. Borra archivos o añade un Booster.
3. En cuanto la Aventura vuelve a caber, el aviso desaparece y sigue publicada.

Si no lo solucionas, se despublica la noche del último día, y para volver a publicarla tendrás que hacer sitio. Si más adelante vuelve a pasar, empieza un plazo nuevo.

:::note Los Players tienen su propio margen
Pueden seguir subiendo fotos y vídeos hasta la mitad más de lo contratado: con 75 MB, hasta 112 MB (ver [Subir Foto](../retos/subir-foto.md)).
:::

:::warning Estado Borrador o Publicada
Mientras la Aventura esté en **Borrador**, solo tú y los Game Designers asignados podréis jugarla (sin gastar Tokens). Cambia a **Publicada** cuando esté lista para los Players.
:::

:::tip
Configura las fechas **Empieza / Acaba** antes de publicar. Si no defines fechas, la Aventura estará disponible indefinidamente una vez publicada.
:::

## 🔑 Acceso a la Aventura

Cada Aventura tiene un **GamePIN** único de 9 dígitos que se genera automáticamente al crearla. Es el código que los Players introducen en la Webapp para unirse a tu Aventura.

![Sección Acceso a la Aventura — Game PIN, enlace directo, código QR y bloqueo por código alfanumérico](/img/gamifier-gamepin.png)

Desde esta sección puedes:

- Consultar el **GamePIN** y copiarlo para compartirlo con los Players.
- Obtener un **enlace directo** a la Aventura (URL con el GamePIN incluido).
- Descargar un **código QR** que los Players pueden escanear para unirse directamente.
- Activar un **bloqueo por código de acceso** alfanumérico para restringir el acceso.

> Ver detalle en [Acceso a la Aventura](game-pin-bloqueos.md).

## 🖼️ Imágenes de la Aventura

Tres imágenes configuran la identidad visual de tu Aventura en la Webapp:

| Imagen | Tamaño recomendado | Dónde aparece |
|---|---|---|
| **Imagen listado** | 725 × 490 px | Listado de Aventuras del Player |
| **Imagen cabecera** | 1200 × 640 px | Cabecera de la Aventura |
| **Logo del Patrocinador** | 400 × 125 px | Zonas promocionales |

Formatos permitidos: JPEG, PNG, GIF.

Junto a las imágenes está el bloque del **vídeo de portada**: puedes subir tu propio vídeo por idioma (en lugar de enlazar uno de YouTube) y mostrarlo a pantalla completa.

> Ver detalle en [Imágenes de la Aventura](imagenes.md) y en [Vídeo de portada](video-portada.md).

## 🌍 Idiomas y traducciones

AdventuriQ soporta hasta **10 idiomas simultáneos** por Aventura. El idioma por defecto se establece en la configuración general, y las traducciones adicionales se gestionan desde la sección **Traducciones** del editor.

Los campos traducibles incluyen: Título, Resumen, Descripción visible, Descripción extendida y Mensaje final de la Aventura. Todos admiten formato enriquecido (negritas, colores, iFrames, listas).

> Ver detalle en [Idiomas y traducciones](idiomas-traducciones.md).

## 👁️ Opciones de la Aventura

Este apartado contiene los interruptores que controlan qué ve el Player en su experiencia. Actívalos o desactívalos según el diseño de tu Aventura:

![Toggles de opciones — visibilidad de Puntos, Ranking, Baúl, Galería, Muro y más](/img/gamifier-toggles-visibilidad.png)

| Toggle | Efecto si se desactiva |
|---|---|
| **Visualizar Puntos** | El Player no verá feedback de Puntos |
| **Visualizar Posición y Ranking** | El Player no verá su posición ni la clasificación |
| **Visualizar Ranking Diario** | Se oculta el ranking del día |
| **Visualizar Baúl** | El Player no tendrá acceso al Baúl de Objetos Digitales |
| **Visualizar Galería de imágenes** | Se oculta la Galería de fotos compartidas |
| **Visualizar Muro** | Se oculta el Muro de actividad (opción de [modo experto](../gamifier/modo-basico-y-experto.md)) |
| **Volver a jugar** | El Player no podrá reiniciar la Aventura |
| **Activar envío de emails** | Controla las notificaciones por correo |
| **Activar Nube de Palabras en la bitácora** | Muestra u oculta la Nube de Palabras en la Bitácora |
| **Permitir regalar Objetos** | Apagado por defecto. Si se activa, cada Player puede regalar sus Objetos Digitales (Llaves incluidas) a otro Player de la Aventura — ver [Regalar Objetos Digitales](regalar-objetos-digitales.md) |
| **Jugar sin registro (nickname)** | Si se activa, los Players que lleguen por el enlace directo entran solo con un nickname, sin crear cuenta — ver [Jugar sin registro (nickname)](jugar-sin-registro.md) |

:::tip
Combina estos toggles para crear diferentes [dinámicas de juego](/conceptos-basicos#-dinámicas-de-juego): competitiva (todo visible), auto-competitiva (Puntos sí, Ranking no), o exploratoria (sin puntos, solo Objetos Digitales).
:::

En este mismo apartado está el bloque **«Mapa del Player»**, donde eliges el estilo del mapa (ilustrado de día, ilustrado de noche o clásico), si los premios se enseñan sobre los puntos del mapa y si la Aventura se abre en Misiones, en el Mapa o [Reto a Reto](mapas-poi.md#reto-a-reto). Lo tienes explicado en [Mapa del Player](mapas-poi.md#mapa-del-player).

> Ver detalle en [Opciones de la Aventura](visibilidad-controles.md).

## 🗺️ Mapas y geolocalización

Tu Aventura puede tener un Mapa que se muestra en la Webapp. Existen tres tipos:

| Tipo | Descripción |
|---|---|
| **Geolocalización** | Mapa de Google Maps con posición Latitud/Longitud |
| **Heredado** | Se compone solo con los puntos de todos los Retos geolocalizados de la Aventura más los POI. Solo necesita un identificador |
| **Mapa Imagen** | Recurso gráfico personalizado (tamaño recomendado 1200 × 1950 px) |

Los Retos geoposicionados de las Misiones pueden heredar sus coordenadas y pintarse como marcadores en el Mapa de la Aventura.

En la Webapp, el mapa geoposicionado se muestra por defecto como **mapa ilustrado de día**. Puedes cambiarlo en el bloque **«Mapa del Player»** de las Opciones de la Aventura.

> Ver detalle en [Mapas y Puntos de Interés](mapas-poi.md).

## 🏁 Condiciones de finalización

La Aventura finaliza automáticamente para cada Player cuando se cumple alguna de las condiciones configuradas. Estas son las más habituales:

1. Si ha finalizado **todas las Misiones** (por defecto).
2. Si ha finalizado **las Misiones seleccionadas** (por ID).
3. Si ha finalizado **un número determinado** de Misiones.
4. Si han transcurrido **un número de segundos** desde el inicio. El Player ve una [cuenta atrás](condiciones-finalizacion.md#cuenta-atras).
5. Si el Player ha conseguido un total de **Puntos igual o mayor** a X.
6. Si el **Clan** ha conseguido un total de Puntos igual o mayor a X.

Se pueden programar **varias condiciones a la vez**, organizadas en Grupos: dentro de un Grupo tienen que cumplirse todas; entre Grupos, basta con uno.

> Ver detalle en [Condiciones de finalización](condiciones-finalizacion.md).

## 👥 Modo de juego y Equipos

Las Aventuras pueden jugarse en dos modos:

| Modo | Característica |
|---|---|
| **Individual** | Cada Player compite por su cuenta. Solo existe clasificación individual. |
| **Por Equipos** | La puntuación individual se suma a la del Equipo (Clan). Aparecen clasificaciones adicionales: dentro del Equipo y por Equipos (Ranking global). |

![Sección Modo de Juego configurada "En equipo" con 5 Clanes — la captura muestra una Aventura en modo Por Equipos con Clanes configurados; si tu Aventura está en modo Individual, no verás los Clanes](/img/gamifier-modo-juego.png)

:::info Clanes opcionales
El modo Por Equipos y los Clanes son completamente opcionales. Solo aplican si el diseño de tu Aventura lo requiere. Consulta la [sección de Clanes en Conceptos Básicos](/conceptos-basicos#-clanes-opcional) para más contexto.
:::

> Ver detalle en [Equipos (Clanes)](equipos-clanes.md).

## 🎮 Así lo verá el Player

Una vez publicada, el Player accede a la Aventura desde la Webapp introduciendo el GamePIN o escaneando el código QR. Verá la lista de Misiones con su imagen, nombre, número de Retos y puntos acumulados:

![Vista del Player en la Webapp — listado de Misiones de la Aventura en formato móvil](/img/webapp-aventura-player.png)

Todo lo que configuras en el Gamifier tiene impacto directo en esta experiencia: las fechas determinan cuándo puede jugar, los toggles de visibilidad controlan qué secciones aparecen en su Bitácora, y las imágenes definen la identidad visual de la Aventura.

:::tip Pruébalo tú mismo
Antes de publicar tu Aventura, juégala con tu propia cuenta de Game Master (la propietaria de la Aventura) o con la del Game Designer asignado. No gastarás Tokens y podrás verificar que todo se ve y funciona como esperas.
:::

## 📚 Continúa aprendiendo

Cada aspecto de la configuración tiene su página dedicada con explicación detallada:

| Sección | Qué encontrarás |
|---|---|
| [Publicación y fechas](publicacion-fechas.md) | Estado Borrador/Publicada, automatización temporal |
| [Acceso a la Aventura](game-pin-bloqueos.md) | GamePIN, enlace directo, QR, bloqueos por código |
| [Jugar sin registro (nickname)](jugar-sin-registro.md) | Acceso por nickname, sin crear cuenta |
| [Opciones de la Aventura](visibilidad-controles.md) | Toggles de visibilidad para la Bitácora del Player |
| [Imágenes](imagenes.md) | Imagen de listado, cabecera y logo del patrocinador |
| [Vídeo de portada](video-portada.md) | Vídeo propio por idioma y portada a pantalla completa |
| [Idiomas y traducciones](idiomas-traducciones.md) | Contenido multiidioma y campos traducibles |
| [Contenido y descripción](contenido-descripcion.md) | Textos enriquecidos de la Aventura |
| [Condiciones de finalización](condiciones-finalizacion.md) | Las condiciones de fin de Aventura, los Grupos AND/OR y la cuenta atrás |
| [Mapas y POI](mapas-poi.md) | Geolocalización, mapas imagen y Puntos de Interés |
| [Equipos (Clanes)](equipos-clanes.md) | Modo Individual vs Por Equipos |
| [Retos de la Aventura](retos-aventura.md) | Listado y gestión de Retos |
| [Objetos Digitales](objetos-digitales.md) | Recompensas al completar la Aventura |
| [Votaciones](votaciones.md) | Sistema de votaciones entre Players |
