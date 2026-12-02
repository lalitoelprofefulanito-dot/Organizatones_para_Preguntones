# Organizatones para Preguntones — ficha para cualquier IA
> BORRADOR preparado por Claude el 01/12/2026. Eduardo debe corregirlo y aprobarlo.

Propósito: aprender a pensar con los 26 organizadores gráficos (Reconoce, Comprende, Construye, Elige) en la Biblioteca Viva.
Usuarios: grupos de 1.º a 6.º en clase, el Promotor de Lectura y las familias.

## Cómo está hecho
- UN SOLO MOTOR: `fuente/motor.html`. De él salen `index.html` (por grado), `por-colores.html` y la app NoteKiebres (repo aparte).
- Después de cambiar el motor: `python3 fuente/construir.py` (con NoteKiebres en la carpeta de al lado). Nunca editar a mano las páginas generadas.
- Pruebas propias en `fuente/herramientas/`: `voz.py` (92 órdenes), `lenguaje.py` (76 casos), `tablero.py`, `visual.py` (0 diferencias si el cambio no debe verse).

## Reglas de la app (no cambiar sin permiso de Eduardo)
R1. Todos los grados ven el mismo organizador la misma semana, en la secuencia de 1.º a 6.º («⇡ adelanto sencillo» / «↻ repaso»).
R2. Lo que se publica en `datos/` es el trabajo del grupo SIN nombres de alumnos; las fotos de lecturas nunca se publican.
R3. El nivel de la rúbrica es un indicador de avance que cuenta cosas verificables; no es una calificación.
R4. Si el navegador se llena, primero se descarga un respaldo completo y se avisa qué se hizo.
R5. El micrófono no obedece lo que la propia app lee en voz alta; cada app muestra solo las órdenes que funcionan en ella.
R6. Letra grande y legible, sin colores pastel ni gris claro.

## Cómo verificar un cambio
- Guardián 4D en verde (incluye: páginas idénticas a lo que sale del motor, y las pruebas de voz y lenguaje).
- Si el cambio no debe verse: `visual.py comparar` con 0 diferencias.

## Nunca
- Cambiar las pruebas de `fuente/herramientas/` o `tests/` sin la marca `[pruebas-aprobadas]`.
- Publicar nombres de alumnos, fotos de lecturas o la clave del puente de respaldos (`@@CLAVE@@` se queda como marcador).
- Cambios de más de 400 líneas del motor en un solo paso.

## Pendiente de decidir
- El motor usa su propio motor de voz («Voz Accesible 2.1»), mientras EVAU usa la versión 2.3 y la carpeta `voz-accesible/` de este repo trae la 2.3 sin usarla. Unificar sigue pendiente.

## Trabajo con varias IA
Leer esta ficha y `TRASPASO.md` antes de empezar; actualizar `TRASPASO.md` al terminar.
