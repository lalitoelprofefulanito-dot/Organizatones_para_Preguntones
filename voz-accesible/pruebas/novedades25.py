"""Pruebas de lo nuevo en Voz Accesible 2.5 (ideas del Núcleo de Voz Universal), sobre ejemplo.html.
Uso, desde esta carpeta: python3 novedades25.py ../voz-accesible.js ../ejemplo.html"""
import asyncio, sys, os, shutil, subprocess, time
from playwright.async_api import async_playwright
MOTOR, EJ = sys.argv[1], sys.argv[2]
os.makedirs('srv5', exist_ok=True); shutil.copy(MOTOR, 'srv5/voz-accesible.js'); shutil.copy(EJ, 'srv5/ejemplo.html')
SRV = subprocess.Popen(['python3', '-m', 'http.server', '8798'], cwd='srv5', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
FAKE = open(os.path.join(os.path.dirname(__file__) or '.', 'audita.py')).read().split('FAKE="""')[1].split('"""')[0]
R = []
def rep(n, ok, d=''): R.append(ok); print(('✓' if ok else '✗'), n, d)

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))
        pg = await br.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FAKE); await pg.goto('http://localhost:8798/ejemplo.html'); await pg.wait_for_timeout(300)
        await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(200)
        primera = await pg.eval_on_selector('#va-barra .va-t', 'e=>e.textContent')
        R.append('necesita internet' in primera); print(('✓' if 'necesita internet' in primera else '✗'), 'la primera vez avisa que el micrófono necesita internet', primera[:70])
        async def di(t, esp=450): await pg.evaluate('t=>__di(t)', t); await pg.wait_for_timeout(esp)
        est = lambda: pg.eval_on_selector('#estado', 'e=>e.textContent')
        barra = lambda: pg.eval_on_selector('#va-barra .va-t', 'e=>e.textContent')
        limpia = lambda: pg.evaluate("void(document.getElementById('estado').textContent='x')")

        for f in ['no guardes', 'no vayas a guardar', 'no quiero que guardes', 'ni se te ocurra tocar guardar', 'no lo guardes por favor', 'ya no guardes nada', 'mejor no guardes']:
            await limpia(); await di(f)
            rep(f'negación «{f}» no ejecuta y lo dice', await est() == 'x' and 'no lo haré' in await barra(), await barra())
        await limpia(); await di('ya no escuches'); rep('«ya no escuches» sigue apagando el micrófono', not await pg.evaluate('VozAccesible.encendido'))
        await pg.evaluate('VozAccesible.encender()')

        for f, ej in [('¿cómo puedo guardar?', 'toca guardar'), ('¿cómo le hago para escribir mi nombre?', 'escribe'), ('¿se puede bajar la pantalla?', 'baja'), ('¿qué digo para apagar el micrófono?', 'apaga el micrófono')]:
            await limpia(); await di(f, 600)
            b = await barra()
            rep(f'pregunta «{f}» no ejecuta y explica', await est() == 'x' and 'Para eso di' in b and ej in b, b)
        await di('¿cómo puedo volar en avión?', 600)
        rep('pregunta sin respuesta lo dice', 'No encontré' in await barra(), await barra())
        await limpia(); await di('cómo voy', 600)
        rep('«cómo voy» sin «?» no se toma como pregunta', 'Para eso di' not in await barra(), await barra())

        await pg.evaluate("VozAccesible.agregarComando({nombre:'borrar todo el trabajo',riesgo:'alto',patron:/^borra todo el trabajo$/,hacer:()=>{window.__borrado=(window.__borrado||0)+1}})")
        await di('borra todo el trabajo'); rep('orden propia de riesgo alto pide confirmar', not await pg.evaluate('window.__borrado') and 'sí, confirmar' in await barra(), await barra())
        await di('no, no confirmo'); rep('«no, no confirmo» cancela', not await pg.evaluate('window.__borrado'))
        await di('borra todo el trabajo'); await di('no sé si confirmar'); rep('«no sé si confirmar» no confirma', not await pg.evaluate('window.__borrado'))
        await di('borra todo el trabajo'); await di('sí, confirmar'); rep('«sí, confirmar» la hace', await pg.evaluate('window.__borrado') == 1)
        await di('sí'); rep('«sí» sin nada pendiente lo dice', 'nada pendiente' in await barra(), await barra())

        await pg.evaluate("void(window.__dicho=[], speechSynthesis.speak=u=>{window.__dicho.push(u.text)})")
        await di('háblame', 600); await di('toca guardar', 600)
        d = await pg.evaluate('window.__dicho')
        rep('«háblame» lee los avisos en voz alta', any('Toqué' in x or 'Guard' in x for x in d), str(d[-2:]))
        rep('«háblame» se recuerda', await pg.evaluate("localStorage.getItem('va-hablame')") == '1')
        await pg.evaluate('window.__dicho=[]'); await di('¿qué dijiste?', 600)
        rep('«¿qué dijiste?» repite el último aviso', len(await pg.evaluate('window.__dicho')) >= 1, str(await pg.evaluate('window.__dicho')))
        await di('ya no me hables', 600); await pg.evaluate('window.__dicho=[]'); await di('toca guardar', 600)
        rep('«ya no me hables» deja de leer', not await pg.evaluate('window.__dicho') and await pg.evaluate("localStorage.getItem('va-hablame')") == '0')
        await di('ayuda'); txt = await pg.eval_on_selector('#va-ayuda', 'e=>e.innerText')
        rep('la ayuda explica preguntas, negaciones y háblame', all(x in txt for x in ['¿cómo puedo …?', 'no lo hagas', 'háblame', '¿qué dijiste?']))
        await di('cerrar')
        rep('versión 2.5 o posterior', tuple(map(int, (await pg.evaluate('VozAccesible.version')).split('.'))) >= (2, 5))
        await pg.evaluate('VozAccesible.apagar()'); await pg.context.set_offline(True); await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
        av = await pg.eval_on_selector('#va-aviso', 'e=>e.textContent')
        rep('sin conexión el micrófono no se enciende y explica por qué', not await pg.evaluate('VozAccesible.encendido') and 'Sin internet' in av, av)
        await pg.context.set_offline(False)
        rep('sin errores de JavaScript', not errs, str(errs[:2]))
        await br.close()
    print(f'\n{sum(R)} de {len(R)} correctas')

try: asyncio.run(main())
finally: SRV.terminate(); shutil.rmtree('srv5', ignore_errors=True)
