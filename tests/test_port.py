import os, asyncio, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
from playwright.async_api import async_playwright
exec(open(os.path.join(HERE,'test_stu.py')).read().split('async def open_page')[0].split('import asyncio, json')[1].replace('from playwright.async_api import async_playwright',''))
INIT = "window.__BS_ENABLE_TEST=true;"
async def main():
    res=[]
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await br.new_context(viewport={"width":1280,"height":900}); await ctx.route("**/*",lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
        page=await ctx.new_page(); errs=[]; page.on("pageerror",lambda e: errs.append(str(e)))
        await ctx.add_init_script(FAKE+";"+INIT)
        await page.goto("file://"+ROOT+"/index.html")
        await page.evaluate("sessionStorage.setItem('__sess',JSON.stringify({user:{id:'t1',email:'x@x.com',user_metadata:{full_name:'Test User'}}}));sessionStorage.setItem('__role','teacher')")
        for _ in range(3):
            await page.reload(); await page.wait_for_timeout(1500)
            if await page.evaluate('window.__BS_TEST.signedIn()'): break
        await page.wait_for_function('window.__BS_TEST.signedIn()', timeout=20000)   # sign-in can be slow on this large page
        d=await page.evaluate("""({hard:Object.keys(BS.hardSets.listening).map(Number), n:Object.values(BS.hardSets.listening).map(h=>h.variants.map(v=>v.reduce((a,b)=>a+(b.items||b.qs).length,0)).join('/')),
          vocab:BS.sections.listening.days.filter(d=>d.stages.some(s=>s.kind==='vocab')).map(d=>d.n), bonus:Object.keys(BS.bonus.reading).map(Number), days:BS.sections.reading.days.map(d=>d.n)})""")
        res.append(("hard sets on Listening Days 2-16", d["hard"]==list(range(2,17))))
        res.append(("each hard set has two 60-question versions", set(d["n"])=={"60/60"}))
        q=await page.evaluate("""(()=>{let n=0,lo=0,sh=0,thin=0;for(let d=6;d<=16;d++)for(const v of BS.hardSets.listening[d].variants)for(const b of v)for(const q of b.qs){n++;const L=q.o[0].length,w=q.o.slice(1).map(x=>x.length);if(L>Math.max(...w))lo++;if(L<Math.min(...w))sh++;if(q.why.length<60||q.why.startsWith('The recording supports'))thin++}return {n,lo:lo/n,sh:sh/n,thin}})()""")
        res.append(("Days 6-16: the key's length gives nothing away", q["n"]==1320 and .15<=q["lo"]<=.32 and .15<=q["sh"]<=.32))
        res.append(("Days 6-16: every question has a written explanation", q["thin"]==0))
        res.append(("daily vocabulary on Days 2-16", d["vocab"]==list(range(2,17))))
        res.append(("reading extra sets Days 9-15", d["bonus"]==list(range(9,16))))
        res.append(("reading still has exactly 17 days", d["days"]==list(range(1,18))))
        async def go(v): await page.evaluate("window.__BS_TEST.go(%s)"%json.dumps(v)); await page.wait_for_timeout(500)
        await page.evaluate("window.__BS_TEST.S().teacher=true")
        for n in range(9,16):
            await go({"name":"bonus","sec":"reading","day":n})
            res.append(("reading extra set Day %d renders"%n, await page.locator("section.stage").count()>=5 and "Daily exposure: timed read" in await page.inner_text("main")))
        await page.screenshot(path="/tmp/port_bonus.png")
        for n in (6,16):
            await go({"name":"hard","sec":"listening","day":n}); res.append(("hard set Day %d renders"%n, "Extra Hard Set" in await page.inner_text("main")))
        await go({"name":"sec","sec":"listening","day":7}); res.append(("vocabulary cards render", await page.locator(".vocab-card").count()==15))
        await page.locator(".vocab-grid").first.screenshot(path="/tmp/port_vocab.png")
        await go({"name":"sim"}); res.append(("simulator lists 24 tests (23 + the Writing I final evaluation)", await page.locator(".sim-card").count()==24))
        for n in range(16,24):
            ok=await page.evaluate("""n=>new Promise(r=>{const s=document.createElement('script');s.src='tests/t'+n+'.js';s.onload=()=>{const T=window.BS_TESTS[n];const c=a=>a.reduce((x,b)=>x+(b.t==='cw'?10:b.t==='cr'?1:b.qs.length),0);
              r(JSON.stringify([c(T.reading.m1),c(T.reading.up),c(T.reading.down),c(T.listening.m1),c(T.listening.up),c(T.listening.down),T.writing.bas.length,T.speaking.lr.items.length,T.speaking.iv.qs.length]))};s.onerror=()=>r('fail');document.head.append(s)})""",n)
            res.append(("test %d loads with the standard item counts"%n, ok=="[20,20,20,18,16,16,10,7,4]"))
            if ok!="[20,20,20,18,16,16,10,7,4]": print(n,ok)
        # gating rules for students
        g=await page.evaluate("""(()=>{const T=window.__BS_TEST,S=T.S();S.teacher=false;T.setAcc({listening:{mode:'open',s:'',e:''}});const o={};
          const set=(n,at)=>S.days['listening-'+n]={done:true,at};
          S.days={};S.hard={};set(6,'2027-01-10T10:00:00Z');o.newGate=T.isUnlocked('listening',7);
          S.days={};set(6,'2026-11-01T10:00:00Z');o.old=T.isUnlocked('listening',7);
          S.days={};set(2,'2026-11-01T10:00:00Z');o.day2=T.isUnlocked('listening',3);S.teacher=true;return o})()""")
        res.append(("a newly finished Day 6 needs the hard set", g["newGate"] is False))
        res.append(("a Day 6 finished earlier is not locked again", g["old"] is True))
        res.append(("Days 2-5 keep the old rule", g["day2"] is False))
        b=await page.evaluate("""(()=>{const T=window.__BS_TEST,S=T.S();S.teacher=false;T.setAcc({reading:{mode:'open',s:'',e:''}});S.days={};T.go({name:'bonus',sec:'reading',day:9});const a=document.querySelector('main').innerText.includes('Finish Day 9 first');
          S.days['reading-9']={done:true,at:'2027-01-01T00:00:00Z'};T.go({name:'bonus',sec:'reading',day:9});const b=document.querySelectorAll('section.stage').length;S.teacher=true;return [a,b]})()""")
        res.append(("student: extra set waits for its day, then opens", b[0] and b[1]>=5))
        res.append(("no page errors", not errs))
        if errs: print(errs[:5])
        await br.close()
    for k,v in res: print(("PASS " if v else "FAIL ")+k)
    print("ALL PASS" if all(v for _,v in res) else "SOME FAIL")
asyncio.run(main())
