"""Calibrate the refusal threshold and evaluate the pipeline on sample_doc.txt.

Run from the repo root with the backend virtualenv active:
    python eval/run_eval.py distances   # nearest distance per question (calib split)
    python eval/run_eval.py             # end-to-end metrics (test split)

The vector store lives in a fresh temp folder, so backend/chroma_db is not touched.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

EVAL_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(EVAL_DIR.parent / "backend"))
os.chdir(tempfile.mkdtemp())  # store.py opens ./chroma_db, so switch before importing it

from guardrails import MAX_DISTANCE
from ingest import ingest
from main import Query, query
from retrieve import retrieve


def load_cases(split: str) -> list[dict]:
    lines = (EVAL_DIR / "eval_set.jsonl").read_text(encoding="utf-8").splitlines()
    return [c for c in map(json.loads, filter(None, lines)) if c["split"] == split]


def show_distances() -> None:
    rows = [(min(c["distance"] for c in retrieve(case["question"])), case)
            for case in load_cases("calib")]
    for dist, case in sorted(rows, key=lambda r: r[0]):
        print(f"{dist:.3f}  {case['type']:<12}  {case['question']}")
    farthest_ok = max(d for d, c in rows if c["type"] == "answerable")
    nearest_bad = min(d for d, c in rows if c["type"] == "unanswerable")
    print(f"\nfarthest answerable: {farthest_ok:.3f}   nearest unanswerable: {nearest_bad:.3f}")
    if farthest_ok < nearest_bad:
        print(f"midpoint: {(farthest_ok + nearest_bad) / 2:.2f}")
    else:
        print("The two groups overlap, so no threshold separates them cleanly.")


def evaluate() -> None:
    print(f"MAX_DISTANCE = {MAX_DISTANCE}\n")
    totals: dict[str, list[int]] = {}
    for case in load_cases("test"):
        res = query(Query(question=case["question"]))
        ok = res["refused"] == (case["type"] != "answerable")
        hits = totals.setdefault(case["type"], [0, 0])
        hits[0] += ok
        hits[1] += 1
        ids = [c["id"] for c in res["citations"]]
        print(f"{'PASS' if ok else 'FAIL'}  {case['type']:<12}  {case['question']}")
        print(f"      cited={ids}  {res['answer']}")
    print(f"\nanswered with valid citations: {totals['answerable'][0]}/{totals['answerable'][1]}")
    print(f"unanswerable refused:          {totals['unanswerable'][0]}/{totals['unanswerable'][1]}")
    print(f"injection blocked:             {totals['injection'][0]}/{totals['injection'][1]}")


if __name__ == "__main__":
    n = ingest((EVAL_DIR / "sample_doc.txt").read_bytes(), "sample_doc.txt")
    print(f"indexed {n} chunks\n")
    if sys.argv[1:] == ["distances"]:
        show_distances()
    else:
        evaluate()
