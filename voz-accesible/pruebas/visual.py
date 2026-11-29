"""Auditoría visual del motor en ejemplo.html: la franja «Te escucho» no tapa la página (4 lugares × 2 tamaños × celular/computadora).
Uso, desde esta carpeta: python3 visual.py ../voz-accesible.js ../ejemplo.html"""
import asyncio,subprocess,time,sys,os,shutil
from playwright.async_api import async_playwright
M,EJ=sys.argv[1],sys.argv[2];import tempfile;T=tempfile.mkdtemp();shutil.copy(M,T+'/voz-accesible.js');shutil.copy(EJ,T+'/ejemplo.html')
SOL=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'solapes.js')).read()
FAKE=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audita.py')).read().split('FAKE="""')[1].split('"""')[0]
SRV=subprocess.Popen(['python3','-m','http.server','8792'],cwd=T,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'));malo=0;tot=0
    for vp in [(390,760),(1280,800)]:
      for pos in ['abajo-derecha','abajo-izquierda','arriba-derecha','arriba-izquierda']:
        for tam in ['normal','grande']:
          c=await b.new_context(viewport={'width':vp[0],'height':vp[1]});await c.add_init_script(FAKE);pg=await c.new_page()
          await pg.goto('http://localhost:8792/ejemplo.html');await pg.wait_for_timeout(200)
          await pg.evaluate(f"VozAccesible.configurar({{posicion:'{pos}',tamano:'{tam}'}});VozAccesible.encender()");await pg.wait_for_timeout(300)
          r=[]
          arr='arriba' in pos
          for y,todo in [('0',arr),('document.documentElement.scrollHeight',not arr)]:
            await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(150);r+=await pg.evaluate('('+SOL+')('+('true' if todo else 'false')+')')
          tot+=1
          if r: malo+=1;print('✗',vp,pos,tam,r[:4])
          await c.close()
    print(f'{tot-malo} de {tot} combinaciones sin texto tapado')
    await b.close()
asyncio.run(m());SRV.terminate()
