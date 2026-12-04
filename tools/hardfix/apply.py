#!/usr/bin/env python3
"""One-time rewrite of Listening Extra Hard Sets Days 6-16 in index.html: new wrong options and explanations,
plus a few transcript/question corrections. Usage: python3 tools/hardfix/apply.py <folder with in/ and out/>"""
import sys, json, pathlib
H = pathlib.Path(sys.argv[1]); page = pathlib.Path("index.html"); ss = page.read_text()
a = ss.index("/* ===== Listening Extra Hard Sets, Days 6-16"); b = ss.index("Object.keys(SETS).forEach", a)
region = ss[a:b]

TEXT = [  # corrections to the recordings
 ("Hey, Priya. I wanted", "Hey, Daniel. I wanted"),
 ("The professor said a small p-value doesn't prove the hypothesis, but that's what my notes say from last week.", "The professor said a small p-value doesn't prove the hypothesis, but my notes from last week seem to say that it does."),
 ("With stops, that's six hours.", "With stops, that's seven hours."),
 ("A debate between supporters and opponents will be held Thursday evening", "Before that, a debate between supporters and opponents will be held this Thursday evening"),
 ("movable type made of clay and later metal had been used in Korea", "movable type made of clay had been used in China and, later, movable type made of metal in Korea"),
 ("Roughly eighty percent of the oxygen in the atmosphere is produced by marine algae and plants combined with land plants contributing the rest.", "About half of the oxygen produced on Earth each year comes from marine algae and bacteria, and land plants contribute most of the rest."),
]
for old, new in TEXT:
    assert region.count(old) == 1, old
    region = region.replace(old, new)

EDIT = {  # question id -> changes
 "6.B.4.1": {"q": "How does the professor respond after hearing her explanation?"},
 "8.B.1.2": {"q": "Why is a half-second of dark suggested before the curtain call?"},
 "8.B.9.1": {"why": ("six-hour", "seven-hour")},
 "11.B.0.0": {"q": "What is the main purpose of the opening part of the talk?"},
 "11.B.11.2": {"k": "A lawyer's time has a higher opportunity cost", "w0": None},
 "13.B.8.2": {"q": "What did Apple build its innovation on, according to the professor?"},
 "14.B.10.3": {"q": "What lesson does she draw?"},
 "14.B.10.4": {"q": "What will she probably explain next?"},
 "15.A.6.0": {"q": "Whom did Kübler-Ross's original proposal concern?"},
 "15.B.11.3": {"k": "Supplying enough to treat all Allied wounded"},
 "16.A.10.4": {"q": "What is the professor's attitude toward waiting?", "k": "She thinks there is wisdom in it", "w": ("He ", "She ")},
 "16.B.4.2": {"q": "Why was the policy changed?"},
 "16.B.9.3": {"q": "Why does she call it 'unflattering'?"},
}
NEW_W = {"11.B.11.2": ["Cleaning services usually charge lawyers a higher price", "A lawyer puts less value on free time than a student does", "A lawyer's training makes cleaning the house much harder"]}

items = []
for f in sorted((H/"in").glob("day*.json")):
    d = int(f.stem[3:]); O = json.loads((H/"out"/f.name.replace("in","out")).read_text())
    for blk in json.loads(f.read_text()):
        for q in blk["questions"]: items.append((q, O[q["id"]]))
todo = {}
for q, o in items: todo.setdefault((q["question"], q["correct"], tuple(q["old_wrong"])), []).append((q["id"], o))
dec = json.JSONDecoder(); out = []; done = 0
for line in region.split("\n"):
    if line.startswith('["'):
        try: arr, end = dec.raw_decode(line)
        except ValueError: arr = None
        if arr and len(arr) >= 5 and all(isinstance(x, str) for x in arr):
            key = (arr[0], arr[1], tuple(arr[2:5]))
            if key in todo:
                qid, o = todo[key].pop(0); e = EDIT.get(qid, {})
                question, right, wrong, why = arr[0], arr[1], list(o["wrong"]), o["why"].strip()
                question = e.get("q", question); right = e.get("k", right)
                if "w" in e: wrong = [w.replace(*e["w"]) for w in wrong]; why = why.replace("The professor says", "The professor says")
                if qid in NEW_W: wrong = NEW_W[qid]
                if isinstance(e.get("why"), tuple): why = why.replace(*e["why"])
                line = json.dumps([question, right, *wrong, why], ensure_ascii=False) + line[end:]; done += 1
    out.append(line)
assert done == len(items) == 1320, (done, len(items))
region = "\n".join(out)
# every explanation is now written out, so the generic fallback is no longer needed
page.write_text(ss[:a] + region + ss[b:])
print("rewritten", done)
