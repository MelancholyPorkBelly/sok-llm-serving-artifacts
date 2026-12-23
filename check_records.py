from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


master = read("p1_1_master_coded_taxonomy.csv")
subset = read("p1_1_master_taxonomy_attack_defense.csv")
corpus = read("corpus.csv")
required = [
    "variation_source",
    "observer_tier",
    "counterfactual_verdict",
    "attribution_status",
    "prior_baseline_status",
]

assert len(master) == 211, len(master)
assert len(subset) == 86, len(subset)
assert len(corpus) == 211, len(corpus)
assert [int(row["manuscript_ref"]) for row in master] == list(range(1, 212))
for field in required:
    assert all(str(row.get(field, "")).strip() for row in master), field

print("PASS: 211 master rows, 86 security-evidence rows, 211 corpus rows, and required coding fields are present.")
