"""Make the simulated log of the satellite lab of R1, Chapter 10 (lab:dop-gnss and fig:dop-gnss).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from a model
and writes them, so that steps 3 to 6 of the lab can be done without a phone that gives raw measurements. A real log
should take their place.

The model, the same as figs/R1/r1-10-gnss.py. A phone lies at latitude 45 degrees on an Earth that turns at
7.2921159e-5 rad/s. Four satellites of GPS move on circles of radius 26 562 km at 55 degrees to the equator, with the
period 43 082 s; their nodes and their places in the orbit at t = 0 are (0, 330), (0, 15), (225, 105) and (180, 180)
degrees, and they get the numbers Svid 5, 13, 20 and 29. Every 30 s for one hour the phone logs each satellite that is
more than 10 degrees above the horizon. The true rate of change of the distance gets a random error with a standard
deviation of 0.2 m/s (Python's random.gauss with the seed 10, in the order of the satellites and then of the times).
The phone's clock drifts by DriftNanosPerSecond = 650 + 0.5 t/min ns/s, which adds 0.2998 m/s per ns/s to every rate,
so step 5 of the lab takes it off. The strength of the signal is 30 + 15 sin(elevation) dB-Hz, rounded to 0.1.

The columns are those of GnssLogger that the lab uses: TimeSeconds (from the start of the log), Svid,
ConstellationType (1 for GPS), CarrierFrequencyHz, PseudorangeRateMetersPerSecond (positive away, uncorrected),
PseudorangeRateUncertaintyMetersPerSecond, DriftNanosPerSecond and Cn0DbHz.

Run: python3 -I fetch.py  (standard library only). It writes extract/gnss-log.csv and SHA256SUMS.
"""
import hashlib
import math
import os
import random

A, R = 26562e3, 6371e3
N = 2 * math.pi / 43082.0
W = 7.2921159e-5
INC, LAT = math.radians(55.0), math.radians(45.0)
L1, C = 1575.42e6, 299792458.0
SATS = [(5, 0, 330), (13, 0, 15), (20, 225, 105), (29, 180, 180)]
SIGMA, SEED = 0.2, 10
HERE = os.path.dirname(os.path.abspath(__file__))


def reading(t, node, u0):
    """The elevation in degrees and the true rate of change of the distance in m/s at the time t."""
    u, om = math.radians(u0) + N * t, math.radians(node)

    def turn(p, q):
        return (p * math.cos(om) - q * math.cos(INC) * math.sin(om), p * math.sin(om) + q * math.cos(INC) * math.cos(om),
                q * math.sin(INC))

    s = turn(A * math.cos(u), A * math.sin(u))
    vs = turn(-A * N * math.sin(u), A * N * math.cos(u))
    th = W * t
    o = (R * math.cos(LAT) * math.cos(th), R * math.cos(LAT) * math.sin(th), R * math.sin(LAT))
    vo = (-W * o[1], W * o[0], 0.0)
    d = [s[i] - o[i] for i in range(3)]
    rho = math.sqrt(sum(x * x for x in d))
    el = math.degrees(math.asin(sum(d[i] * o[i] for i in range(3)) / (rho * R)))
    return el, sum(d[i] * (vs[i] - vo[i]) for i in range(3)) / rho


def drift(t):
    return 650.0 + 0.5 * t / 60.0


def main():
    rng = random.Random(SEED)
    rows = []
    for svid, node, u0 in SATS:
        for t in range(0, 3601, 30):
            el, rate = reading(t, node, u0)
            if el <= 10.0:
                continue
            logged = rate + rng.gauss(0.0, SIGMA) + 0.2998 * drift(t)
            rows.append((t, svid, el, logged))
    rows.sort()
    # checks: the corrected rates stay inside the bound of 929 m/s, and every satellite is seen for at least 30 min
    corr = [r - 0.2998 * drift(t) for t, _, _, r in rows]
    assert max(abs(x) for x in corr) < 800 and min(corr) < -700 and max(corr) > 700
    assert all(sum(1 for row in rows if row[1] == s) > 60 for s, _, _ in SATS)
    assert abs(L1 / C - 5.255) < 0.001
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    path = os.path.join(HERE, "extract", "gnss-log.csv")
    with open(path, "w", newline="\n") as f:
        f.write("TimeSeconds,Svid,ConstellationType,CarrierFrequencyHz,PseudorangeRateMetersPerSecond,"
                "PseudorangeRateUncertaintyMetersPerSecond,DriftNanosPerSecond,Cn0DbHz\n")
        for t, svid, el, r in rows:
            f.write(f"{t},{svid},1,{L1:.0f},{r:.3f},{SIGMA:.1f},{drift(t):.2f},"
                    f"{30 + 15 * math.sin(math.radians(el)):.1f}\n")
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{digest}  extract/gnss-log.csv\n")
    print(len(rows), "rows,", digest)


if __name__ == "__main__":
    main()
