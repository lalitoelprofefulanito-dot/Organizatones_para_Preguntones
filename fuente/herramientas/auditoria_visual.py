"""Auditoría visual (v18): con el micrófono encendido, la franja «Te escucho» y el micrófono no tapan nada de Organizatones
(por grado y por colores) ni de NoteKiebres, en 9 pantallas y en la ventana de ayuda, en celular y computadora.
Uso: python3 fuente/herramientas/auditoria_visual.py carpeta_con_las_apps/   (Playwright + Chrome; ruta de Chrome en la variable CHROME)"""
import asyncio,subprocess,time,sys,os,pathlib
from playwright.async_api import async_playwright
RAIZ=sys.argv[1];SOL=open(pathlib.Path(__file__).with_name('solapes.js')).read()
EXTREMO="""(arriba)=>{const L=[document.scrollingElement,...document.querySelectorAll('*')].filter(e=>{if(e===document.scrollingElement)return true;const o=getComputedStyle(e).overflowY;return(o==='auto'||o==='scroll')&&e.scrollHeight>e.clientHeight+2});L.forEach(e=>e.scrollTop=arriba?0:e.scrollHeight)}"""
FAKE="try{localStorage.setItem('nk:membresia','{"plan":"anual","simulada":1}')}catch(e){};window.webkitSpeechRecognition=window.SpeechRecognition=class{start(){window.__rec=this}stop(){}abort(){}};"
SRV=subprocess.Popen([sys.executable,'-m','http.server','8796'],cwd=RAIZ,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
APPS={'Organizatones':'Organizatones_para_Preguntones/index.html','Por colores':'Organizatones_para_Preguntones/por-colores.html','NoteKiebres':'NoteKiebres/index.html'}
RUTAS=['','#org-05','#organizadores','#retos','#evaluador','#lecturas','#metodo','#clases','#cuaderno']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'));tot=mal=0
    for app,url in APPS.items():
      for vp in [(390,760),(1280,800)]:
        c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},is_mobile=vp[0]<500);await c.add_init_script(FAKE);pg=await c.new_page()
        await pg.goto('http://localhost:8796/'+url);await pg.wait_for_timeout(500)
        for ruta in RUTAS:
          await pg.evaluate(f"location.hash='{ruta}'");await pg.wait_for_timeout(400)
          if not await pg.evaluate("document.querySelector('#va-mic')&&document.querySelector('#va-mic').classList.contains('on')"):
            if await pg.evaluate("!!document.querySelector('#va-mic')"): await pg.evaluate("document.querySelector('#va-mic').click()");await pg.wait_for_timeout(200)
          r=[]
          for extremo,todo in [(True,False),(False,True)]:
            await pg.evaluate(EXTREMO,extremo);await pg.wait_for_timeout(150);r+=await pg.evaluate('('+SOL+')('+('true' if todo else 'false')+')')
          tot+=1
          if r: mal+=1;print('✗',app,vp[0],ruta or '#inicio',r[:4])
        await pg.evaluate("document.querySelector('[data-vz=ayuda]').click()");await pg.wait_for_timeout(400)
        r=[]
        for extremo in [True,False]:
          await pg.evaluate(EXTREMO,extremo);await pg.wait_for_timeout(150);r+=await pg.evaluate('('+SOL+')(true,"#modal")')
        tot+=1
        if r: mal+=1;print('✗',app,vp[0],'ventana de ayuda',r[:4])
        await c.close()
    print(f'{tot-mal} de {tot} pantallas sin nada tapado')
    await b.close()
try: asyncio.run(main())
finally: SRV.terminate()
