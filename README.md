# Organizatones para Preguntones

Aplicación de la **Biblioteca Viva** para aprender a pensar con los 26 organizadores gráficos: Reconoce, Comprende, Construye y Elige.

- **Página de la biblioteca (por grado):** `index.html`
- **Versión por colores:** `por-colores.html`
- **Mis lecturas y modo oscuro por voz (02/12/2026):** «abre las lecturas», «mis lecturas» y «llévame a mis lecturas» abren «Mis lecturas» también en NoteKiebres; el modo claro u oscuro se cambia con o sin verbo («pon el modo oscuro», «cambia al tema claro», «activa el modo noche», «pon el fondo negro»).
- **Voz unificada (v22, 30/11/2026):** el micrófono es ahora el **motor común Voz Accesible 2.5** (`voz-accesible/voz-accesible.js` del repositorio Organizatones_para_Preguntones), el mismo de Vozcalizador, EVAU, Tandas de acomodo y El cajero. Se conservan todas las órdenes propias (piezas, flechas, colores, tablas, sesión, sorteo, letra, menú). Nuevo: «espera» / «sigue escuchando», «lee más despacio», «pícale a …», «el once»… La ventana «Órdenes de voz» lleva el nombre de esta app y solo muestra lo que aquí se puede decir. Desde la 2.5 (30/11/2026): no obedece negaciones («no borres…»), explica en vez de ejecutar las preguntas «¿cómo puedo…?», y «háblame» lee los avisos en voz alta.
- **Piezas siempre a la mano (desde la v22):** en la barra del tablero hay un botón **🧩 Piezas** (también en celular, junto a «🛠 Herramientas») que abre un panel con todas las piezas del organizador: **+** para agregar, **−** para quitar o arrastrar al tablero; abajo, «Volver a armar el organizador» con cada forma **📄 En blanco** o **Con ejemplo**. Si el tablero queda vacío (por «Vaciar» o al quitar todo), aparece al centro: **Plantilla en blanco**, **Con el ejemplo**, **Pieza por pieza** y **↶ Deshacer**. Por voz: «abre piezas», «vacía el tablero», «plantilla en blanco», «pon el ejemplo», «cierra piezas».
- **Voz y celular (desde la v21):** moverse por voz con frases naturales («baja la pantalla», «bájale tantito», «más abajo», «hasta arriba», «regresa a la página anterior»); con una pieza elegida en el tablero, «sube» y «baja» siguen moviendo la pieza. Botón **🎤 Órdenes de voz** al pie de cada pantalla con la lista completa, y «📋 Qué decir» en la franja del micrófono. En celular, el ícono de cada encabezado va al lado del título, los botones de acción llenan su renglón y las tablas anchas se leen como fichas.
- **Texto equilibrado (desde la v20):** en pantalla, los párrafos se justifican con división de palabras en español; lo que ya estaba centrado a propósito (portada, tarjetas de presentación) sigue centrado; las filas de botones, chips y filtros se centran y llenan su renglón; el menú de colores se centra (en celular también su segundo renglón) y la última tarjeta impar ocupa todo el renglón; en computadora los párrafos usan todo el ancho de la sección y la cuadrícula de grupos ya no deja columnas vacías. Ningún texto cambió y la impresión queda igual.
- **Instalar (desde la v19):** las dos versiones se instalan como aplicación en celulares y computadoras, cada una con su ícono (turquesa por grado, morado por colores), y abren sin internet. En Chrome, Edge o Samsung Internet el inicio ofrece **Instalar**, dentro de la página (con «Ahora no»), y al pie de cada página queda **📲 Instalar la app**; en iPhone/iPad ese mismo botón explica «Compartir → Agregar a pantalla de inicio». Archivos: `manifest-grado.webmanifest`, `manifest-colores.webmanifest`, `icono-*.png` (`fuente/herramientas/iconos.py`) y `sw.js` (su caché la renueva `fuente/construir.py`).
- **Familias:** en la página, botón **Familias** → elijan grado y grupo, marquen las actividades que falten e imprímanlas. También pueden entrar con el **código QR** de su grupo (`#cuaderno-4A`, por ejemplo).

En clase: horario de la biblioteca con «Ahora toca» (🗓, cada bloque con su duración real: 20, 30 o 60 min), tarjeta «Empezar con…» con el siguiente organizador del grupo, modo proyector (📽, se avanza con las flechas o con un control de presentaciones), lectura al lado del tablero y «Ver en grande», sorteo de número de lista (🎲), lectura en voz alta (🔊), banco de lecturas con buscador (`#lecturas`), planeación imprimible, juego «¿Qué organizador uso?», ruta de avance y sellos por grupo, y resumen mensual en el Evaluador.

En el organizador, cada recuadro del panel (¿Qué es?, Un ejemplo terminado, Pista para elegirlo…) se pliega y se despliega tocando su título; la aplicación recuerda cuáles se dejaron abiertos. Los apartados de «Reconoce» y las preguntas para comprobar empiezan plegados; en el celular, todos. En el celular, la barra de herramientas queda detrás del botón «🛠 Herramientas» y los momentos (1 Reconoce, 2 Comprende, 3 Construye, 4 Elige) y las etapas se resumen en una sola línea con «Cambiar ▾»; las dos se abren con un toque y se contraen solas tras 5 segundos sin tocarlas. El botón ▾ junto a los momentos oculta el panel y el tablero llena el alto disponible (se recorre deslizándolo con el dedo; «Completo» lo muestra entero).

Orden de los organizadores (escuela): todos los grados ven el mismo organizador la misma semana, en la secuencia de 1.º a 6.º. Si el organizador es del grado siguiente, se trabaja como «⇡ adelanto sencillo»; si es de más adelante, el grupo hace «↻ repaso» de uno que ya conoce de la misma familia.

Micrófono (🎤): cualquier botón, enlace, pestaña o recuadro visible se abre diciendo su nombre, con o sin verbo: «selecciona cuarto grado», «abre Familias», «ve a Clases», «toca 4.º A», «abre pregunta para comprobar», «cierra qué es». Los números se entienden en palabra o en cifra («cuarto», «4», «4.º», «4to»). Se habla con naturalidad: con «por favor» o «¿puedes…?», con verbos en cualquier forma («anótale», «bórralo», «muéstrame»), con «lo/la» para lo seleccionado y con órdenes en cadena («abre cuarto grado y luego clases»). Desde la voz se escribe en una sola frase («escribe en el tema los animales del mar»), se cambia el color, se mueve, se duplica, se resalta, se une con flechas, se agregan filas o columnas, se cambia la letra, se responden preguntas, se maneja la sesión y el sorteo, y se corrige («deshaz», «me equivoqué», «otra vez»). También se guarda («guardar», «guárdalo»), se sale al menú («salir al menú», «regresa al inicio») y se abre cualquier botón del inicio («abre primer grado», «abre el juego», «abre explorar ideas», «abre organizadores»). Di «ayuda» para ver ejemplos.

Micrófono con Voz Accesible (desde la v17): no obedece lo que la propia aplicación lee en voz alta, no repite las frases que Android entrega dos veces, entiende la puntuación dictada («coma», «punto», «abre pregunta», «punto final»), elige en listas («elige 4.º A en grupo», «elige escolar en tipo de letra»), numera los botones repetidos para decir «el dos», respeta casillas ya marcadas, se calla con «calla» y se prende o apaga con **Alt+M**. Desde la v18, la barra «Te escucho» es una franja de lado a lado con el micrófono dentro: el organizador, el panel y las páginas se acortan lo que mide la franja, así no tapa nada; los avisos se leen dentro de ella. El motor general, para usarlo en otras páginas, está en [`voz-accesible/`](voz-accesible/LEEME.md) ([prueba en vivo](https://lalitoelprofefulanito-dot.github.io/Organizatones_para_Preguntones/voz-accesible/ejemplo.html)).

La computadora de la biblioteca sube sola lo trabajado en clase a la carpeta `datos/` (el trabajo de cada grupo, sin nombres de alumnos):

- Lo que se escribe en los tableros **sí se publica**; la aplicación lo recuerda en pantalla para que no se escriban nombres ni datos personales.
- Las **fotos de las lecturas no se publican** (derechos de autor): se quedan en la computadora de la biblioteca y las familias ven un aviso.
- El nivel de la rúbrica que calcula la aplicación es un **indicador de avance**. Revisa cuatro cosas que se pueden contar: si el propósito marcado corresponde al organizador, cuántos espacios tienen texto y si hay frases demasiado largas, si faltan piezas o conexiones, y cuántas respuestas tiene la explicación. No puede leer si lo escrito es correcto: el docente confirma o ajusta el nivel.
- Si el navegador se llena, la aplicación descarga un respaldo completo **antes** de hacer espacio y avisa qué hizo.

Al pie de cada página (y en «Evaluador», apartado Respaldo) hay dos botones:

- **🗑 Borrar datos…** pregunta qué borrar, con casillas separadas: tableros (todos o solo de los grupos elegidos), bitácora e historial, lecturas (o solo sus fotos), grupos y horario, sesión en curso, preferencias, conexión con GitHub y respaldo automático. Muestra cuántos registros se irán, pide escribir BORRAR y **descarga un respaldo antes de borrar**. También se abre por voz: «borra mis datos».
- **☁ Respaldo automático** envía de lunes a viernes, dentro de las fechas del ciclo y fuera de vacaciones, una copia a Google Drive y, si se quiere, al correo. Usa un puente propio de Google Apps Script (`fuente/puente-respaldos.gs`; la ventana trae el código con la clave ya puesta y los pasos para instalarlo). La página solo puede enviar mientras está abierta: envía a la hora elegida o, si ese día no se abrió, al abrirse el siguiente día hábil. La copia no incluye el token de GitHub.

## Cómo se construye

Las tres aplicaciones (`index.html`, `por-colores.html` y NoteKiebres) salen de **un solo motor**: `fuente/motor.html`. Los cambios se hacen ahí y después se corre:

```
python3 fuente/construir.py
```

El script escribe `index.html`, `por-colores.html` y, si el repositorio NoteKiebres está en la carpeta de al lado, también `../NoteKiebres/index.html` y el nombre de la caché sin internet en `../NoteKiebres/sw.js` (cambia solo cuando cambia la aplicación). Los archivos generados lo dicen en su primera línea: no se editan a mano.

### Herramientas de revisión (`fuente/herramientas/`)

- `visual.py`: prueba visual. Captura las tres aplicaciones en escritorio y celular (rutas, sesión, proyector, horario, modo oscuro e impresión) con hora fija, y compara dos corridas píxel por píxel. Antes de publicar un cambio que no debería verse, la comparación tiene que dar 0 diferencias. Necesita Playwright y Chrome (`CHROME=/ruta/a/chrome`).
  ```
  python3 fuente/herramientas/visual.py capturar antes/ carpeta_con_las_apps/
  python3 fuente/herramientas/visual.py capturar despues/ carpeta_con_las_apps/
  python3 fuente/herramientas/visual.py comparar antes/ despues/
  ```
- `tablero.py`: auditoría del tablero. En los 26 organizadores de las tres apps arma cada forma (con ejemplo y en blanco), comprueba que toda pieza esté en la paleta, agrega y quita cada pieza con sus acciones, y revisa que con el tablero vacío se pueda volver a armar y que «🧩 Piezas» muestre todas las piezas.
- `voz.py`: prueba de órdenes de voz. Simula el micrófono y comprueba 46 frases en computadora y celular («selecciona cuarto grado», «abre Familias», «toca 4.º A», «cierra qué es», «ver más»…).
- `lenguaje.py`: prueba de lenguaje natural. Dice 33 secuencias de frases (escribir, color, mover, flechas, tablas, letra, respuestas, sesión, sorteo, deshacer, órdenes en cadena) y revisa lo que quedó guardado.
- `css_limpia.py`: quita del motor los estilos que no tienen efecto (selectores de clases que ya no existen y declaraciones que otra regla igual anula después). Siempre se comprueba con `visual.py`.

Autor: Eduardo Kantún Martínez, Promotor de Lecturas. Desarrollado con apoyo de IA (Claude), con dirección y revisión del autor. Incluye qrcode-generator (Kazuhiko Arase, licencia MIT).
