"""B1, Chapter 2, fig:jmp-lab-record. The sample record of the lab, jump 1 of five. The readings are simulated: a
model of a countermovement jump gives the reading of a phone at the waist, F_N/m along its vertical axis (the y axis
of the phone), 200 times a second. The model: the jumper stands still for 1 s, dips for 0.25 s (a half sine down to
0.4 g), pushes for 0.40 s, flies, and lands with the centre of mass 2 cm lower than at take-off, over 0.30 s. The
phone reads 0.05 m/s^2 too high, and each reading has a random error of 0.25 m/s^2 (seed 2002). The analysis is the
one of the text. (a) The readings against time, with the phases and the flight time marked; the dashed line is the
still reading. (b) The vertical velocity from the integral of (reading - still reading), with the take-off speed
marked. The asserts check the table and the numbers of the text."""

import math

import numpy as np

from phb.figlib import FULL, figure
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
J1 = JUMPS[0]
assert abs(J1["still"] - 9.87) < 0.005 and abs(J1["r"].max() - 27.6) < 0.05, (J1["still"], J1["r"].max())
assert abs(J1["v"].max() - 2.926) < 0.001 and abs(J1["v"].min() + 2.965) < 0.001, (J1["v"].max(), J1["v"].min())
T_OFF, T_LAND = J1["i0"] * DT, (J1["i1"] + 1) * DT
assert abs(T_OFF - 1.65) < 1e-9 and abs(T_LAND - 2.21) < 1e-9, (T_OFF, T_LAND)
assert abs(J1["v"][-1] + 0.032) < 0.001 and all(abs(j["v"][-1]) < 0.1 for j in JUMPS), J1["v"][-1]
assert J1["i1"] - J1["i0"] + 1 == 112 and abs(J1["j0"] * DT - 0.925) < 1e-9, (J1["i0"], J1["i1"], J1["j0"])
PUSH = (T >= START + T1) & (T < START + T1 + T2)
assert abs(J1["r"][PUSH].mean() - 19.0) < 0.1 and J1["r"][PUSH].max() > 2.5 * G, J1["r"][PUSH].mean()
# If the sum subtracted g instead of the still reading, the offset of 0.05 m/s^2 over the 0.725 s of the sum would
# raise v_0 by 0.036 m/s and the height by about 1 cm.
DV = OFFSET * (T_OFF - J1["j0"] * DT)
DH = ((J1["v0"] + DV) ** 2 - J1["v0"] ** 2) / (2 * G)
assert abs(DV - 0.036) < 5e-4 and abs(100 * DH - 1.0) < 0.05, (DV, DH)

ALT = ("Two graphs of a simulated record of one jump, against the time in seconds from 0.6 to 2.8. The left graph "
       "shows the reading of the phone in metres per second squared. It stays near 9.9, the dashed line, until 1 "
       "second. It dips to about 4 in the dip, rises to a peak near 28 in the push, falls to zero at take-off near "
       "1.65 seconds, stays near zero in the flight, which is marked as the flight time, then rises to a peak near "
       "28 in the landing and comes back to 9.9. The right graph shows the velocity from the integral. It is zero "
       "while the jumper stands still, falls to about minus 1 in the dip, rises to about 2.9 near the end of the push "
       "and is marked as the take-off speed at take-off, falls on a straight line to about minus 3 in the flight, and "
       "comes back to zero in the landing.")

SEL = (T >= 0.6) & (T <= 2.8)


@figure("b1-02-lab-record", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def lab_record(a, b):
    ph.plot_frame(a, 0.6, 2.8, -2, 32, x="t", xunit="s", y=r"\text{reading}", yunit="m/s^2",
                  xticks=[1.0, 1.5, 2.0, 2.5], yticks=[0, 10, 20, 30])
    a.segment((0.6, J1["still"]), (2.8, J1["still"]), color="muted", width=0.6, dash="dashed")
    a.curve(list(zip(T[SEL], J1["r"][SEL])), color="series1", width=0.6)
    a.arrow((T_OFF, 4.5), (T_LAND, 4.5), both=True, color="ink", label=r"t_\mathrm{f}", pos="above", at=0.5)
    a.text((0.8, 11.0), "still", pos="above")
    a.text((1.12, 3.5), "dip", pos="below")
    a.text((1.45, 28.0), "push", pos="above")
    a.text((1.93, 11.5), "flight", pos="above")
    a.text((2.37, 26.0), "landing", pos="right")
    a.caption = "phone reading"
    ph.plot_frame(b, 0.6, 2.8, -3.5, 3.5, x="t", xunit="s", y="v", yunit="m/s", xticks=[1.0, 1.5, 2.0, 2.5],
                  yticks=[-3, -2, -1, 0, 1, 2, 3])
    b.segment((0.6, 0), (2.8, 0), color="muted", width=0.4)
    b.curve(list(zip(T[SEL], J1["v"][SEL])), color="series1")
    b.point((T_OFF, J1["v0"]), r"v_0", pos="above right", color="series2", r=2.4)
    b.caption = "velocity from the integral"
