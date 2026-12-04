"""Construye las tres aplicaciones desde un solo motor.

  fuente/motor.html + voz-accesible/voz-accesible.js  ->  index.html          (Organizatones para Preguntones, por grado)
                     ->  por-colores.html    (Organizatones, por colores)
                     ->  ../NoteKiebres/index.html  (NoteKiebres, para estudiar por tu cuenta)

Uso (desde la carpeta del repositorio):
    python3 fuente/construir.py
    python3 fuente/construir.py --notekiebres /ruta/a/NoteKiebres

Todo cambio se hace en fuente/motor.html y después se corre este script.
Nunca edite a mano los archivos generados: el siguiente armado los reemplaza.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
MOTOR = (AQUI / 'motor.html').read_text(encoding='utf-8')
# El micrófono es el motor común Voz Accesible (el mismo de Vozcalizador, EVAU, Tandas y El cajero).
VOZ = (REPO / 'voz-accesible' / 'voz-accesible.js').read_text(encoding='utf-8')
if '</script' in VOZ.lower():
    sys.exit('ERROR: voz-accesible.js no debe contener la cadena </script')
if MOTOR.count('/*@@VOZ_ACCESIBLE@@*/') != 1:
    sys.exit('ERROR: el motor debe tener exactamente una marca /*@@VOZ_ACCESIBLE@@*/')
MOTOR = MOTOR.replace('/*@@VOZ_ACCESIBLE@@*/', VOZ)
sys.path.insert(0, str(AQUI))
import notekiebres_adultos as ADULTOS  # NoteKiebres: ejemplos y lecturas para personas jóvenes y adultas
ESCUDO = (AQUI / 'escudo.txt').read_text(encoding='utf-8').strip()

args = sys.argv[1:]
NK = Path(args[args.index('--notekiebres') + 1]) if '--notekiebres' in args else REPO.parent / 'NoteKiebres'

# Textos de NoteKiebres: la persona estudia sola, no hay grupo.
TEXTOS_NOTEKIEBRES = [
    ('todas las ideas que el grupo conoce o se le ocurren', 'todas las ideas que conoces o se te ocurren'),
    ('recuperar lo que el grupo sabe', 'recuperar lo que ya sabes'),
    ('y el grupo necesita investigarlas', 'y necesitas investigarlas'),
    ('todo lo que el grupo ya sabe', 'todo lo que ya sabes'),
    ('Comparte tu resumen con un compañero', 'Explica tu resumen en voz alta, como si se lo contaras a alguien'),
    # NoteKiebres es pública: sin nombre de la escuela, CCT ni zona.
    (' · Esc. Prim. "Molino de Rosas" (CCT: 09DPR1858N)', ''),
    ('<span>📍 Biblioteca Viva · Escuela Primaria Molino de Rosas</span><span class="hide-s">Alcaldía Álvaro Obregón, CDMX</span>', '<span>📍 Biblioteca Viva</span>'),
    ('alt="Escudo de la Escuela Primaria Molino de Rosas"', 'alt="Escudo de la escuela"'),
    ('<em>Escuela Primaria Molino de Rosas</em>', ''),
    ("'Escuela Primaria «Molino de Rosas» · Biblioteca Viva'", "'Biblioteca Viva'"),
]

CABEZA_NOTEKIEBRES = (
    '<meta name="description" content="¡Organiza tus ideas sin quebrarte la cabeza! 26 organizadores gráficos para docentes, madres y padres de familia, y quien estudia por su cuenta.">\n'
    '<link rel="manifest" href="manifest.webmanifest">\n'
    '<link rel="apple-touch-icon" href="icon-192.png">\n'
    '<meta name="theme-color" content="#1565C0">\n'
)

def cabeza_org(manifiesto, icono, color):
    return (f'<link rel="manifest" href="{manifiesto}">\n'
            f'<link rel="apple-touch-icon" href="{icono}">\n'
            f'<meta name="theme-color" content="{color}">\n')


APPS = [
    dict(nombre='Organizatones (por grado)', salida=REPO / 'index.html', titulo='Organizatones para Preguntones',
         config=[('OYA_MODO', 'grado'), ('OYA_DENSIDAD', 'normal'), ('OYA_PUBLICO', 'escolar'), ('OYA_MOMIMG', 1), ('OYA_ESCUDO', ESCUDO), ('OYA_APP', 'Organizatones')],
         cabeza=cabeza_org('manifest-grado.webmanifest', 'icono-grado-192.png', '#0E8C91'), cache='organizatones'),
    dict(nombre='Organizatones (por colores)', salida=REPO / 'por-colores.html', titulo='Organizatones para Preguntones',
         config=[('OYA_MODO', 'familia'), ('OYA_DENSIDAD', 'compacta'), ('OYA_PUBLICO', 'escolar'), ('OYA_APP', 'Organizatones por colores')],
         cabeza=cabeza_org('manifest-colores.webmanifest', 'icono-colores-192.png', '#6A1B9A'), cache='organizatones'),
    dict(nombre='NoteKiebres', salida=NK / 'index.html', titulo='NoteKiebres',
         config=[('OYA_MODO', 'familia'), ('OYA_DENSIDAD', 'normal'), ('OYA_PUBLICO', 'general'), ('OYA_APP', 'NoteKiebres')],
         textos=TEXTOS_NOTEKIEBRES, reemplazos=ADULTOS.REEMPLAZOS, cabeza=CABEZA_NOTEKIEBRES, cache='notekiebres',
         extra='/* NoteKiebres: lecturas y retos para personas jóvenes y adultas (fuente/notekiebres_adultos.py) */\n'
               '(function(A){var L=window.OYA_LECTURAS;Object.keys(A.l).forEach(function(k){L[k]=Object.assign({},L[k],A.l[k])});'
               '(window.OYA.situaciones||[]).forEach(function(s){if(A.s[s.id])Object.assign(s,A.s[s.id])})})('
               + json.dumps({'l': ADULTOS.LECTURAS, 's': ADULTOS.SITUACIONES}, ensure_ascii=False) + ');'),
]

AVISO_GENERADO = ('<!DOCTYPE html>\n<!-- ARCHIVO GENERADO por fuente/construir.py desde fuente/motor.html '
                  '(repositorio Organizatones_para_Preguntones). No se edita a mano: los cambios se hacen en el motor. -->\n')


def falla(msg):
    sys.exit('ERROR: ' + msg)


for marca in ('/*@@CONFIG@@*/', '<title>@@TITULO@@</title>'):
    if MOTOR.count(marca) != 1:
        falla(f'el motor debe tener exactamente una marca {marca}')

CACHES = {}  # caché sin internet: un sw.js por carpeta, renovado con la huella de todas sus páginas
for app in APPS:
    if not app['salida'].parent.exists():
        print(f'(se omite {app["nombre"]}: no existe {app["salida"].parent})')
        continue
    conf = '\n'.join(f'window.{k}={json.dumps(v, ensure_ascii=False) if isinstance(v, str) else v};' for k, v in app['config'])
    if app.get('extra'):
        conf += '\n' + app['extra']
    html = MOTOR.replace('/*@@CONFIG@@*/', conf).replace('<title>@@TITULO@@</title>', f'<title>{app["titulo"]}</title>')
    for viejo, nuevo in app.get('textos', []):
        n = html.count(viejo)
        if n != 1:
            falla(f'«{viejo}» aparece {n} veces en el motor (se esperaba 1). Revise el texto en motor.html y en TEXTOS_NOTEKIEBRES.')
        html = html.replace(viejo, nuevo)
    for viejo, nuevo in app.get('reemplazos', []):
        if viejo not in html:
            falla(f'«{viejo[:70]}» ya no aparece en el motor. Revise fuente/notekiebres_adultos.py.')
        html = html.replace(viejo, nuevo)
    if app.get('cabeza'):
        html = html.replace('<meta name="author"', app['cabeza'] + '<meta name="author"', 1)
    html = html.replace('<!DOCTYPE html>\n', AVISO_GENERADO, 1)
    app['salida'].write_text(html, encoding='utf-8')
    print(f'{app["nombre"]}: {app["salida"]} ({len(html.encode("utf-8")) // 1024} KB)')
    if app.get('cache'):
        CACHES.setdefault((app['salida'].parent / 'sw.js', app['cache']), []).append(html)

for (sw, prefijo), paginas in CACHES.items():
    # la copia sin internet se renueva sola cuando cambia la aplicación
    version = hashlib.sha1(''.join(paginas).encode('utf-8')).hexdigest()[:10]
    texto = sw.read_text(encoding='utf-8')
    nuevo, n = re.subn(r"const C='" + prefijo + r"-[^']*'", f"const C='{prefijo}-{version}'", texto)
    if n != 1:
        falla(f'no se encontró el nombre de la caché {prefijo} en {sw}')
    sw.write_text(nuevo, encoding='utf-8')
    print(f'  {sw.parent.name}/sw.js: caché {prefijo}-{version}')
