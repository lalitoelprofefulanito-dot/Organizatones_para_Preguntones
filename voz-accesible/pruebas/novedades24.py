"""Pruebas de lo nuevo en Voz Accesible 2.4, sobre ejemplo.html.
Uso, desde esta carpeta: python3 novedades24.py ../voz-accesible.js ../ejemplo.html"""
import asyncio, sys, os, shutil, subprocess, time
from playwright.async_api import async_playwright
MOTOR, EJ = sys.argv[1], sys.argv[2]
os.makedirs('srv4', exist_ok=True); shutil.copy(MOTOR, 'srv4/voz-accesible.js'); shutil.copy(EJ, 'srv4/ejemplo.html')
SRV = subprocess.Popen(['python3', '-m', 'http.server', '8794'], cwd='srv4', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
FAKE = open(os.path.join(os.path.dirname(__file__) or '.', 'audita.py')).read().split('FAKE="""')[1].split('"""')[0]
R = []
def rep(n, ok, d=''): R.append(ok); print(('✓' if ok else '✗'), n, d)

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))
        pg = await br.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FAKE); await pg.goto('http://localhost:8794/ejemplo.html'); await pg.wait_for_timeout(300)
        await pg.evaluate('VozAccesible.encender()')
        async def di(t, esp=450): await pg.evaluate('t=>__di(t)', t); await pg.wait_for_timeout(esp)
        est = lambda: pg.eval_on_selector('#estado', 'e=>e.textContent')
        barra = lambda: pg.eval_on_selector('#va-barra', 'e=>e.textContent')

        await di('deshaz'); rep('«deshaz» sin opción avisa que no hay qué deshacer', 'no hay un cambio' in await barra(), (await barra())[:80])
        await pg.evaluate("VozAccesible.configurar({deshacer:()=>{window.__des=(window.__des||0)+1}})")
        await di('me equivoqué'); rep('«me equivoqué» llama a deshacer de la app', await pg.evaluate('window.__des') == 1)
        await di('control z'); rep('«control z» también', await pg.evaluate('window.__des') == 2)

        await di('escribe Ana en nombre'); await di('pícale a guardar'); rep('«pícale a guardar» toca Guardar', (await est()).startswith('Guardado'), await est())
        await pg.evaluate("void(document.getElementById('estado').textContent='x')")
        await di('ahorita aplástale guardar porfis'); rep('«ahorita aplástale guardar porfis»', (await est()).startswith('Guardado'), await est())

        await di('escribe en comentarios'); await di('hola a todos'); await di('listo', 600)
        v = await pg.input_value('#coment'); dic = await pg.evaluate('VozAccesible.dictando')
        rep('«listo» dicho solo cierra el dictado', not dic and 'Hola a todos' in v, repr(v))
        await di('escribe en comentarios'); await di('el niño está listo'); await pg.wait_for_timeout(200)
        rep('«listo» dentro de una frase es texto', await pg.evaluate('VozAccesible.dictando'))
        await di('cancela', 600); v2 = await pg.input_value('#coment')
        rep('«cancela» cancela y deja el campo como estaba', v2 == v and not await pg.evaluate('VozAccesible.dictando'), repr(v2))

        await di('espera'); rep('«espera» pone el micrófono en espera', await pg.evaluate('VozAccesible.enEspera'))
        await pg.evaluate("void(document.getElementById('estado').textContent='x')")
        await di('toca guardar'); rep('en espera no obedece', await est() == 'x')
        await di('sigue escuchando'); await di('toca guardar')
        rep('«sigue escuchando» vuelve a obedecer', (await est()).startswith('Guardado') and not await pg.evaluate('VozAccesible.enEspera'))

        await di('lee más despacio'); vel = await pg.evaluate("+localStorage.getItem('va-velocidad')")
        rep('«lee más despacio» baja la velocidad', abs(vel - 0.8) < 0.01, str(vel))
        await pg.wait_for_timeout(900); await pg.evaluate('speechSynthesis.cancel()'); await pg.wait_for_timeout(800)
        await di('lee normal'); rep('«lee normal» la regresa', await pg.evaluate("+localStorage.getItem('va-velocidad')") == 1)

        await pg.evaluate("""(()=>{const b=document.createElement('button');b.textContent='Restaurar respaldo';b.onclick=()=>{estado.textContent='restaurado'};document.body.prepend(b);
          for(let i=1;i<=12;i++){const c=document.createElement('button');c.textContent='Copiar';c.onclick=()=>{estado.textContent='copia '+i};document.body.prepend(c)}})()""")
        await pg.evaluate("void(document.getElementById('estado').textContent='x')")
        await di('toca restaurar respaldo'); rep('«restaurar» pide confirmar', await est() == 'x')
        await di('cancelar'); await di('toca copiar')
        n = await pg.evaluate('document.querySelectorAll("#va-badges .va-badge").length')
        await di('el once'); rep('botones repetidos: «el once» con 12 iguales', n == 12 and (await est()).startswith('copia'), f'{n} {await est()}')

        await pg.evaluate("""VozAccesible.agregarComando({nombre:'Mover pieza',prioridad:'alta',patron:/^sube$/,hacer:()=>{window.__pieza=1}})""")
        await di('sube'); rep('orden de prioridad alta va antes que desplazar', await pg.evaluate('window.__pieza') == 1)

        await pg.evaluate("window.__fin=null;VozAccesible.dictar({nombre:'la idea 2',alTerminar:t=>{window.__fin=t}})")
        await di('los peces coma las ballenas'); await di('terminar dictado', 600)
        rep('dictar() a algo que no es campo, con puntuación', await pg.evaluate('window.__fin') == 'Los peces, las ballenas', repr(await pg.evaluate('window.__fin')))

        await pg.evaluate("VozAccesible.configurar({nombreApp:'Prueba',ayudaBase:{'Escribir':['escribe Matutino en turno'],'Moverte':null},notaAyuda:'Nota propia.'})")
        await di('ayuda'); txt = await pg.eval_on_selector('#va-ayuda', 'e=>e.innerText')
        rep('ayuda con nombre de la app', 'Órdenes de voz de Prueba' in txt)
        rep('ayuda con ejemplos propios', 'escribe Matutino en turno' in txt and 'escribe Juan Pérez en nombre' not in txt)
        rep('ayuda sin el grupo oculto', 'Moverte:' not in txt)
        rep('ayuda con nota propia', 'Nota propia.' in txt)
        await di('cerrar')
        rep('versión 2.4 o posterior', tuple(map(int, (await pg.evaluate('VozAccesible.version')).split('.'))) >= (2, 4))
        rep('sin errores de JavaScript', not errs, str(errs[:2]))
        await br.close()
    print(f'\n{sum(R)} de {len(R)} correctas')

try: asyncio.run(main())
finally: SRV.terminate(); shutil.rmtree('srv4', ignore_errors=True)
