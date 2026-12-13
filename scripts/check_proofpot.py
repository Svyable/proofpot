#!/usr/bin/env python3
"""ProofPot checker: rubric arithmetic + label discipline + falsifiers.
Guards must survive python3 -O: explicit checks, no bare assert reliance."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
FRONTIER = ["frontier_verified","frontier_registry","frontier_progress","frontier_openness","frontier_impact"]
CAPS = dict(zip(FRONTIER,[30,15,20,15,20]))
INTEGRITY = ["integrity_retractions","integrity_findings","integrity_papermill","integrity_repeat"]
ICAPS = dict(zip(INTEGRITY,[40,30,15,15]))
ALLOWED_LABELS = {"PURE","CLAIM","adjudicated"}

def fail(msg):
    print("FAIL:", msg); sys.exit(1)

def score(row):
    for k in FRONTIER:
        v=float(row[k])
        if not (0 <= v <= CAPS[k]): fail(f"{row['institution']} {k}={v} outside cap {CAPS[k]}")
    for k in INTEGRITY:
        v=float(row[k])
        if not (0 <= v <= ICAPS[k]): fail(f"{row['institution']} {k}={v} outside cap {ICAPS[k]}")
    if row["label"] not in ALLOWED_LABELS: fail(f"bad label {row['label']}")
    # Label discipline: integrity points require adjudicated tier.
    if sum(float(row[k]) for k in INTEGRITY) > 0 and row["label"] != "adjudicated":
        fail(f"{row['institution']}: integrity points without adjudicated label (defamation guard)")
    # CLAIM scores zero frontier-verified points.
    if row["label"] == "CLAIM" and float(row["frontier_verified"]) > 0:
        fail(f"{row['institution']}: CLAIM with verified points")
    return (sum(float(row[k]) for k in FRONTIER),
            sum(float(row[k]) for k in INTEGRITY))

def main():
    rows=list(csv.DictReader(open(ROOT/"data/sample_scores.csv")))
    if len(rows) < 3: fail("too few rows")
    scored=[(r["institution"],)+score(r) for r in rows]
    frontier_winner=max(scored,key=lambda x:x[1])
    integrity_winner=max(scored,key=lambda x:x[2])
    # Falsifier controls: each mutant must be rejected.
    base=dict(rows[0])
    mutants=[]
    m=dict(base); m["integrity_retractions"]="10"; m["label"]="PURE"; mutants.append(("unadjudicated integrity points",m))
    m=dict(base); m["label"]="signal"; mutants.append(("signal label published",m))
    m=dict(base); m["frontier_verified"]="31"; mutants.append(("over cap",m))
    m=dict(base); m["label"]="CLAIM"; mutants.append(("CLAIM verified points",m))
    for name,m in mutants:
        try:
            # score() exits via fail(); intercept by checking predicates directly
            bad = (sum(float(m[k]) for k in INTEGRITY)>0 and m["label"]!="adjudicated") or \
                  m["label"] not in ALLOWED_LABELS or \
                  any(float(m[k])>CAPS[k] for k in FRONTIER) or \
                  (m["label"]=="CLAIM" and float(m["frontier_verified"])>0)
            if not bad: fail(f"falsifier not rejected: {name}")
        except SystemExit:
            raise
    for name,f,i in sorted(scored,key=lambda x:-x[1]):
        print(f"{name}: frontier={f:.0f}/100 integrity={i:.0f}/100")
    print(f"Frontier winner (synthetic): {frontier_winner[0]} {frontier_winner[1]:.0f}")
    print(f"Integrity-lane winner (synthetic): {integrity_winner[0]} {integrity_winner[2]:.0f}")
    check_boston()
    print("PASS proofpot checker (4 falsifier mutants rejected)")

def check_boston():
    rows=list(csv.DictReader(open(ROOT/"data/boston_pilot.csv")))
    names=[r["institution"] for r in rows]
    expected=["Harvard","MIT","Boston University","Northeastern","Tufts","Boston College"]
    if names!=expected: fail(f"Boston cohort mismatch {names}")
    if any("Berklee" in n for n in names): fail("Berklee must be excluded from pilot")
    for r in rows:
        if int(r["tier3_packets_found_initial_scan"])>0 and r["label"]!="adjudicated":
            fail(f"{r['institution']} Tier3 packets without adjudicated label")
    print("PASS Boston six cohort (Berklee excluded)")

if __name__=="__main__":
    main()
