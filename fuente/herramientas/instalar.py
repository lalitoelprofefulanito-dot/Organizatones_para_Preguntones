"""Prueba de instalación (v19) de Organizatones por grado, por colores y NoteKiebres.
Revisa con Chrome que cada página sea instalable (manifiesto, íconos, sw.js), el aviso y el botón «📲 Instalar la app»,
los pasos para iPhone, «Ahora no», que no se ofrezca dentro de la app instalada y que abra sin internet.
Uso: python3 fuente/herramientas/instalar.py carpeta_con_las_apps/   (Playwright + Chrome; ruta de Chrome en la variable CHROME)"""
import asyncio,subprocess,time,sys,os,tempfile
from playwright.async_api import async_playwright
RAIZ=sys.argv[1]
SRV=subprocess.Popen([sys.executable,'-m','http.server','8799'],cwd=RAIZ,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
B='http://localhost:8799/'
APPS={'Organizatones':'Organizatones_para_Preguntones/index.html','Por colores':'Organizatones_para_Preguntones/por-colores.html','NoteKiebres':'NoteKiebres/index.html'}
FALSO="""window.__p=0;window.__aviso=()=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=()=>{window.__p++};e.userChoice=Promise.resolve({outcome:'dismissed'});dispatchEvent(e)};"""
IOS="""delete Window.prototype.onbeforeinstallprompt;delete window.onbeforeinstallprompt;addEventListener("beforeinstallprompt",e=>e.stopImmediatePropagation(),true);"""
APP_INST="""const mm=matchMedia.bind(window);window.matchMedia=q=>/display-mode: standalone/.test(q)?{matches:true,addEventListener(){},removeEventListener(){}}:mm(q);"""
R=[]
def rep(n,ok,d=''):R.append(ok);print(('✓' if ok else '✗'),n,('' if ok else d))
async def main():
  async with async_playwright() as p:
    CH=os.environ.get('CHROME','/usr/bin/google-chrome')
    for app,url in APPS.items():
      # Chrome: instalable, aviso solo en el inicio, botón al pie, «Ahora no»
      c=await p.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path=CH,viewport={'width':390,'height':780});await c.add_init_script(FALSO)
      pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(B+url);await pg.wait_for_timeout(2500)
      cdp=await c.new_cdp_session(pg);e=await cdp.send('Page.getInstallabilityErrors')
      rep(f'{app}: Chrome la reconoce como instalable',not e['installabilityErrors'],str(e))
      await pg.evaluate('__aviso()');await pg.wait_for_timeout(200)
      rep(f'{app}: el inicio ofrece instalarla, dentro de la página',await pg.locator('.inst-sitio .inst-oferta').count()==1 and await pg.evaluate("getComputedStyle(document.querySelector('.inst-oferta')).position")=='static')
      rep(f'{app}: el pie trae «📲 Instalar la app»',await pg.locator('.inst-pie:not([hidden])').count()==1)
      await pg.click('.inst-oferta [data-z=instalar]');await pg.wait_for_timeout(200)
      rep(f'{app}: «Instalar» abre el aviso de instalación del navegador',await pg.evaluate('__p')==1)
      await pg.evaluate("location.hash='#organizadores'");await pg.wait_for_timeout(400)
      rep(f'{app}: en otras páginas solo queda el botón del pie',await pg.locator('.inst-oferta').count()==0 and await pg.locator('.inst-pie:not([hidden])').count()==1)
      await pg.evaluate("location.hash=''");await pg.wait_for_timeout(400);await pg.click('[data-z=instno]');await pg.wait_for_timeout(200)
      await pg.reload();await pg.wait_for_timeout(800);await pg.evaluate('__aviso()');await pg.wait_for_timeout(200)
      rep(f'{app}: «Ahora no» se recuerda y el botón del pie sigue',await pg.locator('.inst-oferta').count()==0 and await pg.locator('.inst-pie:not([hidden])').count()==1)
      # sin internet
      await c.set_offline(True);await pg.reload();await pg.wait_for_timeout(800)
      rep(f'{app}: abre sin internet',await pg.locator('.mosaic, .nkh, .hcard, .shero').count()>=1)
      await c.set_offline(False);rep(f'{app}: sin errores de JavaScript',not errs,str(errs[:2]))
      await c.close()
      # iPhone: pasos de Safari
      c=await p.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path=CH,viewport={'width':390,'height':780},is_mobile=True,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1');await c.add_init_script(IOS)
      pg=await c.new_page();await pg.goto(B+url);await pg.wait_for_timeout(900)
      await pg.click('.inst-oferta [data-z=instalar]');await pg.wait_for_timeout(300);t=await pg.inner_text('#modal')
      rep(f'{app}: en iPhone explica «Compartir → Agregar a pantalla de inicio»','Compartir' in t and 'Agregar a pantalla de inicio' in t,t[:120])
      await c.close()
      # ya instalada: no se ofrece
      c=await p.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path=CH,viewport={'width':390,'height':780});await c.add_init_script(FALSO+APP_INST)
      pg=await c.new_page();await pg.goto(B+url);await pg.wait_for_timeout(900);await pg.evaluate('__aviso()');await pg.wait_for_timeout(200)
      rep(f'{app}: abierta como app instalada, no ofrece instalarse',await pg.locator('.inst-oferta').count()==0 and await pg.locator('.inst-pie:not([hidden])').count()==0)
      await c.close()
try: asyncio.run(main())
finally: SRV.terminate()
print(f"\n{sum(R)} de {len(R)} comprobaciones correctas.")
