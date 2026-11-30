"""Pruebas del motor común en las seis aplicaciones: órdenes propias de cada una y ayuda sin ejemplos ajenos.
Uso: python3 apps.py carpeta_con_los_repositorios/   (necesita Playwright y Chrome)"""
import asyncio, subprocess, time, sys, json, os
from playwright.async_api import async_playwright
RAIZ = sys.argv[1]
SRV = subprocess.Popen(['python3', '-m', 'http.server', '8795'], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
B = 'http://localhost:8795/'
# Reconocedor simulado: acumula resultados como Chrome en modo continuo; __decir manda una frase final al micrófono activo.
FAKE = """try{localStorage.setItem('nk:membresia','{"plan":"anual","simulada":1}')}catch(e){};window.webkitSpeechRecognition=window.SpeechRecognition=class{constructor(){this.R=[]}
 start(){window.__rec=this;this.R=[];setTimeout(()=>this.onstart&&this.onstart(),0)}
 stop(){if(window.__rec===this)window.__rec=null;setTimeout(()=>this.onend&&this.onend(),0)} abort(){this.stop()}};
window.__decir=t=>{const r=window.__rec;if(!r)return 'sin micrófono';const it=Object.assign([{transcript:t}],{isFinal:true});r.R.push(it);r.onresult({resultIndex:r.R.length-1,results:r.R});return 'ok'};"""
# Frases que solo existen en una app: no deben aparecer en la ayuda de las demás
PROPIAS = {
    'Organizatones': ['pinta el tema de azul', 'une el tema con la idea 2'],
    'Vozcalizador': ['abre ubicar', 'toca identificar'],
    'EVAU': ['soy Ana', 'nuevo registro de Juan'],
    'Tandas': ['borra el último título', 'identifica la tanda'],
    'Cajero': ['tira los dados', 'salieron siete'],
    'Ejemplo del motor': ['escribe Juan Pérez en nombre', 'elige México en país'],
}
R = []
def rep(app, n, ok, d=''): R.append(ok); print(('✓' if ok else '✗'), f'[{app}]', n, d)

async def nueva(br, url, vp=(1366, 800)):
    c = await br.new_context(viewport={'width': vp[0], 'height': vp[1]}, is_mobile=vp[0] < 500, accept_downloads=True)
    await c.add_init_script(FAKE); pg = await c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(B + url); await pg.wait_for_timeout(700)
    return c, pg, errs

async def di(pg, t, esp=700):
    r = await pg.evaluate('t=>__decir(t)', t); await pg.wait_for_timeout(esp); return r

async def revisar_ayuda(pg, app, nombre, debe):
    await pg.evaluate('VozAccesible.ayuda()'); await pg.wait_for_timeout(200)
    txt = await pg.eval_on_selector('#va-ayuda', 'e=>e.innerText')
    rep(app, f'ayuda titulada «Órdenes de voz de {nombre}»', f'Órdenes de voz de {nombre}' in txt)
    faltan = [f for f in debe if f not in txt]
    rep(app, 'ayuda con sus propias órdenes', not faltan, str(faltan))
    ajenas = [f for a, L in PROPIAS.items() if a != app for f in L if f'«{f}»' in txt]
    rep(app, 'ayuda SIN órdenes de otras apps', not ajenas, str(ajenas))
    await pg.evaluate("document.querySelector('#va-ayuda [data-va=cerrar]').click()")

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))

        # ---------------- Organizatones y NoteKiebres
        for app, url, nombre, debe, no in [
            ('Organizatones', 'Organizatones_para_Preguntones/index.html', 'Organizatones para Preguntones', ['pinta el tema de azul', 'elige 4.º A en grupo', 'haz un sorteo', 'toca registrar horario'], ['modo oscuro']),
            ('Organizatones', 'NoteKiebres/index.html', 'NoteKiebres', ['pinta el tema de azul', 'modo oscuro', 'abre organizadores'], ['elige 4.º A en grupo', 'haz un sorteo'])]:
            c, pg, errs = await nueva(br, url)
            await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
            await revisar_ayuda(pg, app, nombre, debe)
            txt = await pg.evaluate("document.querySelector('#va-ayuda').innerText")
            rep(app, f'{nombre}: la ayuda no trae lo que no aplica', not any(f'«{x}»' in txt for x in no))
            await c.close()
        c, pg, errs = await nueva(br, 'NoteKiebres/index.html#org-05')
        await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
        P = "(()=>{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith('ogp:v1:')&&k.endsWith(':5'))return JSON.parse(localStorage.getItem(k))}})()"
        await di(pg, 'escribe en el criterio'); await di(pg, 'qué comen coma dónde viven'); await di(pg, 'listo', 900)
        d = await pg.evaluate(P)
        rep('Organizatones', 'dictado largo dentro de una pieza, con puntuación', any(x.get('text') == 'Qué comen, dónde viven' for x in d['P']), str([x.get('text') for x in d['P']][:6]))
        await di(pg, 'selecciona el conjunto general'); y0 = [x for x in (await pg.evaluate(P))['P'] if x.get('text') == 'FIGURAS'][0]['y']
        await di(pg, 'sube'); y1 = [x for x in (await pg.evaluate(P))['P'] if x.get('text') == 'FIGURAS'][0]['y']
        rep('Organizatones', '«sube» con una pieza elegida mueve la pieza, no la pantalla', y1 < y0, f'{y0} -> {y1}')
        await di(pg, 'deshaz'); y2 = [x for x in (await pg.evaluate(P))['P'] if x.get('text') == 'FIGURAS'][0]['y']
        rep('Organizatones', '«deshaz» regresa la pieza', y2 == y0, f'{y2}')
        await di(pg, 'espera'); await di(pg, 'agrega otra categoría'); n1 = len((await pg.evaluate(P))['P'])
        await di(pg, 'sigue escuchando'); await di(pg, 'agrega otra categoría'); n2 = len((await pg.evaluate(P))['P'])
        rep('Organizatones', '«espera» no obedece y «sigue escuchando» vuelve', n2 == n1 + 1, f'{n1} {n2}')
        rep('Organizatones', 'sin errores de JavaScript', not errs, str(errs[:2]))
        await c.close()

        # ---------------- Vozcalizador
        for url in ['Vozcalizador/index.html', 'Vozcalizador/ejemplo.html']:
            c, pg, errs = await nueva(br, url)
            if 'ejemplo' in url:
                await pg.click('#cargarEjemplos'); await pg.wait_for_timeout(800)
                await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.get_by_text('Ajustes y plan').first.click(); await pg.wait_for_selector('#accVoz')
                await pg.click('#accVoz'); await pg.wait_for_timeout(400)
            else:
                await pg.click('#accVozIni'); await pg.wait_for_timeout(400)
                await revisar_ayuda(pg, 'Vozcalizador', 'Vozcalizador', ['abre ubicar', 'escribe Martillo en nombre', 'micrófono grande'])
                rep('Vozcalizador', f'{url}: sin errores', not errs, str(errs[:2])); await c.close(); continue
            await di(pg, 'abre explorar')
            rep('Vozcalizador', f'{url}: «abre explorar»', await pg.evaluate("document.querySelector('[data-p=explorar]').getAttribute('aria-selected')") == 'true')
            await di(pg, 'pícale a ubicar')
            rep('Vozcalizador', f'{url}: «pícale a ubicar»', await pg.evaluate("document.querySelector('[data-p=tandas]').getAttribute('aria-selected')") == 'true')
            await revisar_ayuda(pg, 'Vozcalizador', 'Vozcalizador', ['abre ubicar', 'escribe Martillo en nombre', 'micrófono grande'])
            rep('Vozcalizador', f'{url}: sin errores', not errs, str(errs[:2])); await c.close()

        # ---------------- EVAU
        c, pg, errs = await nueva(br, 'EVAU/index.html')
        await pg.click('#acc-voz'); await pg.wait_for_timeout(400)
        await revisar_ayuda(pg, 'EVAU', 'EVAU', ['soy Ana', 'nuevo registro de Juan', 'escribe en observación', 'elige Matutino en turno'])
        rep('EVAU', 'sin errores', not errs, str(errs[:2])); await c.close()

        # ---------------- Tandas de acomodo
        c, pg, errs = await nueva(br, 'tandas-acomodo-biblioteca-viva/index.html')
        await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
        await di(pg, 'dicta la tanda', 900)
        rep('Tandas', '«dicta la tanda» enciende el micrófono de la tanda y el control por voz espera',
            await pg.evaluate("document.querySelector('#microfono').classList.contains('activo') && VozAccesible.pausado"))
        await di(pg, 'el teléfono desocupado'); await di(pg, 'la calle del fantasma'); await di(pg, 'borra el último título')
        v = await pg.input_value('#dictado')
        rep('Tandas', '«borra el último título» mientras dicta (y no se escribe como título)', v.strip() == 'el teléfono desocupado', repr(v))
        await di(pg, 'mate maldición de Lane Smith'); await di(pg, 'identifica la tanda', 1200)
        v = await pg.input_value('#dictado')
        rep('Tandas', '«identifica la tanda» apaga el micrófono e identifica', 'identifica' not in v and not await pg.evaluate("document.querySelector('#resultado').hidden"), repr(v))
        rep('Tandas', 'al apagar el micrófono de la tanda, el control por voz vuelve a escuchar', await pg.evaluate('VozAccesible.encendido && !VozAccesible.pausado'))
        n = await pg.evaluate("document.querySelectorAll('#resultado li, #resultado tr, #resultado .libro').length")
        rep('Tandas', 'la tanda identificada tiene los 2 títulos', n >= 2, str(n))
        await revisar_ayuda(pg, 'Tandas', 'Tandas de acomodo', ['borra el último título', 'identifica la tanda', 'dicta la tanda'])
        rep('Tandas', 'sin errores', not errs, str(errs[:2])); await c.close()

        # ---------------- El cajero
        c, pg, errs = await nueva(br, 'El-cajero-de-las-operaciones-b-sicas/juego/index.html')
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(700)
        await pg.evaluate('VozAccesible.encender()'); await pg.wait_for_timeout(300)
        await di(pg, 'resta'); rep('Cajero', '«resta» elige el juego de resta', await pg.is_checked('input[name=modo][value=resta]'))
        await di(pg, 'suma'); await di(pg, 'un jugador'); await di(pg, 'dos dados'); await di(pg, 'empezar', 900)
        rep('Cajero', '«empezar» abre el juego', await pg.evaluate("!document.querySelector('#pantalla-juego').hidden"))
        LETRA = {2: 'dos', 3: 'tres', 4: 'cuatro', 5: 'cinco', 6: 'seis', 7: 'siete', 8: 'ocho', 9: 'nueve', 10: 'diez', 11: 'once', 12: 'doce'}
        PART = "JSON.parse(localStorage.getItem('cajero.partida.v1'))"
        await di(pg, 'tira los dados', 2200)
        p0 = await pg.evaluate(PART)
        rep('Cajero', '«tira los dados»', p0 and p0['fase'] == 'contar', p0 and p0['fase'])
        suma = sum(p0['dados'])
        await di(pg, f'salieron {LETRA[suma]}', 1800)
        p1 = await pg.evaluate(PART)
        rep('Cajero', f'«salieron {LETRA[suma]}» (número dicho con letra)', p1['fase'] != 'contar', p1['fase'])
        pasos = []
        for _ in range(6):
            p1 = await pg.evaluate(PART)
            if p1['fase'] == 'canje': await di(pg, 'canjea', 1800); pasos.append('canjea')
            elif p1['fase'] == 'verificar':
                f = p1['jugadores'][0]['fichas']; t = f['amarillas'] * 100 + f['rojas'] * 10 + f['azules']
                await di(pg, f'tengo {t}', 1800); pasos.append(f'tengo {t}')
            else: break
        p2 = await pg.evaluate(PART)
        rep('Cajero', 'turno completo por voz (contar, canjear y verificar)', p2['fase'] == 'tirar' and len(p2['jugadores'][0]['registro']) == 1, f"{pasos} -> {p2['fase']}")
        await revisar_ayuda(pg, 'Cajero', 'El cajero', ['tira los dados', 'salieron siete', 'canjea', 'paga'])
        rep('Cajero', 'sin errores', not errs, str(errs[:2])); await c.close()

        await br.close()
    print(f'\n{sum(R)} de {len(R)} correctas')

try: asyncio.run(main())
finally: SRV.terminate()
