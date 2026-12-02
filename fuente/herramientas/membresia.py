"""Prueba del plan gratis y la membresía de NoteKiebres (y de que Organizatones no cambia).
Uso: python3 fuente/herramientas/membresia.py carpeta_con_las_apps/   (necesita Playwright y Chrome)"""
import asyncio, subprocess, time, sys
from playwright.async_api import async_playwright
RAIZ = sys.argv[1]
SRV = subprocess.Popen(['python3', '-m', 'http.server', '8783'], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
B = 'http://localhost:8783/'
NK = B + 'NoteKiebres/index.html'
OP = B + 'Organizatones_para_Preguntones/index.html'
FAKE = """window.webkitSpeechRecognition=window.SpeechRecognition=class{start(){window.__rec=this}stop(){}abort(){}};
window.__decir=t=>window.__rec.onresult({resultIndex:0,results:[Object.assign([{transcript:t}],{isFinal:true})]});"""
ok = fallas = 0
def rev(nombre, cond):
    global ok, fallas
    if cond: ok += 1
    else: fallas += 1; print('FALLA:', nombre)

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for vp in [(1280, 860), (390, 780)]:
            c = await br.new_context(viewport={'width': vp[0], 'height': vp[1]}, is_mobile=vp[0] < 500)
            await c.add_init_script(FAKE); pg = await c.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            ev = pg.evaluate; t = f'[{vp[0]}] '
            async def ir(h): await ev(f"location.hash='{h}'"); await pg.wait_for_timeout(350)
            await pg.goto(NK); await pg.wait_for_timeout(700)
            rev(t+'chip «Plan gratis»', await ev("(document.querySelector('.nk-chip')||{}).textContent==='Plan gratis'"))
            rev(t+'portada dice para quién es', await ev("/docentes/.test(document.querySelector('.nkp').textContent)&&/madres y padres/.test(document.querySelector('.nkp').textContent)"))
            await ir('#organizadores')
            rev(t+'5 tarjetas «Construye gratis»', await ev("document.querySelectorAll('.nk-libre').length===5"))
            # organizador gratis: se construye
            await ir('#org-01')
            rev(t+'org 1 sin velo', await ev("!document.querySelector('#nkvelo')"))
            await ev("document.querySelector('[data-mo=\"2\"]').click()"); await pg.wait_for_timeout(200)
            rev(t+'org 1 entra a Construye', await ev("!document.querySelector('#modal').classList.contains('show')&&!document.querySelector('#etps').hidden"))
            # organizador con candado
            await ir('#org-05')
            rev(t+'org 5 con velo', await ev("!!document.querySelector('#nkvelo')"))
            await ev("document.querySelector('[data-mo=\"2\"]').click()"); await pg.wait_for_timeout(200)
            rev(t+'org 5: Construye ofrece membresía', await ev("document.querySelector('#modal').classList.contains('show')&&!!document.querySelector('.nk-dlg')&&/Construir en/.test(document.querySelector('.nk-que').textContent)"))
            rev(t+'org 5: no cambió de momento', await ev("document.querySelector('#etps').hidden"))
            await ev("document.querySelector('[data-nk=\"x\"].pri').click()"); await pg.wait_for_timeout(150)
            rev(t+'«Ahora no» cierra', await ev("!document.querySelector('#modal').classList.contains('show')"))
            await ev("document.querySelector('[data-mo=\"1\"]').click()"); await pg.wait_for_timeout(150)
            rev(t+'org 5: Comprende sí se abre', await ev("!document.querySelector('#modal').classList.contains('show')"))
            await ev("document.querySelector('#va-mic')&&document.querySelector('#va-mic').click()"); await pg.wait_for_timeout(200)
            antes = await ev("localStorage.getItem(Object.keys(localStorage).find(k=>/:5$/.test(k))||'x')")
            await ev("window.__decir&&window.__rec&&__decir('agrega otra categoría')"); await pg.wait_for_timeout(300)
            rev(t+'org 5: la voz no construye sin membresía', await ev("document.querySelector('#modal').classList.contains('show')") and antes == await ev("localStorage.getItem(Object.keys(localStorage).find(k=>/:5$/.test(k))||'x')"))
            await ev("document.querySelector('#modal').classList.remove('show')")
            # retos, juego, avance, cuaderno
            await ir('#retos')
            rev(t+'retos: 3 de muestra', await ev("/Situación 1 de 3/.test(document.body.innerText)&&!!document.querySelector('.nk-muestra')"))
            await ir('#juego')
            rev(t+'juego bloqueado', await ev("/🔒/.test(document.querySelector('h1').textContent)"))
            await ir('#evaluador')
            rev(t+'Mi avance bloqueado', await ev("/Mi avance/.test(document.querySelector('h1').textContent)&&!!document.querySelector('.nk-precio')"))
            # imprimir con candado
            await ir('#org-01'); await ev("document.querySelector('[data-mo=\"2\"]').click()"); await pg.wait_for_timeout(150)
            await ev("document.querySelector('#etps [data-et=\"6\"]').click()"); await pg.wait_for_timeout(200)
            await ev("document.querySelector('#img2').click()"); await pg.wait_for_timeout(200)
            rev(t+'Guardar como imagen ofrece membresía', await ev("/Guardar como imagen/.test((document.querySelector('.nk-que')||{}).textContent||'')"))
            # activar (vista previa)
            await ev("document.querySelector('[data-nk=\"anual\"]').click()"); await pg.wait_for_timeout(400)
            rev(t+'membresía anual guardada', await ev("JSON.parse(localStorage.getItem('nk:membresia')).plan==='anual'"))
            await ir('#organizadores')
            rev(t+'chip «Miembro»', await ev("/Miembro/.test(document.querySelector('.nk-chip').textContent)"))
            await ir('#org-05')
            rev(t+'org 5 sin velo como miembro', await ev("!document.querySelector('#nkvelo')"))
            await ev("document.querySelector('[data-mo=\"2\"]').click()"); await pg.wait_for_timeout(200)
            rev(t+'org 5: Construye abierto', await ev("!document.querySelector('#modal').classList.contains('show')&&!document.querySelector('#etps').hidden"))
            await ir('#retos')
            rev(t+'retos completos', await ev("!/Situación 1 de 3\\b/.test(document.body.innerText)&&!document.querySelector('.nk-muestra')"))
            await ir('#evaluador')
            rev(t+'Mi avance abierto', await ev("!/🔒/.test(document.querySelector('h1').textContent)"))
            await ir('#membresia')
            rev(t+'página de membresía', await ev("/membresía anual/.test(document.body.innerText)&&!!document.querySelector('[data-nk=\"gratis\"]')"))
            await ev("document.querySelector('[data-nk=\"gratis\"]').click()"); await pg.wait_for_timeout(300)
            rev(t+'volver al plan gratis', await ev("localStorage.getItem('nk:membresia')===null&&!!document.querySelector('.nk-precio')"))
            rev(t+'sin errores NK', not errs)
            if errs: print(errs[:3])
            # Organizatones: sin candados ni chip
            await pg.goto(OP); await pg.wait_for_timeout(700); errs.clear()
            rev(t+'Organizatones sin chip', await ev("!document.querySelector('.nk-chip')"))
            await ev("location.hash='#org-05'"); await pg.wait_for_timeout(350)
            await ev("document.querySelector('[data-mo=\"2\"]').click()"); await pg.wait_for_timeout(200)
            rev(t+'Organizatones construye sin candado', await ev("!document.querySelector('#nkvelo')&&!document.querySelector('#modal').classList.contains('show')"))
            await ev("location.hash='#evaluador'"); await pg.wait_for_timeout(350)
            rev(t+'Organizatones evaluador abierto', await ev("!/🔒/.test(document.body.innerText)"))
            rev(t+'sin errores Organizatones', not errs)
            await c.close()
        await br.close()
    print(f'{ok}/{ok+fallas} correctas')

try: asyncio.run(main())
finally: SRV.terminate()
