"""Second independent sample of 150 resources for the confirmation run.

Leaves out every resource already used (the pilot and the first 150), draws a new
sample with a different seed, splits it into 3 batches of 50 and checks there is no overlap.

    python prepare_sample2.py
"""
import json, os, subprocess, sys, collections

P = os.environ.get("P")
if not P:
    sys.exit("P is not set - run: source env.sh")

def load(path):
    data = json.load(open(path))
    return data if isinstance(data, list) else data["cases"]

def key(c):                       # works whether a case is a string or a dict
    return json.dumps(c, sort_keys=True)

# 1. everything used before
used = load("pilot_cases.json") + load("cases_150.json")
json.dump(used, open("exclude_run2.json", "w"), indent=1)
print(f"excluding {len(used)} resources already used (pilot + first 150)")

# 2. new sample (same tool and settings as the first one, new seed)
subprocess.run([sys.executable, "make_sample.py", "--pkg", P, "--n", "150", "--seed", "43",
                "--exclude", "exclude_run2.json", "--out", "cases_150_r2.json"], check=True)
new = load("cases_150_r2.json")

# 3. checks
assert len(new) == 150, f"expected 150, got {len(new)}"
assert len({key(c) for c in new}) == 150, "duplicates inside the new sample"
overlap = {key(c) for c in new} & {key(c) for c in used}
assert not overlap, f"{len(overlap)} resources overlap with earlier runs"
print("checks ok: 150 resources, no duplicates, no overlap with pilot or first 150")

# 4. three batches of 50 (same layout as cases_150_b1..b3)
for b in range(3):
    json.dump(new[b * 50:(b + 1) * 50], open(f"cases_150_r2_b{b + 1}.json", "w"), indent=1)
print("written cases_150_r2.json and cases_150_r2_b1.json .. b3.json")

kinds = collections.Counter(c.get("kind", "?") if isinstance(c, dict) else "?" for c in new)
if "?" not in kinds:
    print("resource kinds:", dict(kinds.most_common()))
