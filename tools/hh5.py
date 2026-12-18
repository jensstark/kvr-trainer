from playwright.sync_api import sync_playwright
from PIL import Image
ims=[];errs=[]
cases=[('querab Seemannshöft',0),('aus dem Köhlfleet aus und willst elbab',0)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1200,'height':1100})
    pg.on('pageerror',lambda e:errs.append(str(e)))
    for needle,night in cases:
        pg.goto('file:///home/claude/work/test.html');pg.wait_for_timeout(400)
        pg.evaluate("""([needle,night])=>{const T=window.__t;for(const x in T.GEN)T.GEN[x]=()=>genHH(night);T.bs(false);for(let i=0;i<600;i++){T.next();const q=T.Q();if(q.sit.includes(needle)&&!!q.night==!!night)return}}""",[needle,night])
        pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/s.png');ims.append(Image.open('/tmp/s.png').crop((30,170,780,560)))
    b.close()
print(errs)
w,h=ims[0].size;im=Image.new('RGB',(w*2,h*4),'white')
for i,x in enumerate(ims):im.paste(x,((i%2)*w,(i//2)*h))
im.save('/tmp/hh5.png')
