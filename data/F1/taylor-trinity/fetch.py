"""Write the extract of the radius-time table of G. I. Taylor (1950) for the Trinity test, and check it.

Source: G. I. Taylor, "The formation of a blast wave by a very intense explosion. II. The atomic explosion of 1945",
Proceedings of the Royal Society of London A 201 (1065), 175-186 (1950), doi:10.1098/rspa.1950.0050, Table 1.
Taylor measured the radius of the fireball on the photographs of the test taken by J. E. Mack, which carry a scale of
length and the time of each frame.

The paper gives its results as a printed table, not as a data file, so there is nothing to download as data. The 25
pairs below were typed from Table 1: the time t after the explosion in milliseconds and the radius R of the fireball
in metres.

Run: python fetch.py           writes extract/trinity.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("trinity.csv", "conditions.json")

# time (ms), radius (m), as printed in Table 1 of the paper
T_MS = [0.10, 0.24, 0.38, 0.52, 0.66, 0.80, 0.94, 1.08, 1.22, 1.36, 1.50, 1.65, 1.79, 1.93, 3.26, 3.53, 3.80, 4.07,
        4.34, 4.61, 15.0, 25.0, 34.0, 53.0, 62.0]
R_M = [11.1, 19.9, 25.4, 28.8, 31.9, 34.2, 36.3, 38.9, 41.0, 42.8, 44.4, 46.0, 46.9, 48.7, 59.0, 61.1, 62.9, 64.3,
       65.6, 67.3, 106.5, 130.0, 145.0, 175.0, 185.0]

CONDITIONS = {
    "source": "G. I. Taylor 1950, Proc. R. Soc. A 201, 175-186, doi:10.1098/rspa.1950.0050, Table 1",
    "event": "the Trinity test, New Mexico, 16 July 1945",
    "photographs": "J. E. Mack, with a scale of length and the time of each frame",
    "columns": {"t_ms": "time after the explosion in ms", "r_m": "radius of the fireball in m"},
    "rows": len(T_MS),
}


def table() -> str:
    lines = ["t_ms,r_m"] + [f"{t:.2f},{r:.1f}" for t, r in zip(T_MS, R_M)]
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(T_MS) == len(R_M) == 25
    assert all(a < b for a, b in zip(T_MS, T_MS[1:])), "the times grow"
    assert all(a < b for a, b in zip(R_M, R_M[1:])), "the radii grow"
    assert R_M[T_MS.index(25.0)] == 130.0 and R_M[T_MS.index(0.10)] == 11.1 and R_M[-1] == 185.0


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "trinity.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "trinity.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(T_MS)} frames, {T_MS[0]} to {T_MS[-1]} ms, {R_M[0]} to {R_M[-1]} m")
