"""How many jobs are reachable in half an hour?."""

from collections import defaultdict
from heapq import heappush, heappop
from math import inf, isfinite


def travel(data, allow_transit):
    edges = defaultdict(list)
    for a,b,minutes,mode in data["edges"]:
        if not isfinite(minutes) or minutes<=0:
            raise ValueError("Travel times must be positive")
        if mode=="walk" or allow_transit:
            edges[a].append((b,minutes,mode))
    initial = (data["origin"],"walk")
    queue = [(0,*initial)]
    best = {initial:0}
    while queue:
        time,stop,line = heappop(queue)
        if time>best[stop,line]:
            continue
        for other,duration,next_line in edges[stop]:
            wait = 0 if next_line=="walk" or next_line==line else data["headway"][next_line]/2
            if wait<0 or not isfinite(wait):
                raise ValueError("Invalid service frequency")
            new = time + wait + duration
            if new<best.get((other,next_line),inf):
                best[other,next_line] = new
                heappush(queue,(new,other,next_line))
    arrivals = {node:min((t for (s,_),t in best.items() if s==node),default=None)
                for node in data["jobs"]}
    return dict(minutes=arrivals,jobs=sum(data["jobs"][s] for s,t in arrivals.items()
                                        if t is not None and t<=data["cutoff_min"]))


def analyze(data):
    if data["cutoff_min"] < 0 or any(n<0 for n in data["jobs"].values()):
        raise ValueError("Negative cutoff or jobs")
    return {"walking":travel(data,False),"transit":travel(data,True)}

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
