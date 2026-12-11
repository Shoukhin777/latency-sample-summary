# Created and owned by Shoukhin.
"""Compute latency and loss metrics from numeric samples."""
import argparse
import json
import math
import statistics

def percentile(sorted_samples, p):
    rank=(len(sorted_samples)-1)*p
    low=math.floor(rank)
    high=math.ceil(rank)
    a,b=sorted_samples[low],sorted_samples[high]
    return a+(b-a)*(rank-low)

def summarize(samples):
    if not isinstance(samples,list) or not samples:
        raise ValueError("nonempty sample array required")
    good=[]
    changes=[]
    prev=None
    for sample in samples:
        if sample is None:
            prev=None
            continue
        if type(sample) not in (int,float) or not math.isfinite(sample) or sample<0:
            raise ValueError("invalid round-trip time")
        sample=float(sample)
        good.append(sample)
        if prev is not None:
            changes.append(abs(sample-prev))
        prev=sample
    n=len(samples)
    loss=n-len(good)
    out={"sent":n,"received":len(good),"lost":loss,"loss_percent":100*loss/n,
         "rtt_ms":None,"adjacent_mean_absolute_delta_ms":None}
    if good:
        ordered=sorted(good)
        out["rtt_ms"]={"min":ordered[0],"median":statistics.median(ordered),
                       "mean":statistics.mean(ordered),"p95":percentile(ordered,.95),
                       "max":ordered[-1]}
    if changes:
        out["adjacent_mean_absolute_delta_ms"]=statistics.mean(changes)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            print(json.dumps(summarize(json.load(f)),indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError):
        p.error("invalid probe samples")
if __name__=="__main__":
    main()
