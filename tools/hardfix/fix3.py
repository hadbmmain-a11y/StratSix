#!/usr/bin/env python3
"""Third pass: make quoted evidence in explanations match the recordings exactly (one-time)."""
import json, pathlib
page = pathlib.Path("index.html"); ss = page.read_text()
a = ss.index("/* ===== Listening Extra Hard Sets, Days 6-16"); b = ss.index("Object.keys(SETS).forEach", a)
dec = json.JSONDecoder(); lines = ss[a:b].split("\n")
def fix(old, new):
    hits = 0
    for i, l in enumerate(lines):
        if not l.startswith('["'): continue
        try: arr, end = dec.raw_decode(l)
        except ValueError: continue
        if len(arr) == 6 and old in arr[5]:
            arr[5] = new; lines[i] = json.dumps(arr, ensure_ascii=False) + l[end:]; hits += 1
    assert hits == 1, (hits, old)
fix('answers "what if they get defensive?"', 'The advice answers "And if they get defensive?" By blaming the thin walls, she avoids attacking them, since "Most people have no idea how far sound carries." She is not asked to hide that she hears them.')
fix("We didn't know they were so close,", 'She says "I don\'t think it was loud" and "We didn\'t realize the sound carried so easily," yet someone below complained. She admits which night it was and doesn\'t blame another room.')
fix("is more persuasive than letting someone else find them", 'He says that if she presents objections fairly, "the audience will trust you more," and that naming weaknesses herself is "more persuasive than letting someone else find them."')
fix("charging reduced printing by almost half", 'At another university, "charging cut printing by almost half" and reduced waste. It was the charge, not a free quota, that had this effect.')
fix("But first, let's consider how the Dust Bowl", 'She says "Later, I\'ll come back to how policy also helped solve it. But first, let\'s consider how the Dust Bowl changed" American thinking about farmland. The policy solution comes afterwards.')
fix("hopeful message here: small changes", 'Near the end the speaker says, "I think there\'s a hopeful message here. Small changes can make a large difference." Problems such as bird deaths are admitted, but the tone is not resigned or alarmed.')
fix("and later metal had been used in Korea", 'The talk says clay type had been used in China and, later, "movable type made of metal in Korea". The question asks about metal type. China is also linked to the earlier woodblock printing.')
fix("Let me guess: both in two weeks", 'He says "acceptance deadlines usually come quickly" and that he would write to the alumni "this week". That suggests both deadlines are probably close. Nothing suggests extra time or a missed date.')
fix("to develop ways to preserve vaccines without refrigeration", 'Researchers study the proteins "in the hope of developing ways to preserve vaccines without refrigeration." Radiation and drying are mentioned about the animals, but the stated goal is vaccines.')
page.write_text(ss[:a] + "\n".join(lines) + ss[b:]); print("ok")
