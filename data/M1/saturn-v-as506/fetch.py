"""Fetch the flight evaluation report of AS-506 and write the extract of lab:saturn-v.

Source: Saturn V Flight Evaluation Working Group, Saturn V Launch Vehicle Flight Evaluation Report, AS-506, Apollo 11
Mission, MPR-SAT-FE-69-9, NASA George C. Marshall Space Flight Center, 20 September 1969 (NTRS 19900066485). The scan
and its OCR text are on the Internet Archive, item nasa_techdoc_19900066485. Fetched on 2026-12-18.

The report is a scan of a typed document, and its OCR text is noisy, so the numbers of the extract were read by hand
from the tables of the report and are typed below, each with its table. The script downloads the scan and the OCR
text, checks their SHA-256 against SHA256SUMS, checks that the numbers that the OCR reads cleanly are in the text,
recomputes the derived values that the book prints, and writes extract/events.csv and extract/engines.csv.

The report gives no uncertainties. Its own measure of the quality of a value is the difference between the actual
(reconstructed) value and the predicted (nominal) value, which the extract keeps where the book uses it.

Run: python fetch.py  (standard library only). The downloads go to a cache outside the repository
($XDG_CACHE_HOME/physics3/as506).
"""
import csv
import hashlib
import math
import os
import urllib.request

ITEM = "https://archive.org/download/nasa_techdoc_19900066485/"
FILES = {"19900066485.pdf": "2200dc5fa0bbb9b3601c2573e107a53130af7ecd8de66273532b23c0ea20acb1",
         "19900066485_djvu.txt": "6c8a959b3a41139b5176b1d8db2ad30748dcca60bcb393b32e57eb6c73af0248"}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "as506")
OUT = os.path.join(HERE, "extract")

# Events of the first stage (S-IC). Range time (s); total vehicle mass (kg, Table 20-1, actual); space-fixed speed,
# actual and nominal (m/s, Table 4-2); altitude (km, Table 4-2); flight path angle above the local horizontal and
# heading from north (deg, Table 4-2, actual). Liftoff is first motion (holddown release); its speed is not in the
# tables and is computed below from the rotation of the Earth.
EVENTS = [
    # event, time, mass, speed, nominal speed, altitude, path angle, heading
    ("liftoff", 0.3, 2899008, None, None, 0.0, None, None),
    ("centre engine cutoff (CECO)", 135.2, 1110189, 1979.0, 1989.8, 44.0, 22.957, 76.315),
    ("outboard engines cutoff (OECO)", 161.6, 827292, 2764.1, 2755.6, 66.1, 19.114, 75.439),
]
# Table 5-1, the five F-1 engines reduced to standard sea-level conditions at the 35 to 38 s time slice:
# thrust (kN), specific impulse (N s/kg) and total flowrate (kg/s), predicted and reconstructed from the flight.
ENGINES = [
    # engine, thrust predicted, thrust reconstructed, Isp predicted, Isp reconstructed, flow predicted, flow reconstructed
    (1, 6727, 6740, 2598, 2599, 2589, 2594),
    (2, 6695, 6674, 2599, 2598, 2576, 2569),
    (3, 6717, 6725, 2596, 2596, 2587, 2590),
    (4, 6748, 6783, 2594, 2595, 2602, 2613),
    (5, 6717, 6674, 2587, 2584, 2597, 2582),
]
FIRST_MOTION_ACCEL = 10.47   # m/s^2, total inertial acceleration at first motion, actual (Table 4-1); nominal 10.61
LATITUDE = 28.6              # deg N, Launch Complex 39A (28.61 deg); not from the report
R_EQ, T_SIDEREAL = 6378.137e3, 86164.1   # m, s: the equatorial radius of the Earth (GRS 80) and the sidereal day
CLEAN = ["2899008", "1110189", "2764.1", "2755.6", "22.957", "19.114", "75.439", "76.315", "10.47", "6727", "2598"]


def get(name):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        with urllib.request.urlopen(ITEM + name, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if digest != FILES[name]:
        raise SystemExit(f"{name}: SHA-256 {digest}, expected {FILES[name]}; the source changed")
    return path


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    get("19900066485.pdf")
    text = open(get("19900066485_djvu.txt"), encoding="utf-8").read()
    for n in CLEAN:
        assert n in text, f"{n} is not in the OCR text"

    v0 = 2 * math.pi * R_EQ / T_SIDEREAL * math.cos(math.radians(LATITUDE))
    u = sum(e[4] for e in ENGINES) / 5
    thrust = sum(e[2] for e in ENGINES) * 1e3
    flow = sum(e[6] for e in ENGINES)
    (_, t0, m0, *_), (_, t1, m1, *_), (_, t2, m2, *_) = EVENTS
    rate1, rate2 = (m0 - m1) / (t1 - t0), (m1 - m2) / (t2 - t1)
    ideal = u * math.log(m0 / m2)
    print(f"speed of the pad {v0:.1f} m/s; mean exhaust speed {u:.1f} m/s; thrust {thrust / 1e6:.2f} MN; "
          f"flow {flow:.0f} kg/s")
    print(f"burn rates {rate1:.0f} and {rate2:.0f} kg/s; mass ratio {m0 / m2:.3f}; ideal dv {ideal:.0f} m/s; "
          f"loss at OECO {v0 + ideal - 2764.1:.0f} m/s")
    print(f"force at first motion {FIRST_MOTION_ACCEL * m0 / 1e6:.2f} MN against a weight of {m0 * 9.81 / 1e6:.2f} MN")
    assert abs(v0 - 408.4) < 0.1 and abs(u - 2594.4) < 0.05 and abs(rate1 - 13260) < 1 and abs(rate2 - 10716) < 1
    assert abs(ideal - 3253) < 1

    with open(os.path.join(OUT, "events.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["event", "range_time_s", "total_mass_kg", "space_fixed_speed_m_s", "nominal_speed_m_s",
                    "altitude_km", "path_angle_deg", "heading_deg"])
        for row in EVENTS:
            w.writerow(["" if x is None else x for x in row])
    with open(os.path.join(OUT, "engines.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["engine", "thrust_predicted_kN", "thrust_reconstructed_kN", "isp_predicted_N_s_kg",
                    "isp_reconstructed_N_s_kg", "flow_predicted_kg_s", "flow_reconstructed_kg_s"])
        w.writerows(ENGINES)

    names = [f"raw/{n}" for n in FILES] + ["extract/engines.csv", "extract/events.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            path = os.path.join(RAW, n[4:]) if n.startswith("raw/") else os.path.join(HERE, n)
            f.write(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  {n}\n")


if __name__ == "__main__":
    main()
