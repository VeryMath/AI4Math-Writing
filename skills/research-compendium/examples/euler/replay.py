import json
from math import isqrt
from pathlib import Path


def first_composite(data):
    if set(data) != {"linear", "constant", "start", "stop_inclusive"}:
        raise ValueError("expected integer quadratic parameters and inclusive search bounds")
    if not all(type(value) is int for value in data.values()):
        raise TypeError("integer inputs required")
    start = data["start"]
    stop = data["stop_inclusive"]
    if not 0 <= start <= stop:
        raise ValueError("require a nonnegative inclusive range")
    for n in range(start, stop + 1):
        value = n**2 + data["linear"] * n + data["constant"]
        if value < 2:
            raise ValueError("the prime versus composite check requires values >= 2")
        for divisor in range(2, isqrt(value) + 1):
            if value % divisor == 0:
                return {"first_index": n, "value": value, "factor": divisor, "primes_before": n - start}
    raise ValueError("no composite in the specified range")


if __name__ == "__main__":
    source = Path(__file__).with_name("input.json")
    print(json.dumps(first_composite(json.loads(source.read_text(encoding="utf-8")))))
