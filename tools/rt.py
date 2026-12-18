from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/work/test.html');pg.wait_for_timeout(800)
    for i in range(600):
        pg.evaluate("i=>{const T=window.__t;T.bs(i%3==0);T.next();const Q=T.Q();if(Q.v&&Q.v.phi!=null)Q.v.phi=(i*37)%360-180}",i);pg.wait_for_timeout(25)
    print(len(errs),errs[:3]);b.close()
