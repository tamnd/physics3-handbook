"""Write the extract of the DART impact data of Thomas et al. (2023) and Cheng et al. (2023), and check it.

Sources, both open access under CC BY 4.0:
  C. A. Thomas et al., "Orbital period change of Dimorphos due to the DART kinetic impact", Nature 616, 448-451 (2023),
  doi:10.1038/s41586-023-05805-2, preprint arXiv:2303.02077v1.
  A. F. Cheng et al., "Momentum transfer from the DART mission kinetic impact on asteroid Dimorphos", Nature 616,
  457-460 (2023), doi:10.1038/s41586-023-05878-z, preprint arXiv:2303.03464v1 (Extended Data Table 1).

The papers give their results in the text and in tables, not as data files. The values below were typed from the
papers; each row names its source. The script can download the two preprints and check them against the pinned
SHA-256 sums below, so that a reader can see the numbers in the source. It keeps the downloads in a cache outside
the repository: $DART_CACHE, or ~/.cache/physics3/dart-dimorphos.

Run: python fetch.py              writes extract/dart.csv and extract/derived.json, then SHA256SUMS
     python fetch.py --download   also downloads the two preprints to the cache and checks their SHA-256
     python fetch.py --check      checks the extract against SHA256SUMS and the values here, and writes nothing
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("dart.csv", "derived.json")
CACHE = os.environ.get("DART_CACHE") or os.path.join(os.path.expanduser("~"), ".cache", "physics3", "dart-dimorphos")
PDFS = {
    "2303.02077v1.pdf": ("https://arxiv.org/pdf/2303.02077v1",
                         "be64f7d3c5505f94ed53c059f934ded8454d126d75f1722d394cce988309d91e"),
    "2303.03464v1.pdf": ("https://arxiv.org/pdf/2303.03464v1",
                         "0eeaf71d1cf37663ff0586759fb7c8d012f387512e2b7cac2485f8165c96c594"),
}

T = "Thomas et al. 2023"
C = "Cheng et al. 2023, Extended Data Table 1"
CT = "Cheng et al. 2023, main text"
# name, value, uncertainty, kind of uncertainty, unit, source
ROWS = [
    ("impact_time_utc", "2022-09-26T23:14:24.183", "", "", "", C),
    ("period_pre", 11.92148, 0.00013, "3 sigma", "h", T),
    ("period_post", 11.372, 0.017, "3 sigma", "h", T),
    ("period_change", -33.0, 1.0, "3 sigma", "min", T),
    ("dart_mass", 579.4, 0.7, "1 sigma", "kg", C),
    ("dart_velocity_x", 3.57399, "", "", "km/s", C),
    ("dart_velocity_y", -4.64106, "", "", "km/s", C),
    ("dart_velocity_z", -1.85622, "", "", "km/s", C),
    ("separation_pre", 1.206, 0.035, "1 sigma", "km", C),
    ("dimorphos_axis_x", 177, 2, "uniform half range", "m", C),
    ("dimorphos_axis_y", 174, 4, "uniform half range", "m", C),
    ("dimorphos_axis_z", 116, 2, "uniform half range", "m", C),
    ("dimorphos_density", 2400, 900, "uniform half range", "kg/m3", C),
    ("delta_v_along_track", -2.70, 0.10, "1 sigma", "mm/s", CT),
    ("beta_at_2400", 3.61, "+0.19 -0.25", "1 sigma", "", CT),
    ("beta_at_1500", 2.2, "", "mean", "", CT),
    ("beta_at_3300", 4.9, "", "mean", "", CT),
    ("track_direction_ra", 134, "", "", "deg", "Cheng et al. 2023, Extended Data Fig. 1"),
    ("track_direction_dec", 5, "", "", "deg", "Cheng et al. 2023, Extended Data Fig. 1"),
]
# the direction of the orbital velocity of Dimorphos at the impact, right ascension 134 deg and declination +5 deg in
# EME J2000 (Cheng et al. 2023, Extended Data Fig. 1); the along-track part of the velocity of DART is its component
# against this direction
TRACK_RA_DEC_DEG = (134.0, 5.0)


def angle_to_track_deg() -> float:
    """The angle between the velocity of DART and the direction opposite to the orbital velocity of Dimorphos."""
    v = {r[0]: r[1] for r in ROWS}
    u = [v["dart_velocity_x"], v["dart_velocity_y"], v["dart_velocity_z"]]
    n = math.sqrt(sum(x * x for x in u))
    ra, de = (math.radians(x) for x in TRACK_RA_DEC_DEG)
    t = (math.cos(de) * math.cos(ra), math.cos(de) * math.sin(ra), math.sin(de))
    return math.degrees(math.acos(-sum(a * b for a, b in zip(u, t)) / n))


def derived() -> dict:
    v = {r[0]: r[1] for r in ROWS}
    u = math.sqrt(v["dart_velocity_x"] ** 2 + v["dart_velocity_y"] ** 2 + v["dart_velocity_z"] ** 2)
    ang = angle_to_track_deg()
    u_t = u * math.cos(math.radians(ang))
    vol = math.pi / 6 * v["dimorphos_axis_x"] * v["dimorphos_axis_y"] * v["dimorphos_axis_z"]
    mass = vol * v["dimorphos_density"]
    p = v["period_pre"] * 3600
    speed = 2 * math.pi * v["separation_pre"] * 1000 / p
    dp = (v["period_post"] - v["period_pre"]) * 3600
    dv = speed * dp / (3 * p)
    dv0 = v["dart_mass"] * u_t * 1000 / mass
    return {
        "dart_speed_km_s": round(u, 4),
        "angle_to_track_deg": round(ang, 2),
        "dart_speed_along_track_km_s": round(u_t, 3),
        "dimorphos_volume_m3": round(vol, -3),
        "dimorphos_mass_kg_at_2400": round(mass, -6),
        "orbital_speed_m_s": round(speed, 5),
        "period_change_min": round(dp / 60, 2),
        "delta_v_from_period_mm_s": round(dv * 1000, 3),
        "delta_v_no_ejecta_mm_s": round(dv0 * 1000, 3),
        "beta_simple_from_cheng_delta_v": round(abs(v["delta_v_along_track"]) / (dv0 * 1000), 2),
        "beta_simple_from_period": round(abs(dv) / dv0, 2),
        "note": "simple model: circular orbit, dP/P = 3 dv/v, ejecta straight back along the path of DART",
    }


def table() -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["name", "value", "uncertainty", "uncertainty_kind", "unit", "source"])
    w.writerows(ROWS)
    return buf.getvalue()


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def download():
    os.makedirs(CACHE, exist_ok=True)
    for name, (url, want) in PDFS.items():
        path = os.path.join(CACHE, name)
        if not os.path.exists(path):
            req = urllib.request.Request(url, headers={"User-Agent": "physics3-handbook data fetch"})
            with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        got = sha(path)
        if got != want:
            sys.exit(f"{name}: sha256 {got} differs from the pinned {want}")
        print(f"{name}: ok, in {CACHE}")


def checks():
    d = derived()
    assert abs(d["dart_speed_km_s"] - 6.1448) < 1e-3
    assert abs(d["period_change_min"] + 32.97) < 0.01
    assert abs(d["delta_v_from_period_mm_s"] + 2.713) < 0.01
    assert 3.4 < d["beta_simple_from_cheng_delta_v"] < 3.6
    assert abs(d["angle_to_track_deg"] - 14.05) < 0.01


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "dart.csv")).read() == table(), "the extract differs from the values"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    if "--download" in sys.argv:
        download()
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "dart.csv"), "w").write(table())
    with open(os.path.join(OUT, "derived.json"), "w") as f:
        json.dump(derived(), f, indent=1)
        f.write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(json.dumps(derived(), indent=1))
