"""Check the extract of the ISS elements of Chapter 12, and fetch the current elements from CelesTrak.

Source: CelesTrak (https://celestrak.org), general perturbations (GP) elements of the International Space Station,
NORAD catalogue number 25544, in the OMM format as JSON. CelesTrak serves the element sets that the United States
Space Force (18th and 19th Space Defense Squadrons) publishes on space-track.org.

CelesTrak serves only the current element set, which changes several times a day. The book uses the set of the epoch
2026-12-16T13:07:41.783232 UTC, fetched on 2026-12-16 by figs/M1/_m1_12_fetch.py. Its four numbers are typed below
and in extract/iss-2026-12-16.csv. The script checks the extract against SHA256SUMS and against these numbers,
recomputes the period, the semi-major axis and the height that the book prints, and then fetches the current set and
prints it beside the stored one. Older sets are in the archive of space-track.org, which needs a free account.

Run: python fetch.py  (standard library only). Use --offline to skip the fetch.
"""
import csv
import hashlib
import json
import math
import os
import sys
import urllib.request

URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=json"
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract", "iss-2026-12-16.csv")
STORED = {"epoch_utc": "2026-12-16T13:07:41.783232", "mean_motion_rev_per_day": 15.49898308,
          "eccentricity": 0.0006924, "inclination_deg": 51.6312}
GM_E = 3.986004e14      # m^3/s^2, IAU 2015 B3, nominal
R_E = 6378.1e3          # m, IAU 2015 B3, nominal equatorial radius


def main():
    digest = hashlib.sha256(open(EXTRACT, "rb").read()).hexdigest()
    want = open(os.path.join(HERE, "SHA256SUMS")).read().split()[0]
    assert digest == want, f"extract SHA-256 {digest}, expected {want}"
    row = next(csv.DictReader(open(EXTRACT)))
    assert row["epoch_utc"] == STORED["epoch_utc"]
    for k in ("mean_motion_rev_per_day", "eccentricity", "inclination_deg"):
        assert float(row[k]) == STORED[k], k
    T = 86400 / STORED["mean_motion_rev_per_day"]
    a = (GM_E * T ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
    print(f"stored set {STORED['epoch_utc']}: T = {T / 60:.2f} min, a = {a / 1e3:.0f} km, "
          f"height {(a - R_E) / 1e3:.0f} km, r_a - r_p = {2 * a * STORED['eccentricity'] / 1e3:.1f} km")
    assert abs(T / 60 - 92.91) < 0.005 and abs(a / 1e3 - 6795) < 0.5
    if "--offline" in sys.argv:
        return
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        now = json.loads(r.read().decode())[0]
    print(f"current set {now['EPOCH']}: {now['MEAN_MOTION']} turns a day, e = {now['ECCENTRICITY']}, "
          f"i = {now['INCLINATION']} deg")


if __name__ == "__main__":
    main()
