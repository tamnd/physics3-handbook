"""Write the extract of Table III of Rutherford (1900), the decay of the thorium emanation (thoron), and check it.

Source: E. Rutherford, "A radio-active substance emitted from thorium compounds", The London, Edinburgh, and Dublin
Philosophical Magazine and Journal of Science, series 5, 49 (296), 1-14 (1900), doi:10.1080/14786440009463821. The
values were typed from a scan of volume 49 at the Internet Archive (item londonedinburgh549190lond; page 6 is the
leaf n21) on 2026-12-23 and read twice against the scan.

Table III (page 6, potential difference 100 volts): a slow current of air carried the emanation of thorium oxide
into a brass cylinder with an electrode; the flow was stopped, and the ionization current was read at eight times.
The current just before the flow stopped is 1. The text (page 7) says that the current falls to one half in about
one minute. The extract keeps every number as printed.

The checks hold the fit of the text of Q1 Chapter 7 (sec:dcy-decay-law): the least-squares line of ln(current)
against the time, with equal weights, has the slope -0.01145 per second with the standard uncertainty 0.00042 per
second, and so the half-life 60.6 s with 2.2 s.

Run: python3 -I fetch.py           writes extract/table3.csv, extract/conditions.json and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("table3.csv", "conditions.json")

# Table III: time in seconds, current (the current before the flow stopped is 1)
T3 = [("0", "1"), ("28", ".69"), ("62", ".51"), ("118", ".23"), ("155", ".14"), ("210", ".067"), ("272", ".041"),
      ("360", ".018")]

CONDITIONS = {
    "source": "Rutherford 1900, Phil. Mag. (5) 49, 1-14, doi:10.1080/14786440009463821",
    "scan": "archive.org item londonedinburgh549190lond, page 6 (leaf n21)",
    "table": "III",
    "potential_difference_V": 100,
    "method": "ionization current between a brass cylinder and an insulated electrode, read with a Thomson "
              "electrometer, after a slow current of air that carried the emanation from thorium oxide was stopped",
    "normalization": "the current just before the flow of air was stopped is taken as 1",
    "text": "the intensity of the radiation has fallen to one-half its value after an interval of about one minute "
            "(page 7)",
    "columns": {"t_s": "time after the flow stopped, s", "current": "ionization current, relative"},
}


def fit() -> tuple[float, float]:
    """The slope of ln(current) against t (1/s) by least squares with equal weights, and its standard uncertainty."""
    t = [float(a) for a, _ in T3]
    y = [math.log(float(b)) for _, b in T3]
    n = len(t)
    tm, ym = sum(t) / n, sum(y) / n
    sxx = sum((a - tm) ** 2 for a in t)
    b = sum((a - tm) * (c - ym) for a, c in zip(t, y, strict=True)) / sxx
    a0 = ym - b * tm
    s2 = sum((c - a0 - b * a) ** 2 for a, c in zip(t, y, strict=True)) / (n - 2)
    return b, math.sqrt(s2 / sxx)


def verify() -> None:
    assert len(T3) == 8 and T3[0] == ("0", "1")
    cur = [float(b) for _, b in T3]
    assert all(x > y for x, y in zip(cur, cur[1:]))
    b, sb = fit()
    assert f"{b:.5f}" == "-0.01145" and f"{sb:.5f}" == "0.00042"
    assert f"{math.log(2) / -b:.1f}" == "60.6" and f"{math.log(2) * sb / b ** 2:.1f}" == "2.2"


def texts() -> dict[str, str]:
    t = {"table3.csv": "t_s,current\n" + "".join(f"{a},{b}\n" for a, b in T3)}
    t["conditions.json"] = json.dumps(CONDITIONS, indent=2) + "\n"
    return t


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    verify()
    t = texts()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
