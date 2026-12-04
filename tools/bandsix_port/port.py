#!/usr/bin/env python3
"""One-time port of BandSix content into StratSix (index.html, tests/tNN.js).
Usage: python3 tools/bandsix_port/port.py <bandsix index.html> <folder holding tests/t16.js..t23.js>
Content is copied unchanged; only the product name and the wiring differ."""
import sys, re, pathlib
bs = pathlib.Path(sys.argv[1]).read_text().split("\n")
src_tests = pathlib.Path(sys.argv[2])
page = pathlib.Path("index.html"); ss = page.read_text()
assert "BS_PORT_START" not in ss, "already ported"

def find(text, start=0):
    return next(i for i in range(start, len(bs)) if text in bs[i])
def block(a, b):
    return "\n".join(bs[a:b]).replace("BandSix", "StratSix")
def rep(old, new, count=1):
    global ss
    assert ss.count(old) >= 1, old[:80]
    ss = ss.replace(old, new, count)

# 1. Listening Extra Hard Sets, Days 6-16
a = find("/* ===== Listening Extra Hard Sets, Days 6-16")
reg = find("BS.hardSets = BS.hardSets || {}", a)
end = next(i for i in range(reg, len(bs)) if bs[i].strip() == "})();")
hard = block(a, end + 1)

# 2. Reading C2 extra sets (Days 9-15) and their timed reads
r1 = find('Reading · C2 "Extra set (hard)" days 9')
r1e = next(i for i in range(r1, len(bs)) if bs[i].strip() == "</script>")
r2 = find('Reading · C2 "Extra set (hard)" days 12')
r2e = next(i for i in range(r2, len(bs)) if bs[i].strip() == "</script>")
r3 = find("Reading extra sets (hard): C2 daily-exposure timed read")
r3e = next(i for i in range(r3, len(bs)) if bs[i].strip() == "</script>")
x1, x2, x3 = block(r1, r1e), block(r2, r2e), block(r3, r3e)
old = "const days = BS.sections.reading.days; days.push(d); days.sort((a,b)=>a.n-b.n);"
assert old in x1
x1 = x1.replace(old, "(BS.bonus = BS.bonus || {reading:{}}).reading[parent] = d;   /* kept outside days[]: optional, never shifts day numbers */")
old = "const d = BS.sections.reading.days.find(x=>x.n===a.n); if(!d) return;"
assert old in x3
x3 = x3.replace(old, "const d = BS.bonus.reading[Math.floor(a.n)]; if(!d) return;")
data = "<script>\n/* BS_PORT_START: content ported from BandSix (tools/bandsix_port) */\n" + hard + "\n</script>\n<script>\n" + x1 + "\n</script>\n<script>\n" + x2 + "\n</script>\n<script>\n" + x3 + "\n/* BS_PORT_END */\n</script>\n"
anchor = "<style>\n.spk-rater{"
rep(anchor, data + anchor)

# 3. Listening daily vocabulary (after the listening ramp patch, which addresses stages by position)
v = find("Listening · Daily vocabulary (C1")
ve = next(i for i in range(v, len(bs)) if bs[i].strip() == "</script>")
vocab = block(v, ve)
rep("/*LISTENING_PATCH_END*/", "/*LISTENING_PATCH_END*/\n/*VOCAB_PATCH_START*/\n" + vocab + "\n/*VOCAB_PATCH_END*/")
c = find(".vocab-grid{")
css = block(c, next(i for i in range(c, len(bs)) if bs[i].strip() == "</style>"))
rep(anchor, "<style>\n" + css + "\n</style>\n" + anchor)
rv = find("R.vocab = (b, ctx)")
rve = find("R.html = ", rv)
rep("const R = {};\n", "const R = {};\n\n" + block(rv, rve) + "\n")
rep('mock:"Mock test",hard:"Extra Hard Set"}', 'mock:"Mock test",hard:"Extra Hard Set",vocab:"Vocabulary"}')
rep('"X-Q":"Strategy check"', '"X-Q":"Strategy check","L-HARD":"Listening Extra Hard Set","L-VOC":"Listening vocabulary"')
rep('done+" of 15 tests completed', 'done+" of "+SIM.plan.length+" tests completed')
rep("Tests 13–15 are final rehearsals after all four modules.", "Tests 13–15 are final rehearsals after all five modules. Tests 16–23 are Mock 3 (opens after Day 16) and Mock 4 (opens after Day 17) for each module.")

# 4. Students who already passed a day before the new sets arrived are not locked again
rep("function dayOverride(sec, n){", '''/* Listening sets 6-16 arrived later: a day finished before this date (or already followed by a finished day) is not locked again */
const HARD616_FROM = "2026-12-05";
function hardLegacy(sec, n){ if(sec!=="listening" || n<6 || hardPassed(sec,n)) return false; const p = S.days[dayKey(sec,n)]||{}; return !!((p.done && p.at && p.at < HARD616_FROM) || (S.days[dayKey(sec,n+1)]||{}).done); }
function hardGate(sec, n){ return !!hardOf(sec,n) && !hardPassed(sec,n) && !hardLegacy(sec,n); }
function dayOverride(sec, n){''')
rep("(!hardOf(sec,n-1) || hardPassed(sec,n-1)) && !doneToday", "!hardGate(sec,n-1) && !doneToday")
rep("if(hardOf(sec,n-1) && (S.days[dayKey(sec,n-1)]||{}).done && !hardPassed(sec,n-1)) return", "if(hardGate(sec,n-1) && (S.days[dayKey(sec,n-1)]||{}).done) return")
rep('hardNote.className = "hard-card"+(hp?" ok":""); hardNote.innerHTML = "";', 'hardNote.className = "hard-card"+(hp?" ok":""); hardNote.innerHTML = ""; if(hardLegacy(sec,day.n)){ hardNote.append(h("div",{class:"eyebrow"},"Extra Set · Day "+day.n), h("p",{class:"small"},"New extra practice. You had already passed this day, so it does not lock anything."), h("button",{class:"btn",type:"button",onclick:()=>go({name:"hard",sec,day:day.n})},"Open Extra Set · Day "+day.n+" →")); } else')

# 5. Reading extra sets: menu entry under the parent day, own page
rep("const hb = hardOf(sec,d.n); if(!hb) return [b];\n", "const bx = bonusButton(sec, d.n, hardView && d.n===curDay); const hb = hardOf(sec,d.n); if(!hb) return bx? [b, bx] : [b];\n")
rep("const hb = hardOf(sec,d.n); if(!hb) return [o];\n", 'const bd = bonusOf(sec,d.n); const hb = hardOf(sec,d.n); if(!hb) return bd? [o, h("option",{value:"b"+d.n,selected:(hardView && d.n===curDay)?true:null,disabled:bonusOpen(sec,d.n)?null:true}, "★ "+bonusName(d.n)+((S.days[dayKey(sec,bd.n)]||{}).done?" ✓":(bonusOpen(sec,d.n)?"":" (locked)")))] : [o];\n')
rep('if(v[0]==="x") go({name:"hard",sec,day:+v.slice(1)});', 'if(v[0]==="x") go({name:"hard",sec,day:+v.slice(1)}); else if(v[0]==="b") go({name:"bonus",sec,day:+v.slice(1)});')
rep("function viewTutorials(){", '''/* Optional C2 extra sets (Reading Days 9-15): open when the parent day is done; they never lock the next day */
function bonusOf(sec, n){ return (BS.bonus && BS.bonus[sec] && BS.bonus[sec][n]) || null; }
function bonusName(n){ return "C2 Extra Set · Day "+n; }
function bonusOpen(sec, n){ return !!S.teacher || (modOpen(sec) && !!(S.days[dayKey(sec,n)]||{}).done); }
function bonusButton(sec, n, current){
  const d = bonusOf(sec,n); if(!d) return null; const open = bonusOpen(sec,n), done = !!(S.days[dayKey(sec,d.n)]||{}).done;
  return h("button",{class:"day-btn extra"+(done?" done":"")+(open?"":" locked"),"aria-current":current?"true":"false",disabled:open?null:true,title:open?null:"Finish Day "+n+" first",onclick:()=>go({name:"bonus",sec,day:n})},
    h("span",{class:"day-num",html: done? "✓" : (open? "★" : LOCK_SVG)}),
    h("span",null, h("div",{class:"day-title"},bonusName(n)), h("div",{class:"day-sub"}, done? "Completed" : (open? "Optional · "+d.task : "Opens when Day "+n+" is finished"))));
}
function viewBonus(){
  const sec = VIEW.sec, n = VIEW.day, s = BS.sections[sec], day = bonusOf(sec,n);
  if(!day) return viewHome();
  if(!modOpen(sec)) return lockedSection(sec);
  let track = trackFor(sec, n, true); const sel = trackSelect(sec, n, true); const dk = dayKey(sec, day.n);
  const head = h("div",{class:"sheet-head"}, h("div",{class:"row",style:"justify-content:space-between"}, h("span",{class:"eyebrow"}, s.title+" · "+bonusName(n)), (S.days[dk]||{}).done? h("span",{class:"pill ok"},"Completed") : null), h("h1",null, bonusName(n)), h("div",{class:"meta"}, h("span",{class:"pill"}, day.task), h("span",{class:"pill plain"}, "≈ "+durText(dayMinutes(day))), h("span",{class:"pill plain"}, "Optional")), h("p",{class:"objective",html:"<b>By the end of this set:</b> you can "+day.objective}));
  const back = h("button",{class:"btn",onclick:()=>go({name:"sec",sec,day:n})},"← Day "+n);
  if(!bonusOpen(sec,n)) return h("main",{class:"page"}, h("div",{class:"desk"}, track, h("div",{class:"sheet"}, sel, head, h("div",{class:"hard-card"}, h("h3",null,"Finish Day "+n+" first")), h("div",{class:"day-foot"}, back))));
  const stages = day.stages.map((st,si)=>h("section",{class:"stage"}, h("div",{class:"stage-head"}, h("span",{class:"stage-no"},"STAGE "+(si+1)+" / "+day.stages.length), h("h3",null, st.title || STAGE[st.kind]), h("span",{class:"pill plain"}, STAGE[st.kind]||st.kind), st.mins? h("span",{class:"pill plain"}, st.mins+" min"):null), h("div",{class:"stage-body"}, ...st.blocks.map((b,bi)=>h("div",{class:"blk",id:"blk-"+blkKey(day,dk,si,bi)}, renderBlock(b, {key:blkKey(day,dk,si,bi)})))) ));
  const status = h("p",{class:"small"}); const list = h("ul",{class:"req-list"});
  function refresh(){
    const reqs = dayReqs(sec, day); const all = reqs.every(r=>r.ok);
    if(all && !(S.days[dk]||{}).done){ S.days[dk] = {done:true, at:new Date().toISOString()}; persist(); celebrate(); toast(bonusName(n)+" complete."); const nt = trackFor(sec, n, true); track.replaceWith(nt); track = nt; }
    status.textContent = (S.days[dk]||{}).done? "Extra set complete. You worked at C2 level." : "This set is optional. To mark it complete, finish every activity with at least 90% accuracy.";
    list.innerHTML = ""; reqs.forEach(r=>list.append(h("li",{class:r.ok?"ok":""}, h("span",{class:"tick","aria-hidden":"true"}, r.ok?"✓":""), h("a",{href:"#"+r.id,onclick:(e)=>{ e.preventDefault(); const t=document.getElementById(r.id); if(t) t.scrollIntoView({behavior:"smooth",block:"start"}); }}, r.label))));
    const low = (reqs.find(r=>r.acc && !r.ok)||{}).low;
    if(low && low.length) list.append(h("li",null, h("span"), h("button",{class:"btn sm primary",type:"button",onclick:()=>{ low.forEach(x=>{ delete S.res[x.k]; }); save(); go({name:"bonus",sec,day:n}); }},"Redo the sets below 90%")));
  }
  onSaveHook = refresh; refresh();
  return h("main",{class:"page"}, h("div",{class:"desk"}, track, h("div",{class:"sheet"}, sel, head, ...stages, h("div",{class:"day-foot",style:"flex-direction:column;align-items:stretch"}, h("h3",null,"Checklist"), status, list, h("div",{class:"row"}, back)))));
}

function viewTutorials(){''')
rep('else if(VIEW.name==="hard") v = viewHard();', 'else if(VIEW.name==="hard") v = viewHard();\n  else if(VIEW.name==="bonus") v = viewBonus();')

# 6. Simulator: Tests 16-23 (Mock 3 after Day 16, Mock 4 after Day 17)
rep("built: [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],", "built: [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23],")
rep('["Final rehearsal A","Final rehearsal B","Final rehearsal C"].forEach(r=>SIM.plan.push({n:n++, mod:"all", role:r}));',
    '["Final rehearsal A","Final rehearsal B","Final rehearsal C"].forEach(r=>SIM.plan.push({n:n++, mod:"all", role:r}));\n  mods.forEach(m=>{ SIM.plan.push({n:n++, mod:m, role:"Mock 3", after:16}, {n:n++, mod:m, role:"Mock 4", after:17}); });')
page.write_text(ss)
for n in range(16, 24):
    t = (src_tests / f"t{n}.js").read_text().replace("BandSix", "StratSix")
    pathlib.Path(f"tests/t{n}.js").write_text(t)
print("ported")
