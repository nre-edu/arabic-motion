"""Offline preflight. Read a bounded JSON plan on stdin. Never invoke providers."""
import json
import math
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate field")
        result[key] = value
    return result


def fields(obj, names):
    require(type(obj) is dict and set(obj) == set(names.split()), "unexpected or missing fields")


def check(plan):
    fields(plan, "fps mode rights currency ceiling spent shots")
    require(type(plan["fps"]) is int and 1 <= plan["fps"] <= 120, "fps")
    require(plan["rights"] in ("original", "licensed", "authorized", "public-domain"), "rights")
    require(plan["mode"] in ("local", "estimate"), "mode")
    cur = plan["currency"]
    require(type(cur) is str and len(cur) == 3 and cur.isascii() and cur.isalpha() and cur.isupper(), "currency")
    shots = plan["shots"]
    require(type(shots) is list and 1 <= len(shots) <= 500, "shots")
    def money(n):
        require(type(n) is int and 0 <= n <= 10**12, "invalid amount")
        return n
    maximum = money(plan["ceiling"])
    total = money(plan["spent"])
    last = 0
    for i, shot in enumerate(shots, 1):
        fields(shot, "n start end subject action continuity unit attempts")
        require(type(shot["n"]) is int and shot["n"] == i, "shot order")
        for key in ("subject", "action", "continuity"):
            s = shot[key]
            require(type(s) is str and 0 < len(s.strip()) <= len(s) <= 400, "missing shot direction")
        a, b = shot["start"], shot["end"]
        require(all(type(x) in (int, float) and 0 <= x <= 86400 and math.isfinite(x)
                    for x in (a, b)), "invalid time")
        require(last <= a < b and int(a*plan["fps"]+.5) < int(b*plan["fps"]+.5), "overlap or empty shot")
        last = b
        count = shot["attempts"]
        require(type(count) is int and 1 <= count <= 20, "attempts")
        total += count * money(shot["unit"])
    require(total <= maximum, "over budget")
    if plan["mode"] == "local":
        require(maximum == 0, "local must be zero cost")
    else:
        require(maximum > 0 and all(s["unit"] > 0 for s in shots), "missing estimate")
    return total


def main():
    try:
        raw = sys.stdin.buffer.read(1048577)
        require(len(raw) <= 1048576, "too large")
        plan = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
        total = check(plan)
    except (ValueError, RecursionError, TypeError, OverflowError):
        print("REJECT: invalid plan, timing, rights or budget. No action taken.", file=sys.stderr)
        return 1
    print(f"PASS: {len(plan['shots'])} shots, {total} minor units. Planning only. No execution authorized.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
