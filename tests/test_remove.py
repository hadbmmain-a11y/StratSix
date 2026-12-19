import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
import asyncio, json
from playwright.async_api import async_playwright
exec(open(os.path.join(HERE,'test_stu.py')).read().split('async def open_page')[0].split('import asyncio, json')[1].replace('from playwright.async_api import async_playwright',''))
bad=[]
def chk(n,c,i=""):
    print(("ok   " if c else "FAIL ")+n+(" "+str(i) if (i and not c) else "")); 
    if not c: bad.append(n)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await br.new_context(viewport={'width':1100,'height':900}); await ctx.route("**/*",lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
        page=await ctx.new_page(); errs=[]; page.on("pageerror",lambda e: errs.append(str(e)))
        await ctx.add_init_script(FAKE); await page.goto("file://"+ROOT+"/index.html")
        await page.evaluate("sessionStorage.setItem('__sess',JSON.stringify({user:{id:'t1',email:'h@x.com',user_metadata:{full_name:'Hans'}}}));sessionStorage.setItem('__role','teacher')")
        for _ in range(3):
            await page.reload(); await page.wait_for_timeout(1200)
            if await page.evaluate('window.__BS_TEST.signedIn()'): break
        await page.evaluate("window.__BS_TEST.loadStudents()"); await page.wait_for_timeout(800)
        await page.evaluate("(()=>{const T=window.__BS_TEST; T.STU.sel = T.STU.rows.find(r=>r.p.id==='u1'); T.go({name:'students'}); })()"); await page.wait_for_timeout(800)
        n=await page.locator("[data-remove-student]").count(); chk("student page has a Remove button",n==1,n)
        await page.locator("[data-remove-student]").click(); await page.wait_for_timeout(200)
        btn=page.locator("button:has-text('Remove permanently')")
        chk("confirm button disabled at first", await btn.is_disabled())
        await page.locator("input[aria-label*='confirm']").fill("wrong@x.com")
        chk("still disabled with wrong email", await btn.is_disabled())
        await page.locator("input[aria-label*='confirm']").fill("ANA@x.com")
        chk("enabled when the email matches", not await btn.is_disabled())
        await page.screenshot(path="/tmp/remove.png")
        await btn.click(); await page.wait_for_timeout(800)
        calls=await page.evaluate("window.__calls.filter(c=>c[0]==='rpc')")
        chk("rpc remove_student called for u1", calls==[['rpc',['remove_student',{'p_user':'u1'}]]], calls)
        gone=await page.evaluate("!window.__BS_TEST.STU.rows.some(r=>r.p.id==='u1') && window.__BS_TEST.STU.sel===null")
        chk("student gone from the list, back to list view", gone)
        # teacher accounts get no button
        await page.evaluate("(()=>{const T=window.__BS_TEST; T.STU.sel = T.STU.rows.find(r=>r.p.role==='teacher'); T.go({name:'students'}); })()"); await page.wait_for_timeout(600)
        chk("no Remove button on a teacher account", await page.locator("[data-remove-student]").count()==0)
        chk("no page errors", not errs, errs)
        await br.close()
asyncio.run(main()); print("SOME FAIL" if bad else "REMOVE OK")
