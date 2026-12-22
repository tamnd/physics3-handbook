"""B1, Chapter 2, fig:jmp-lab-heights. The heights of the five jumps of the sample record, from the flight time,
h = g t_f^2/8, and from the take-off speed of the integral, h = v_0^2/(2g), with the mean of each method. The readings
are simulated, by the model of fig:jmp-lab-record (the same program text and the same seed). The computer used
take-off speeds whose mean height is 37.8 cm. The asserts check the table, the means, the standard uncertainties
and the differences of the text."""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

G = 9.81                  # m/s^2
FS, DT = 200.0, 1 / 200.0  # readings per second
OFFSET, NOISE = 0.05, 0.25  # the phone reads 0.05 m/s^2 high; random error of each reading, m/s^2
T1, T2, A1 = 0.25, 0.40, 0.6 * G  # the dip and the push in s; the depth of the dip in m/s^2
DROP, TL = 0.02, 0.30     # the centre of mass lands 2 cm lower than at take-off; the landing lasts 0.30 s
V0S = [2.68, 2.77, 2.63, 2.74, 2.80]  # the true take-off speeds of the five jumps, m/s
START = 1.0               # the jumper stands still for 1 s, then dips


def reading(v0, t):
    """The true reading of the phone, F_N/m in m/s^2, at the times t, for a jump of take-off speed v0. The dip is a
    half sine below g; in the push the reading falls on a line from g to 0 plus a half sine; in the flight it is 0;
    in the landing it rises on a line from 0 to g plus a half sine. The half sines are sized so that the push gives
    the speed v0 at take-off and the landing stops the body."""
    vdip = 2 * A1 * T1 / math.pi
    c = (v0 + vdip + G * T2 / 2) * math.pi / (2 * T2)
    vl = math.sqrt(v0 * v0 + 2 * G * DROP)
    tf = (v0 + vl) / G
    e = (vl + G * TL / 2) * math.pi / (2 * TL)
    t1, t2 = START + T1, START + T1 + T2
    t3, t4 = t2 + tf, t2 + tf + TL
    r = np.full_like(t, G)
    for lo, hi, f in ((START, t1, lambda s: G - A1 * np.sin(math.pi * s / T1)),
                      (t1, t2, lambda s: G * (1 - s / T2) + c * np.sin(math.pi * s / T2)),
                      (t2, t3, lambda s: 0 * s),
                      (t3, t4, lambda s: G * s / TL + e * np.sin(math.pi * s / TL))):
        m = (t >= lo) & (t < hi)
        r[m] = f(t[m] - lo)
    return r, dict(t_off=t2, t_land=t3, tf=tf)


def analyse(t, r):
    """The analysis of the text: the still reading, the flight time from the readings below 1 m/s^2, its height,
    and the take-off speed from the integral of (reading - still reading), started 0.1 s before the dip."""
    still = float(r[t < 0.8].mean())
    low = np.nonzero(r < 1.0)[0]
    i0, i1 = int(low[0]), int(low[-1])
    tf = (i1 - i0 + 1) * DT
    j0 = int(np.nonzero(r < still - 1.5)[0][0]) - int(0.1 * FS)
    v = np.zeros_like(r)
    v[j0:] = np.cumsum(r[j0:] - still) * DT
    v0 = float(v[i0])
    return dict(still=still, tf=tf, hf=G * tf * tf / 8, v0=v0, hv=v0 * v0 / (2 * G), v=v, i0=i0, i1=i1, j0=j0)


RNG = np.random.default_rng(2002)
T = np.arange(0, 3.0, DT)
JUMPS = []
for v0 in V0S:
    true, info = reading(v0, T)
    r = true + OFFSET + RNG.normal(0, NOISE, T.size)
    JUMPS.append(dict(analyse(T, r), r=r, info=info))
# The table of the text: t_f in s, h from t_f in cm, v_0 in m/s, h from v_0 in cm.
TABLE = [(0.560, 38.5, 2.646, 35.7), (0.580, 41.3, 2.802, 40.0), (0.555, 37.8, 2.619, 35.0),
         (0.570, 39.8, 2.746, 38.4), (0.585, 42.0, 2.789, 39.6)]
for j, (tf, hf, v0, hv) in zip(JUMPS, TABLE, strict=True):
    assert abs(j["tf"] - tf) < 1e-9 and abs(j["v0"] - v0) < 5e-4, (j["tf"], j["v0"])
    assert abs(100 * j["hf"] - hf) < 0.05 and abs(100 * j["hv"] - hv) < 0.05, (j["hf"], j["hv"])
HF = np.array([100 * j["hf"] for j in JUMPS])
HV = np.array([100 * j["hv"] for j in JUMPS])


def mean_u(x):
    return float(np.mean(x)), float(np.std(x, ddof=1)), float(np.std(x, ddof=1) / math.sqrt(len(x)))


for x, (m, s, u) in ((HF, (39.9, 1.8, 0.8)), (HV, (37.7, 2.3, 1.0)), (HF - HV, (2.1, 0.7, 0.3))):
    got = mean_u(x)
    assert all(abs(a - b) < 0.05 for a, b in zip(got, (m, s, u))), got
TRUE = float(np.mean([v * v / (2 * G) for v in V0S])) * 100
assert abs(TRUE - 37.8) < 0.05, TRUE
# Jump 1: the true flight time, the flight time with no drop at landing, and the heights that they give, in cm.
TF1, TF1_SAME = JUMPS[0]["info"]["tf"], 2 * V0S[0] / G
assert abs(TF1 - 0.5537) < 5e-5 and abs(TF1_SAME - 0.5464) < 5e-5, (TF1, TF1_SAME)
assert abs(100 * G * TF1**2 / 8 - 37.6) < 0.05 and abs(100 * G * TF1_SAME**2 / 8 - 36.6) < 0.05, TF1

ALT = ("A graph of the height of the jump in centimetres, from 33 to 44, for the jumps 1 to 5. Each jump has two "
       "points: one from the flight time and one from the take-off speed of the integral. The points from the flight "
       "time lie between about 38 and 42 centimetres, around a dashed line at 39.9. The points from the integral lie "
       "between about 35 and 40 centimetres, around a dashed line at 37.7. For every jump the point from the flight "
       "time is the higher one. A dot beside each of the two names gives the colour of its points.")


@figure("b1-02-lab-heights", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lab_heights(c):
    ph.plot_frame(c, 0.4, 5.6, 33, 44, x=r"\text{jump}", y="h", yunit="cm", xticks=[1, 2, 3, 4, 5],
                  yticks=[34, 36, 38, 40, 42, 44])
    xs = np.arange(1, 6)
    for ys, col, dx, name, ylab in ((HF, "series1", -0.08, "from the flight time", (2.2, 43.2)),
                                    (HV, "series2", 0.08, "from the integral", (3.75, 34.0))):
        m = float(np.mean(ys))
        c.segment((0.4, m), (5.6, m), color=col, width=0.6, dash="dashed")
        for x, y in zip(xs + dx, ys):
            c.point((x, y), color=col, r=2.2)
        c.point((ylab[0] - 0.1, ylab[1]), color=col, r=2.2)
        c.text(ylab, name, pos="right")
