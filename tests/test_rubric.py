"""Checks for rubric scoring: teacher scores by criterion, rubric report for the student, AI criteria and the missing-column fallback."""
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

FAKE = FAKE.replace("if(m==='select') st.cols=String(a[0]||'');", "if(m==='select') st.cols=String(a[0]||''); if(m==='update') rec('update',a[0]);", 1)
assert "rec('update'" in FAKE
FAKE = FAKE.replace("if(sessionStorage.getItem('__nofb') && st.cols", "if(sessionStorage.getItem('__notr') && st.cols && /teacher_rubric/.test(st.cols)) return res({data:null,error:{message:'column submissions.teacher_rubric does not exist'}}); if(sessionStorage.getItem('__nofb') && st.cols", 1)
assert "__notr" in FAKE

PROF = [
  {"id":"t1","full_name":"Hans","email":"h@x.com","role":"teacher","created_at":ago(60)},
  {"id":"u1","full_name":"Ana Perez","email":"ana@x.com","role":"student","created_at":ago(30)}]
EM = "[Writing I · Day 6 · Write an Email] Write to your professor about a missed quiz."
EMAIL_TXT = "Dear Professor, I was sick on Monday and missed the quiz. I am agree to send it Friday."
FB_EM = {"level":3,"why":{"summary":"You fully reached level 3.","earned":{"text":"Clear purpose.","quote":"I was sick on Monday and missed the quiz"},"held_back":{"text":"Verb forms.","quote":"I am agree"}},
  "criteria":[{"id":"Elaboration","label":"Elaboration","score":4,"note":"All points covered."},{"id":"Social","label":"Social conventions","score":3,"note":"Polite; closing abrupt."},{"id":"Accuracy","label":"Accuracy","score":3,"note":"Verb forms."}],
  "fixes":[{"criterion":"Accuracy","from":"I am agree","to":"I agree","why":"Agree is a verb."}],"next":"To reach 4: fix verb forms."}
FB_IV = {"level":3,"why":{"summary":"You fully reached level 3.","earned":{"text":"Relevant answer.","quote":""},"held_back":{"text":"Thin support.","quote":""}},
  "criteria":[{"id":"Elaboration","label":"Topic and elaboration","score":3,"note":"One general reason."},{"id":"Language","label":"Grammar and vocabulary","score":3,"note":"Simple sentences."}],"fixes":[],"next":"To reach 4: add an example."}
def sub(i, task, prompt, txt, fb, ts=None, tr=None, days_ago=1, section="Writing"):
    return {"id":i,"user_id":"u1","section":section,"day":6,"task":task,"app":"StratSix","prompt":prompt,"response_text":txt,"words":18,"audio_path":None,
            "ai_result":"✓ 2026-11-19 · AI 3.5/5 · Band ≈ 4.5","teacher_score":ts,"teacher_note":None,"created_at":ago(days_ago),"ai_feedback":fb,"teacher_rubric":tr}
QUEUE = [sub(1,"Write an Email",EM,EMAIL_TXT,FB_EM,days_ago=1), sub(2,"Interview Q2","[Speaking · Day 6 · Interview] Describe a hard decision.","I think it is hard because I have little time.",FB_IV,days_ago=2,section="Speaking")]
SCORED = [sub(3,"Write an Email",EM,EMAIL_TXT,FB_EM,ts=3,tr={"v":2,"rid":"email","level":3,"cats":{"Elaboration":4,"Social":3,"Accuracy":2}})]

async def main():
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        # ---------- helpers ----------
        page, errs = await open_page(br, 'student', dbx={"submissions":[]})
        r = await page.evaluate("""(()=>{ const T = window.__BS_TEST; return {
          ok:T.cleanRubric({rid:'email',level:3,cats:{Elaboration:4,Social:3.5,Accuracy:2}}), nolevel:T.cleanRubric({rid:'email',cats:{Elaboration:4}}), bad:T.cleanRubric({rid:'nope',level:3,cats:{}}), range:T.cleanRubric({rid:'email',level:6,cats:{Elaboration:4}}), nocats:T.cleanRubric({rid:'email',level:3,cats:{}}),
          rows:T.critRows({task:'Write an Email', fb:{criteria:[{id:'elaboration',score:4},{label:'Accuracy',score:2}]}, trub:{v:2,cats:{Social:3}}}).map(x=>[x.def.id,x.ai,x.te]),
          none:T.critRows({task:'Build a Sentence'}).length, ids:Object.fromEntries(['email','discussion','interview','repeat'].map(k=>[k,BS.ets[k].cats.map(c=>c.id)])),
          full:['email','discussion','interview','repeat'].every(k=>BS.ets[k].cats.every(c=>[0,1,2,3,4,5].every(v=>c.levels[v])) && [0,1,2,3,4,5].every(v=>BS.ets[k].overall[v])), names:BS.ets.names}; })()""")
        res.append(("category levels are whole numbers and the overall level is kept", r["ok"]=={"v":2,"rid":"email","level":3,"cats":{"Elaboration":4,"Social":3,"Accuracy":2}}))
        res.append(("a rubric needs an overall level and at least one category; unknown tasks and out-of-range levels are rejected", r["nolevel"] is None and r["bad"] is None and r["range"] is None and r["nocats"] is None))
        res.append(("AI categories match by id or by name", r["rows"]==[["Elaboration",4,None],["Syntax",None,None],["Social",None,3],["Accuracy",2,None]]))
        res.append(("tasks without a scoring guide have no categories", r["none"]==0))
        res.append(("ETS categories per task", r["ids"]=={"email":["Elaboration","Syntax","Social","Accuracy"],"discussion":["Elaboration","Syntax","Accuracy"],"interview":["Elaboration","Pace","Intelligibility","Language"],"repeat":["Accuracy","Intelligibility"]}))
        res.append(("every category has a description for every level 0 to 5, with the ETS level names", r["full"] and r["names"]["5"]=="Fully successful" and r["names"]["3"]=="Partially successful" and r["names"]["0"]=="No credit"))
        # ---------- teacher: score with the ETS levels ----------
        page, errs = await open_page(br, 'teacher', dbx={"profiles":PROF, "progress":[], "submissions":QUEUE})
        await page.evaluate("window.__BS_TEST.go({name:'teacher'})"); await page.wait_for_selector(".tq-item", timeout=8000)
        await page.locator(".tq-item").filter(has_text="Write an Email").first.click(); await page.wait_for_selector("#tq-rubric")
        res.append(("email shows the overall levels and four ETS categories with the AI level beside each", await page.locator("#tq-rubric .rub-row").count()==4 and await page.locator("#tq-rubric #rs-L-5").count()==1 and "AI: 4" in await page.locator("#tq-rubric .rub-row[data-crit=Elaboration]").inner_text() and "AI: not judged" in await page.locator("#tq-rubric .rub-row[data-crit=Syntax]").inner_text()))
        res.append(("overall score starts empty", await page.input_value("#tq-score")==""))
        await page.click("#rs-from-ai")
        res.append(("Start from the AI levels fills the overall level and the categories", await page.input_value("#tq-score")=="3" and "Level 3, Partially successful" in await page.inner_text("#tq-rub-overall")))
        await page.click("#rs-L-4")
        d4 = await page.inner_text("#tq-rub-overall"); ov4 = await page.evaluate("BS.ets.email.overall[4]")
        res.append(("choosing an overall level sets the score and shows the ETS description", await page.input_value("#tq-score")=="4" and ov4[:30] in d4 and "Generally successful" in d4))
        await page.click("#rs-Accuracy-2")
        d2 = await page.locator("#tq-rubric .rub-row[data-crit=Accuracy] .rub-desc").first.inner_text()
        lv2 = await page.evaluate("BS.ets.email.cats.find(c=>c.id==='Accuracy').levels[2]")
        res.append(("a category level shows its ETS description and does not change the overall score", d2.startswith("Level 2:") and lv2[:30] in d2 and await page.input_value("#tq-score")=="4"))
        await page.fill("#tq-score", "2")
        res.append(("typing a score moves the level buttons", "Level 2, Mostly unsuccessful" in await page.inner_text("#tq-rub-overall")))
        await page.click("#rs-L-3")
        await page.locator("button:has-text('Publish to student')").click(); await page.wait_for_timeout(500)
        ups = [c[1] for c in await page.evaluate("window.__calls") if c[0]=='update']
        res.append(("publishing sends the score, the ETS level and the categories", any(isinstance(u,dict) and u.get("teacher_score")==3 and u.get("teacher_rubric")=={"v":2,"rid":"email","level":3,"cats":{"Elaboration":4,"Social":3,"Accuracy":2}} for u in ups)))
        # interview: the AI cannot judge pace or pronunciation from a transcript
        await page.locator(".tq-item").filter(has_text="Interview").first.click(); await page.wait_for_selector("#tq-rubric")
        res.append(("interview has the four ETS categories", await page.locator("#tq-rubric .rub-row").count()==4))
        res.append(("pace and pronunciation are marked as not judged by the AI", "AI: not judged" in await page.locator("#tq-rubric .rub-row[data-crit=Pace]").inner_text() and "AI: not judged" in await page.locator("#tq-rubric .rub-row[data-crit=Intelligibility]").inner_text()))
        n0 = len([c for c in await page.evaluate("window.__calls") if c[0]=='update'])
        await page.click("#rs-L-3"); await page.click("#rs-Pace-3")
        await page.locator("button:has-text('Publish to student')").click(); await page.wait_for_timeout(400)
        ups = [c[1] for c in await page.evaluate("window.__calls") if c[0]=='update']
        res.append(("a partial set of categories is allowed", len(ups)==n0+1 and ups[-1].get("teacher_rubric")=={"v":2,"rid":"interview","level":3,"cats":{"Pace":3}}))
        await page.locator(".tq-item").filter(has_text="Interview").count()
        res.append(("no page errors (teacher queue)", not errs))
        # ---------- student: scoring-guide report ----------
        page, errs = await open_page(br, 'student', dbx={"submissions":SCORED})
        await page.wait_for_selector(".fb-card", timeout=8000)
        rr = page.locator(".fb-card .rubric-report").first; rt = await rr.inner_text()
        res.append(("student sees the report with overall levels and the ETS categories", "Scoring-guide report" in rt and "AI 3" in rt and "Teacher 3" in rt and "Elaboration" in rt and "Social conventions" in rt and "Accuracy" in rt))
        res.append(("overall level shows the ETS name and description", "Partially successful" in rt))
        vals = await page.evaluate("[...document.querySelectorAll('.fb-card .rubric-report .rr-item')].map(d=>[...d.querySelectorAll('summary .rr-v')].map(x=>x.innerText))")
        res.append(("AI and teacher level per category", vals==[["4","4"],["3","3"],["3","2"]]))
        res.append(("categories are not averaged", "Average" not in rt))
        opened = await page.evaluate("[...document.querySelectorAll('.fb-card .rubric-report .rr-item')].map(d=>d.open)")
        res.append(("the weakest category starts open", opened==[False,False,True]))
        body = await page.locator(".fb-card .rubric-report .rr-item[data-crit=Accuracy]").inner_text()
        lva = await page.evaluate("BS.ets.email.cats.find(c=>c.id==='Accuracy').levels")
        res.append(("open category explains the level reached and the next one", "Your teacher: level 2" in body and lva["2"][:30] in body and "Level 3" in body and lva["3"][:30] in body))
        res.append(("links to the official ETS guides", await page.locator(".fb-card .rubric-report a[href*='ets.org']").count()==1))
        res.append(("categories are not repeated in the older bars", "What affected your score" not in await page.locator(".fb-card").first.inner_text()))
        # older note whose criteria are not the ETS ones: the bars stay so nothing is lost
        FBX = dict(FB_EM, criteria=[{"id":"task","label":"Task completion","score":4,"note":""},{"id":"language","label":"Language use","score":2.5,"note":""}])
        page, errs = await open_page(br, 'student', dbx={"submissions":[sub(4,"Academic Discussion","[Writing II · Day 6 · Academic Discussion] q","I think so because it helps.",FBX)]})
        await page.wait_for_selector(".fb-card", timeout=8000); ot = await page.locator(".fb-card").first.inner_text()
        res.append(("older criteria with other names keep the bars", "What affected your score" in ot and "Task completion" in ot and "2.5/5" in ot))
        res.append(("no page errors (student)", not errs))
        # ---------- older server without the teacher_rubric column ----------
        page, errs = await open_page(br, 'teacher', dbx={"profiles":PROF, "progress":[], "submissions":QUEUE}, nofb=False)
        await page.evaluate("sessionStorage.setItem('__notr','1')"); await page.evaluate("window.__BS_TEST.go({name:'home'})"); await page.evaluate("window.__BS_TEST.go({name:'teacher'})"); await page.wait_for_selector(".tq-item", timeout=8000)
        await page.locator(".tq-item").filter(has_text="Write an Email").first.click(); await page.wait_for_selector("#tq-rubric")
        res.append(("queue still loads and the scorer works without the column", await page.locator("#tq-rubric .rub-row").count()==4))
        res.append(("no page errors (old server)", not errs))
        await br.close()
    for k, v in res: print(("PASS " if v else "FAIL ") + k)
    print("ALL PASS" if all(v for _, v in res) else "SOME FAIL")
asyncio.run(main())
