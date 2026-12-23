---
sidebar_position: 3
title: 📢 Publicar una Aventura
description: Cómo publicar una Aventura en AdventuriQ para que los Players puedan jugarla — ciclo de vida Borrador → Publicada, checklist previo, qué ocurre al publicar y cómo despublicar.
keywords: [aventura, publicar, published, draft, estado, licencia, caducidad, gamepin, gamifier, adventuriq]
---

# 📢 Publicar una Aventura

:::info 👑 Quién puede hacer esto
Solo el **Game Master** puede cambiar el estado de una Aventura entre **Borrador** y **Publicada**.
:::
<!-- REVISAR: confirmar si un Game Designer asignado también ve el campo Estado (FSD 2026-10-30 cambiar-estado-aventura-desde-listado) -->

Publicar una Aventura es el paso que la hace accesible a los Players. Hasta ese momento, la Aventura permanece en **Borrador** y solo es visible para el Game Master y los Game Designers asignados. El ciclo habitual es:

1. **Crear** la Aventura (ver [Crear una Aventura](crear-aventura.md)).
2. **Configurar** su contenido: Misiones, Retos, recompensas, mapas, etc.
3. **Publicar** cuando todo esté listo — es el paso que tratamos en esta página.

## ✅ Antes de publicar — Checklist

Antes de cambiar el estado a **Publicada**, asegúrate de haber completado estos puntos:

| Elemento | Dónde se configura | Por qué es importante |
|---|---|---|
| **Fechas (Empieza / Acaba)** | Editor de Aventura → Configuración general | Delimitan la ventana de juego. Los Players solo podrán acceder dentro de este intervalo. |
| **Al menos una Misión con Retos** | Editor de Aventura → Misiones | Sin Misiones ni Retos, los Players entrarán a una Aventura vacía. |
| **Título y descripción** | Editor de Aventura → Contenido | Es lo primero que ven los Players al acceder. |
| **Imagen de portada** | Editor de Aventura → Imágenes | Aparece en la pantalla de inicio de la Aventura en la Webapp. |
| **Tokens suficientes** | Panel de resumen / [Tienda de Tokens](/tokens) | Cada Player nuevo consume 1 Token al iniciar la Aventura. Sin Tokens no puedes publicar ni entran Players nuevos. No hacen falta con la [Licencia Gratis](../licencia-gratis.md) ni con un Plan Luna o Mundo. |
| **GamePIN compartido** | Editor de Aventura → Acceso a la Aventura | Los Players necesitan el GamePIN (o el enlace directo / QR) para unirse. |

:::tip Que lo revise el Gamifier por ti
Pulsa **[Comprobar Aventura](comprobar-aventura.md)** en la ficha: repasa todas las Misiones, los Retos, los idiomas y las imágenes, y te lleva a arreglar lo que falte. Lo que se queda sin hacer no impide publicar: solo lo impiden la Licencia, los Tokens y el espacio (ver [¿Por qué no se ha podido publicar?](#-por-qué-no-se-ha-podido-publicar)).
:::

:::tip Prueba antes de publicar
Mientras la Aventura está en Borrador, puedes jugarla con tu cuenta, si eres su Game Master o su Game Designer, sin consumir Tokens: pulsa **«Probar como Player»** en la tarjeta [Siguientes pasos](constructor-de-aventuras.md#siguientes-pasos). Si la App no tiene tu sesión abierta, te lleva a la pantalla de acceso para que [entres con tu cuenta](jugar-sin-registro.md#probar-en-borrador). Aprovecha para recorrer toda la experiencia y verificar que los Retos, mapas y recompensas funcionan como esperas.
:::

## 🚀 Cómo publicar una Aventura

Puedes cambiar el estado de una Aventura desde **dos sitios**: directamente en el **listado de Aventuras** o desde el **editor** de la Aventura. En los dos casos el cambio **se guarda al momento**, sin pulsar «Guardar aventura», y una ventana te confirma el resultado. Si es la primera vez o queda algo por revisar, antes verás una [ventana de confirmación](#confirmacion).

### Desde el listado de Aventuras

1. En el menú lateral del Gamifier, entra en **Aventuras**.
2. Localiza la Aventura. A la derecha de su fila, junto al número de Players, verás un desplegable con el estado actual (en verde si está publicada).
3. Elige **Publicada**. Mientras se guarda aparece un pequeño indicador de carga junto al desplegable.

![Fila del listado de Aventuras con el desplegable de la columna Estado](/img/gamifier-listado-estado-desplegable.png)

4. Si la Aventura cumple las condiciones, aparece la ventana **«Estado actualizado»**: *La Aventura «[título]» está ahora en estado PUBLICADA.* Pulsa **OK**.

![Ventana Estado actualizado sobre el listado de Aventuras tras publicar una Aventura](/img/gamifier-listado-estado-publicada-ok.png)

Si no las cumple, aparece la ventana **«No se ha podido publicar la Aventura»** con los motivos y el desplegable vuelve a **Borrador** (ver [¿Por qué no se ha podido publicar?](#-por-qué-no-se-ha-podido-publicar)).

### Desde el editor de la Aventura

1. Entra en **Aventuras** y haz clic en la Aventura para abrir el editor.
2. Localiza el campo **Estado** (justo debajo de las fechas) y elige **Publicada**.

![Editor de la Aventura con el campo Estado en Borrador — la Aventura aún no es visible para los Players](/img/gamifier-estado-draft.png)

3. **No hace falta pulsar «Guardar aventura»**: la Aventura se guarda sola en ese momento y aparece la ventana **«Estado actualizado»**: *La Aventura está ahora en estado PUBLICADA. También se han guardado el resto de cambios del formulario.*

![Ventana Estado actualizado en el editor de la Aventura, indicando que también se han guardado el resto de cambios del formulario](/img/gamifier-editor-estado-autoguardado.png)

:::warning Al cambiar el estado se guarda todo el formulario
El guardado automático guarda **la Aventura entera**: si tenías otros cambios a medio hacer en el editor (fechas, textos…), también quedan guardados. Y si la publicación se bloquea, el estado vuelve a **Borrador**, pero **el resto de cambios sí se han guardado**.
:::

:::tip Publicarla al pagar
Si compras la licencia [desde la ficha de la Aventura](../tokens.md#renovar), puede publicarse sola en cuanto se confirma el pago.
:::

### La confirmación antes de publicar {#confirmacion}

Antes de publicar, el Gamifier revisa la Aventura. Si la Licencia todavía no ha empezado a contar o hay algo pendiente, te lo enseña y te pide confirmación:

![Ventana ¿Publicar la Aventura?: aviso de que empieza a contar la Licencia, una Misión sin Retos y cuántas cosas quedan por revisar](/img/gamifier-publicar-confirmacion-avisos.png)

- **La Licencia**: la primera vez, te recuerda que empieza a contar y durante cuántos días. No se puede deshacer. Si la licencia va a caducar **antes de la fecha «Acaba»**, también te avisa: ese día la Aventura dejará de estar publicada.
- **Antes de publicar, revisa esto**: Misiones sin Retos, Retos con el texto de ejemplo, Retos que no están en ninguna Misión o fechas ya pasadas.
- **«Quedan N cosas por revisar. Comprobar Aventura →»**: te lleva a [Comprobar Aventura](comprobar-aventura.md) sin publicar.

Pulsa **Publicar** para seguir adelante o **Cancelar** para dejarla como estaba. Los avisos son una ayuda: puedes publicar igualmente.

:::caution Si no hay nada que avisar, se publica directamente
Cuando la Licencia ya está en marcha y no queda nada pendiente, la Aventura se publica en cuanto cambias el estado, y los Players pueden verla de inmediato si las fechas lo permiten.
:::

## ❓ ¿Por qué no se ha podido publicar?

Para pasar de **Borrador** a **Publicada**, la Aventura tiene que cumplir estas condiciones. Si falla alguna, la ventana **«No se ha podido publicar la Aventura»** te muestra **todas** las que no se cumplen (no solo la primera) y la Aventura se queda en Borrador:

| Condición | Mensaje si no se cumple | Cómo solucionarlo |
|---|---|---|
| Tener una Licencia asignada | «No tiene ninguna Licencia asignada.» | Asigna una Licencia en el apartado **Licencia de Aventura** del editor. |
| Que la Licencia no haya caducado | «Su Licencia ha caducado.» | [Renueva la Licencia](../tokens.md#renovar) desde la ficha de la Aventura. |
| Que su propietario tenga Tokens disponibles (no aplica con Plan Luna, Plan Mundo ni Licencia Gratis) | «Su propietario no tiene Tokens disponibles.» | [Compra Tokens](../tokens.md#comprar). |
| No ocupar más espacio del que permite su Licencia | «Ocupa más espacio del que permite su Licencia.» | Borra archivos que no uses desde la [Biblioteca de Medios](../gamifier/biblioteca-de-medios.md) o amplía el espacio con un [Booster](configuracion.md#-ampliar-el-espacio-con-boosters). |
| No estar aparcada con un Parking | «Está aparcada con un Parking: asígnale una licencia de Aventura para poder publicarla.» | Asigna una Licencia de Aventura (ver [Licencia Parking](../tokens.md#-licencia-parking-aparcar-una-aventura)). |

![Ventana No se ha podido publicar la Aventura con el motivo Su Licencia ha caducado](/img/gamifier-listado-estado-publicacion-bloqueada.png)

:::note Licencias recién asignadas
Una Aventura con una Licencia recién asignada, que todavía no había empezado a contar, a veces no se dejaba publicar como si la Licencia estuviera caducada. Ya está corregido: se publica sin problemas y el periodo de la Licencia empieza a contar en ese momento.
:::

## 📌 Qué ocurre al publicar

Cuando cambias el estado a **Publicada**, se producen varios efectos:

### La caducidad de la licencia arranca

Al publicar por primera vez, la licencia asignada a la Aventura comienza su periodo de validez. Si la Aventura **ya está publicada** cuando le aplicas la licencia, empieza a contar en ese momento; al renovar, se suman los días que te quedaban. Puedes ver la fecha de caducidad en el apartado **Licencia de Aventura** del editor, donde aparece el campo **Caduca en** con la fecha exacta de expiración.

| Tipo de licencia | Duración desde la publicación |
|---|---|
| Plan Creador, 1 año | 12 meses |
| Plan Creador, 1 mes | 31 días |
| [Licencia Gratis](../licencia-gratis.md) | 10 días |
| Plan anterior, anual | 12 meses |
| Plan anterior, mensual | 31 días |

Consulta los detalles y precios en [Tokens y Licencias](/tokens).

:::danger La caducidad es irreversible
Una vez que publicas la Aventura, el contador de la licencia comienza y **no se detiene**. Aunque vuelvas a poner la Aventura en Borrador, la fecha de caducidad sigue corriendo. Planifica bien el momento de la primera publicación.
:::

### El GamePIN se activa

El GamePIN de 9 dígitos (generado al crear la Aventura) pasa a estar operativo. Los Players pueden introducirlo en la Webapp, escanear el código QR o usar el enlace directo para unirse a la Aventura.

### Los Players pueden acceder (dentro de la ventana de fechas)

Si la fecha actual está dentro del intervalo configurado en **Empieza** y **Acaba**, los Players podrán acceder de inmediato. Si la fecha de inicio aún no ha llegado, la Aventura aparecerá como publicada pero los Players no podrán jugar hasta que se alcance esa fecha.

### Se consumen Tokens

Cada Player que pulse **Adelante** en la pantalla de inicio de la Aventura consumirá **1 Token** de tu saldo, también si entra por código de acceso, QR o Token de acceso único. Asegúrate de tener suficientes Tokens antes de compartir el GamePIN. Si tu Aventura está cubierta por un **Plan Luna o Plan Mundo**, o tiene la **Licencia Gratis**, no consume Tokens y el bloqueo por falta de Tokens no te afecta.

Si se te acaban con la Aventura publicada, quien ya jugaba continúa y los Players nuevos esperan a que compres más. Tienes 7 días antes de que se despublique (ver [¿Qué pasa si me quedo sin Tokens?](../tokens.md#sin-tokens)).

### Si después supera su espacio

Las fotos y los vídeos de los Players también ocupan. Si la Aventura supera el espacio de su Licencia, **sigue publicada 3 días** para que lo soluciones (ver [Al llegar al límite de espacio](configuracion.md#limite-de-espacio)).

## 🔄 Despublicar una Aventura (volver a Borrador)

Puedes devolver una Aventura publicada al estado **Borrador** en cualquier momento, desde el **listado de Aventuras** (desplegable de estado de su fila → **Borrador**) o desde el **editor** (campo **Estado** → **Borrador**). Volver a Borrador no tiene condiciones y, como al publicar, se guarda al momento y aparece la ventana «Estado actualizado». Al volver a Borrador:

- Los **Players que ya se unieron** conservan su progreso, pero no podrán continuar jugando hasta que vuelvas a publicar.
- Los **nuevos Players** no podrán unirse con el GamePIN.
- Solo el Game Master y los Game Designers asignados podrán acceder a la Aventura.
- Los Players que estén jugando en ese momento **no reciben ningún aviso** — simplemente dejarán de poder avanzar.

:::tip ¿Cuándo despublicar?
Volver a Borrador es útil si detectas un error en los Retos o necesitas hacer ajustes sin que los Players se vean afectados.
:::

:::warning La caducidad no se pausa
Recuerda que al volver a Borrador la caducidad de la licencia **sigue corriendo**. No uses Borrador como forma de "pausar" la Aventura a largo plazo.
:::

## 📅 Fechas y ventana de juego

Las fechas **Empieza** y **Acaba** trabajan junto con el estado para determinar cuándo es jugable una Aventura:

| Estado | Dentro de fechas | Fuera de fechas |
|---|---|---|
| **Publicada** | ✅ Los Players pueden jugar | ❌ Los Players no pueden acceder |
| **Borrador** | ❌ Solo Game Master y Game Designers | ❌ Solo Game Master y Game Designers |

Para que un Player pueda jugar, se deben cumplir **ambas condiciones**: que la Aventura esté Publicada **y** que la fecha actual esté dentro del intervalo Empieza–Acaba.

Si un Player accede fuera de la ventana de fechas, verá un mensaje según el caso:

- **Antes de la fecha de inicio** → el Player ve el mensaje **"Próximamente"**.
- **Después de la fecha de fin** → el Player ve el mensaje **"Finalizada"**.

:::tip
Las fechas se pueden modificar en cualquier momento desde el editor, tanto en Borrador como Publicada. Si necesitas ampliar el periodo de juego, simplemente ajusta la fecha de **Acaba**.
:::

## 🔜 Siguientes pasos

Con la Aventura publicada, ya puedes:

1. **Compartir el GamePIN** con tus Players — envíales el código, el enlace directo o el QR desde la sección de acceso a la Aventura en el editor.
2. **Monitorizar la participación** en tiempo real desde los indicadores del editor y la Clasificación.
3. **Consultar el Game Board** para analizar los resultados por Reto.
