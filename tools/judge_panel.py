"""Blind judge panel: score submission texts against the ForgeHacks criteria with independent models.

Each judge is a separate headless worker that sees only the rubric and the texts, with the file names hidden and
the order shuffled per judge. Use it on README drafts, the Devpost text or the video script, or to compare two
versions of one text.

Usage:
  python tools/judge_panel.py README.md [other.md ...] [--judges opus sonnet fable]

Writes runs/judge/<timestamp>/report.md and judges.json (runs/ is not committed) and prints the table.
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
import string
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from headless import extract_json, run

ROOT = Path(__file__).resolve().parent.parent
CRITERIA = ["impact", "technical_ai", "innovation", "execution", "presentation"]
SYS = ("You are a strict, experienced judge at a student AI hackathon with about 150 entries. You score only what "
       "the text shows, not what it promises. Answer with JSON only.")


def judge(args):
    n, model, entries = args
    order = entries[:]
    random.Random(100 + n).shuffle(order)
    rubric = (ROOT / "docs/hackathon/JUDGING.md").read_text(encoding="utf-8")
    body = "\n\n".join(f"=== Entry {code} ===\n{text}" for code, text in order)
    prompt = f"""{rubric}

Score each entry 1-10 on each criterion: {", ".join(CRITERIA)}. 5 is an average hackathon entry, 8 is top 10%.
Judge only the text. A claim without evidence or a number without a baseline earns little.

{body}

Return only JSON: {{"scores": [{{"code": "..", {", ".join(f'"{c}": 0' for c in CRITERIA)},
"weakest_point": "...", "best_fix": "..."}}]}}"""
    return model, extract_json(run(model, SYS, prompt))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--judges", nargs="+", default=["opus", "sonnet", "fable"])
    a = ap.parse_args()
    codes = random.Random(time.time_ns()).sample([x + y for x in string.ascii_uppercase for y in string.ascii_uppercase],
                                                 len(a.files))
    key = dict(zip(codes, a.files))
    entries = [(c, Path(f).read_text(encoding="utf-8")) for c, f in key.items()]
    with ThreadPoolExecutor(max_workers=4) as ex:
        results = list(ex.map(judge, [(n, m, entries) for n, m in enumerate(a.judges)]))

    out = ROOT / "runs" / "judge" / time.strftime("%Y-%m-%d-%H%M")
    out.mkdir(parents=True, exist_ok=True)
    (out / "judges.json").write_text(json.dumps({"key": key, "results": results}, indent=1), encoding="utf-8")
    L = ["| File | Mean | " + " | ".join(a.judges) + " | " + " | ".join(CRITERIA) + " |",
         "|---" * (2 + len(a.judges) + len(CRITERIA)) + "|"]
    notes = []
    for code, f in key.items():
        per = {m: next(s for s in r["scores"] if s["code"] == code) for m, r in results}
        tot = {m: statistics.mean(s[c] for c in CRITERIA) for m, s in per.items()}
        crit = [statistics.mean(per[m][c] for m in per) for c in CRITERIA]
        L.append(f"| {f} | **{statistics.mean(tot.values()):.2f}** | " + " | ".join(f"{tot[m]:.1f}" for m in a.judges)
                 + " | " + " | ".join(f"{x:.1f}" for x in crit) + " |")
        notes += [f"\n### {f}"] + [f"- {m}: weakest: {s['weakest_point']} Fix: {s['best_fix']}" for m, s in per.items()]
    report = "\n".join(["# Blind judge panel", ""] + L + ["", "## Weakest points and fixes"] + notes)
    (out / "report.md").write_text(report, encoding="utf-8")
    print(report)
    print(f"\nSaved to {out}")


if __name__ == "__main__":
    main()
