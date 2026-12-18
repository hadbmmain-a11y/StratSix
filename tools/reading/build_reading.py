#!/usr/bin/env python3
"""Splices the Writing II background-reading gate into index.html.
Source: tools/reading/reading_patch.js + tools/reading/readings.json (one entry per Academic Discussion: day, match text from the professor's question, title, text, vocab).
Run from the project folder:  python3 tools/reading/build_reading.py
Safe to run again: the patch sits between RGATE_PATCH_START / RGATE_PATCH_END, and the day-requirement line is only added once."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
idx = os.path.join(ROOT, "index.html")
s = open(idx, encoding="utf-8").read()
js = open(os.path.join(HERE, "reading_patch.js"), encoding="utf-8").read()
data = json.load(open(os.path.join(HERE, "readings.json"), encoding="utf-8"))
js = js.replace("/*READINGS_JSON*/[]", json.dumps(data, ensure_ascii=False))
block = "/*RGATE_PATCH_START*/\n" + js + "\n/*RGATE_PATCH_END*/\n"
if "/*RGATE_PATCH_START*/" in s:
    s = re.sub(r"/\*RGATE_PATCH_START\*/.*?/\*RGATE_PATCH_END\*/\n", lambda m: block, s, flags=re.S)
else:
    anchor = "/* test hooks exist only when a test harness sets window.__BS_ENABLE_TEST"
    assert s.count(anchor) == 1, "anchor not found"
    s = s.replace(anchor, block + anchor)
req_old = 'if(ok!==null) out.push({label:(st.title||STAGE[st.kind])+": "+REQ_LABEL[b.t], ok, id:"blk-"+key, si});'
req_new = req_old + '\n    if(b.t==="write" && b.reading) out.push({label:(st.title||STAGE[st.kind])+": read the background", ok:!!(S.reading||{})[b.reading.id?"rd:"+b.reading.id:key], id:"blk-"+key, si});'
s = re.sub(r"\n    if\(b\.t===\"write\" && b\.reading\) out\.push\(.*?\);(?=\n)", "", s)
assert s.count(req_old) == 1, "dayReqs line not found"
s = s.replace(req_old, req_new)
open(idx, "w", encoding="utf-8").write(s)
print("reading gate spliced:", len(data), "readings")
