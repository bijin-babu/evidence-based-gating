"""Timing per condition from iterative_summary.json files (LLM time only, excluding scanners and --sleep).

    python timing_report.py runs/px_pilot_together runs/ollama_pilot_together ...
"""
import json, os, statistics, sys

print(f"{'run':38} {'cases':>5} {'calls':>5} {'s/call mean':>11} {'min':>6} {'max':>7} {'LLM s/case':>10} {'total min':>9}")
for d in sys.argv[1:]:
    rows = json.load(open(os.path.join(d, "iterative_summary.json")))
    t = [x for r in rows for x in r.get("llm_seconds", [])]
    if not t:
        print(f"{d:38} no per-call timing (run made before timing was added)"); continue
    tot = sum(t)
    print(f"{d:38} {len(rows):>5} {len(t):>5} {statistics.mean(t):>11.1f} {min(t):>6.1f} {max(t):>7.1f} {tot/len(rows):>10.1f} {tot/60:>9.1f}")
