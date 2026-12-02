"""Auditoría del tablero en los 26 organizadores de las tres aplicaciones.
Uso: python3 fuente/herramientas/tablero.py carpeta_con_las_apps/   (necesita Playwright y Chrome)

Por cada organizador revisa:
  - que cada forma (A, B, C) se arme con ejemplo y en blanco sin errores ni flechas sueltas;
  - que toda pieza usada en las formas esté en la paleta (si no, después de «Vaciar» no se podría rearmar);
  - que cada pieza de la paleta se agregue, acepte las acciones de su barra (filas, columnas, duplicar…) y se quite;
  - que con el tablero vacío aparezca el aviso con «Plantilla en blanco», y que ese botón vuelva a armarlo;
  - que el botón «🧩 Piezas» abra el panel con todas las piezas del organizador.
No modifica las apps: trabaja con copias temporales que llevan una sonda para leer el estado interno."""
import asyncio, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from playwright.async_api import async_playwright

RAIZ = Path(sys.argv[1]).resolve()
APPS = {'NoteKiebres': 'NoteKiebres/index.html', 'Organizatones (grado)': 'Organizatones_para_Preguntones/index.html',
        'Organizatones (colores)': 'Organizatones_para_Preguntones/por-colores.html'}
MARCA = "setTimeout(abRevisa,3000);\n}\n</script>"

JS = r"""
(n)=>{const R={err:[],faltan:[]};const o=ORGS[n-1];const pal=Object.assign({},o.kinds,GK);const usados=new Set();
 o.forms.forEach((f,fi)=>{for(const bl of [false,true]){try{const b=buildForm(o,fi,bl);b.P.forEach(p=>usados.add(p.k));S.P=b.P;S.C=b.C;render();
   b.C.forEach(c=>{if(!b.P.find(p=>p.id===c.a)||!b.P.find(p=>p.id===c.b))R.err.push(`forma ${'ABC'[fi]}: flecha suelta`)})}
  catch(e){R.err.push(`forma ${'ABC'[fi]} ${bl?'en blanco':'con ejemplo'}: ${e.message}`)}}});
 usados.forEach(k=>{if(!pal[k])R.faltan.push(k)});
 S.P=[];S.C=[];render();
 const v=document.querySelector('#vacio');if(!v||v.hidden||!v.querySelector('[data-blank="1"]'))R.err.push('tablero vacío sin aviso para rearmar');
 for(const kk of Object.keys(pal)){try{addPiece(kk);const p=S.P[S.P.length-1];S.sel=p.id;render();
   for(const b of document.querySelectorAll('#selbar [data-sa]')){const a=b.dataset.sa;if(['edit','from','desel','color','font','del'].includes(a))continue;try{S.sel=p.id;selAct(a)}catch(e){R.err.push(`pieza ${kk}, acción ${a}: ${e.message}`)}}
   minusPiece(kk);if(S.P.some(q=>q.id===p.id))R.err.push(`no se pudo quitar ${kk}`)}catch(e){R.err.push(`agregar ${kk}: ${e.message}`)}}
 S.P=[];S.C=[];S.undo=[];render();document.querySelector('#vacio [data-blank="1"]').click();
 if(S.P.length!==buildForm(o,Math.max(0,'ABC'.indexOf(S.form||'A')),true).P.length)R.err.push('«Plantilla en blanco» no rearmó el organizador');
 document.querySelector('.pzb').click();const pz=document.querySelector('#pzpop');
 if(!pz||pz.hidden)R.err.push('«🧩 Piezas» no abrió el panel');else{const n2=pz.querySelectorAll('.pal li').length;if(n2!==Object.keys(pal).length)R.err.push(`el panel muestra ${n2} de ${Object.keys(pal).length} piezas`)}
 return R}
"""


async def main():
    tmp = Path(tempfile.mkdtemp())
    for rel in APPS.values():
        dst = tmp / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        s = (RAIZ / rel).read_text(encoding='utf-8')
        if s.count(MARCA) != 1:
            sys.exit(f'No encontré el final del programa en {rel}')
        dst.write_text(s.replace(MARCA, "setTimeout(abRevisa,3000);\nwindow.__ev=x=>eval(x);\n}\n</script>"), encoding='utf-8')
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8773'], cwd=tmp, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    fallas = 0
    try:
        async with async_playwright() as p:
            br = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))
            for nombre, rel in APPS.items():
                pg = await br.new_page(viewport={'width': 1366, 'height': 800})
                errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                malos = 0
                for n in range(1, 27):
                    await pg.goto(f'http://localhost:8773/{rel}#org-{n:02d}')
                    await pg.evaluate('localStorage.clear()')
                    await pg.reload()
                    await pg.wait_for_timeout(300)
                    r = await pg.evaluate("([src,n])=>__ev('('+src+')('+n+')')", [JS, n])
                    prob = r['err'] + [f'pieza sin paleta: {k}' for k in r['faltan']] + errs
                    errs.clear()
                    if prob:
                        malos += 1
                        print(f'  ❌ {nombre} · {n:02d}: ' + '; '.join(prob[:6]))
                print(f'{nombre}: {26 - malos} de 26 organizadores sin problemas')
                fallas += malos
                await pg.close()
            await br.close()
    finally:
        srv.terminate()
        shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(1 if fallas else 0)

asyncio.run(main())
