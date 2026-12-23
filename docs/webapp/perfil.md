---
sidebar_position: 1
title: 👤 Perfil del Player
description: Perfil del Player en la Webapp de AdventuriQ — edición de datos personales, historial de Aventuras con estadísticas, todos sus Objetos Digitales, código QR personal, preferencias de idioma e información de versión.
keywords: [perfil, player, cuenta, avatar, mis-aventuras, mis-objetos, regalar, qr, preferencias, webapp, adventuriq]
---

# 👤 Perfil del Player

El **Perfil** es el espacio personal del Player dentro de la Webapp. Desde aquí puedes editar tus datos (nombre, nickname, email, contraseña y avatar), consultar todas las Aventuras en las que participas con sus estadísticas, ver todos tus Objetos Digitales, mostrar tu código QR personal, configurar el idioma de las Aventuras y apagar los sonidos.

:::info 🎮 Vista del Player
Esta página describe la vista del Player en la Webapp. El Game Master no interviene en la configuración del perfil — cada Player gestiona el suyo de forma autónoma.
:::

## Acceder al Perfil

Para abrir tu perfil, pulsa tu **avatar** en la esquina superior derecha de la Webapp o entra desde el **menú lateral**. El perfil se organiza en seis pestañas: Cuenta, Mis Aventuras, Mis Objetos, QR, Preferencias y Acerca de.

## Pestaña Cuenta

La pestaña Cuenta muestra tus datos personales con un campo editable por fila:

| Campo | Editable | Notas |
|---|---|---|
| **Avatar** | Sí | Toca el badge naranja de la cámara sobre la foto para cambiar la imagen. |
| **Nombre** | Sí | Tu nombre real. |
| **Nickname** | Sí | Nombre visible para otros Players en la Clasificación. Permite espacios (mín. 3 caracteres). |
| **Email** | Sí | Correo asociado a tu cuenta. |
| **Contraseña** | Sí | Se edita mediante un diálogo con 3 campos: actual, nueva y repetir nueva. |

### Editar un campo

1. Pulsa el **icono del lápiz** naranja a la derecha del campo que quieres cambiar.
2. Escribe el nuevo valor en el diálogo que aparece.
3. Pulsa **Guardar**.
4. Si el email o nickname ya están en uso por otro Player, aparece un mensaje de error y el cambio no se guarda.
5. Tras guardar con éxito, aparece un aviso verde "Actualizado correctamente".

### Cambiar la contraseña

1. Pulsa el lápiz en la fila **Contraseña**.
2. Rellena los 3 campos: contraseña actual, nueva contraseña, repetir nueva contraseña. Cada campo tiene un icono de "ojo" para mostrar/ocultar el texto.
3. Pulsa **Guardar**.
4. Si la contraseña actual es incorrecta o las nuevas no coinciden (mínimo 6 caracteres), aparece un error.

¿No recuerdas la actual? Mira [Recuperar la contraseña](../recuperar-la-contrasena.md).

### Cambiar el avatar

1. Toca el **badge naranja de la cámara** (esquina inferior derecha de tu foto circular en el hero banner del perfil).
2. Selecciona una imagen de tu dispositivo.
3. Mientras sube, aparece un indicador de progreso.
4. Al terminar, la nueva imagen se muestra inmediatamente.

La imagen puede ser **JPG, PNG o GIF de hasta 8 MB** y se **recorta en cuadrado** (centrada) automáticamente. Si no puedes cambiar la foto, recarga la Webapp: puede que tengas abierta una versión antigua.

## Pestaña Mis Aventuras

Muestra todas las Aventuras en las que estás apuntado, en un grid de tarjetas con la imagen de cada Aventura como fondo. Cada tarjeta incluye un badge de estado:

| Badge | Significado |
|---|---|
| **Finalizada** (dorado, icono trofeo) | Has completado la Aventura según sus condiciones de finalización. |
| **En curso** (naranja, icono play) | La Aventura está activa y has empezado a jugar. |
| **No jugada** (blanco, icono "nuevo") | Te has apuntado pero aún no has completado ningún Reto. |

### Resumen de una Aventura

Al pulsar sobre una tarjeta se abre una pantalla de resumen con:

- **Hero banner** con la imagen de cabecera de la Aventura y el badge de estado.
- **Cuatro tarjetas de estadísticas**: Misiones finalizadas, Retos completados, Puntos obtenidos y Posición en el ranking (cada una muestra tu valor y el total entre paréntesis).
- **Botón "Objetos conseguidos"** que abre el baúl de esa Aventura con todos los Objetos Digitales que has obtenido. Desde ahí puedes abrir el detalle de cada objeto.

El botón **atrás** (flecha en círculo naranja) del hero banner te devuelve al punto exacto desde donde entraste al perfil.

## Pestaña Mis Objetos

Reúne tus **Objetos Digitales de todas tus Aventuras**, agrupados por Aventura. Cada Objeto muestra su imagen y su nombre y, si te lo regaló otro Player, su nombre junto al icono de regalo.

Al pulsar un Objeto se abre su ficha. Si la Aventura lo permite, desde ahí puedes **regalarlo** a otro Player de esa misma Aventura; en las Aventuras que no lo permiten verás «En esta Aventura no se pueden regalar Objetos». Todo el detalle en [Regalar Objetos Digitales](../aventuras/regalar-objetos-digitales.md).

![Pestaña Mis Objetos del perfil: los Objetos agrupados por Aventura, uno recibido como regalo de otro Player y otra Aventura con el aviso En esta Aventura no se pueden regalar Objetos](/img/webapp-perfil-mis-objetos.png)

## Pestaña QR

Muestra tu **código QR personal**, un identificador único y aleatorio representado como un QR grande y de alto contraste. Sirve para que otro Player te **regale un Objeto Digital** escaneándolo (si la Aventura lo permite): abre esta pestaña y enséñaselo.

El QR **no es una credencial** — contiene un identificador aleatorio sin información sensible. Es seguro mostrarlo en pantalla o dejar que otro Player lo escanee.

:::note
El código QR se genera automáticamente con tu cuenta. Si tu cuenta es anterior a esta funcionalidad, se genera la primera vez que entras en la pestaña QR.
:::

## Pestaña Preferencias

![Pestaña Preferencias del Perfil: Idioma de Aventuras y el interruptor Sonidos](/img/webapp-perfil-preferencias-sonidos.png)

### Idioma de Aventuras

Permite elegir el **idioma de las Aventuras** entre los disponibles. La selección se guarda en tu cuenta, así que el idioma que elijas **te acompaña en cualquier dispositivo**: si entras con la misma cuenta desde otro móvil, otro ordenador u otro navegador, las Aventuras aparecen directamente en ese idioma, sin tocar nada.

- Si una Aventura no está traducida al idioma que has elegido, la verás entera en el **idioma por defecto** de esa Aventura. Es el comportamiento correcto, no un error.
- Los premios del Baúl conservan el idioma en el que los ganaste.
- Al **cerrar sesión**, el idioma se olvida en ese dispositivo (para que el siguiente Player que use ese navegador no herede el tuyo). Al volver a iniciar sesión, se recupera el de tu cuenta.
- Si juegas **sin registro**, se usa el idioma con el que entraste.

:::tip Game Master y Game Designer
Si tienes cuenta en el Gamifier, esta misma preferencia se elige también desde tu [perfil de usuario del Gamifier](../gamifier/perfil-de-usuario.md#idioma-preferido).
:::

:::note El idioma cambia también la app
Esta opción cambia el **contenido** (títulos, descripciones, Misiones, Retos y premios) y, en el mismo momento, los textos propios de la app (botones, menús, mensajes), siempre que la app esté traducida a ese idioma. Si no lo está, la app sigue en el idioma de tu navegador o dispositivo.
:::

Los idiomas de la interfaz de la Webapp son: Español, Inglés, Català y Francés. Si el idioma de tu dispositivo no coincide con ninguno de estos, se usa Inglés por defecto.

### Sonidos

El interruptor **Sonidos** activa o apaga los efectos al acertar, al fallar y al recibir Objetos Digitales. Vienen activados y la elección se guarda **en ese dispositivo**: en otro móvil volverán a estar activados. La Ruleta de la Fortuna tiene su propio sonido. Más detalles en [Jugar y moverse por la Aventura](./jugar-y-moverse-por-la-aventura.md#-sonidos).

## Pestaña Acerca de

Muestra la **versión y número de build** de la Webapp y una nota informativa sobre los idiomas disponibles en la interfaz.

## Navegación del Perfil

El botón atrás del hero banner siempre te devuelve al lugar exacto desde donde entraste al perfil (menú lateral, listado de Aventuras, una pantalla de juego, etc.). Si entras directamente por un enlace, te lleva por defecto al listado de Aventuras.

## Continúa aprendiendo

- Cómo funciona la Clasificación y tu posición: [Clasificación](../metricas/clasificacion.md).
- Qué son los Objetos Digitales: [Objetos Digitales](../aventuras/objetos-digitales.md).
- Regalar Objetos a otros Players: [Regalar Objetos Digitales](../aventuras/regalar-objetos-digitales.md).
- Instalar la app para jugar a pantalla completa: [Instalar la App](../instalar-la-app.md).
