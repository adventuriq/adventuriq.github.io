---
sidebar_position: 5
title: 🎨 Game Designer
description: El rol Game Designer en AdventuriQ — qué puede hacer, qué no puede hacer, cómo se invita, permisos y relación con el Game Master.
keywords: [game-designer, rol, permisos, asignar, invitar, gamifier, adventuriq]
---

# 🎨 Game Designer

El **Game Designer** es el tercer rol de AdventuriQ, junto al Game Master y al Player. Es un colaborador que trabaja bajo la supervisión de un Game Master, con acceso al Gamifier para diseñar y configurar Aventuras que le sean asignadas. Su función principal es permitir que equipos de trabajo compartan la carga de diseño de contenido sin ceder el control total de la cuenta.

## Los tres roles de AdventuriQ

| Rol | Función | Accede a |
|---|---|---|
| **Game Master (GM)** | Crea y gestiona Aventuras, Players y Game Designers. Control total. | Gamifier |
| **Game Designer (GD)** | Diseña y configura Aventuras asignadas por un GM. Permisos limitados. | Gamifier |
| **Player** | Juega las Aventuras publicadas. | Webapp |

## Qué puede hacer un Game Designer 👑

Un Game Designer tiene acceso al Gamifier con permisos orientados al **diseño de contenido**:

- Editar las Aventuras que el Game Master le haya asignado (Misiones, Retos, configuración, contenido).
- Acceder a la Clasificación y al Game Board de las Aventuras asignadas para monitorizar el progreso.
- Jugar las Aventuras asignadas en estado **Borrador** sin consumir Token — ideal para testear el contenido antes de publicar.
- Usar los botones **"Eliminar mis jugadas"** y **"Eliminar mis objetos"** para reiniciar sus propias partidas de test.

## Qué NO puede hacer un Game Designer

Las limitaciones del Game Designer garantizan que el control de la cuenta permanezca en manos del Game Master:

- **No puede crear Aventuras** — solo el GM puede crear nuevas Aventuras y luego asignarlas al GD.
- **No puede comprar Tokens ni Licencias** — la gestión económica es exclusiva del GM.
- **No puede gestionar otros Game Designers** — no puede invitar ni desvincular GDs.
- **No puede publicar Aventuras** — la publicación (cambiar de Borrador a Publicada) requiere autorización del GM.
- **No puede acceder a la tienda** de AdventuriQ.
- **No puede usar el botón Raze** — la eliminación masiva de estados de juego está reservada al GM.

:::warning
Un Game Designer vinculado a un Game Master tiene acceso a **todas** las Aventuras que le sean asignadas. Antes de asignar una Aventura, asegúrate de que el GD debe tener acceso a su contenido y a los datos de los Players que participan en ella.
:::

## Cómo invitar a un Game Designer 👑

### Desde la lista de Aventuras

En la lista de Aventuras del Gamifier, cada Aventura tiene un botón **"Asignar Game Designer"**. Al pulsarlo, se abre un diálogo que muestra los Game Designers disponibles vinculados a tu cuenta. Selecciona uno y confirma para darle acceso a esa Aventura.

![Modal de asignación de Game Designer — listado de GDs disponibles con opción de seleccionar y asignar a la Aventura](/img/gamifier-game-designer-asignar-modal.png)

### Desde el menú lateral

El Gamifier incluye en el menú lateral la sección **"Mis Game Designers (GD)"** con el submenú **"Listado GD"**. Desde esta pantalla, el GM puede:

- Ver todos los Game Designers vinculados a su cuenta.
- Crear un nuevo Game Designer con el botón **"Nuevo Game Designer"**.
- Abrir la ficha de un Game Designer para editarlo.
- Sincronizar el listado con el botón **"Sincronizar"**.
- Filtrar por nombre, email o nickname.

![Listado de Game Designers en el Gamifier — tabla con los GDs vinculados al Game Master, botón Nuevo y Sincronizar](/img/gamifier-game-designer-listado.png)

### La ficha del Game Designer

Al dar de alta un Game Designer, o al abrir uno existente, se abre su **ficha**, con el mismo diseño que tu [perfil de usuario](./gamifier/perfil-de-usuario.md):

- **Cabecera** con su foto, su rol y su idioma con bandera. Al editar, el botón de la **cámara** sobre la foto permite cambiarla (JPG, PNG o GIF de hasta 8 MB, recortada en cuadrado); la foto se guarda sola al subirla. En el alta, la cabecera indica *Podrás añadir la foto cuando el usuario esté creado*.
- **Datos de la cuenta**: nickname, nombre, e-mail, contraseña (obligatoria en el alta; al editar, déjala en blanco para mantener la actual), **Rol** (siempre **Game Designer**) e **Idioma**: pulsa **Cambiar** y elige su idioma preferido en la ventana con buscador, o **Sin preferencia**. Es el idioma en que verá los contenidos de las Aventuras al jugar en la Webapp.
- **Licencia Game Designer**: la Licencia asignada (fecha de compra y caducidad) o *Sin licencia*, con los botones **Seleccionar licencia** e **Ir a la Tienda**.

![Ficha de un Game Designer: cabecera con foto, Datos de la cuenta con el Idioma y tarjeta Licencia Game Designer](/img/gamifier-game-designer-ficha.png)

**Para dar de alta un Game Designer:**

1. Menú **Mis Game Designers** → **Nuevo**.
2. Rellena nickname, nombre, e-mail y contraseña.
3. En **Idioma**, pulsa **Cambiar** y elige su idioma (o **Sin preferencia**).
4. En **Licencia Game Designer**, pulsa **Seleccionar licencia** y elige una libre en el selector de Licencias: cada una aparece con la imagen y el nombre de su tipo y su fecha de compra, y puedes filtrar por tipo, ordenar, buscar o hacer doble clic para elegirla directamente (es el mismo selector que el de [Asignar licencia](aventuras/configuracion.md#-asignar-una-licencia) en la ficha de la Aventura).
5. Pulsa **Crear**. Después, desde su ficha, puedes añadir su foto con la cámara.

![Alta de un Game Designer, con el aviso de que la foto se podrá añadir cuando el usuario esté creado](/img/gamifier-game-designer-alta.png)

:::note Solo Game Designers
Desde esta ficha solo puedes dar de alta usuarios con el rol **Game Designer**, y sin una Licencia de Game Designer no se puede crear: bajo el botón **Crear** aparece *Falta seleccionar una Licencia válida*.
:::

Para cambiar el idioma de un Game Designer existente, ábrelo, cambia el **Idioma** y pulsa **Guardar cambios**.

### Licencia de Game Designer

Para vincular un Game Designer a tu cuenta necesitas una **Licencia de Game Designer** activa. Las licencias se adquieren desde la tienda de AdventuriQ (producto "Game Designer Mensual" o "Game Designer Anual") o desde el botón **"Comprar Licencia GD"** en el resumen de la cuenta del Gamifier.

El contador de **"Game Designers"** en el resumen de la cuenta muestra cuántas licencias de GD tienes disponibles.

## Relación entre Game Master y Game Designer

Un Game Designer está **siempre vinculado** a al menos un Game Master. La relación permite:

- Un GD puede estar vinculado a **varios GMs** simultáneamente (trabaja para múltiples cuentas).
- Un GM puede tener **varios GDs** vinculados (equipo de diseño).
- La asignación es por Aventura: tener un GD vinculado no le da acceso automático a todas las Aventuras — el GM asigna explícitamente cuáles puede editar.

## 🔐 Qué Aventuras ve y gestiona cada rol

Cada usuario solo ve y gestiona **sus propias** Aventuras:

| Rol | Ve y gestiona |
|---|---|
| **Game Master** | Las Aventuras de las que es **propietario** (verlas, editarlas, publicarlas, duplicarlas, exportarlas, borrarlas, Game Board, Clasificación, estadísticas y Modo Arena), y solo **sus** Game Designers (los vinculados a su cuenta) con sus datos y Licencias. |
| **Game Designer** | Solo las Aventuras en las que su Game Master le ha **asignado como creador** con **Asignar Game Designer**. Ya no ve las demás Aventuras de su Game Master aunque trabaje para él. En sus Aventuras trabaja con las mismas herramientas de diseño y seguimiento que el Game Master (editar, Game Board, Clasificación, Modo Arena, duplicar, exportar…), con las limitaciones de [Qué NO puede hacer](#qué-no-puede-hacer-un-game-designer). |
| **Player** | El contenido, la Clasificación, las votaciones, los premios, la galería y el muro solo de las Aventuras en las que participa. Un Player no puede ver el progreso de otro ni borrarlo. |

**Para que un Game Designer trabaje en una Aventura:**

1. En el listado de Aventuras, pulsa el botón **Asignar Game Designer** (icono de flechas junto al **Creador** de la Aventura).
2. Elige el Game Designer. Desde ese momento la Aventura aparece en su listado y puede gestionarla.

Para que trabaje en varias Aventuras, asígnaselas una a una (cada Aventura tiene un creador). Tú conservas siempre el control de tus Aventuras, aunque las tengas asignadas a un Game Designer.

**Si alguien abre algo que no es suyo** (por ejemplo, con un enlace antiguo a una Aventura, Misión o Reto de otra cuenta), el Gamifier muestra el aviso **«No tienes permiso sobre esta Aventura…»** y le devuelve al listado de Aventuras. Las pantallas que no corresponden a su rol muestran «No tienes permiso para abrir esa pantalla».

![Aviso rojo No tienes permiso sobre esta Aventura sobre el listado de Aventuras del Gamifier](/img/gamifier-aviso-sin-permiso.png)

Al eliminar uno de tus Game Designers, vuelves a tu listado de Game Designers.

:::note Los Players no notan nada
Los Players siguen uniéndose a las Aventuras con su GamePIN, enlace, QR o invitación y juegan como siempre (también sin conexión). Abrir a mano la dirección de una Aventura a la que no se han unido no muestra su contenido.
:::

## Cómo se ve el Gamifier desde un Game Designer

Cuando un Game Designer inicia sesión en el Gamifier, la interfaz es similar a la del Game Master pero con elementos ausentes:

- No aparece el botón **"Nueva Aventura"** (no puede crear).
- No aparece la **tienda** ni los botones de compra.
- No aparece el botón **"Raze"** en las Aventuras.
- Solo ve las Aventuras que le han sido asignadas por su(s) GM(s).
- El menú lateral no incluye la sección de gestión de Game Designers.

:::tip 👑 Para el Game Master
El rol Game Designer es ideal para formadores que delegan el diseño de contenido a su equipo pedagógico, empresas con múltiples diseñadores instruccionales trabajando en la misma plataforma, o agencias que gestionan Aventuras para varios clientes y necesitan colaboradores con acceso limitado.
:::

## Continúa aprendiendo

- Licencias y precios del Game Designer: [Tokens y Licencias](./tokens.md).
- Clasificación y Game Board (accesibles por el GD): [Métricas](./metricas/index.md).
- Crear Aventuras (paso previo a asignar al GD): [Crear una Aventura](./aventuras/crear-aventura.md).
