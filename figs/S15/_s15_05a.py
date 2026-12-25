"""S15, Chapter 5 (Power), the opening and sections 01 and 02: the numbers of the text and the drawing helpers of
the figures s15-05-... of that part (W1).

Run python3 _s15_05a.py on its own to print the numbers: the drawing part needs numpy and phb, and the numbers do
not. Every case of the text:

- ST_*: ex:pwr-stairs and fig:pwr-stairs. A pupil of 60 kg climbs stairs 3.0 m high in 4.0 s: the work against
  gravity is m g h = 1765.8 J, and the mean power 441.45 W, about 441 W. Walking up in 10 s takes 176.6 W.
- HP: one horsepower is 746 W [urone2022, Section 7.7; ling2016, Section 7.4]. The car of the opening, 110 kW, is
  147.5 hp.
- KT_*: ex:pwr-kettle and fig:pwr-kettle. A kettle of 2.0 kW runs for 3.0 min: 0.10 kW h, or 360 kJ. At an example
  price of 20 cents for each kW h the water costs 2 cents. KWH: 1 kW h = 3.6 MJ.
- BO_*: ex:pwr-bolt and fig:pwr-bolt, from data/S14/berlin-2009-100m (graubner2011). Bolt reacted in 0.146 s and
  reached 10 m at 1.88 s on the clock, 1.734 s after his push. His mean speed over the first 10 m, 5.767 m/s, is
  taken as his speed at the middle of that time, 0.867 s after the push. With a mass of 94 kg (the estimate of
  S14 ex:snd-bolt; the data set does not give it) his kinetic energy then is 1563 J, and the mean power into kinetic
  energy over the first 0.867 s is 1803 W, about 1.80 kW. The same for each 10 m: K at the middle of each split,
  with error bars from the 0.02 s of the times (2 dt/t of K; dt = 0.02 s for the first split, whose start is the
  push, given to 0.001 s, and sqrt(2) 0.02 s for the others).
- CF_*: ex:pwr-force. A car whose drive gives 50 kW to the road at 25 m/s pushes forward with 2.0 kN; at 5.0 m/s the
  same power gives 10 kN. The drag at 25 m/s, with b = 0.40 kg/m (S14 ex:drg-car), is only 250 N.
- TS_*: ex:pwr-topspeed, fig:pwr-topspeed and fig:pwr-curve. At its top speed on a level road the drive force
  equals the drag b v^2, so P = b v^3 and v = (P/b)^(1/3). With b = 0.40 kg/m, 50 kW gives 50.0 m/s (180 km/h) and
  100 kW gives 63.0 m/s (227 km/h): 2^(1/3) = 1.26 times, 26 percent more. Doubling the top speed takes 8 times the
  power. 110 kW gives 65.0 m/s (234 km/h) in this model.
- SV_*: fig:pwr-saturn, from data/M1/saturn-v-as506 (msfc1969). The five F-1 engines give 33596 kN at sea level
  (Table 5-1), the four outboard ones (engines 1 to 4; engine 5 is the centre engine) 26922 kN. With the
  space-fixed speeds of Table 4-2 and the thrust taken along the velocity: 66.49 GW just before the centre engine
  cutoff (135.2 s), 53.28 GW just after it, and 74.42 GW at the outboard cutoff (161.6 s).
- LADDER: the powers of fig:pwr-ladder, from urone2022 Table 7.3 and from the cases of this chapter.
- the checks (CHK_*): the answers of the check blocks of the opening and of sections 01 and 02.
"""

import csv
import math
import os

try:
    import numpy as np

    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # python3 _s15_05a.py prints the numbers with no phb and no numpy
    np = ph = style = None

G = 9.81  # \const{g}, m/s^2
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

# ---- ex:pwr-stairs ----
ST_M, ST_H, ST_T, ST_T2 = 60.0, 3.0, 4.0, 10.0
ST_W = ST_M * G * ST_H
ST_P = ST_W / ST_T
ST_P2 = ST_W / ST_T2
assert f"{ST_W:.1f}" == "1765.8" and f"{ST_P:.2f}" == "441.45" and f"{ST_P2:.1f}" == "176.6"

# ---- horsepower ----
HP = 746.0  # W, urone2022 Section 7.7, ling2016 Section 7.4
CAR_P = 110e3
CAR_HP = CAR_P / HP
assert f"{CAR_HP:.1f}" == "147.5"

# ---- kW h and ex:pwr-kettle ----
KWH = 1000.0 * 3600.0
assert KWH == 3.6e6
KT_P, KT_MIN = 2.0, 3.0  # kW, min
KT_H = KT_MIN / 60.0
KT_E = KT_P * KT_H  # kW h
KT_J = KT_E * KWH
KT_PRICE = 20.0  # cents for each kW h, an example price
KT_COST = KT_E * KT_PRICE
assert f"{KT_H:.3f}" == "0.050" and f"{KT_E:.2f}" == "0.10" and round(KT_J) == 360000 and f"{KT_COST:.1f}" == "2.0"
assert round(KT_P * 1000 * KT_MIN * 60) == 360000  # the same in W and s

# ---- Bolt, ex:pwr-bolt and fig:pwr-bolt ----
with open(os.path.join(ROOT, "data", "S14", "berlin-2009-100m", "extract", "splits_10m.csv"), newline="") as fh:
    _row = next(r for r in csv.DictReader(fh) if r["athlete"] == "Bolt")
BO_REACT = float(_row["reaction_s"])
BO_CLOCK = [float(_row[f"t{10 * k}_s"]) for k in range(1, 11)]
BO_T = [t - BO_REACT for t in BO_CLOCK]  # from the push
BO_M = 94.0  # kg, the estimate of S14 ex:snd-bolt
BO_DT = 0.02  # s, the uncertainty of the split times
BO_START = [0.0] + BO_T[:-1]
BO_SPLIT = [b - a for a, b in zip(BO_START, BO_T, strict=True)]
BO_V = [10.0 / d for d in BO_SPLIT]
BO_MID = [(a + b) / 2 for a, b in zip(BO_START, BO_T, strict=True)]
BO_K = [0.5 * BO_M * v * v for v in BO_V]
BO_DK = [k * 2 * (BO_DT if i == 0 else math.sqrt(2) * BO_DT) / d
         for i, (k, d) in enumerate(zip(BO_K, BO_SPLIT, strict=True))]
BO_P = BO_K[0] / BO_MID[0]
assert BO_REACT == 0.146 and f"{BO_T[0]:.3f}" == "1.734" and f"{BO_MID[0]:.3f}" == "0.867"
assert f"{BO_V[0]:.3f}" == "5.767" and f"{BO_K[0]:.1f}" == "1563.1" and round(BO_P) == 1803
assert round(1563 / 0.867) == 1803 and round(0.5 * 94 * 5.767 ** 2) == 1563  # from the printed rounded values
assert round(BO_T[-1], 3) == 9.434 and f"{max(BO_K):.0f}" == "7164"

# ---- ex:pwr-force ----
CF_P, CF_V, CF_V2 = 50e3, 25.0, 5.0
CF_F = CF_P / CF_V
CF_F2 = CF_P / CF_V2
B = 0.40  # kg/m, S14 ex:drg-car
CF_D = B * CF_V ** 2
assert CF_F == 2000.0 and CF_F2 == 10000.0 and round(CF_D) == 250

# ---- top speed ----
def v_top(p, b=B):
    """The top speed (m/s) on a level road for a power p (W) at the wheels and a drag b v^2."""
    return (p / b) ** (1 / 3)


TS_P1, TS_P2 = 50e3, 100e3
TS_V1, TS_V2 = v_top(TS_P1), v_top(TS_P2)
TS_CAR = v_top(CAR_P)
TS_R = TS_V2 / TS_V1
assert f"{TS_V1:.1f}" == "50.0" and f"{TS_V2:.1f}" == "63.0" and f"{TS_R:.2f}" == "1.26"
assert f"{3.6 * TS_V1:.0f}" == "180" and f"{3.6 * TS_V2:.0f}" == "227" and f"{2 ** (1 / 3):.3f}" == "1.260"
assert f"{TS_CAR:.1f}" == "65.0" and f"{3.6 * TS_CAR:.0f}" == "234"
assert abs(B * (2 * TS_V1) ** 3 / TS_P1 - 8) < 1e-9

# ---- Saturn V, fig:pwr-saturn ----
_sv = os.path.join(ROOT, "data", "M1", "saturn-v-as506", "extract")
with open(os.path.join(_sv, "engines.csv"), newline="") as fh:
    SV_THRUST = {int(r["engine"]): float(r["thrust_reconstructed_kN"]) for r in csv.DictReader(fh)}
with open(os.path.join(_sv, "events.csv"), newline="") as fh:
    _ev = list(csv.DictReader(fh))
SV_F5 = sum(SV_THRUST.values()) * 1e3  # N
SV_F4 = sum(v for k, v in SV_THRUST.items() if k != 5) * 1e3  # engine 5 is the centre engine
SV_T0 = float(_ev[0]["range_time_s"])
SV_TC, SV_VC = float(_ev[1]["range_time_s"]), float(_ev[1]["space_fixed_speed_m_s"])
SV_TO, SV_VO = float(_ev[2]["range_time_s"]), float(_ev[2]["space_fixed_speed_m_s"])
SV_PC5 = SV_F5 * SV_VC
SV_PC4 = SV_F4 * SV_VC
SV_PO = SV_F4 * SV_VO
SV_POINTS = [(SV_T0, 0.0), (SV_TC, SV_PC5 / 1e9), (SV_TC, SV_PC4 / 1e9), (SV_TO, SV_PO / 1e9), (SV_TO, 0.0)]
assert SV_F5 == 33596e3 and SV_F4 == 26922e3 and (SV_TC, SV_VC, SV_TO, SV_VO) == (135.2, 1979.0, 161.6, 2764.1)
assert f"{SV_PC5 / 1e9:.2f}" == "66.49" and f"{SV_PC4 / 1e9:.2f}" == "53.28" and f"{SV_PO / 1e9:.2f}" == "74.42"
assert f"{33.6 * 1979 / 1e3:.1f}" == "66.5" and f"{26.9 * 1979 / 1e3:.1f}" == "53.2"
assert f"{26.9 * 2764 / 1e3:.1f}" == "74.4"

# ---- the ladder of powers, fig:pwr-ladder: (name, W) ----
LADDER = [
    ("pocket calculator", 1e-3),  # urone2022 Table 7.3
    ("electric clock", 3.0),
    ("light bulb", 60.0),
    ("person at rest", 100.0),
    ("pupil on the stairs", ST_P),  # this chapter
    ("kettle", KT_P * 1e3),
    ("car", 8e4),  # urone2022, useful and heat
    ("dragster", 2e6),
    ("aircraft carrier", 1e8),
    ("power station", 3e9),
    ("Saturn V", SV_PO),  # this chapter
]
assert all(a[1] < b[1] for a, b in zip(LADDER, LADDER[1:]))

# ---- the checks ----
CHK_READY = {
    1: 50.0 * 4.0,  # J
    2: 50.0 * G * 3.0,  # J
    3: 0.5 * 1000.0 * 20.0 ** 2,  # J
    4: B * 20.0 ** 2,  # N
}
assert CHK_READY[1] == 200 and f"{CHK_READY[2]:.1f}" == "1471.5" and CHK_READY[3] == 200000
assert round(CHK_READY[4]) == 160
CHK_EPT = {
    1: 6000.0 / 20.0,  # W
    3: (75e3 / HP),  # hp
    4: (1.5 * 2.0, 1.5 * 2.0 * 3.6),  # kW h, MJ
}
assert CHK_EPT[1] == 300 and f"{CHK_EPT[3]:.1f}" == "100.5" and f"{CHK_EPT[4][0]:.1f}" == "3.0"
assert f"{CHK_EPT[4][1]:.1f}" == "10.8"
CHK_FTV = {
    1: 500.0 * 2.0,  # W
    2: 100.0 * 1.5 * math.cos(math.radians(30)),  # W
    3: (30e3 / 10.0, 30e3 / 30.0),  # N
    4: B * 40.0 ** 3,  # W
    5: 3 ** 3,
}
assert CHK_FTV[1] == 1000 and f"{CHK_FTV[2]:.1f}" == "129.9" and CHK_FTV[3] == (3000, 1000)
assert round(CHK_FTV[4]) == 25600 and CHK_FTV[5] == 27


# ---- drawing helpers ----
def plate(c, x, y, w, h, fill="white"):
    """A small sign: a rectangle w by h with its centre at (x, y), in thin ink."""
    c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
           color="ink", width=style.CTRL, closed=True, fill=fill)


def runner(c, p, h, color="ink"):
    """A stick sprinter of height h in full stride, leaning forward, facing right, the back foot at about p."""
    x, y = float(p[0]), float(p[1])
    hip = np.array([x + 0.25 * h, y + 0.47 * h])
    neck = hip + np.array([0.17 * h, 0.27 * h])
    hr = 0.1 * h
    c.circle(tuple(neck + (0.05 * h, 0.09 * h)), hr, color=color, width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color=color, width=style.CURVE)
    knee_f = hip + np.array([0.2 * h, 0.08 * h])
    c.path([tuple(hip), tuple(knee_f), tuple(knee_f + (-0.07 * h, -0.22 * h))], color=color, width=style.CURVE)
    knee_b = hip + np.array([-0.1 * h, -0.22 * h])
    c.path([tuple(hip), tuple(knee_b), (x, y)], color=color, width=style.CURVE)
    sh = neck - np.array([0.03 * h, 0.05 * h])
    elb_f = sh + np.array([0.12 * h, -0.1 * h])
    c.path([tuple(sh), tuple(elb_f), tuple(elb_f + (0.06 * h, 0.13 * h))], color=color, width=style.CURVE)
    elb_b = sh + np.array([-0.13 * h, -0.06 * h])
    c.path([tuple(sh), tuple(elb_b), tuple(elb_b + (-0.04 * h, -0.13 * h))], color=color, width=style.CURVE)


if __name__ == "__main__":
    print(f"stairs: W = {ST_W:.4f} J, P = {ST_P:.4f} W, in 10 s {ST_P2:.4f} W")
    print(f"110 kW = {CAR_HP:.4f} hp")
    print(f"kettle: {KT_E:.4f} kW h = {KT_J:.1f} J, cost {KT_COST:.2f} cents")
    print("Bolt from the push (s):", [round(t, 3) for t in BO_T])
    print("Bolt split times (s):", [round(d, 3) for d in BO_SPLIT])
    print("Bolt mid times (s):", [round(t, 4) for t in BO_MID])
    print("Bolt mean speeds (m/s):", [round(v, 4) for v in BO_V])
    print("Bolt K (J):", [round(k, 1) for k in BO_K])
    print("Bolt dK (J):", [round(k, 1) for k in BO_DK])
    print(f"Bolt first: K = {BO_K[0]:.3f} J, P = {BO_P:.3f} W")
    print(f"force: F = {CF_F:.1f} N at 25 m/s, {CF_F2:.1f} N at 5 m/s, drag {CF_D:.1f} N")
    print(f"top speed: 50 kW {TS_V1:.4f} m/s ({3.6 * TS_V1:.2f} km/h), 100 kW {TS_V2:.4f} m/s "
          f"({3.6 * TS_V2:.2f} km/h), ratio {TS_R:.5f}; 110 kW {TS_CAR:.4f} m/s ({3.6 * TS_CAR:.2f} km/h)")
    print(f"Saturn V: F5 = {SV_F5:.0f} N, F4 = {SV_F4:.0f} N; P (GW):", [(t, round(p, 3)) for t, p in SV_POINTS])
    print("ladder (W):", [(n, f"{p:.3g}") for n, p in LADDER])
    print("chk ready:", CHK_READY)
    print("chk energy per time:", CHK_EPT)
    print("chk force times velocity:", CHK_FTV)
