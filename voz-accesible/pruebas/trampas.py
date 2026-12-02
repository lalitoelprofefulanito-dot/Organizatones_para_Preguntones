"""Banco de frases trampa: frases que PARECEN órdenes y que ninguna app debe ejecutar
(negaciones, preguntas sobre cómo se hace algo, «sí» suelto, títulos con «para», «no» o «listo»).
Cada caso dice una frase y comprueba que nada cambió. Se corre en cada cambio del motor.
Uso: python3 trampas.py carpeta_con_los_repositorios/   (necesita Playwright y Chrome)"""
import asyncio, subprocess, time, sys, os
from playwright.async_api import async_playwright
RAIZ = sys.argv[1]
SRV = subprocess.Popen(['python3', '-m', 'http.server', '8793'], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
B = 'http://localhost:8793/'
FAKE = """try{localStorage.setItem('nk:membresia','{"plan":"anual","simulada":1}')}catch(e){};window.webkitSpeechRecognition=window.SpeechRecognition=class{constructor(){this.R=[]}
 start(){window.__rec=this;this.R=[];setTimeout(()=>this.onstart&&this.onstart(),0)}
 stop(){if(window.__rec===this)window.__rec=null;setTimeout(()=>this.onend&&this.onend(),0)} abort(){this.stop()}};
window.__decir=t=>{const r=window.__rec;if(!r)return 'sin micrófono';const it=Object.assign([{transcript:t}],{isFinal:true});r.R.push(it);r.onresult({resultIndex:r.R.length-1,results:r.R});return 'ok'};"""
R = []
def rep(app, n, ok, d=''): R.append(ok); print(('✓' if ok else '✗'), f'[{app}]', n, d)

async def nueva(br, url):
    c = await br.new_context(viewport={'width': 1366, 'height': 800}, accept_downloads=True)
    await c.add_init_script(FAKE); pg = await c.new_page(); errs = []; descargas = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('download', lambda d: descargas.append(d.suggested_filename))
    await pg.goto(B + url); await pg.wait_for_timeout(700)
    return c, pg, errs, descargas

async def di(pg, t, esp=700):
    await pg.evaluate('t=>__decir(t)', t); await pg.wait_for_timeout(esp)

async def trampa(app, pg, frase, estado_js, explica=None):
    """Dice la frase y comprueba que el estado (una expresión JS) no cambió; si se da «explica», la franja debe decir ese ejemplo."""
    antes = await pg.evaluate(estado_js)
    await di(pg, frase)
    despues = await pg.evaluate(estado_js)
    franja = await pg.evaluate("(document.querySelector('#va-barra .va-t')||{}).textContent||''")
    ok = antes == despues and (explica is None or explica in franja)
    rep(app, f'«{frase}» no hace nada' + (f' y explica «{explica}»' if explica else ''), ok, '' if ok else f'{str(antes)[:60]} -> {str(despues)[:60]} | {franja[:80]}')

COMUNES = ['sí', 'no, no confirmo', 'no sé si confirmar', 'no vayas a borrar nada', 'ni se te ocurra borrar todo']

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))

        # ---- Organizatones y NoteKiebres: el tablero no debe cambiar
        for app, url in [('Organizatones', 'Organizatones_para_Preguntones/index.html#org-05'), ('NoteKiebres', 'NoteKiebres/index.html#org-05')]:
            c, pg, errs, _ = await nueva(br, url)
            await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
            EST = "location.hash+'|'+(()=>{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith('ogp:v1:')&&k.endsWith(':5'))return localStorage.getItem(k)}return ''})()+'|'+document.querySelectorAll('#bd .pc, #bd [data-id]').length"
            for f in COMUNES + ['no agregues otra categoría', 'no pintes el criterio de azul', 'no lo muevas', 'mejor no dupliques el criterio']:
                await trampa(app, pg, f, EST)
            await trampa(app, pg, '¿cómo pinto el tema de azul?', EST, 'pinta el tema de azul')
            await trampa(app, pg, '¿cómo le hago para unir dos piezas?', EST, 'une el tema con la idea 2')
            await trampa(app, pg, '¿se puede imprimir en media carta?', EST, 'imprime en media carta')
            rep(app, 'sin errores de JavaScript', not errs, str(errs[:2])); await c.close()

        # ---- Vozcalizador: la pestaña no debe cambiar
        c, pg, errs, _ = await nueva(br, 'Vozcalizador/ejemplo.html')
        await pg.click('#cargarEjemplos'); await pg.wait_for_timeout(800)
        await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.get_by_text('Ajustes y plan').first.click(); await pg.wait_for_selector('#accVoz')
        await pg.click('#accVoz'); await pg.wait_for_timeout(400)
        EST = "[...document.querySelectorAll('[role=tab]')].map(t=>t.getAttribute('aria-selected')).join()+'|'+document.querySelectorAll('.dialogo').length"
        for f in COMUNES + ['no abras ubicar', 'no quiero que abras explorar']:
            await trampa('Vozcalizador', pg, f, EST)
        await trampa('Vozcalizador', pg, '¿cómo abro ubicar?', EST, 'abre ubicar')
        await trampa('Vozcalizador', pg, '¿se puede poner el micrófono más grande?', EST, 'micrófono grande')
        rep('Vozcalizador', 'sin errores', not errs, str(errs[:2])); await c.close()

        # ---- EVAU: no debe descargar ni cambiar de pantalla
        c, pg, errs, desc = await nueva(br, 'EVAU/index.html')
        await pg.click('#acc-voz'); await pg.wait_for_timeout(400)
        EST = "location.hash+'|'+(document.querySelector('#quien')||{}).value"
        for f in COMUNES + ['no descargues el respaldo', 'no entres como Ana']:
            await trampa('EVAU', pg, f, EST)
        await trampa('EVAU', pg, '¿cómo descargo el respaldo?', EST, 'descarga el respaldo')
        await trampa('EVAU', pg, '¿cómo entro?', EST, 'soy Ana')
        rep('EVAU', 'no descargó nada', not desc, str(desc))
        rep('EVAU', 'sin errores', not errs, str(errs[:2])); await c.close()

        # ---- Tandas de acomodo
        c, pg, errs, desc = await nueva(br, 'tandas-acomodo-biblioteca-viva/index.html')
        await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
        EST = "document.querySelector('#resultado').hidden+'|'+document.querySelector('#dictado').value+'|'+document.querySelector('#microfono').classList.contains('activo')"
        for f in COMUNES + ['no identifiques la tanda', 'no dictes la tanda']:
            await trampa('Tandas', pg, f, EST)
        await trampa('Tandas', pg, '¿cómo identifico la tanda?', EST, 'identifica la tanda')
        await di(pg, 'dicta la tanda', 900)
        for titulo in ['Para que no se apague la luz', 'No te rindas', 'Listo para el viaje', 'Identifica la tanda de colores']:
            await di(pg, titulo)
        v = await pg.input_value('#dictado')
        rep('Tandas', 'títulos con «para», «no» o «listo» se escriben y no se obedecen',
            all(x in v for x in ['Para que no se apague la luz', 'No te rindas', 'Listo para el viaje', 'Identifica la tanda de colores']) and await pg.evaluate("document.querySelector('#microfono').classList.contains('activo')"), repr(v))
        rep('Tandas', 'no descargó nada', not desc, str(desc))
        rep('Tandas', 'sin errores', not errs, str(errs[:2])); await c.close()

        # ---- El cajero
        c, pg, errs, _ = await nueva(br, 'El-cajero-de-las-operaciones-b-sicas/juego/index.html')
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(700)
        await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
        await di(pg, 'empezar', 900)
        EST = "localStorage.getItem('cajero.partida.v1')"
        for f in COMUNES + ['no tires los dados', 'todavía no tires', 'no pagues']:
            await trampa('Cajero', pg, f, EST)
        await trampa('Cajero', pg, '¿cómo tiro los dados?', EST, 'tira los dados')
        await di(pg, 'cómo voy', 700)
        franja = await pg.evaluate("document.querySelector('#va-barra .va-t').textContent")
        rep('Cajero', '«cómo voy» sigue siendo una orden del juego (no una pregunta)', 'Para eso di' not in franja, franja)
        rep('Cajero', 'sin errores', not errs, str(errs[:2])); await c.close()
        await br.close()
    print(f'\n{sum(R)} de {len(R)} correctas')

try: asyncio.run(main())
finally: SRV.terminate()
