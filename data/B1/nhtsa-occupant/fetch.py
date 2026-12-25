"""Fetch the dummy signals of NHTSA test 10146 and write the extract.

Source: NHTSA Vehicle Crash Test Database, test 10146 (reference BT17100331): a 2018 Toyota Camry LE in the NCAP full
frontal test into a rigid barrier at 57.09 km/h, run by MGA Research on 2017-10-03. The car pulse of the same test is
the data set data/M1/nhtsa-crash-pulse. Fetched on 2026-12-25.

The driver is a Hybrid III 50th percentile male dummy (Part 572E) and the front passenger a Hybrid III 5th percentile
female dummy (Part 572O), both belted, with front and knee airbags. The API is described at
https://nrd.api.nhtsa.dot.gov/nhtsa/vehicle/v3/api-docs. For each channel the script reads the detail record
(get-instrumentation-detail-info/<curve>/10146) and the ASCII signal (time and value, tab-separated), sampled at
10 kHz from -50 ms to 300 ms.

Channels: the head accelerometers X, Y, Z (curves 1-3 driver, 47-49 passenger), the chest accelerometer X (13, 59),
the chest displacement (19, 65) and the longitudinal accelerometers on the rear seat cross member (93, 94). Axis X
points forward, so a deceleration is negative.

Processing, by SAE J211-1: subtract the mean before impact; filter the head with CFC 1000, the chest acceleration with
CFC 180, the chest displacement with CFC 600 and the car with CFC 60 (a 2-pole Butterworth of J211, run forward and
back); take the resultant of the head; keep every second sample (0.2 ms steps) from -0.010 s to 0.200 s. The head
injury criterion HIC15 is the largest (t2 - t1) * (mean of a over [t1, t2] in g)^2.5 for windows of at most 15 ms,
computed on the 0.1 ms signal. The raw files go to a cache outside the repository
($XDG_CACHE_HOME/physics3/nhtsa-10146).

Run: python3 -I fetch.py  (needs numpy). It prints the checks and writes extract/occupant.csv, then SHA256SUMS.
"""
import hashlib
import json
import math
import os
import urllib.request

import numpy as np

TEST = 10146
API = "https://nrd.api.nhtsa.dot.gov/nhtsa/vehicle/api/v1/vehicle-database-test-results"
TSV = "https://nrd-static.nhtsa.dot.gov/tsv/vehdb/v10000/v10100/v10146/v10146tsv.{:03d}"
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
G = 9.80665
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nhtsa-10146")
OUT = os.path.join(HERE, "extract")
REPORT = {"driver": {"hic15": 140, "chest_mm": 23}, "passenger": {"hic15": 335, "chest_mm": 18}}


def get(url, name):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def cfc(x, dt, cls):
    """The 2-pole Butterworth filter of SAE J211-1, Appendix C, run forward and then back."""
    wd = 2 * math.pi * cls * 2.0775
    wa = math.sin(wd * dt / 2) / math.cos(wd * dt / 2)
    den = 1 + math.sqrt(2) * wa + wa * wa
    a0 = wa * wa / den
    b1 = -2 * (wa * wa - 1) / den
    b2 = (-1 + math.sqrt(2) * wa - wa * wa) / den

    def run(u):
        y = np.empty_like(u)
        y[0], y[1] = u[0], u[1]
        for i in range(2, len(u)):
            y[i] = a0 * u[i] + 2 * a0 * u[i - 1] + a0 * u[i - 2] + b1 * y[i - 1] + b2 * y[i - 2]
        return y

    return run(run(x)[::-1])[::-1]


def load(curve, cls):
    meta = json.load(open(get(f"{API}/get-instrumentation-detail-info/{curve}/{TEST}",
                              f"curve_{curve:03d}.json")))["results"][0]
    d = np.loadtxt(get(TSV.format(curve), os.path.basename(TSV.format(curve))))
    dt = meta["timeIncrement"] * 1e-6
    n = np.arange(meta["numberofFirstPoint"], meta["numberofLastPoint"] + 1)
    assert len(n) == len(d) and np.allclose(d[:, 0], n * dt, atol=1e-9)
    x = d[:, 1] - d[n < 0, 1].mean()
    return n, dt, cfc(x, dt, cls)


def hic(t, a_g, wmax=0.015):
    """The head injury criterion: the largest (t2 - t1) * mean(a)^2.5 over windows of at most wmax seconds."""
    dt = t[1] - t[0]
    c = np.concatenate([[0], np.cumsum((a_g[1:] + a_g[:-1]) / 2 * dt)])
    best, win = 0.0, (0.0, 0.0)
    m = int(round(wmax / dt))
    for k in range(1, m + 1):
        w = k * dt
        mean = (c[k:] - c[:-k]) / w
        v = w * np.clip(mean, 0, None) ** 2.5
        i = int(np.argmax(v))
        if v[i] > best:
            best, win = float(v[i]), (float(t[i]), float(t[i + k]))
    return best, win


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    cols, names = [], []
    v0 = 57.09 / 3.6
    car = []
    for c in (93, 94):
        n, dt, a = load(c, 60)
        car.append(a * G)
    car = np.mean(car, axis=0)
    t = n * dt
    for who, head, chest, disp in (("driver", (1, 2, 3), 13, 19), ("passenger", (47, 48, 49), 59, 65)):
        h = np.sqrt(sum(load(c, 1000)[2] ** 2 for c in head))
        ax = load(chest, 180)[2] * G
        dx = load(disp, 600)[2]
        j = (t >= 0) & (t <= 0.2)
        h15, win = hic(t[j], h[j])
        rel = ax - car
        vr = np.concatenate([[0], np.cumsum((rel[j][1:] + rel[j][:-1]) / 2 * dt)])
        xr = np.concatenate([[0], np.cumsum((vr[1:] + vr[:-1]) / 2 * dt)])
        print(f"{who:9s} head peak {h[j].max():5.1f} g at {t[j][np.argmax(h[j])] * 1e3:5.1f} ms  HIC15 {h15:5.0f} "
              f"({win[0] * 1e3:.1f}-{win[1] * 1e3:.1f} ms, report {REPORT[who]['hic15']})  "
              f"chest X peak {-ax[j].min() / G:5.1f} g  chest disp {-dx[j].min():5.1f} mm "
              f"(report {REPORT[who]['chest_mm']})  chest moves {xr.max():.3f} m forward in the car by "
              f"{t[j][np.argmax(xr)] * 1e3:.0f} ms, top relative speed {vr.max():.2f} m/s")
        cols += [h, ax, dx]
        names += [f"{who}_head_g", f"{who}_chest_x_m_s2", f"{who}_chest_disp_mm"]
    vc = v0 + np.concatenate([[0], np.cumsum((car[t >= 0][1:] + car[t >= 0][:-1]) / 2 * dt)])
    print(f"car       peak {-car.min() / G:5.1f} g  speed zero at {t[t >= 0][np.argmin(np.abs(vc))] * 1e3:.1f} ms")
    cols.append(car)
    names.append("car_x_m_s2")
    k = (n % 2 == 0) & (t >= -0.0100001) & (t <= 0.2000001)
    fmt = ["%.4f"] + ["%.2f"] * len(cols)
    np.savetxt(os.path.join(OUT, "occupant.csv"), np.column_stack([np.round(t[k], 4)] + [c[k] for c in cols]),
               fmt=fmt, delimiter=",", header="t_s," + ",".join(names), comments="")
    raw = sorted(nm for nm in os.listdir(RAW)
                 if nm.split(".")[-1] in {"001", "002", "003", "013", "019", "047", "048", "049", "059", "065",
                                          "093", "094"}
                 or nm.split("_")[-1].split(".")[0] in {"001", "002", "003", "013", "019", "047", "048", "049",
                                                        "059", "065", "093", "094"})
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in raw:
            f.write(f"{sha(os.path.join(RAW, nm))}  raw/{nm}\n")
        f.write(f"{sha(os.path.join(OUT, 'occupant.csv'))}  extract/occupant.csv\n")
