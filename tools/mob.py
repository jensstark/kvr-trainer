from playwright.sync_api import sync_playwright
from PIL import Image
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/work/test.html');pg.wait_for_timeout(800)
    for i,(gen,needle,night) in enumerate([('hh','HADAG',False),('ves',None,False)]):
        pg.goto('file:///home/claude/work/test.html');pg.wait_for_timeout(800)
        pg.evaluate("""([gen,needle,night])=>{const T=window.__t;const g=gen=='hh'?genHH:T.GEN.ves;for(const x in T.GEN)T.GEN[x]=()=>g(night);T.bs(false);for(let i=0;i<300;i++){T.next();const Q=T.Q();if(needle?Q.sit.includes(needle):(Q.v&&Q.v.k=='trawl'))return}}""",[gen,needle,night])
        pg.wait_for_timeout(1200);pg.screenshot(path=f'/mnt/user-data/outputs/mobil-{i+1}.png',full_page=True)
    b.close()
print(errs)
