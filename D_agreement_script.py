#!/usr/bin/env python3
"""
Merge Dr Aljehani's returned scores with the charted Table 1 values and report agreement.

Usage:  python3 -I kappa.py Aljehani_Scoring_Sheet_COMPLETED.csv

Reports, overall and for the metabolic flux column on its own:
  n, observed agreement, Cohen's kappa, its 95% CI, and PABAK.
PABAK is reported because the category marginals are skewed (dash 55/115);
unadjusted kappa understates agreement under skewed marginals.
Writes merged_for_resolution.csv listing every disagreement for the discussion step.
"""
import csv, sys, math
from collections import Counter

CATS = ["filled", "open", "dash"]

def load(path, score_col):
    out = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            v = (r[score_col] or "").strip().lower()
            if v in ("f","●"): v = "filled"
            if v in ("o","○"): v = "open"
            if v in ("d","-","—"): v = "dash"
            out[(r["Study"].strip(), r["Step"].strip())] = (v, r.get("Note_if_not_obvious") or r.get("Charted_qualifier") or "")
    return out

def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ma, mb = Counter(a for a,_ in pairs), Counter(b for _,b in pairs)
    pe = sum((ma[c]/n) * (mb[c]/n) for c in CATS)
    k = (po - pe) / (1 - pe) if pe < 1 else float("nan")
    se = math.sqrt(po * (1 - po) / (n * (1 - pe) ** 2)) if pe < 1 else float("nan")
    pabak = (len(CATS) * po - 1) / (len(CATS) - 1)   # k categories
    return n, po, k, k - 1.96*se, k + 1.96*se, pabak

def report(label, pairs):
    n, po, k, lo, hi, pabak = kappa(pairs)
    print(f"\n{label}")
    print(f"  n cells              {n}")
    print(f"  observed agreement   {po:.3f}  ({sum(a==b for a,b in pairs)}/{n})")
    print(f"  Cohen's kappa        {k:.3f}   95% CI {lo:.3f} to {min(hi,1.0):.3f}")
    print(f"  PABAK                {pabak:.3f}")
    if hi > 1.0:
        print(f"    note: the normal-approximation upper bound was {hi:.3f}, truncated at 1.000.")
    if n < 50:
        print(f"    note: n={n} is small; report this CI as wide, do not read precision into it.")

def main(path):
    a = load("/home/claude/kappa/Charted_Table1_RaterA.csv", "Charted_score")
    b = load(path, "Score_filled_open_dash")
    missing = [k for k in a if k not in b or b[k][0] not in CATS]
    if missing:
        print(f"STOP: {len(missing)} cells unscored or unrecognised. First few: {missing[:5]}")
        sys.exit(1)
    keys  = sorted(a)
    pairs = [(a[k][0], b[k][0]) for k in keys]
    report("ALL 115 CELLS", pairs)
    flux = [(a[k][0], b[k][0]) for k in keys if "metabolic flux" in k[1]]
    report("METABOLIC FLUX COLUMN ONLY (carries the central claim)", flux)

    with open("/home/claude/kappa/merged_for_resolution.csv","w",newline="",encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Study","Step","Charted_A","Aljehani_B","Agree","A_qualifier","B_note","Resolved_score"])
        for k in keys:
            w.writerow([k[0], k[1], a[k][0], b[k][0],
                        "yes" if a[k][0]==b[k][0] else "NO", a[k][1], b[k][1], ""])
    d = [k for k in keys if a[k][0] != b[k][0]]
    print(f"\n{len(d)} disagreements written to merged_for_resolution.csv for discussion.")
    for k in d:
        print(f"  {k[0]:<22} {k[1]:<28} charted={a[k][0]:<7} Aljehani={b[k][0]}")

if __name__ == "__main__":
    main(sys.argv[1])
