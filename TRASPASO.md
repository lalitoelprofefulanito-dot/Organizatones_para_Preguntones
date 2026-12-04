# TRASPASO · en qué se quedó el trabajo (máximo 40 líneas)
> Lo actualiza la IA al terminar cada sesión. La siguiente IA lo lee junto con AGENTS.md antes de empezar.

- Fecha y quién trabajó: 04/12/2026 (2.ª parte) · Claude
- Qué se pidió: completar la v17 de la #2. La #7 dejó fuera su segunda parte, el desplazamiento de la pantalla por voz, porque se dio por cubierto con Voz Accesible, y no lo estaba.
- Qué se cambió:
  · voz-accesible.js → 2.5.2: «scroll up/arriba» suben (antes bajaban); «avanza la pantalla», «siguiente pantalla» y «hasta el inicio» desplazan. «Siguiente» a secas sigue tocando el botón.
  · fuente/motor.html: el tablero ya no se reajusta (ni regresa arriba) cuando solo cambia el alto (franja «Te escucho», teclado) si la persona lo amplió o acercó (S.amp / S.zman). Antes, cualquier desplazamiento del tablero se perdía al hablar.
  · AGENTS.md y voz-accesible/LEEME.md: versión 2.5.2.
- Pendiente:
  · Sincronizar Voz Accesible 2.5.2 a EVAU, Tandas, Vozcalizador, El cajero y NoteKiebres con voz-accesible/sincronizar.py (esta sesión solo tenía permiso en este repositorio).
  · NoteKiebres: recompilar su index.html con este motor y publicarlo en su repositorio.
  · Ya fallaba antes: «toca registrar horario» (voz 90/92); modo proyector descuadrado y barra de selección encimada en celular; voz-accesible/pruebas/regresion.py se cae igual con el motor 2.5.1.
- Qué NO tocar: las páginas generadas a mano; tests/ y fuente/herramientas/ (no se modificaron).
- Pruebas: 93/93 frases de desplazamiento de la v17 (página, tablero ampliado y ventana, en celular) · voz 90/92 (igual que main) · lenguaje 76/76 · tablero 26/26 · 28/28 órdenes de la #7 · Voz Accesible: auditoría 13/13, novedades 2.4 23/23, 2.5 28/28, frases trampa de Organizatones y NoteKiebres 26/26 · visual 0 diferencias.
- Sesión anterior (misma fecha): la #7 integró la parte de celular y «guarda» por voz de la #2; la #2 se cerró sin fusionar.
