"""Write the extract of the time-of-flight table of Bertozzi (1964), and check it.

Source: W. Bertozzi, "Speed and Kinetic Energy of Relativistic Electrons", American Journal of Physics 32 (7),
551-555 (1964), doi:10.1119/1.1970770. The paper is not open; it is on the site of the American Association of Physics
Teachers and AIP Publishing.

The paper gives its results as a printed table, not as a data file, so there is nothing to download as data. The five
runs below are the table of the paper as teaching sources quote it: the kinetic energy that the accelerator gave the
electrons, in MeV, and the time they took to fly the 8.4 m from the start pickup to the aluminium disc at the end, in
units of 1e-8 s. The speeds v = L/t follow from the times. They agree with the speeds that secondary sources give
(0.867, 0.910, 0.960, 0.987 and 1.0 c). A check of the five times against a scan of the paper is still to do.

The paper does not give the times as numbers with error bars in the sources above; the uncertainty of the
measurements is quoted as about 10 per cent. The lab of Q1, Chapter 2 states its own assumption for the
uncertainty of the times.

Run: python fetch.py           writes extract/runs.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("runs.csv", "conditions.json")

# kinetic energy from the accelerator (MeV), time of flight over 8.4 m (1e-8 s), as quoted from the paper
K_MEV = [0.5, 1.0, 1.5, 4.5, 15.0]
T_1E8_S = [3.23, 3.08, 2.92, 2.84, 2.80]
L_M = 8.4
C = 299792458.0

CONDITIONS = {
    "source": "Bertozzi 1964, Am. J. Phys. 32, 551-555, doi:10.1119/1.1970770",
    "particles": "electrons from an accelerator at MIT, in short pulses",
    "flight_path_m": L_M,
    "time": "from the signal of a pickup at the start of the path to the signal of the aluminium disc at its end, "
            "read on an oscilloscope",
    "kinetic_energy": "the energy that the accelerator gave the electrons; the paper checks it with a calorimeter",
    "relative_uncertainty_note": "about 10 per cent, as secondary sources quote it; no error bar for each time",
    "columns": {"K_MeV": "kinetic energy in MeV", "t_1e-8_s": "time of flight in units of 1e-8 s",
                "v_1e8_m_s": "speed L/t in units of 1e8 m/s", "beta": "v/c"},
    "rows": len(K_MEV),
}


def table() -> str:
    lines = ["K_MeV,t_1e-8_s,v_1e8_m_s,beta"]
    for k, t in zip(K_MEV, T_1E8_S):
        v = L_M / (t * 1e-8)
        lines.append(f"{k:.1f},{t:.2f},{v / 1e8:.4f},{v / C:.4f}")
    return "\n".join(lines) + "\n"


def texts() -> dict[str, str]:
    return {"runs.csv": table(), "conditions.json": json.dumps(CONDITIONS, indent=2) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    t = texts()
    v = [L_M / (x * 1e-8) / C for x in T_1E8_S]
    assert [f"{b:.3f}" for b in v[:4]] == ["0.867", "0.910", "0.960", "0.987"] and abs(v[4] - 1) < 0.001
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
