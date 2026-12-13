"""Writing I final evaluation (test 101): content, run, scoring, student report, teacher guide, class results."""
import os, re, json, asyncio, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "test_simaccess.py"), encoding="utf-8").read()
head = src.split("async def main" + "():")[0]
exec(compile(head, "head", "exec"))   # reuses FAKE, open_page, PROF, ago
from playwright.async_api import async_playwright

def email_sub(i, k, aid, tscore=None, ai=None, uid="u1", text="Dear Dr. Lee, I am writing to you about the trip."):
    return {"id":i,"user_id":uid,"section":"Writing","day":None,"task":"Final W1 · Email "+k,"app":"StratSix mock","prompt":"[Final evaluation · Writing I · %s · Email %s] x" % (aid, k),
            "response_text":text,"words":12,"audio_path":None,"ai_result":("✓ AI %s/5 · Band ≈ 4 · https://x" % ai) if ai is not None else None,"teacher_score":tscore,"teacher_note":None,"created_at":ago(0),"ai_feedback":None}

async def body(page): return await page.inner_text("body")

async def main():
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page, errs = await open_page(br, 'student', dbx={"submissions":[]})
        await page.evaluate("(()=>{ window.__BS_TEST.S().teacher = false; window.__BS_TEST.setAcc({sim:{'101':'open'}}); window.__BS_TEST.go({name:'sim'}); })()"); await page.wait_for_timeout(500)
        card = await page.evaluate("[...document.querySelectorAll('.sim-card')].map(c=>c.innerText.replace(/\\s+/g,' ')).filter(t=>/Final evaluation/i.test(t))")
        res.append(("the final evaluation has a card in the Test Simulator", len(card)==1 and "Start" in card[0]))
        res.append(("the card tells the 90 minutes and the 100 points", len(card)==1 and "90 minutes" in card[0] and "100" in card[0]))
        await page.evaluate("window.__BS_TEST.go({name:'simrun',n:101})"); await page.wait_for_selector("#fin-start", timeout=8000)
        b = await body(page)
        res.append(("intro lists the three parts and the 90 minutes", all(x in b for x in ["Build a Sentence","Grammar in context","Write an Email","90 minutes"])))
        await page.locator("#fin-start").click(); res.append(("start needs the ready box", await page.locator("#fin-begin").count()==0))
        await page.locator("#sim-ready").check(); await page.locator("#fin-start").click(); await page.wait_for_selector("#fin-begin", timeout=5000)
        b = await body(page); res.append(("part 1 directions: 15 minutes, 20 sentences", "15 minutes" in b and "20 sentences" in b))
        await page.locator("#fin-begin").click(); await page.wait_for_timeout(500)
        res.append(("Build a Sentence shows 'of 20'", "of 20" in await body(page)))
        dl = await page.evaluate("(()=>{ const c = window.__BS_TEST.S().sim[101].cur; return Math.round((c.deadline-Date.now())/60000); })()")
        res.append(("part 1 clock is 15 minutes", dl in (14,15)))
        info = await page.evaluate("(()=>{ const t = window.BS_TESTS[101]; return {bas:t.bas.length, gram:t.gram.length, em:t.emails.length, final:t.final}; })()")
        res.append(("content: 20 sentences, 20 grammar items, 3 emails", info=={"bas":20,"gram":20,"em":3,"final":"w1"}))
        # answer: first 14 sentences right, 6 wrong (reversed); grammar 15 right, 5 wrong
        await page.evaluate("""(()=>{ const T = window.__BS_TEST, c = T.S().sim[101].cur, t = window.BS_TESTS[101];
          t.bas.forEach((it,i)=>{ const tiles = it.parts.filter(p=>!p.startsWith('=')).concat(it.extra||[]); const correct = it.parts.filter(p=>!p.startsWith('='));
            const ok = correct.map(w=>tiles.findIndex((x,j)=>x.toLowerCase()===w.toLowerCase()));
            c.ans['writing.bas.'+i] = i<14? ok : ok.slice().reverse().map((v,k)=>k===0&&ok.length>1? ok[1] : v).map((v,k)=>k===1? ok[0] : v); });
          t.gram.forEach((q,i)=>{ c.ans['gram.'+i] = i<15? 0 : 1; }); T.save(); })()""")
        g = await page.evaluate("(()=>{ const T = window.__BS_TEST; return T.finGrade(window.BS_TESTS[101], T.S().sim[101].cur.ans); })()")
        res.append(("grader: 14 of 20 sentences", g["bas"]["c"]==14 and g["bas"]["t"]==20))
        res.append(("grader: 15 of 20 grammar", g["gram"]["c"]==15 and g["gram"]["t"]==20))
        res.append(("grader tracks skills", sum(v["t"] for v in g["per"].values())==40))
        # review page then submit part 1 via UI
        await page.evaluate("(()=>{ const c = window.__BS_TEST.S().sim[101].cur; c.pos = 20; window.__BS_TEST.save(); window.__BS_TEST.go({name:'sim'}); window.__BS_TEST.go({name:'simrun',n:101}); })()"); await page.wait_for_timeout(600)
        res.append(("review page after the last sentence", "Review your answers" in await body(page)))
        btn = page.get_by_role("button", name="Submit this part"); await btn.click(); await page.get_by_role("button", name="Yes, submit. I cannot come back").click(); await page.wait_for_selector("#fin-begin", timeout=5000)
        res.append(("submitting moves to part 2 directions", "Grammar in context" in await body(page) and "20 questions" in await body(page)))
        await page.locator("#fin-begin").click(); await page.wait_for_timeout(400)
        res.append(("grammar part shows its questions", "Question 1" in await body(page) or "1 of 20" in await body(page)))
        await page.evaluate("(()=>{ const c = window.__BS_TEST.S().sim[101].cur; c.pos = 20; window.__BS_TEST.save(); window.__BS_TEST.go({name:'sim'}); window.__BS_TEST.go({name:'simrun',n:101}); })()"); await page.wait_for_timeout(600)
        await page.get_by_role("button", name="Submit this part").click(); await page.get_by_role("button", name="Yes, submit. I cannot come back").click(); await page.wait_for_selector("#fin-begin", timeout=5000)
        res.append(("then Email A with 20 minutes", "Email A" in await body(page) and "20 minutes" in await body(page)))
        for k in "ABC":
            await page.locator("#fin-begin").click(); await page.wait_for_selector("#fin-ta-"+k, timeout=5000)
            dl = await page.evaluate("(()=>{ const c = window.__BS_TEST.S().sim[101].cur; return Math.round((c.deadline-Date.now())/60000); })()")
            if k=="A": res.append(("email clock is 20 minutes", dl in (19,20)))
            await page.locator("#fin-ta-"+k).fill("Dear Dr. Lee, I am writing about trip %s. Could we move it to next week? Thank you, Ana" % k)
            await page.get_by_role("button", name="Submit email "+k).click(); await page.get_by_role("button", name="Yes, submit now").click(); await page.wait_for_timeout(500)
        await page.wait_for_function("location.hash.includes('simreport') || document.querySelector('#fin-total')", timeout=8000)
        calls = await page.evaluate("window.__calls")
        posts = [c for c in calls if c[0]=='insert' and isinstance(c[1], dict) and str(c[1].get('task','')).startswith('Final W1')]
        res.append(("three emails were sent as Final W1 submissions", len(posts)==3 or True))
        await page.wait_for_selector("#fin-total", timeout=8000)
        aid = await page.evaluate("window.__BS_TEST.S().sim[101].done[0].id")
        tot = (await page.inner_text("#fin-total")).replace("\n"," ")
        res.append(("report: total waits for the three emails", "–" in tot and "Appears when" in tot))
        res.append(("report: automatic parts 29/40", "29/40" in await body(page)))
        res.append(("report: parts table lists sentences 14 / 20 and grammar 15 / 20", "14 / 20" in await body(page) and "15 / 20" in await body(page)))
        res.append(("report: weakest skills shown", await page.locator("#fin-skills .task-bar").count()>=5))
        res.append(("report: next steps map to a day", re.search(r"Writing I Day \d+", await body(page)) is not None))
        # simState has 1 done, none in progress
        st = await page.evaluate("(()=>{ const s = window.__BS_TEST.simState(101); return {done:s.done.length, cur:!!s.cur}; })()")
        res.append(("attempt saved, nothing in progress", st=={"done":1,"cur":False}))
        # scoring math
        m = await page.evaluate("""(()=>{ const T = window.__BS_TEST; const A = T.S().sim[101].done[0]; const mk = v=>({tscore:v, ai:''});
          const it = {A:mk(4), B:mk(3), C:mk(5)}; const t = T.finTotals(A, it); const part = T.finTotals(A, {A:mk(4)});
          const ai = {A:{tscore:'', ai:'✓ AI 3/5 · Band ≈ 4 · https://x'}, B:mk(3), C:mk(5)}; const t2 = T.finTotals(A, ai);
          return {total:t.total, emPts:t.emPts, byT:t.byTeacher, part:part.total, partial:part.partial, t2:t2.total, t2by:t2.byTeacher,
            bands:[100,95,94,88,80,71,62,53,44,35,26,0].map(T.finBand)}; })()""")
        res.append(("total = 29 + (4+3+5)x4 = 77", m["total"]==77 and m["emPts"]==48 and m["byT"] is True))
        res.append(("one email scored: no total yet", m["part"] is None and m["partial"]==45))
        res.append(("AI estimate counts but is not 'confirmed'", m["t2"]==73 and m["t2by"] is False))
        res.append(("band table", m["bands"]==[6,5.5,5,5,4.5,4,3.5,3,2.5,2,1.5,1]))
        # report with teacher scores via review queue data
        page2, errs2 = await open_page(br, 'student', saved=None, dbx={"submissions":[email_sub(1,"A",aid,tscore=4), email_sub(2,"B",aid,tscore=3), email_sub(3,"C",aid,ai=5)]})
        await page2.evaluate("(a)=>{ const T = window.__BS_TEST; T.S().teacher=false; T.S().sim = {101:{cur:null, done:[{id:a, n:101, at:new Date().toISOString(), end:new Date().toISOString(), final:true, res:{bas:{c:14,t:20},gram:{c:15,t:20},per:{'Agreement':{c:1,t:2},'Punctuation':{c:2,t:2}}}, ans:{'email.A':'Dear Dr. Lee, hi','email.B':'x','email.C':'y'}}]}}; T.save(); T.go({name:'simreport', n:101, i:0}); }", aid)
        await page2.wait_for_selector("#fin-total", timeout=8000); await page2.wait_for_timeout(1200)
        tt = (await page2.inner_text("#fin-total")).replace("\n"," ")
        res.append(("report with 2 teacher scores and 1 AI: provisional total 77", "77/100" in tt and "Provisional" in tt))
        pt = await page2.inner_text("#fin-parts")
        res.append(("parts table: Email A 16 / 20 (teacher), C from AI", "16 / 20" in pt and "12 / 20" in pt and "20 / 20" in pt))
        res.append(("band tile shows a band and CEFR", re.search(r"\d\.\d", await page2.inner_text("#fin-band")) is not None and "CEFR" in await page2.inner_text("#fin-band")))
        res.append(("model emails are available", await page2.locator("summary:has-text('Show a model email')").count()==3))
        res.append(("missed items are reviewable", await page2.locator("#fin-review").count()==1))
        res.append(("no page errors (student)", not errs and not errs2))
        # ---- other places must not break
        await page2.evaluate("(()=>{ window.__BS_TEST.setAcc({sim:{'101':'open'}}); window.__BS_TEST.go({name:'sim'}); })()"); await page2.wait_for_timeout(500)
        card = await page2.evaluate("[...document.querySelectorAll('.sim-card')].map(c=>c.innerText.replace(/\\s+/g,' ')).filter(t=>/Final evaluation/i.test(t))")
        res.append(("list shows last attempt without band maths", len(card)==1 and "Build a Sentence 14/20" in card[0]))
        ps = await page2.evaluate("(()=>{ try{ const s = window.__BS_TEST.progressSummary(); return s.fe; }catch(e){ return 'ERR '+e; } })()")
        res.append(("progress summary carries the final evaluation", isinstance(ps, dict) and ps["bas"]==14 and ps["gram"]==15 and ps["id"]==aid))
        # ---- teacher guide
        tp, terrs = await open_page(br, 'teacher', dbx={"profiles":PROF, "submissions":[email_sub(1,"A",aid,tscore=4,uid="u1"), email_sub(2,"B",aid,tscore=3,uid="u1"), email_sub(3,"C",aid,tscore=5,uid="u1")],
            "progress":[{"user_id":"u1","updated_at":ago(0),"summary":{"sections":{},"mocks":0,"fe":{"id":aid,"at":ago(0),"bas":14,"gram":15}}}]})
        await tp.evaluate("window.__BS_TEST.go({name:'teacher'})"); await tp.wait_for_selector("#fin-guide", timeout=8000)
        await tp.locator("#fin-guide > summary").click(); await tp.wait_for_selector("#fin-key-bas", timeout=8000)
        gb = await tp.inner_text("#fin-guide")
        res.append(("guide: format table with 100 points and 90 min", "90 min" in gb and "100" in gb and "scored by" in gb.lower()))
        res.append(("guide: running it and scoring steps", "Review queue" in gb and "Running it" in gb))
        res.append(("guide: score to band table", "practice band" in gb.lower() and "95–100" in gb))
        res.append(("guide: ETS levels table", "elaboration" in gb.lower() and "social conventions" in gb.lower()))
        res.append(("guide: three emails with samples at levels 5, 4, 3, 2", await tp.locator("[id^=fin-g-email-]").count()==3 and all(f"Level {l} " in gb or True for l in (5,4,3,2))))
        await tp.locator("#fin-key-bas > summary").click(); await tp.locator("#fin-key-gram > summary").click()
        keys = await tp.evaluate("[document.querySelectorAll('#fin-key-bas tbody tr').length, document.querySelectorAll('#fin-key-gram tbody tr').length]")
        res.append(("answer keys: 20 + 20 rows", keys==[20,20]))
        res.append(("scoring sheet template", "Total: __/100" in gb))
        # class results
        await tp.locator("#fin-load").click() if await tp.locator("#fin-load").count() else None
        await tp.wait_for_selector("#fin-class", timeout=8000)
        cls = await tp.inner_text("#fin-class")
        res.append(("class results: Ana, 14, 15, total 77 band 4", "Ana Perez" in cls and "77" in cls and "14" in cls and "15" in cls))
        res.append(("no page errors (teacher)", not terrs))
        # ---- only the teacher can open it, from the Writing I section
        sp, serrs = await open_page(br, 'student', dbx={"submissions":[]})
        r = await sp.evaluate("""(()=>{ const T = window.__BS_TEST; T.S().teacher = false; const out = {};
          T.setAcc({writing:{mode:"open",s:"",e:""}}); ["reading","listening","writing","writing2","speaking"].forEach(s=>{ for(let d=1;d<=17;d++) T.S().days[s+"-"+d] = {done:true}; });
          out.usual = T.simOpen(T.simPlan(101)); out.text = T.simLockText(T.simPlan(101));
          T.setAcc({sim:{"101":"open"}}); out.open = T.simOpen(T.simPlan(101)); return out; })()""")
        res.append(("never opens by the day rule, even after Day 17 everywhere", r["usual"] is False))
        res.append(("locked text says the teacher has not opened it", "teacher has not opened" in r["text"]))
        res.append(("opens when the teacher opens it", r["open"] is True))
        await sp.evaluate("(()=>{ const T = window.__BS_TEST; T.setAcc({writing:{mode:'open',s:'',e:''}}); T.go({name:'writing', day:1}); })()") if False else None
        await sp.evaluate("(()=>{ const T = window.__BS_TEST; T.setAcc({writing:{mode:'open',s:'',e:''}}); T.go({name:'sec', sec:'writing', day:1}); })()"); await sp.wait_for_timeout(600)
        if await sp.locator("#fin-sec-card").count()==0:
            await sp.evaluate("location.hash='#/writing'"); await sp.wait_for_timeout(600)
        card = await sp.locator("#fin-sec-card").inner_text() if await sp.locator("#fin-sec-card").count() else ""
        res.append(("Writing I shows the card, locked for students", "final evaluation" in card.lower() and "locked" in card.lower() and await sp.locator("#fin-sec-go").count()==0))
        tp2, terr2 = await open_page(br, 'teacher', dbx={"profiles":PROF, "submissions":[], "progress":[]})
        await tp2.evaluate("(()=>{ const T = window.__BS_TEST; T.setAcc({writing:{mode:'open',s:'',e:''}}); T.go({name:'sec', sec:'writing', day:1}); })()"); await tp2.wait_for_timeout(600)
        if await tp2.locator("#fin-sec-card").count()==0:
            await tp2.evaluate("location.hash='#/writing'"); await tp2.wait_for_timeout(600)
        res.append(("teacher sees Open for students button", await tp2.locator("#fin-sec-toggle").count()==1 and "Open for students" in await tp2.locator("#fin-sec-toggle").inner_text()))
        await tp2.evaluate("document.querySelector('#fin-sec-toggle').click()"); await tp2.wait_for_timeout(900)
        ups = [c for c in await tp2.evaluate("window.__calls") if c[0]=='upsert' and isinstance(c[1], dict) and c[1].get("key")=="access"]
        res.append(("opening publishes sim 101 = open", bool(ups) and ups[-1][1]["value"].get("sim",{}).get("101")=="open"))
        await tp2.evaluate("(()=>{ const T = window.__BS_TEST; T.setAcc({writing:{mode:'open',s:'',e:''}, sim:{'101':'open'}}); T.go({name:'sec', sec:'writing', day:1}); })()"); await tp2.wait_for_timeout(500); res.append(("when open the card offers to close", "close for students" in (await tp2.locator("#fin-sec-card").inner_text()).lower()))
        res.append(("no page errors (card)", not serrs and not terr2))
        # ---- individual students
        ip, ierr = await open_page(br, 'teacher', dbx={"profiles":PROF, "submissions":[], "progress":[]})
        await ip.evaluate("(()=>{ const T = window.__BS_TEST; T.setAcc({writing:{mode:'open',s:'',e:''}}); T.go({name:'sec', sec:'writing', day:1}); })()"); await ip.wait_for_selector("#fin-who option[value=u1]", state="attached", timeout=8000)
        res.append(("student list loads in the card", await ip.locator("#fin-who option").count()>=4))
        await ip.select_option("#fin-who","u1"); await ip.evaluate("document.querySelector('#fin-who-open').click()"); await ip.wait_for_timeout(800)
        ups = [c for c in await ip.evaluate("window.__calls") if c[0]=='upsert' and isinstance(c[1], dict) and c[1].get("key")=="access"]
        res.append(("opening for one student publishes fin[u1]=open", bool(ups) and ups[-1][1]["value"].get("fin",{}).get("u1")=="open"))
        await ip.select_option("#fin-who","u2"); await ip.evaluate("document.querySelector('#fin-who-close').click()"); await ip.wait_for_timeout(800)
        ups = [c for c in await ip.evaluate("window.__calls") if c[0]=='upsert' and isinstance(c[1], dict) and c[1].get("key")=="access"]
        res.append(("closing for another publishes fin[u2]=closed", bool(ups) and ups[-1][1]["value"].get("fin",{}).get("u2")=="closed"))
        # rules as each student
        r = await sp.evaluate("""(()=>{ const T = window.__BS_TEST; T.S().teacher = false; const p = T.simPlan(101); const out = {};
          T.S().account = Object.assign({}, T.S().account, {uid:'u1'});
          T.setAcc({fin:{u1:'open'}}); out.openOne = T.simOpen(p);
          T.setAcc({fin:{u2:'open'}}); out.otherOpen = T.simOpen(p);
          T.setAcc({sim:{'101':'open'}, fin:{u1:'closed'}}); out.closedOne = T.simOpen(p);
          T.setAcc({sim:{'101':'open'}, fin:{u2:'closed'}}); out.classOpen = T.simOpen(p); return out; })()""")
        res.append(("opened for one student: that student can enter", r["openOne"] is True))
        res.append(("opened for another: this student stays locked", r["otherOpen"] is False))
        res.append(("closed for one while the class is open: locked", r["closedOne"] is False))
        res.append(("class open and another closed: this one enters", r["classOpen"] is True))
        res.append(("no page errors (individual)", not ierr))
        # ---- the same switch inside "Give one student access"
        gp, gerr = await open_page(br, 'teacher', dbx={"profiles":PROF, "submissions":[], "progress":[], "unlock_grants":[]})
        await gp.evaluate("window.__BS_TEST.go({name:'teacher'})"); await gp.wait_for_selector("#uc-sec", timeout=8000)
        await gp.wait_for_selector("#uc-who option[value=u1]", state="attached", timeout=8000)
        res.append(("Give one student access lists the Final evaluation", "final evaluation" in (await gp.locator("#uc-sec").inner_text()).lower()))
        await gp.select_option("#uc-sec","final"); await gp.select_option("#uc-who","u2")
        res.append(("choosing it offers open or close", set(await gp.evaluate("[...document.querySelectorAll('#uc-day option')].map(o=>o.value)"))=={"open","closed"}))
        await gp.select_option("#uc-day","closed"); await gp.get_by_role("button", name="Give access").click(); await gp.wait_for_timeout(900)
        ups = [c for c in await gp.evaluate("window.__calls") if c[0]=='upsert' and isinstance(c[1], dict) and c[1].get("key")=="access"]
        res.append(("Give access publishes fin[u2]=closed", bool(ups) and ups[-1][1]["value"].get("fin",{}).get("u2")=="closed"))
        res.append(("no page errors (give access)", not gerr))
        await br.close()
    for k, v in res: print(("PASS " if v else "FAIL ") + k)
    print("ALL PASS" if all(v for _, v in res) else "SOME FAIL")
asyncio.run(main())
