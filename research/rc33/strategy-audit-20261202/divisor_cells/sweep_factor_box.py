#!/usr/bin/env python3
"""Exhaustive rectangular box in canonical A_+,C_+ factors; no height cap."""
import argparse
import json
import time
from collections import Counter
from math import gcd
from pathlib import Path
from sweep_fixed_factors import run


def sweep(limit, outpath):
    started=time.monotonic()
    pairs=[(b,d) for b in range(3,limit+1,2)
                  for d in range(3,limit+1,2) if gcd(b,d)==1]
    counts=Counter()
    cores=[]
    completed=[]
    report={"canonical_factor_box":{"lower_inclusive":3,"upper_inclusive":limit,
                "parity":"odd","restriction":"gcd(b,d)=1"},
            "scope":"All primitive realizable cores in this canonical-factor box; both j; no height cutoff",
            "uniform_derived_height_bound_strict":4*limit**4,
            "expected_factor_pairs":len(pairs),"complete":False}

    def save():
        report.update({"completed_factor_pairs":len(completed),
            "last_completed_pair":list(pairs[len(completed)-1]) if completed else None,
            "total_counters":dict(counts),"cores":cores,
            "per_factor_pair":completed,"elapsed_seconds":time.monotonic()-started})
        outpath.write_text(json.dumps(report,indent=2)+"\n")

    for i,(b,d) in enumerate(pairs,1):
        result=run(b,d,quiet=True)
        counts.update(result["total_counters"])
        cores.extend(result["cores"])
        completed.append({"b":b,"d":d,"counters":result["total_counters"],
                          "cores":len(result["cores"])})
        if i%100==0 or i==len(pairs):
            save()
            print(json.dumps({"complete_pairs":i,"total_pairs":len(pairs),
                "last_pair":[b,d],"cofactor_cells":counts["cells_in_geometric_cofactor_box"],
                "cores":len(cores),"elapsed_seconds":time.monotonic()-started}),flush=True)
    report["complete"]=True
    save()
    return report


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--limit",type=int,default=101)
    ap.add_argument("--output",type=Path,
                    default=Path(__file__).with_name("factor_box_101_result.json"))
    args=ap.parse_args()
    r=sweep(args.limit,args.output)
    print(json.dumps({"complete":r["complete"],"saved":str(args.output),
                      "cores":len(r["cores"]),"elapsed_seconds":r["elapsed_seconds"]}),flush=True)
