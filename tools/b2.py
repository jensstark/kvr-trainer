from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/work/test.html');pg.wait_for_timeout(1500)
    r=pg.evaluate("""()=>{let n=0,t=0,e=[];for(let i=0;i<3000;i++){try{const q=window.__t.GEN[['ves','mark','pass','dec','vtg','fog','sss','nok'][i%8]](Math.random()<.5);if(/Tagfahrzeit|Bordzeit/.test(q.sit+q.prompt))t++;n++}catch(x){e.push(String(x))}}return [n,t,e.slice(0,3)]}""")
    print(r,errs)
    b.close()
