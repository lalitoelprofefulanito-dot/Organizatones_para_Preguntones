# Voz Accesible 2.5.2

Con este motor puedes manejar cualquier página web con la voz, en español y hablando de forma natural. Es el **motor común** de seis aplicaciones de lalitoelprofefulanito (con colaboración de IA): **Organizatones para Preguntones**, **NoteKiebres**, **Vozcalizador**, **EVAU**, **Tandas de acomodo** y **El cajero de las operaciones básicas**.

Es un solo archivo, `voz-accesible.js`, sin dependencias externas. Usa el reconocimiento de voz del navegador (Chrome o Edge, con internet y permiso para el micrófono). **Privacidad:** el navegador manda el audio a su servicio de reconocimiento (en Chrome, a Google) para convertirlo en texto; avisa de esto a quien use tu aplicación y no pidas que dicte datos personales.

Prueba en vivo: https://lalitoelprofefulanito-dot.github.io/Organizatones_para_Preguntones/voz-accesible/ejemplo.html


## Un solo motor, seis aplicaciones (desde la 2.4)

El motor oficial es **este archivo**, `voz-accesible/voz-accesible.js`. Cada aplicación guarda una copia para funcionar sola, y **`sincronizar.py`** mantiene todas las copias iguales:

```
python3 voz-accesible/sincronizar.py            # copia el motor, reconstruye y renueva la caché de cada app
python3 voz-accesible/sincronizar.py --revisar  # solo dice qué copias están atrasadas
```

Los repositorios deben estar clonados uno junto a otro (misma carpeta). Dónde queda la copia en cada uno:

| Aplicación | Dónde vive la copia del motor | Dónde están sus órdenes propias |
|---|---|---|
| Organizatones y NoteKiebres | se inserta al construir (`fuente/construir.py`, marca `/*@@VOZ_ACCESIBLE@@*/` de `fuente/motor.html`) | `fuente/motor.html` (capa natural, `iniciarVoz()`) |
| EVAU | `src/00-voz-accesible.js` | `src/08-accesibilidad.js` y `src/05-ordenes.js` |
| Vozcalizador | entre `/*VOZ-ACCESIBLE-INICIO*/` y `/*VOZ-ACCESIBLE-FIN*/` de `index.html` y `ejemplo.html` | `iniciarVozAcc()` en las mismas páginas |
| Tandas de acomodo | entre las mismas marcas en `index.html` | bloque «Control por voz» de `index.html` |
| El cajero | `js/voz-accesible.js` | `js/voz-cajero.js` |

**Cada aplicación muestra solo sus órdenes.** El motor entiende las órdenes generales en todas, pero la ventana «Órdenes de voz» de cada app lleva su nombre (`nombreApp`), sus grupos propios (`ayudaExtra` y los `ejemplos` de sus comandos) y sus propios ejemplos en los grupos generales (`ayudaBase`); un grupo que no aplica se oculta con `null`. La prueba `pruebas/apps.py` revisa que ninguna ayuda muestre ejemplos de otra app.

**Novedad 2.5.2:** «scroll up» y «scroll arriba» ahora suben (antes bajaban, porque «scroll» contaba como abajo); también desplazan «avanza la pantalla», «siguiente pantalla» y «hasta el inicio». «Siguiente» a secas sigue tocando el botón «Siguiente».

**Novedad 2.5.1:** aviso claro de que **el micrófono necesita internet** (el navegador envía la voz a su servicio de reconocimiento; en Chrome, Google): la primera vez que se enciende en cada aparato, al principio de la ayuda y cuando no hay conexión, en cuyo caso el micrófono no se enciende y lo explica.

**Novedades 2.5 (ideas del Núcleo de Voz Universal, hechas a prueba de errores):**
- **Negaciones**: «no borres…», «no vayas a…», «no quiero que…», «ni se te ocurra…», «mejor no…» nunca se ejecutan; responde «Entendido: no lo haré».
- **Preguntas**: «¿cómo puedo…?», «¿se puede…?», «¿qué digo para…?» no ejecutan; buscan en la ayuda de la propia app el ejemplo que sirve («Para eso di: «toca guardar»»).
- **Riesgo por orden propia**: `{riesgo: 'alto'}` pide «sí, confirmar» aunque la app no lo pida. «no, no confirmo», «mejor no», «no gracias» cancelan; «sí» sin nada pendiente avisa que no hay nada que confirmar.
- **«háblame»**: lee en voz alta cada aviso (pantallas dañadas, baja visión) y se recuerda; «ya no me hables» lo quita; «¿qué dijiste?» repite el último aviso.
- **Frases trampa**: `pruebas/trampas.py` dice en las seis apps frases que parecen órdenes (negaciones, preguntas, «sí» suelto, títulos con «para», «no» o «listo») y comprueba que nada cambie.

**Novedades 2.4:** «deshaz», «me equivoqué», «control z» (opción `deshacer`); el dictado termina también con «listo» o «ya terminé» dichos solos y se cancela con «cancela» o «borra eso»; expresiones mexicanas («pícale a …», «aplástale …», «échale …», «ahorita», «porfis»); «espera» o «pausa el micrófono» deja de obedecer hasta «sigue escuchando»; «lee más despacio», «lee más rápido», «lee normal»; «restaurar» pide confirmar; botones repetidos con número dicho con letra hasta «el veinte»; íconos pegados a un nombre («🔍Explorar») ya no lo esconden; órdenes de prioridad alta (`prioridad: 'alta'`) que van antes que «sube» y «baja»; `dictar()` para dictar con puntuación hacia algo que no es un campo de texto.

**Novedad 2.3:** moverse por la pantalla con frases naturales antes que cualquier otra orden: «baja la pantalla», «bájale tantito», «más abajo», «desliza hacia arriba», «hasta abajo», «al principio», «regresa a la página anterior», «vuelve atrás». La frase solo se toma como movimiento si no nombra otra cosa («baja el volumen» no desplaza). Si la página no se desplaza, se desplaza el recuadro con más contenido. «qué decir» y «órdenes de voz» abren la lista, que empieza por cómo bajar y subir.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `voz-accesible.js` | El motor (v2.5). Es lo único que necesitas copiar a tu aplicación; también se puede pegar dentro de la página. |
| `sincronizar.py` | Copia el motor a las seis aplicaciones y renueva su caché. |
| `ejemplo.html` | Página para probar dictado con puntuación, listas, botones repetidos, casillas y confirmación segura. |
| `acciones.schema.json` | Esquema JSON de las acciones que una IA puede enviar a `VozAccesible.ejecutar()`. |
| `pruebas/` | Pruebas automáticas (Playwright + Chrome): `audita.py` (13 fallas que tenía la 2.0), `regresion.py` (24 funciones), `novedades24.py` (23 comprobaciones de la 2.4), `novedades25.py` (28 de la 2.5 y 2.5.1), `trampas.py` (69 frases que no deben hacer nada en las seis apps), `apps.py` (las seis aplicaciones: órdenes propias y ayuda sin ejemplos ajenos) y `visual.py` (la franja no tapa la página). |
| `LEEME.md` | Esta guía. |

## Integrarlo en 2 pasos

```html
<script src="voz-accesible.js"></script>
<script>
  VozAccesible.iniciar();   // aparece el micrófono abajo a la derecha
</script>
```

También puedes encender y apagar el micrófono con **Alt+M**.

## Lo que entiende sin configurar nada

| Grupo | Ejemplos |
|---|---|
| Tocar botones, enlaces, pestañas y casillas | «toca guardar», «abre Ajustes», «marca acepto» (si ya está marcada, no la desmarca), «abre detalles» |
| Elegir en listas desplegables | «elige México en país», «selecciona segunda en estado» |
| Botones repetidos | Si hay varios «Editar», muestra `[1]`, `[2]` y basta decir «el dos» |
| Escribir en un campo | «escribe Ana López en nombre», «pon 25 en edad», «borra el campo correo» |
| Dictado largo | «escribe en comentarios»: se ve en el campo mientras hablas; «coma», «punto», «dos puntos», «abre pregunta», «nueva línea», «borra la última palabra»; termina con «terminar dictado», «listo ya» o «punto final» |
| Desplazar la pantalla | «baja la pantalla», «sube un poco», «hasta abajo», «hasta arriba» |
| Moverse | «regresa» (usa el botón Volver de la página si lo hay), «ve al inicio» (de la aplicación, no del sitio), «recarga» (pide confirmar) |
| Ventanas y confirmaciones | «entendido», «cerrar», «aceptar», «sí, confirmar», «cancelar» |
| Leer en voz alta | «lee la pantalla», «lee esto», «calla», «lee más despacio», «lee más rápido», «lee normal» |
| Corregir | «deshaz», «me equivoqué», «control z» (si la app da la opción `deshacer`), «otra vez» |
| Preguntar o negar | «¿cómo puedo …?», «¿se puede …?», «no lo hagas», «no borres …» |
| Respuestas en voz | «háblame», «¿qué dijiste?», «ya no me hables» |
| Control | «ayuda», «espera» / «sigue escuchando», «apaga el micrófono» |

## Qué cambió en la 2.2 (29/11/2026)

La barra «Te escucho» ya no flota encima de la página. Con el micrófono encendido es una **franja de lado a lado** (abajo, o arriba si el micrófono está arriba) y el micrófono queda dentro de ella. La página se recorre exactamente lo que mide la franja, así ningún texto ni botón queda tapado. Los avisos («Toqué: Guardar») se leen dentro de la franja en lugar de flotar. Con el micrófono apagado solo flota el ícono.

Si tu aplicación tiene **alto fijo** (por ejemplo `height:100%` con pestañas abajo), usa `reservar: false` y acorta tu contenedor con las variables CSS que publica el motor:

```css
html.va-franja .app { height: calc(100% - var(--va-arriba,0px) - var(--va-abajo,0px)); margin-top: var(--va-arriba,0px); }
.mi-boton-flotante { bottom: calc(1rem + var(--va-abajo,0px)); }
```

## Qué cambió de la 2.0 a la 2.1 (auditoría del 28/11/2026)

| Falla en 2.0 | Arreglo en 2.1 |
|---|---|
| Al leer en voz alta, el micrófono oía a la página y obedecía lo que ella decía | No obedece mientras la página habla ni un momento después |
| Android entregaba la misma frase dos veces («Ana Ana») | Se descarta la repetida y se toma solo lo nuevo de una frase acumulada |
| «marca acepto» dicho dos veces la desmarcaba | «marca» y «desmarca» respetan cómo está la casilla |
| «cancelar» en una ventana tocaba «Exportar» (tiene una x); «aceptar» tocaba «Cerrar sesión» (tiene «si») | Se buscan palabras completas, primero el nombre exacto, y lo peligroso pide confirmar |
| Las listas se nombraban con todas sus opciones; la etiqueta y su control contaban como dos botones; «elige España en país» fallaba | Las listas y casillas se nombran por su etiqueta; etiqueta + control, tarjeta + botón y dos enlaces al mismo lugar son un solo objetivo |
| «el dos» no funcionaba con números en palabra | Entiende «el uno», «el dos»… y «el 2» |
| La puntuación solo funcionaba si «coma» era una frase sola; «punto final» no ponía punto; un parcial dejaba el dictado abierto para siempre | Puntuación dentro de la frase, mayúsculas después del punto, «punto final» y cierre por silencio siempre |
| Un «sí» tardío tocaba un botón que ya no existía | La confirmación caduca a los 15 s y revisa que el botón siga ahí |
| `navegar` aceptaba `javascript:` y otros sitios | Solo direcciones http(s) del mismo sitio |
| «ve al inicio» llevaba a la raíz del dominio (en GitHub Pages, fuera de la aplicación) | Lleva a la carpeta de la aplicación |
| Sin micrófono conectado, se reiniciaba sin fin | Avisa y se apaga |
| El comentario `</script>` impedía pegar el motor dentro de una página | Se puede pegar en línea |

## Opciones

```js
VozAccesible.iniciar({
  idioma: 'es-MX',
  boton: true,
  posicion: 'abajo-derecha',    // abajo-izquierda, arriba-derecha, arriba-izquierda (pantallas dañadas, otros botones)
  tamano: 'normal',             // 'grande' para pantallas dañadas o motricidad fina
  color: '#12A3A8', colorActivo: '#C62828',
  inicio: null,                 // por omisión, la carpeta de la aplicación
  reservar: true,               // la página se recorre la altura de la franja; false si tu app usa --va-arriba / --va-abajo
  umbral: 0.5,
  excluir: '[data-voz-ignorar]',
  zona: () => document.querySelector('main'),
  leerRespuestas: false,
  tiempoDictado: 8500,
  retardoReinicio: 220,
  confirmarPeligrosos: true,
  patronPeligroso: /(eliminar|borrar|vaciar|reemplazar todo|pagar)/,
  sinConfirmar: '.mi-dialogo [data-ok]',  // botones que ya son la confirmación de tu aplicación
  mascara: t => t.replace(/\d/g, '•'),    // lo que se muestra en pantalla (para claves dichas en voz alta)
  recordar: 'mi-app-voz',       // recuerda si quedó encendido y lo vuelve a encender al abrir
  alCambiar: encendido => {},
  comandos: [], ayudaExtra: [],
  nombreApp: 'Mi app',          // título de la ayuda: «Órdenes de voz de Mi app»
  ayudaBase: { 'Escribir': ['escribe Matutino en turno'], 'Moverte': null }, // ejemplos propios en los grupos generales; null oculta el grupo
  notaAyuda: 'Aviso propio al pie de la ayuda.',
  deshacer: () => miApp.deshacer(),  // «deshaz», «me equivoqué»; devuelve false si no había nada que deshacer
  velocidad: 1,                 // lectura en voz alta (0.6 a 1.6)
  ia: null, alOir: texto => {}, alNoEntender: texto => {}
});
```

## API

| Función | Qué hace |
|---|---|
| `iniciar(opciones)` | Crea el micrófono y prepara todo (una sola vez; volver a llamarla solo cambia opciones). |
| `encender()`, `apagar()`, `alternar()` | Prende o apaga el micrófono. |
| `pausar()`, `reanudar()` | Cede el micrófono a otro dictado de tu aplicación y lo retoma, sin olvidar que estaba encendido. |
| `configurar(opciones)` | Cambia opciones en caliente (por ejemplo `posicion` o `tamano`). |
| `oir(texto)` | Procesa un texto como si se hubiera dicho. |
| `ejecutar(accion)` | Acción estructurada: `{accion:'clic', objetivo:'Editar', indice:2}`, `{accion:'seleccionar', objetivo:'País', texto:'México'}`. |
| `describirPantalla()` | Controles y campos visibles (contexto para una IA). |
| `agregarComando({nombre, patron, hacer, ejemplos, prioridad, riesgo})` | Agrega una orden propia; se revisa antes que las generales. Con `prioridad: 'alta'` se revisa incluso antes que «sube» y «baja». Si `hacer` devuelve `false`, el motor sigue buscando. Con `riesgo: 'alto'` pide «sí, confirmar» antes. |
| `dictar({nombre, alCambiar, alTerminar})` | Dicta con puntuación hacia algo que no es un campo (por ejemplo, una pieza de un tablero). |
| `dictarCampo(campo, nombre)` | Abre el dictado en un campo de texto. |
| `esperar()`, `seguir()` | Lo mismo que decir «espera» y «sigue escuchando». |
| `ayuda()`, `aviso(texto)`, `decir(texto)` | Ventana de ayuda, aviso breve y lectura en voz alta. |
| `encendido`, `pausado`, `disponible`, `dictando`, `enEspera`, `version` | Estado. |

Si tu aplicación reescribe la página entera (`document.body.innerHTML = …`), el micrófono y su barra vuelven a aparecer solos.
