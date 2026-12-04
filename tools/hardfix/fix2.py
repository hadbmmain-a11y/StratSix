#!/usr/bin/env python3
"""Second pass after blind review: corrections to recordings, stems and a few keys (one-time)."""
import json, pathlib
page = pathlib.Path("index.html"); ss = page.read_text()
a = ss.index("/* ===== Listening Extra Hard Sets, Days 6-16"); b = ss.index("Object.keys(SETS).forEach", a); R = ss[a:b]
def sub(old, new):
    global R
    assert R.count(old) == 1, (R.count(old), old)
    R = R.replace(old, new)
sub("We didn't know they were so close to the floor.", "We didn't realize the sound carried so easily to the room below.")
sub("found that charging reduced printing by almost half, and as a result less waste.", "found that charging cut printing by almost half and, as a result, reduced waste.")
sub("a mores in another", "one of the mores in another")
sub("how enzymes achieve this specificity:", "how selective enzymes are:")
sub("A rare finding is that even infants show surprise at violations of scales from their own culture, but not from others, suggesting that this learning starts early.", "Studies also suggest that, within the first year of life, infants become more sensitive to wrong notes in the music of their own culture than in unfamiliar music, so this learning starts early.")
sub("as when we know Romeo is about to find Juliet apparently dead, but is in fact only sleeping.", "as when we know that Juliet, whom Romeo is about to find apparently dead, is in fact only sleeping.")
sub("A related warning: the mean can also mislead in the opposite direction.", "A related warning: the mean can also mislead you about exam results.")
sub("in which a faulty gene is corrected in a patient's blood cells.", "in which a patient's own blood cells are edited so that they can make healthy hemoglobin.")
sub("Banting sold the patent to the University of Toronto for one dollar, believing that the treatment should be available to everyone.", "The patent was sold to the University of Toronto for a token sum, because the discoverers believed that the treatment should be available to everyone.")
sub("lives a microscopic algae", "live microscopic algae")
sub("One gave 0.12 molar, another 0.19, and the third 0.15.", "One gave 0.12 molar, another 0.13, and the third 0.19.")
sub("That's the group that helped you pass statistics, right?", "That's the group that's been helping you with statistics, right?")
sub("Your acceptance deadlines? Let me guess: both in two weeks.", "Check both offer letters, but acceptance deadlines usually come quickly, so I'd write to those alumni this week.")

dec = json.JSONDecoder(); lines = R.split("\n"); seen = set()
def row(question, **ch):
    hits = []
    for i, l in enumerate(lines):
        if l.startswith('["' + question + '"'):
            hits.append(i)
    assert len(hits) == 1, (question, len(hits))
    arr, end = dec.raw_decode(lines[hits[0]])
    for k, v in ch.items():
        arr[{"q":0, "k":1, "w":slice(2,5), "why":5}[k]] = v
    lines[hits[0]] = json.dumps(arr, ensure_ascii=False) + lines[hits[0]][end:]
row("What criticism does the woman make of other candidates?", q="What criticism is made of one of the other candidates?")
row("How is this year's exhibition different from usual?", q="What does the speaker point out about this year's exhibition?")
row("What does carbon-14 measure?", q="What does radiocarbon dating estimate?")
row("What did the pancreas do in insulin resistance?", q="What does the pancreas do in insulin resistance?")
row("Why did Banting sell the patent for a dollar?", q="Why was the insulin patent sold for a token sum?", k="The discoverers wanted the treatment open to everyone",
    w=["The discoverers doubted that the new drug would really work", "Banting and Best could not agree on how to share the profits", "The university planned to earn large sums by selling the drug"],
    why="The lecture says it was sold for a token sum \"because the discoverers believed that the treatment should be available to everyone.\" Doubt and profit are never given as reasons.")
row("What example of a CRISPR treatment does the professor give?", k="Editing a patient's blood cells to treat sickle cell disease",
    why="The professor describes sickle cell trials in which \"a patient's own blood cells are edited so that they can make healthy hemoglobin.\" The twins belong to the 2018 controversy.")
row("What does the finding about infants suggest?", why="Infants soon notice wrong notes better in their own culture's music, and the speaker concludes that \"this learning starts early.\" Nothing says babies are born knowing every scale.")
R = "\n".join(lines)
page.write_text(ss[:a] + R + ss[b:])
print("ok")
