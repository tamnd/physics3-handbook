"""Write the extract of the raindrop table of Gunn and Kinzer (1949), and check it.

Source: R. Gunn and G. D. Kinzer, "The terminal velocity of fall for water droplets in stagnant air", Journal of
Meteorology 6 (4), 243-248 (1949), doi:10.1175/1520-0469(1949)006<0243:TTVOFF>2.0.CO;2. The paper is on the site of
the American Meteorological Society (the journal is now the Journal of the Atmospheric Sciences):
https://journals.ametsoc.org/view/journals/atsc/6/4/1520-0469_1949_006_0243_ttvoff_2_0_co_2.xml

The paper gives its results as a printed table, not as a data file, so there is nothing to download as data. The 34
values below were typed from the table of the paper: the terminal speed of drops of distilled water in still air at
1013 hPa (760 mm of mercury) and 20 degC, against the diameter of the sphere of the same volume. The paper states an
accuracy better than 0.7 per cent for the measurements of mass and terminal speed.

Run: python fetch.py           writes extract/raindrops.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("raindrops.csv", "conditions.json")

# diameter (mm), terminal speed (m/s), as printed in the paper (speeds in cm/s there: 27, 72, ...)
D_MM = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4,
        3.6, 3.8, 4.0, 4.2, 4.4, 4.6, 4.8, 5.0, 5.2, 5.4, 5.6, 5.8]
V_M_S = [0.27, 0.72, 1.17, 1.62, 2.06, 2.47, 2.87, 3.27, 3.67, 4.03, 4.64, 5.17, 5.65, 6.09, 6.49, 6.90, 7.27, 7.57,
         7.82, 8.06, 8.26, 8.44, 8.60, 8.72, 8.83, 8.92, 8.98, 9.03, 9.07, 9.09, 9.12, 9.14, 9.16, 9.17]

CONDITIONS = {
    "source": "Gunn and Kinzer 1949, J. Meteorol. 6, 243-248, doi:10.1175/1520-0469(1949)006<0243:TTVOFF>2.0.CO;2",
    "medium": "still air",
    "pressure_hPa": 1013.25,
    "temperature_C": 20.0,
    "relative_humidity_percent": 50,
    "drops": "distilled water; the diameter is that of the sphere of the same volume",
    "relative_uncertainty": 0.007,
    "uncertainty_note": "the paper gives an over-all accuracy better than 0.7 per cent for mass and terminal speed",
    "columns": {"d_mm": "diameter in mm", "v_t_m_s": "terminal speed in m/s"},
    "rows": len(D_MM),
}


def table() -> str:
    lines = ["d_mm,v_t_m_s"] + [f"{d:.1f},{v:.2f}" for d, v in zip(D_MM, V_M_S)]
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(D_MM) == len(V_M_S) == 34
    assert all(a < b for a, b in zip(D_MM, D_MM[1:])), "the diameters grow"
    assert all(a < b for a, b in zip(V_M_S, V_M_S[1:])), "the speeds grow"
    assert abs(V_M_S[D_MM.index(3.0)] - 8.06) < 1e-9 and abs(V_M_S[D_MM.index(2.0)] - 6.49) < 1e-9


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "raindrops.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "raindrops.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(D_MM)} drops, {D_MM[0]} to {D_MM[-1]} mm, {V_M_S[0]} to {V_M_S[-1]} m/s")
