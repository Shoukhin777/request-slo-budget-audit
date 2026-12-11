# Created and owned by Shoukhin.
"""Exact request-weighted SLO budget accounting."""
import argparse,json
from fractions import Fraction
def integer(x,lo=0,hi=2**63-1):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def q(x):return None if x is None else {"numerator":x.numerator,"denominator":x.denominator}
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    target=integer(d.get("target_basis_points"),1,10000)
    windows=d.get("windows")
    if not isinstance(windows,list) or len(windows)>100000:raise ValueError("invalid windows")
    rows=[]
    for w in windows:
        if not isinstance(w,dict):raise ValueError("invalid window")
        a=integer(w.get("start"));b=integer(w.get("end"));n=integer(w.get("total"));bad=integer(w.get("failed"),0,n)
        if b<=a:raise ValueError("invalid interval")
        rows.append((a,b,n,bad))
    rows.sort();previous=-1
    for a,b,n,bad in rows:
        if a<previous:raise ValueError("overlapping windows")
        previous=b
    total=sum(n for _,_,n,_ in rows);failed=sum(x for _,_,_,x in rows)
    allowed=Fraction(total*(10000-target),10000)
    success=Fraction(total-failed,total) if total else None
    burn=Fraction(failed,1)/allowed if allowed else None
    return {"window_count":len(rows),"observed_seconds":sum(b-a for a,b,_,_ in rows),
            "total_requests":total,"failed_requests":failed,"target_basis_points":target,
            "success_rate":q(success),"allowed_failures":q(allowed),"remaining_error_budget":q(allowed-failed),
            "burn_rate":q(burn),"passed":bool(total) and failed<=allowed,"has_requests":bool(total)}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2));return 0 if r["passed"] else 1
    except (OSError,ValueError):p.error("invalid request observations")
if __name__=="__main__":raise SystemExit(main())
