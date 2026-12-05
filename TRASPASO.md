# TRASPASO · en qué se quedó el trabajo (máximo 40 líneas)
> Lo actualiza la IA al terminar cada sesión. La siguiente IA lo lee junto con AGENTS.md antes de empezar.

- Fecha y quién trabajó: 04/12/2026 · Claude
- Qué se pidió: resolver la solicitud #2 («v17» paralela, de la rama claude/project-thread-nlama8). Esa rama salió antes de la v16 y chocaba con v17–v22; se integró a mano lo que seguía faltando, sobre la main actual, en vez de fusionarla.
- Qué se cambió (fuente/motor.html; páginas recompiladas con construir.py):
  · Celular: el organizador se ve completo (fitZoom se ajusta a lo dibujado); «Ampliar» ↔ «Completo» alterna con llenar el alto (S.amp). «ver todo» por voz vuelve a la vista completa. Imprimir sigue usando la hoja entera (S.todo).
  · Celular: barras mínimas. Herramientas flotan arriba («🛠 ▸» + 🧩 Piezas); con el panel oculto, los momentos quedan como un botón chico abajo a la izquierda, encima de la franja «Te escucho» (var --va-abajo). La barra de selección sube para no quedar debajo.
  · Celular: en las ventanas, los botones de abajo quedan siempre a la vista (sticky).
  · Voz: «guarda» (guarda en el aparato; el indicador muestra Guardado ✓ o el error real) y «guarda/descarga copia en archivo» (saveJSON). En NoteKiebres, «familias» lleva a #organizadores. Ayuda: grupo «Guardar» y ejemplos de «Moverte» propios de cada app.
- Decisiones: NO se trajo de la #2 lo que ya hace mejor la main: su barra de voz vieja (.vzbar/.micf) y su desplazamiento por voz propio (lo hace Voz Accesible 2.3+).
- Pendiente:
  · Voz Accesible 2.5.1: «scroll up» baja en vez de subir (mvLee cuenta «scroll» como abajo y «up» como arriba; el desempate solo mira «arriba»). Corregir en el motor común y sincronizar a todas las apps; no se agregó «scroll up» a la ayuda.
  · NoteKiebres: recompilar su index.html con este motor y publicarlo en su repositorio (esta sesión no tenía permiso de escritura ahí).
  · Ya fallaba antes de este cambio: «toca registrar horario» (voz 90/92); modo proyector descuadrado en celular; barra de selección encimada en celular.
- Qué NO tocar: las páginas generadas a mano; tests/ y fuente/herramientas/ (no se modificaron).
- Pruebas: voz 90/92 (igual que main) · lenguaje 76/76 · tablero 26/26 en las dos de Organizatones · visual: 0 diferencias en escritorio e impresión, 31 en celular (las esperadas) · 28/28 órdenes nuevas en celular y escritorio · ESLint 0 errores · auditor 4D igual que main.
