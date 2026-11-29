"""Checks for the student sheet: section cards, 85-day timeline, group heat map and alerts with suggested actions."""
import os, re, json, asyncio, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
from playwright.async_api import async_playwright
src = open(os.path.join(HERE, "test_stu.py"), encoding="utf-8").read()
FAKE = re.search(r'FAKE = r"""(.*?)"""', src, re.S).group(1)
assert "  const rec=(k,v)=>" in FAKE
FAKE = FAKE.replace("  const rec=(k,v)=>", "  Object.assign(DB, JSON.parse(sessionStorage.getItem('__dbx')||'{}'));\n  const rec=(k,v)=>", 1)
# a server without the ai_feedback column answers with an error when it is selected
FAKE = FAKE.replace("return (...a)=>{ st.ops.push(m); if(m==='upsert') st.payload=a[0]; return b; };",
                    "return (...a)=>{ st.ops.push(m); if(m==='select') st.cols=String(a[0]||''); if(m==='upsert') st.payload=a[0]; return b; };", 1)
FAKE = FAKE.replace("res({data:DB[t]||[],error:null}); };",
                    "if(sessionStorage.getItem('__nofb') && st.cols && /ai_feedback/.test(st.cols)) return res({data:null,error:{message:'column submissions.ai_feedback does not exist'}}); res({data:(sessionStorage.getItem('__nofb')&&Array.isArray(DB[t]))? DB[t].map(r=>{const c=Object.assign({},r); delete c.ai_feedback; return c;}) : (DB[t]||[]),error:null}); };", 1)
assert "__nofb" in FAKE and "st.cols=" in FAKE

NOW = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
def ago(d): return (NOW - datetime.timedelta(days=d)).strftime("%Y-%m-%dT%H:%M:%SZ")

async def open_page(br, role, dbx=None, saved=None, nofb=False):
    ctx = await br.new_context(); await ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
    page = await ctx.new_page(); errs = []; page.on("pageerror", lambda e: errs.append(str(e)))
    await ctx.add_init_script(FAKE)
    await page.goto("file://" + ROOT + "/index.html"); await page.wait_for_timeout(300)
    uid = 't1' if role == 'teacher' else 'u1'
    sess = "sessionStorage.setItem('__sess',JSON.stringify({user:{id:'%s',email:'x@x.com',user_metadata:{full_name:'Test User'}}}));sessionStorage.setItem('__role','%s');" % (uid, role)
    if dbx: sess += "sessionStorage.setItem('__dbx',%s);" % json.dumps(json.dumps(dbx))
    if saved: sess += "sessionStorage.setItem('__saved',%s);" % json.dumps(json.dumps(saved))
    if nofb: sess += "sessionStorage.setItem('__nofb','1');"
    await page.evaluate(sess)
    for _ in range(3):
        await page.reload(); await page.wait_for_timeout(300)
        if await page.evaluate('!!window.__sess'): break
        await page.evaluate(sess)
    await page.wait_for_function('window.__BS_TEST && window.__BS_TEST.signedIn()', timeout=8000)
    await page.wait_for_timeout(900)
    return page, errs

PROF = [
  {"id":"t1","full_name":"Hans","email":"h@x.com","role":"teacher","created_at":ago(60)},
  {"id":"u1","full_name":"Ana Perez","email":"ana@x.com","role":"student","created_at":ago(30)},
  {"id":"u2","full_name":"Beto Rios","email":"beto@x.com","role":"student","created_at":ago(9)},
  {"id":"u3","full_name":"Carla Soto","email":"carla@x.com","role":"student","created_at":ago(20)},
  {"id":"u4","full_name":"Dario Vega","email":"dario@x.com","role":"student","created_at":ago(0)}]
def sec(done, c=0, t=0): return {"done":done,"total":17,"c":c,"t":t,"self":None}
def dd(n, day_ago=3): return ["2026-11-%02d" % (i+1) if i < n else "" for i in range(17)]
def da(pairs):
    a = [[0,0] for _ in range(17)]
    for d, c, t in pairs: a[d-1] = [c, t]
    return a
EMPTY = {s: [[0,0] for _ in range(17)] for s in ["reading","listening","writing","writing2","speaking"]}
EMPTYDD = {s: ["" for _ in range(17)] for s in ["reading","listening","writing","writing2","speaking"]}
ANA_DD = dict(EMPTYDD, reading=dd(5)); ANA_DA = dict(EMPTY, reading=da([(1,9,10),(2,8,10),(3,10,10),(4,5,10),(5,17,20)]))
PROG = [
  {"user_id":"u1","updated_at":ago(10),"summary":{"sections":{"reading":sec(5,49,60),"listening":sec(0),"writing":sec(0),"writing2":sec(0),"speaking":sec(0)},"mocks":0,"last":{"sec":"reading","day":5},"lastAct":ago(10),
     "types":{"R-CW":{"c":5,"t":20},"R-DL":{"c":44,"t":50}},"dd":ANA_DD,"da":ANA_DA,"act":[]}},
  {"user_id":"u3","updated_at":ago(0),"summary":{"sections":{"reading":sec(8,40,44),"listening":sec(3),"writing":sec(0),"writing2":sec(0),"speaking":sec(0)},"mocks":0,"last":{"sec":"listening","day":3},"lastAct":ago(0),
     "types":{"R-CW":{"c":19,"t":20},"L-CR":{"c":3,"t":3}},"act":[ago(0)[:10], ago(1)[:10]]}}]
SUBS = [
  {"id":2,"user_id":"u1","section":"Writing","day":4,"task":"Email","app":"StratSix","prompt":"[Writing I · Day 4] x","response_text":"hello again","words":2,"audio_path":None,"ai_result":None,"teacher_score":None,"teacher_note":None,"created_at":ago(5)}]

async def main():
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        # ---------- what the student syncs ----------
        page, errs = await open_page(br, 'student', dbx={"submissions":[]})
        r = await page.evaluate("""(()=>{ const T = window.__BS_TEST; const S = T.S();
          S.days["reading-3"] = {done:true, at:"2026-11-10T15:00:00.000Z"}; S.days["speaking-1"] = {done:true};
          S.res["reading-3-q1"] = {tt:"R-CW", c:4, t:5, at:"2026-11-10T15:00:00.000Z"}; S.res["reading-3-q2"] = {tt:"R-DL", c:3, t:5};
          const m = T.progressSummary(); return {dd:m.dd, da:m.da}; })()""")
        res.append(("summary carries done dates for 17 days in each section", all(len(r["dd"][s])==17 for s in ["reading","listening","writing","writing2","speaking"])))
        res.append(("a finished day has its date; a day not done is empty", r["dd"]["reading"][2].startswith("2026-11-1") and r["dd"]["reading"][0]=="" and r["dd"]["speaking"][0]!=""))
        res.append(("per-day accuracy adds correct and total", r["da"]["reading"][2]==[7,10] and r["da"]["reading"][0]==[0,0]))
        res.append(("no page errors (student)", not errs))
        # ---------- helpers ----------
        h = await page.evaluate("[window.__BS_TEST.heatClass(95,10), window.__BS_TEST.heatClass(85,10), window.__BS_TEST.heatClass(65,10), window.__BS_TEST.heatClass(40,10), window.__BS_TEST.heatClass(50,3), window.__BS_TEST.heatClass(0,0)]")
        res.append(("heat classes by accuracy and sample size", h==["hm-4","hm-3","hm-2","hm-1","hm-f","hm-0"]))
        # ---------- teacher: group panels ----------
        page, errs = await open_page(br, 'teacher', dbx={"profiles":PROF, "progress":PROG, "submissions":SUBS})
        await page.click("header.bar >> text=Students"); await page.wait_for_selector("#alerts-panel", timeout=8000)
        al = (await page.inner_text("#alerts-panel"))
        res.append(("alerts panel lists a stalled student with a suggested action", "Ana Perez" in al and "No activity for 10 days" in al and "Suggested action:" in al))
        res.append(("repeat-day alert names the day and the accuracy", "Reading Day 4 finished at 50%" in al and "repeat Reading Day 4" in al))
        res.append(("weak task type alert with answers", "Weak spot: Complete the Words 25% (20 answers)" in al))
        res.append(("pending-score alert shows the oldest age", "1 response waiting for your score (oldest 5 days)" in al))
        res.append(("student who has not started is flagged", "Beto Rios" in al and "Has not started" in al))
        res.append(("healthy student has no alert", "Carla Soto" not in al and "Dario Vega" not in al))
        first = await page.evaluate("document.querySelector('#alerts-panel .al-row').className")
        res.append(("most urgent alert comes first", "al-high" in first))
        res.append(("copy message button on student-facing alerts", await page.locator("#alerts-panel button:has-text('Copy message')").count()>=3))
        hm = await page.evaluate("[...document.querySelectorAll('#heatmap-panel thead th')].map(t=>t.innerText.trim())")
        res.append(("heat map columns are the task types with data", [x.upper() for x in hm]==["STUDENT","R-CW","R-DL","L-CR"]))
        cells = await page.evaluate("[...document.querySelectorAll('#heatmap-panel tbody tr')].map(r=>[...r.children].map(c=>c.innerText.trim()+'|'+c.className))")
        ana = [r for r in cells if r[0].startswith("Ana")][0]; carla = [r for r in cells if r[0].startswith("Carla")][0]
        res.append(("heat cells show percent and colour", ana[1]=="25%|hm hm-1" and ana[2]=="88%|hm hm-3" and carla[1]=="95%|hm hm-4"))
        res.append(("few answers are drawn muted", carla[3]=="100%|hm hm-f"))
        foot = [r for r in cells if r[0].startswith("Group")][0]
        res.append(("group row aggregates all students", foot[1]=="60%|hm hm-2" and foot[2]=="88%|hm hm-3"))
        # ---------- teacher: student sheet ----------
        await page.locator("#heatmap-panel button:has-text('Ana Perez')").click(); await page.wait_for_selector("#sheet-timeline", timeout=8000)
        res.append(("sheet shows five section cards", await page.locator(".sec-card").count()==5))
        rc = await page.locator(".sec-card[data-sec=reading]").inner_text()
        res.append(("reading card: days, next day, accuracy", "5 of 17 days" in rc and "next: Day 6" in rc and "82% · 49/60" in rc))
        lc = await page.locator(".sec-card[data-sec=listening]").inner_text()
        res.append(("untouched section says not started", "not started" in lc.lower() and "0 of 17 days" in lc))
        tl = await page.evaluate("""(()=>{ const c = [...document.querySelectorAll('#sheet-timeline .tl-row:not(.tl-head) .tl-c')]; return {n:c.length, g:c.filter(x=>x.classList.contains('tl-g')).length, a:c.filter(x=>x.classList.contains('tl-a')).length, r:c.filter(x=>x.classList.contains('tl-r')).length, cur:c.filter(x=>x.classList.contains('tl-cur')).length, d:c.filter(x=>x.classList.contains('tl-n')).length}; })()""")
        res.append(("timeline has 85 cells", tl["n"]==85))
        res.append(("done days are coloured by accuracy (2 green, 2 light, 1 red... )", tl["g"]==2 and tl["a"]==2 and tl["r"]==1))
        res.append(("one 'next day' marker per section", tl["cur"]==5))
        tt = await page.evaluate("document.querySelector('#sheet-timeline .tl-c.tl-r').title")
        res.append(("cell tooltip tells the day and result", "Reading Day 4" in tt and "50% (5/10)" in tt))
        sa = await page.inner_text("#sheet-alerts")
        res.append(("sheet lists this student's suggested actions", "Suggested action:" in sa and "No activity for 10 days" in sa and "Ana" not in sa.split("Suggested actions")[0]))
        res.append(("timeline title counts days done", "5 of 85 done" in await page.inner_text("#sheet-timeline")))
        res.append(("no estimate note when dates are known", "appears after this student syncs again" not in await page.inner_text("#sheet-timeline")))
        # student without day-by-day data: falls back to order and says so
        await page.locator("button:has-text('All students')").click(); await page.wait_for_selector("#alerts-panel")
        await page.locator("#heatmap-panel button:has-text('Carla Soto')").click(); await page.wait_for_selector("#sheet-timeline")
        ct = await page.inner_text("#sheet-timeline")
        res.append(("older sync: shown in order with a note", "11 of 85 done" in ct and "appears after this student syncs again" in ct))
        res.append(("healthy student: nothing needs action", "Nothing needs action" in await page.inner_text("#sheet-alerts")))
        res.append(("no page errors (teacher)", not errs))
        await br.close()
    for k, v in res: print(("PASS " if v else "FAIL ") + k)
    print("ALL PASS" if all(v for _, v in res) else "SOME FAIL")
asyncio.run(main())
