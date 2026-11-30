"""Copia el motor común Voz Accesible a todas las aplicaciones que lo usan.

Hay UN solo motor oficial: voz-accesible/voz-accesible.js de este repositorio. Las aplicaciones guardan una copia
(así cada una funciona sola, sin depender de otro repositorio), y este script mantiene todas las copias iguales.
Las órdenes propias de cada aplicación NO viven en el motor: están en cada app y este script no las toca.

Uso (con los repositorios clonados uno junto a otro, en la misma carpeta):
    python3 voz-accesible/sincronizar.py            # copia, reconstruye y renueva la caché
    python3 voz-accesible/sincronizar.py --revisar  # solo dice qué copias están atrasadas

Qué hace en cada aplicación:
  Organizatones y NoteKiebres  corre fuente/construir.py (inserta el motor en index.html, por-colores.html y NoteKiebres)
  EVAU                          copia a src/00-voz-accesible.js y corre herramientas/construir.py
  Vozcalizador                  reemplaza el bloque entre /*VOZ-ACCESIBLE-INICIO*/ y /*VOZ-ACCESIBLE-FIN*/ de index.html y ejemplo.html
  Tandas de acomodo             reemplaza el mismo bloque en index.html
  El cajero                     copia a js/voz-accesible.js
Y en cada una cambia el nombre de la caché de sw.js, para que los celulares instalados bajen la versión nueva.
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
RAIZ = REPO.parent
MOTOR = (AQUI / 'voz-accesible.js').read_text(encoding='utf-8')
VERSION = re.search(r"version: '([\d.]+)'", MOTOR).group(1)
INI, FIN = '/*VOZ-ACCESIBLE-INICIO*/', '/*VOZ-ACCESIBLE-FIN*/'
SOLO_REVISAR = '--revisar' in sys.argv
if '</script' in MOTOR.lower():
    sys.exit('ERROR: el motor no debe contener la cadena </script (impide pegarlo dentro de una página).')

def huella(*rutas):
    h = hashlib.sha1()
    for r in rutas:
        h.update(Path(r).read_bytes())
    return h.hexdigest()[:10]

def cache(sw, patron, nuevo):
    texto = sw.read_text(encoding='utf-8')
    texto2, n = re.subn(patron, nuevo, texto, count=1)
    if n != 1:
        sys.exit(f'ERROR: no encontré el nombre de la caché en {sw}')
    sw.write_text(texto2, encoding='utf-8')
    print(f'   caché: {re.search(patron, texto2).group(0)}')

def bloque(ruta):
    """Pone el motor entre las marcas de una página."""
    s = ruta.read_text(encoding='utf-8')
    if s.count(INI) != 1 or s.count(FIN) != 1:
        sys.exit(f'ERROR: {ruta} debe tener una vez cada marca {INI} y {FIN}')
    i, j = s.index(INI) + len(INI), s.index(FIN)
    actual = s[i:j].strip('\n')
    if actual == MOTOR.strip('\n'):
        return False
    if not SOLO_REVISAR:
        ruta.write_text(s[:i] + '\n' + MOTOR.strip('\n') + '\n' + s[j:], encoding='utf-8')
    return True

def copia(destino):
    if destino.exists() and destino.read_text(encoding='utf-8') == MOTOR:
        return False
    if not SOLO_REVISAR:
        destino.write_text(MOTOR, encoding='utf-8')
    return True

def app(nombre, carpeta):
    c = RAIZ / carpeta
    if not c.exists():
        print(f'(se omite {nombre}: no está {c})')
        return None
    return c

print(f'Motor oficial: Voz Accesible {VERSION}')

# Organizatones y NoteKiebres: el motor se inserta al construir
print('\nOrganizatones para Preguntones y NoteKiebres')
genera = REPO / 'index.html'
atrasado = MOTOR.strip('\n')[:2000] not in genera.read_text(encoding='utf-8') or MOTOR.strip('\n')[-2000:] not in genera.read_text(encoding='utf-8')
print('   ' + ('atrasado' if atrasado else 'al día'))
if not SOLO_REVISAR:
    subprocess.run([sys.executable, str(REPO / 'fuente' / 'construir.py')], cwd=REPO, check=True)

c = app('EVAU', 'EVAU')
if c:
    print('\nEVAU')
    cambio = copia(c / 'src' / '00-voz-accesible.js')
    print('   ' + ('atrasado' if cambio else 'al día'))
    if not SOLO_REVISAR:
        subprocess.run([sys.executable, str(c / 'herramientas' / 'construir.py'), str(c)], check=True)
        v = re.search(r"const VERSION = '([^']+)'", (c / 'src' / '01-nucleo.js').read_text(encoding='utf-8')).group(1)
        cache(c / 'sw.js', r"const CACHE = '[^']*';", f"const CACHE = 'evau-{v}-{huella(c / 'index.html')}';")

c = app('Vozcalizador', 'Vozcalizador')
if c:
    print('\nVozcalizador')
    cambio = [bloque(c / f) for f in ('index.html', 'ejemplo.html')]
    print('   ' + ('atrasado' if any(cambio) else 'al día'))
    if not SOLO_REVISAR:
        cache(c / 'sw.js', r"const CACHE = 'vozcalizador-[^']*';", f"const CACHE = 'vozcalizador-{huella(c / 'index.html', c / 'ejemplo.html')}';")

c = app('Tandas de acomodo', 'tandas-acomodo-biblioteca-viva')
if c:
    print('\nTandas de acomodo')
    print('   ' + ('atrasado' if bloque(c / 'index.html') else 'al día'))
    if not SOLO_REVISAR:
        cache(c / 'sw.js', r"const CACHE = '[^']*';", f"const CACHE = 'tandas-bv-voz-{huella(c / 'index.html')}';")

c = app('El cajero', 'El-cajero-de-las-operaciones-b-sicas')
if c:
    print('\nEl cajero de las operaciones básicas')
    print('   ' + ('atrasado' if copia(c / 'js' / 'voz-accesible.js') else 'al día'))
    if not SOLO_REVISAR:
        fuentes = [c / 'js' / f for f in ('voz-accesible.js', 'voz-cajero.js', 'interfaz.js')] + [c / 'juego' / 'index.html']
        cache(c / 'sw.js', r"const VERSION = '[^']*';", f"const VERSION = 'cajero-v3-{huella(*fuentes)}';")

print('\nListo.' if not SOLO_REVISAR else '\nRevisión terminada (no se cambió nada).')
