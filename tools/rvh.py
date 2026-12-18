import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
cases=json.loads(sys.argv[1]);out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1200,'height':900});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    ims=[]
    for cs in cases:
        key,phi,bv,night=cs[:4];hl=cs[4] if len(cs)>4 else None
        pg.goto('file:///home/claude/work/test.html');pg.wait_for_timeout(500)
        pg.evaluate("""([k,phi,bv,night,hl])=>{const T=window.__t;T.bs(bv);const g=k.startsWith('nok')?T.GEN.nok:T.GEN.ves;for(const x in T.GEN)T.GEN[x]=n=>g(night);for(let i=0;i<8000;i++){T.next();const Q=T.Q();if(Q.v&&Q.kind=='ves'&&(Q.cat=='nok')==k.startsWith('nok')){Q.v.k=k;Q.v.phi=phi;Q.v.var=0;Q.v.hl=hl;Q._sig=null;Q.night=night;break}}}""",[key,phi,bv,night,hl])
        pg.wait_for_timeout(450);pg.screenshot(path='/tmp/c.png',clip={'x':30,'y':170,'width':750,'height':390});ims.append(Image.open('/tmp/c.png').copy())
    print(errs);b.close()
n=len(ims);cols=2;rows=(n+1)//2;W,H=ims[0].size
c=Image.new('RGB',(W*cols,H*rows),'white')
for i,im in enumerate(ims):c.paste(im,((i%cols)*W,(i//cols)*H))
c.save(out)
