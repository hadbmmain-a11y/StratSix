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
FB_EM = {"level":3,"why":{"summary":"You fully reached level 3 and part of level 4.","earned":{"text":"Clear purpose.","quote":"I was sick on Monday and missed the quiz"},"held_back":{"text":"Verb forms.","quote":"I am agree"}},
  "criteria":[{"id":"Task","label":"Task completion","score":4,"note":"All points covered."},{"id":"Register","label":"Organization and tone","score":3.5,"note":"Polite; closing abrupt."},{"id":"Language","label":"Language use","score":3,"note":"Verb forms."}],
  "fixes":[{"criterion":"Language","from":"I am agree","to":"I agree","why":"Agree is a verb."}],"next":"To reach 4: fix verb forms."}
FB_IV = {"level":3,"why":{"summary":"You fully reached level 3.","earned":{"text":"Relevant answer.","quote":""},"held_back":{"text":"Thin support.","quote":""}},
  "criteria":[{"id":"Development","label":"Development and coherence","score":3,"note":"One general reason."},{"id":"Language","label":"Grammar and vocabulary","score":3,"note":"Simple sentences."}],"fixes":[],"next":"To reach 3.5: add an example."}
def sub(i, task, prompt, txt, fb, ts=None, tr=None, days_ago=1, section="Writing"):
    return {"id":i,"user_id":"u1","section":section,"day":6,"task":task,"app":"StratSix","prompt":prompt,"response_text":txt,"words":18,"audio_path":None,
            "ai_result":"✓ 2026-11-19 · AI 3.5/5 · Band ≈ 4.5","teacher_score":ts,"teacher_note":None,"created_at":ago(days_ago),"ai_feedback":fb,"teacher_rubric":tr}
QUEUE = [sub(1,"Write an Email",EM,EMAIL_TXT,FB_EM,days_ago=1), sub(2,"Interview Q2","[Speaking · Day 6 · Interview] Describe a hard decision.","I think it is hard because I have little time.",FB_IV,days_ago=2,section="Speaking")]
SCORED = [sub(3,"Write an Email",EM,EMAIL_TXT,FB_EM,ts=3.5,tr={"v":1,"rid":"email","scores":{"Task":4,"Register":3,"Language":3}})]

async def main():
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        # ---------- helpers ----------
        page, errs = await open_page(br, 'student', dbx={"submissions":[]})
        r = await page.evaluate("""(()=>{ const T = window.__BS_TEST; return {
          ok:T.cleanRubric({rid:'email',scores:{Task:4,Register:3.5,Language:2.5}}), part:T.cleanRubric({rid:'email',scores:{Task:4}}), bad:T.cleanRubric({rid:'nope',scores:{}}), range:T.cleanRubric({rid:'email',scores:{Task:6,Register:3,Language:3}}),
          rows:T.critRows({task:'Write an Email', fb:{criteria:[{id:'task',score:4},{label:'Language use',score:2.5}]}, trub:{scores:{Register:3}}}).map(x=>[x.def.id,x.ai,x.te]),
          none:T.critRows({task:'Build a Sentence'}).length}; })()""")
        res.append(("a complete rubric score is kept, halves included", r["ok"]=={"v":1,"rid":"email","scores":{"Task":4,"Register":3.5,"Language":2.5}}))
        res.append(("partial, unknown or out-of-range rubric scores are rejected", r["part"] is None and r["bad"] is None and r["range"] is None))
        res.append(("AI criteria match the rubric by id or by name", r["rows"]==[["Task",4,None],["Register",None,3],["Language",2.5,None]]))
        res.append(("tasks without a rubric have no criteria", r["none"]==0))
        # ---------- teacher: score by criterion ----------
        page, errs = await open_page(br, 'teacher', dbx={"profiles":PROF, "progress":[], "submissions":QUEUE})
        await page.evaluate("window.__BS_TEST.go({name:'teacher'})"); await page.wait_for_selector(".tq-item", timeout=8000)
        await page.locator(".tq-item").filter(has_text="Write an Email").first.click(); await page.wait_for_selector("#tq-rubric")
        res.append(("email has three criterion rows with the AI score beside each", await page.locator("#tq-rubric .rub-row").count()==3 and "AI: 4" in await page.locator("#tq-rubric .rub-row[data-crit=Task]").inner_text() and "AI: 3.5" in await page.locator("#tq-rubric .rub-row[data-crit=Register]").inner_text()))
        res.append(("overall score starts empty until every criterion is scored", await page.input_value("#tq-score")==""))
        await page.click("#rs-from-ai")
        res.append(("Start from the AI scores fills the criteria and the overall score", await page.input_value("#tq-score")=="3.5" and "suggested score 3.5" in await page.inner_text("#tq-rub-avg")))
        await page.click("#rs-Language-2")
        res.append(("changing one criterion recalculates the average", await page.input_value("#tq-score")=="3" and "Average of 3 criteria" in await page.inner_text("#tq-rub-avg")))
        d2 = await page.locator("#tq-rubric .rub-row[data-crit=Language] .rub-desc").inner_text()
        lv2 = await page.evaluate("BS.rubrics.email.criteria.find(c=>c.id==='Language').levels[2]")
        res.append(("the selected level shows its rubric description", d2.startswith("Level 2:") and lv2[:30] in d2))
        await page.click("#rs-Language-half")
        res.append(("the half toggle adds .5 to the criterion and the average", await page.input_value("#tq-score")=="3.5" and "Also meets part of level 3" in await page.locator("#tq-rubric .rub-row[data-crit=Language]").inner_text()))
        await page.locator("button:has-text('Publish to student')").click(); await page.wait_for_timeout(500)
        ups = [c[1] for c in await page.evaluate("window.__calls") if c[0]=='update']
        res.append(("publishing sends the overall score and the criterion scores", any(isinstance(u,dict) and u.get("teacher_score")==3.5 and u.get("teacher_rubric")=={"v":1,"rid":"email","scores":{"Task":4,"Register":3.5,"Language":2.5}} for u in ups)))
        # interview: AI cannot judge fluency or pronunciation from a transcript
        await page.locator(".tq-item").filter(has_text="Interview").first.click(); await page.wait_for_selector("#tq-rubric")
        res.append(("interview has four criteria", await page.locator("#tq-rubric .rub-row").count()==4))
        res.append(("fluency and pronunciation are marked as not judged by the AI", "AI: not judged" in await page.locator("#tq-rubric .rub-row[data-crit=Fluency]").inner_text() and "AI: not judged" in await page.locator("#tq-rubric .rub-row[data-crit=Intelligibility]").inner_text() and "AI: 3" in await page.locator("#tq-rubric .rub-row[data-crit=Language]").inner_text()))
        n0 = len([c for c in await page.evaluate("window.__calls") if c[0]=='update'])
        await page.click("#rs-Fluency-3"); await page.fill("#tq-score", "3")
        res.append(("a partial rubric asks to finish it", "Score every criterion to get the average (1 of 4)" in await page.inner_text("#tq-rub-avg")))
        await page.locator("button:has-text('Publish to student')").click(); await page.wait_for_timeout(400)
        n1 = len([c for c in await page.evaluate("window.__calls") if c[0]=='update'])
        res.append(("a partial rubric is not published", n1==n0 and "Score every criterion" in await page.inner_text("#toast, .toast, body")))
        res.append(("no page errors (teacher queue)", not errs))
        # ---------- student: rubric report ----------
        page, errs = await open_page(br, 'student', dbx={"submissions":SCORED})
        await page.wait_for_selector(".fb-card", timeout=8000)
        rr = page.locator(".fb-card .rubric-report").first; rt = await rr.inner_text()
        res.append(("student sees the rubric report with AI and teacher columns", "Rubric report" in rt and "Task completion" in rt and "Organization and tone" in rt and "Language use" in rt))
        vals = await page.evaluate("[...document.querySelectorAll('.fb-card .rubric-report .rr-item')].map(d=>[...d.querySelectorAll('summary .rr-v')].map(x=>x.innerText))")
        res.append(("AI and teacher scores per criterion", vals==[["4","4"],["3.5","3"],["3","3"]]))
        res.append(("average row for AI and for the teacher", "Average of criteria" in rt and (await page.locator(".fb-card .rubric-report .rr-avg span").all_inner_texts())==["3.5","3.5"]))
        opened = await page.evaluate("[...document.querySelectorAll('.fb-card .rubric-report .rr-item')].map(d=>d.open)")
        res.append(("the weakest criterion starts open", opened==[False,True,False]))
        body = await page.locator(".fb-card .rubric-report .rr-item[data-crit=Register]").inner_text()
        lvr = await page.evaluate("BS.rubrics.email.criteria.find(c=>c.id==='Register').levels")
        res.append(("open criterion explains the level reached and the next one", "Your teacher: level 3 reached" in body and lvr["3"][:30] in body and "To reach level 4" in body and lvr["4"][:30] in body))
        res.append(("criteria are not repeated in the older bars", "What affected your score" not in await page.locator(".fb-card").first.inner_text()))
        # older note whose criteria are not the rubric's: the bars stay so nothing is lost
        FBX = dict(FB_EM, criteria=[{"id":"task","label":"Task completion","score":4,"note":""},{"id":"language","label":"Language use","score":2.5,"note":""}])
        page, errs = await open_page(br, 'student', dbx={"submissions":[sub(4,"Academic Discussion","[Writing II · Day 6 · Academic Discussion] q","I think so because it helps.",FBX)]})
        await page.wait_for_selector(".fb-card", timeout=8000); ot = await page.locator(".fb-card").first.inner_text()
        res.append(("older criteria with other names keep the bars", "What affected your score" in ot and "Task completion" in ot and "2.5/5" in ot))
        res.append(("no page errors (student)", not errs))
        # ---------- older server without the teacher_rubric column ----------
        page, errs = await open_page(br, 'teacher', dbx={"profiles":PROF, "progress":[], "submissions":QUEUE}, nofb=False)
        await page.evaluate("sessionStorage.setItem('__notr','1')"); await page.evaluate("window.__BS_TEST.go({name:'home'})"); await page.evaluate("window.__BS_TEST.go({name:'teacher'})"); await page.wait_for_selector(".tq-item", timeout=8000)
        await page.locator(".tq-item").filter(has_text="Write an Email").first.click(); await page.wait_for_selector("#tq-rubric")
        res.append(("queue still loads and the scorer works without the column", await page.locator("#tq-rubric .rub-row").count()==3))
        res.append(("no page errors (old server)", not errs))
        await br.close()
    for k, v in res: print(("PASS " if v else "FAIL ") + k)
    print("ALL PASS" if all(v for _, v in res) else "SOME FAIL")
asyncio.run(main())
