#!/usr/bin/env python3
"""Usage: python3 -I check.py <day number>   (checks out/dayNN.json against in/dayNN.json)"""
import json,sys,pathlib,re,collections
H=pathlib.Path(__file__).resolve().parent.parent; n=int(sys.argv[1])
I={q["id"]:q for b in json.loads((H/"in"/f"day{n:02d}.json").read_text()) for q in b["questions"]}
O=json.loads((H/"out"/f"day{n:02d}.json").read_text()); err=[]; rank=collections.Counter()
if set(I)!=set(O): err.append(f"id mismatch: missing {sorted(set(I)-set(O))[:5]} extra {sorted(set(O)-set(I))[:5]}")
whys=collections.Counter()
for i,q in I.items():
    if i not in O: continue
    w=O[i].get("wrong",[]); why=O[i].get("why","").strip(); k=q["correct"]; L=len(k)
    if len(w)!=3 or len({x.strip().lower().rstrip('.') for x in w+[k]})!=4: err.append(i+" needs 3 distinct wrong options, none equal to the key"); continue
    for x in w:
        if not (min(0.75*L,L-6)<=len(x)<=max(1.3*L,L+8)): err.append(f"{i} length {len(x)} vs key {L}: {x}")
        if re.match(r"(all|none|both) of",x,re.I): err.append(i+" no all/none of the above")
    if len(why)<60 or len(why)>330: err.append(f"{i} why length {len(why)} (60-330)")
    if re.search(r"\([A-D]\)|\b[Oo]ption [A-D]\b|first option|last option",why): err.append(i+" why must not cite letters/positions")
    whys[why]+=1
    ls=[len(x) for x in w]
    if all(L>x for x in ls): rank["longest"]+=1
    if all(L<x for x in ls): rank["shortest"]+=1
t=len(I)
for r in("longest","shortest"):
    p=100*rank[r]/t
    if not 15<=p<=32: err.append(f"key is strictly {r} in {p:.0f}% of questions; must be 15-32%")
if any(c>1 for c in whys.values()): err.append("duplicate explanations")
print("\n".join(err[:60]) or "OK"); print("key longest %d%%, shortest %d%%, errors %d"%(100*rank['longest']/t,100*rank['shortest']/t,len(err)))
