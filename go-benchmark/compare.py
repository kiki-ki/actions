import re
import sys
from collections import defaultdict
from statistics import median


def read(path):
    runs, package = defaultdict(lambda: defaultdict(list)), ""
    with open(path) as lines:
        for line in lines:
            if line.startswith("pkg: "):
                package = line.split()[1]
            elif line.startswith("Benchmark"):
                name, _, *values = line.split()
                for value, unit in zip(values[::2], values[1::2]):
                    runs[package, re.sub(r"-\d+$", "", name)][unit].append(float(value))
    return {key: {unit: median(v) for unit, v in units.items()} for key, units in runs.items()}


def main(base_path, head_path, max_time_ratio, max_allocs_ratio):
    base, head = read(base_path), read(head_path)
    limits = {"ns/op": float(max_time_ratio), "allocs/op": float(max_allocs_ratio)}
    worse = False
    print("| Benchmark | Unit | Base | Head | Ratio | Limit |")
    print("|---|---|---|---|---|---|")
    for key in sorted(base.keys() & head.keys()):
        for unit, limit in limits.items():
            before, after = base[key][unit], head[key][unit]
            ratio = after / before if before else float("inf") if after else 1
            failed = ratio > limit
            worse |= failed
            print(f"| {'.'.join(key)} | {unit} | {before:,.0f} | {after:,.0f} | {ratio:.2f}{' ❌' if failed else ''} | {limit} |")
    for title, keys in ("New", head.keys() - base.keys()), ("Removed", base.keys() - head.keys()):
        if keys:
            print(f"\n{title}: {', '.join('.'.join(key) for key in sorted(keys))}")
    return worse


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
