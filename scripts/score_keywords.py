"""Score every saved payload against scripts/signatures.json (keyword fraction matched).

Use it to tune keywords: known failures should score 1.0 on their signature,
novel failures should stay below the app's 'known' threshold.
"""
import glob
import json
import os

SIGS = json.load(open("scripts/signatures.json"))
for path in sorted(glob.glob("payloads/*.json")):
    log = json.load(open(path))["log_tail"].lower()
    scores = {s["name"]: sum(k in log for k in s["keywords"]) / len(s["keywords"]) for s in SIGS}
    best = max(scores, key=scores.get)
    print(f"{os.path.basename(path):26} {best:26} {scores[best]:.2f}")
