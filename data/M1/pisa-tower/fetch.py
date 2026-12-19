"""Write the extract of the published values of the Leaning Tower of Pisa, and check it.

Source: J. B. Burland, M. B. Jamiolkowski and C. Viggiani, "Leaning Tower of Pisa: behaviour after stabilization
operations", International Journal of Geoengineering Case Histories 1 (3), 156-169 (2009), open access:
https://www.geocasehistoriesjournal.org/pub/article/view/ijgch_1_3_2

The paper gives its values in its text and in the table of its Figure 3, not as a data file, so there is nothing to
download as data. The values below were typed from the paper, with the page where each one is printed.

- tower.json: the tower in 1993 (Figure 3, p. 158), the stages of construction (Figure 2, p. 157) and the rate of
  tilt in 1990 (p. 159).
- rotation.csv: the reduction of the tilt since 1993, as the text prints it, in arc seconds to the north.
- works.csv: the dates of the works (pp. 161-164).

Run: python fetch.py           writes the extract, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the values, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("tower.json", "rotation.csv", "works.csv")

TOWER = {
    "source": "Burland, Jamiolkowski and Viggiani 2009, Int. J. Geoeng. Case Hist. 1 (3), 156-169",
    "year": 1993,
    "weight_MN": 142,
    "height_of_centre_of_gravity_m": 22.6,
    "overturning_moment_MN_m": 327,
    "mean_foundation_pressure_kPa": 500,
    "pressure_south_edge_kPa": 1000,
    "pressure_north_edge_kPa": 0,
    "pressure_note": "about 1000 kPa at the south edge, with the soil in local yield, and close to zero at the north edge (p. 156)",
    "tilt_deg": 5.5,
    "height_m": 60,
    "height_note": "the drawing of Figure 3 gives about 60 m",
    "foundation_outer_diameter_m": 19.60,
    "foundation_inner_diameter_m": 4.5,
    "foundation_note": "a ring: 7.54 m of masonry on each side of a central space of 4.5 m (Figure 3)",
    "construction": [
        {"from": 1173, "to": 1178, "weight_MN": 93},
        {"from": 1272, "to": 1278, "weight_MN": 135},
        {"from": 1360, "to": 1370, "weight_MN": 142},
    ],
    "tilt_rate_1990_arcsec_per_year": 6,
    "top_movement_1990_mm_per_year": 1.5,
    "closed_to_public": 1990,
    "reopened": "2001-12",
}

# year (decimal), reduction of the tilt since 1993 in arc seconds (to the north), uncertainty, what the paper says
ROTATION = [
    (1993.5, 0, 0, "start of the works; tilt about 5.5 degrees (Figure 3)"),
    (1994.0, 60, 10, "600 t of lead on the north side: about one minute of arc (p. 161)"),
    (2002.5, 1880, 10, "mid 2002, after the underexcavation and the drainage: 1880 arc seconds (p. 166)"),
    (2008.7, 1948, 5, "September 2008: 1948 arc seconds, rate below 0.2 arc seconds a year (p. 166 and Figure 16)"),
]

# start (decimal year), end, name, what the paper says
WORKS = [
    (1993.5, 1994.0, "lead counterweight", "600 t of lead on the north side in the second half of 1993 (p. 161)"),
    (1995.7, 1995.7, "lead raised to 900 t", "September 1995 (p. 161)"),
    (1999.11, 1999.42, "preliminary underexcavation", "9 February 1999 to early June 1999, about 80 arc seconds (p. 162)"),
    (2000.14, 2001.43, "full underexcavation", "21 February 2000 to 6 June 2001, about 1800 arc seconds (p. 162)"),
    (2002.25, 2002.42, "drainage on the north side", "April and May 2002 (p. 164)"),
]


def table(header, rows, fmt):
    return "\n".join([header] + [fmt(r) for r in rows]) + "\n"


def rotation_csv():
    return table("year,reduction_arcsec,uncertainty_arcsec,note", ROTATION,
                 lambda r: f'{r[0]:.2f},{r[1]},{r[2]},"{r[3]}"')


def works_csv():
    return table("start_year,end_year,work,note", WORKS, lambda r: f'{r[0]:.2f},{r[1]:.2f},{r[2]},"{r[3]}"')


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    t = TOWER
    assert abs(t["overturning_moment_MN_m"] / t["weight_MN"] - 2.30) < 0.01, "the lever arm of the weight, 2.30 m"
    assert abs(math.degrees(math.atan(t["foundation_outer_diameter_m"] / 2 / t["height_of_centre_of_gravity_m"]))
               - 23.4) < 0.05, "a rigid tower would tip at 23.4 degrees"
    area = math.pi / 4 * (t["foundation_outer_diameter_m"] ** 2 - t["foundation_inner_diameter_m"] ** 2)
    assert abs(t["weight_MN"] * 1e3 / area - t["mean_foundation_pressure_kPa"]) < 5, "the mean pressure, 497 kPa"
    assert abs(2 * 7.54 + 4.5 - t["foundation_outer_diameter_m"]) < 0.05
    assert all(a[0] < b[0] for a, b in zip(ROTATION, ROTATION[1:]))
    assert abs(ROTATION[-1][1] / 3600 / t["tilt_deg"] - 0.10) < 0.01, "about 10 percent of the tilt"


if __name__ == "__main__":
    checks()
    texts = {"tower.json": json.dumps(TOWER, indent=1) + "\n", "rotation.csv": rotation_csv(),
             "works.csv": works_csv()}
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert all(open(os.path.join(OUT, f)).read() == texts[f] for f in FILES), "the extract differs from the values"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    for name in FILES:
        open(os.path.join(OUT, name), "w").write(texts[name])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
    print(f"tower of {TOWER['weight_MN']} MN at {TOWER['tilt_deg']} degrees; {len(ROTATION)} rotations, "
          f"{len(WORKS)} works")
