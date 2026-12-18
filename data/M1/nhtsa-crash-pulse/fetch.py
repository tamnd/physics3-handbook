"""Fetch the crash pulse of NHTSA test 10146 and write the extract.

Source: NHTSA Vehicle Crash Test Database, test 10146 (reference BT17100331): a 2018 Toyota Camry LE in the NCAP full
frontal test into a rigid barrier at 57.09 km/h, run by MGA Research on 2017-10-03. Fetched on 2026-12-17.

The API is described at https://nrd.api.nhtsa.dot.gov/nhtsa/vehicle/v3/api-docs. For each channel the script reads
the detail record (get-instrumentation-detail-info/<curve>/10146) and the ASCII signal (time and value in g,
tab-separated). The four channels are the longitudinal accelerometers on the rear seat cross member, left and right,
primary and redundant. The axis X is fixed to the car and points forward, so the crash deceleration is negative.

Processing: subtract the mean before impact, filter with CFC 60 (SAE J211: a 2-pole Butterworth at 124.65 Hz run
forward and back), convert g to m/s^2 with 9.80665, and keep every tenth sample (1 ms steps) from -0.010 s to
0.200 s. The raw files go to a cache outside the repository ($XDG_CACHE_HOME/physics3/nhtsa-10146).

Run: python fetch.py  (needs numpy and scipy). It prints the checks and writes extract/pulse.csv and
extract/test.json, then SHA256SUMS.
"""
import hashlib
import json
import os
import urllib.request

import numpy as np
from scipy.signal import butter, filtfilt

TEST = 10146
API = "https://nrd.api.nhtsa.dot.gov/nhtsa/vehicle/api/v1/vehicle-database-test-results"
TSV = "https://nrd-static.nhtsa.dot.gov/tsv/vehdb/v10000/v10100/v10146/v10146tsv.{:03d}"
CURVES = {93: "left_primary", 94: "right_primary", 99: "left_redundant", 100: "right_redundant"}
G = 9.80665
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nhtsa-10146")
OUT = os.path.join(HERE, "extract")


def get(url, name):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        with urllib.request.urlopen(url, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def cfc60(a, dt):
    b, c = butter(2, 2.0775 * 60, fs=1.0 / dt)
    return filtfilt(b, c, a)


def load(curve):
    meta = json.load(open(get(f"{API}/get-instrumentation-detail-info/{curve}/{TEST}",
                              f"curve_{curve:03d}.json")))["results"][0]
    d = np.loadtxt(get(TSV.format(curve), os.path.basename(TSV.format(curve))))
    dt = meta["timeIncrement"] * 1e-6
    n = np.arange(meta["numberofFirstPoint"], meta["numberofLastPoint"] + 1)
    assert len(n) == len(d) and np.allclose(d[:, 0], n * dt, atol=1e-9)
    g = d[:, 1] - d[n < 0, 1].mean()
    return n, dt, cfc60(g, dt) * G


def integrate(t, a, v0):
    v = v0 + np.concatenate([[0], np.cumsum((a[1:] + a[:-1]) / 2 * np.diff(t))])
    x = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(t))])
    return v, x


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    detail = json.load(open(get(f"{API}/get-test-detail/{TEST}", f"get-test-detail_{TEST}.json")))
    vehicle = json.load(open(get(f"{API}/get-vehicle-info/{TEST}", f"get-vehicle-info_{TEST}.json")))
    v0 = 57.09 / 3.6
    cols, t = [], None
    for c, name in CURVES.items():
        n, dt, a = load(c)
        step = round(1e-3 / dt)
        k = (n % step == 0) & (n * dt >= -0.0100001) & (n * dt <= 0.2000001)
        t = np.round(n[k] * dt, 3)
        cols.append(a[k])
        j = t >= 0
        v, x = integrate(t[j], a[k][j], v0)
        print(f"curve {c:3d} {name:16s} peak {a[k].min() / G:6.1f} g  dv(0.15 s) {v[150] - v0:6.2f} m/s  "
              f"max crush {x.max():.3f} m at {t[j][np.argmax(x)] * 1e3:.0f} ms")
    np.savetxt(os.path.join(OUT, "pulse.csv"), np.column_stack([t] + cols), fmt=["%.3f"] + ["%.2f"] * 4,
               delimiter=",", header="t_s," + ",".join(f"a_{v}_m_s2" for v in CURVES.values()), comments="")
    info = {"test": TEST, "vehicle": "2018 Toyota Camry LE, 4-door sedan", "test_mass_kg": 1719,
            "closing_speed_km_h": 57.09, "barrier": "rigid load-cell barrier, 0 degrees, no offset",
            "static_crush_m": 0.518, "sensors": "rear seat cross member, X forward, curves 93, 94, 99, 100",
            "filter": "CFC 60 (SAE J211)", "source_detail": detail.get("results", detail),
            "source_vehicle": vehicle.get("results", vehicle)}
    json.dump(info, open(os.path.join(OUT, "test.json"), "w"), indent=1, default=str)
    names = sorted(os.listdir(RAW))
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in names:
            f.write(f"{sha(os.path.join(RAW, nm))}  raw/{nm}\n")
        for nm in ("pulse.csv", "test.json"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
