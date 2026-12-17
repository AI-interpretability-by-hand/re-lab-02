"""02 · What an attention head reads and writes"""
import json
import math


def lab02(rng):
    """Hold QK scores fixed while rescaling the value projection."""
    weights = [math.exp(s) for s in (0, math.log(2), 0)]
    a = [w/sum(weights) for w in weights]
    rows = []
    for c in [0, 1, 1.5, 2]:
        x = 1 + a[0] + a[2]
        y = a[1]*2*c
        rows.append(dict(scale=c, state=[x, y], gap=x-y))
    return dict(attention=a, sweep=rows)


if __name__ == "__main__":
    result = lab02(None)
    print(json.dumps(result, indent=2, allow_nan=False))
