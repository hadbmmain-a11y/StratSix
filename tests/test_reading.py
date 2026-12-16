import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
import asyncio, json, sys
from playwright.async_api import async_playwright
exec(open(os.path.join(HERE,'test_stu.py')).read().split('async def open_page')[0].split('import asyncio, json')[1].replace('from playwright.async_api import async_playwright',''))
bad = []
def chk(name, cond, info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: bad.append(name)
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await br.new_context(viewport={'width':1200,'height':900}); await ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
        page = await ctx.new_page(); errs = []; page.on("pageerror", lambda e: errs.append(str(e)))
        await ctx.add_init_script(FAKE)
        await page.goto("file://"+ROOT+"/index.html"); await page.wait_for_timeout(500)
        await page.evaluate("sessionStorage.setItem('__sess',JSON.stringify({user:{id:'u1',email:'a@x.com',user_metadata:{full_name:'Ana Perez'}}}));sessionStorage.setItem('__role','student')")
        for _ in range(3):
            await page.reload(); await page.wait_for_timeout(1000)
            if await page.evaluate('window.__BS_TEST && window.__BS_TEST.signedIn()'): break
        r = await page.evaluate("""()=>{ const w=BS.sections.writing2.days, o={};
          w.forEach(d=>{ let n=0, t=0; d.stages.forEach(s=>s.blocks.forEach(b=>{ if(b.t==='write'&&b.kind==='discussion'){ t++; if(b.reading) n++; } })); o[d.n]=[n,t]; }); return o; }""")
        chk("Day 1: all 3 discussions have a reading", r["1"]==[3,3], r["1"])
        chk("Day 2: all 3 discussions have a reading", r["2"]==[3,3], r["2"])
        chk("every discussion on all 17 days has a reading", all(a==b and b>0 for a,b in r.values()) and len(r)==17, r)
        ids = await page.evaluate("""()=>{ const o={}; BS.sections.writing2.days.forEach(d=>d.stages.forEach(s=>s.blocks.forEach(b=>{ if(b.reading&&b.reading.id){ (o[b.reading.id]=o[b.reading.id]||[]).push(d.n); } }))); return o; }""")
        chk("repeated topic shares one reading (parking: Days 14, 16, 17)", ids.get("t40")==[14,16,17], ids.get("t40"))
        chk("44 distinct topics on Days 3-17 plus 6 on Days 1-2", len(ids)==41, len(ids))
        rd = await page.evaluate("""()=>{ const b=[]; BS.sections.writing2.days.slice(0,2).forEach(d=>d.stages.forEach(s=>s.blocks.forEach(x=>{ if(x.reading) b.push([x.reading.title, x.reading.text.split(/\\s+/).length, x.reading.vocab.length]); }))); return b; }""")
        chk("readings of about 200 words", len(rd)==6 and all(180<=w<=225 for _,w,_ in rd), rd)
        chk("each reading has key vocabulary", all(v>=2 for _,_,v in rd), rd)
        await page.evaluate("(()=>{const T=window.__BS_TEST; T.S().teacher=false; T.setAcc({writing2:{mode:'open',s:'',e:''}}); T.go({name:'sec',sec:'writing2',day:1}); })()")
        await page.wait_for_timeout(800)
        n = await page.evaluate("document.querySelectorAll('.rg-bar').length"); chk("3 reading bars on Day 1", n==3, n)
        reqs = await page.evaluate("[...document.querySelectorAll('.req-list li')].map(x=>x.innerText)")
        chk("checklist lists 'read the background' three times", sum('read the background' in x for x in reqs)==3, reqs)
        hid = await page.evaluate("[...document.querySelectorAll('.rg-bar')].map(b=>b.nextElementSibling.nextElementSibling.hidden)")
        chk("discussion hidden until read", all(hid), hid)
        # open the first reading: button disabled until the 2-minute timer ends
        await page.evaluate("document.querySelector('.rg-bar button').click()")
        await page.wait_for_timeout(300)
        st = await page.evaluate("({dis:document.querySelector('.rg-foot .btn.primary').disabled, clock:document.querySelector('.rg-clock').textContent})")
        chk("button disabled at 2:00", st["dis"] and st["clock"]=="2:00", st)
        await page.wait_for_timeout(2300)
        st = await page.evaluate("({dis:document.querySelector('.rg-foot .btn.primary').disabled, clock:document.querySelector('.rg-clock').textContent})")
        chk("clock counts down", st["dis"] and st["clock"] in ("1:57","1:58"), st)
        # close early: not counted
        await page.evaluate("document.querySelector('.rg-x').click()")
        read = await page.evaluate("Object.keys(window.__BS_TEST.S().reading||{}).length"); chk("closing early does not count", read==0, read)
        # fast-forward the timer by overriding the countdown: reopen and wait the full time using a patched setInterval
        await page.evaluate("""(()=>{ const real=window.setInterval; window.setInterval=(f,ms)=>real(f,ms>=1000?10:ms); })()""")
        await page.evaluate("document.querySelector('.rg-bar button').click()")
        await page.wait_for_timeout(1700)
        st = await page.evaluate("({dis:document.querySelector('.rg-foot .btn.primary').disabled, clock:document.querySelector('.rg-clock').textContent})")
        chk("button opens at 0:00", (not st["dis"]) and st["clock"]=="0:00", st)
        await page.evaluate("document.querySelector('.rg-foot .btn.primary').click()")
        await page.wait_for_timeout(300)
        read = await page.evaluate("Object.keys(window.__BS_TEST.S().reading||{})"); chk("reading saved after confirming", len(read)==1, read)
        hid = await page.evaluate("[...document.querySelectorAll('.rg-bar')].map(b=>b.nextElementSibling.nextElementSibling.hidden)")
        chk("first discussion opens, others stay hidden", hid[0]==False and hid[1]==True and hid[2]==True, hid)
        again = await page.evaluate("(()=>{ document.querySelector('.rg-bar button').click(); const b=document.querySelector('.rg-foot .btn.primary'); const o={dis:b.disabled, txt:b.textContent, clock:document.querySelector('.rg-clock').hidden}; document.querySelector('.rg-x').click(); return o; })()")
        chk("re-opening after reading has no timer", (not again["dis"]) and again["clock"], again)
        # Day 2 as a student: all three discussions locked until the reading is done
        await page.evaluate("(()=>{ window.__BS_TEST.S().reading={}; window.__BS_TEST.S().teacher=false; window.__BS_TEST.go({name:'sec',sec:'writing2',day:2}); })()")
        await page.wait_for_timeout(800)
        d2 = await page.evaluate("[...document.querySelectorAll('.rg-bar')].map(b=>[b.nextElementSibling.nextElementSibling.hidden, b.nextElementSibling.nextElementSibling.querySelectorAll('textarea').length])")
        chk("Day 2 student: 3 discussions locked before reading", len(d2)==3 and all(x[0] for x in d2), d2)
        # teacher preview bypass
        await page.evaluate("(()=>{ window.__BS_TEST.S().teacher=true; window.__BS_TEST.go({name:'sec',sec:'writing2',day:2}); })()")
        await page.wait_for_timeout(700)
        hid = await page.evaluate("[...document.querySelectorAll('.rg-bar')].map(b=>b.nextElementSibling.nextElementSibling.hidden)")
        chk("teacher preview bypasses the lock", len(hid)==3 and not any(hid), hid)
        chk("no page errors", not errs, errs)
        await br.close()
asyncio.run(main())
print("SOME FAIL" if bad else "READING GATE OK")
