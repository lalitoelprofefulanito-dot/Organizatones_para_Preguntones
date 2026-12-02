# Casos de prueba · Organizatones para Preguntones (complementan voz.py, lenguaje.py y tablero.py)
> Tabla de Eduardo: la IA la lee, no la cambia (marca `[pruebas-aprobadas]`).
> «Resultado esperado» lo propuso Claude; Eduardo confirma (✔) o corrige.

| # | Situación | Datos de entrada | Resultado esperado | ✔ |
|---|---|---|---|---|
| 1 | Guardar tablero y recargar | Llenar un mapa conceptual en 4.º A; recargar | El tablero sigue igual | |
| 2 | Misma semana, todos los grados | Ver «Ahora toca» en 1.º y en 6.º la misma semana | El mismo organizador (adelanto o repaso según el grado) | |
| 3 | Sin nombres publicados | Escribir un nombre propio en un tablero | La app recuerda que no se escriban nombres | |
| 4 | Foto de lectura | Guardar una lectura con foto y sincronizar | La foto NO aparece en `datos/` | |
| 5 | Navegador lleno | Llenar el espacio con fotos | Descarga respaldo antes de hacer espacio y avisa | |
| 6 | Borrar datos | «🗑 Borrar datos…» sin escribir BORRAR | No borra nada | |
| 7 | Borrado con respaldo | Escribir BORRAR | Primero descarga un respaldo, luego borra solo lo elegido | |
| 8 | QR de familias | Abrir `#cuaderno-4A` | Muestra el cuaderno de 4.º A | |
| 9 | Rúbrica | Organizador con todos los espacios llenos y propósito correcto | Nivel más alto del indicador | |
| 10 | Sin internet | Modo avión con la app instalada | Abre y permite trabajar | |
