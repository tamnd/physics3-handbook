"""B1, Chapter 1, fig:kck-lab-record. The sample record of the lab. The readings are simulated: a computer threw a
light ball (m = 10 g, d = 70 mm, C_D = 0.5, C_L = 0.25 with backspin, none without) from 1.5 m by RK4 steps of
0.1 ms, sampled its position 60 times a second with a random error of 2 mm in x and in z (seed 2026), and fitted a
parabola to each coordinate over 0.2 s on each side of the highest point. The vertical acceleration at the top is
a_z = 2 c_2 of the z fit, the speed v is the slope of the x fit at the top, and C_L = 2m(g + a_z)/(rho A v^2).
(a) The points of the fit window of throw 1 and of the throw with no spin, against the time from the top, with
their fitted parabolas. (b) C_L of the five throws with spin, with their uncertainties from the fit, the mean of
the five (line) and the throw with no spin. The asserts check the table of the text."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import G, RHO, area  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, CD = 0.010, 0.070, 0.5
A = area(D)
K = RHO * A / (2 * M)
SIG, FPS, WIN = 0.002, 60, 0.2
THROWS = [(7.2, 42, 0.25, 6.4), (7.0, 40, 0.25, 5.9), (7.5, 38, 0.25, 6.8), (6.8, 44, 0.25, 6.1),
          (7.3, 41, 0.25, 6.6), (7.1, 41, 0.0, 0.0)]       # speed, elevation, true C_L, turns per second


def throw(v0, el, cl, z0=1.5, dt=1e-4):
    """The flight of the ball in the vertical plane, by RK4: the times and the states (x, z, vx, vz)."""
    s = np.array([0.0, z0, v0 * math.cos(math.radians(el)), v0 * math.sin(math.radians(el))])

    def f(u):
        vx, vz = u[2], u[3]
        sp = math.hypot(vx, vz)
        return np.array([vx, vz, -K * CD * sp * vx - K * cl * sp * vz, -G - K * CD * sp * vz + K * cl * sp * vx])
    ts, us, t = [0.0], [s.copy()], 0.0
    while s[1] > 0 and t < 2:
        a1 = f(s)
        a2 = f(s + dt / 2 * a1)
        a3 = f(s + dt / 2 * a2)
        a4 = f(s + dt * a3)
        s = s + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        t += dt
        ts.append(t)
        us.append(s.copy())
    return np.array(ts), np.array(us)


RNG = np.random.default_rng(2026)


def analyse(ts, us):
    tf = np.arange(0, ts[-1], 1 / FPS)
    xs = np.interp(tf, ts, us[:, 0]) + RNG.normal(0, SIG, tf.size)
    zs = np.interp(tf, ts, us[:, 1]) + RNG.normal(0, SIG, tf.size)
    t0 = tf[int(np.argmax(zs))]
    sel = np.abs(tf - t0) <= WIN + 1e-9
    tt = tf[sel] - t0
    cz, covz = np.polyfit(tt, zs[sel], 2, cov="unscaled")
    cx, covx = np.polyfit(tt, xs[sel], 2, cov="unscaled")
    az, saz = 2 * cz[0], 2 * SIG * math.sqrt(covz[0, 0])
    ttop = -cz[1] / (2 * cz[0])
    v, sv = cx[1] + 2 * cx[0] * ttop, SIG * math.sqrt(covx[1, 1])
    q = K * v * v
    cl = (G + az) / q
    return dict(az=az, saz=saz, v=v, cl=cl, scl=math.hypot(saz / q, 2 * cl * sv / v), tt=tt, zs=zs[sel], cz=cz)


REC = [analyse(*throw(v0, el, cl)) for v0, el, cl, _ in THROWS]
for r, (_, _, _, turns) in zip(REC, THROWS):
    r["S"] = (D / 2) * 2 * math.pi * turns / r["v"]
TABLE = [(-8.978, 3.754, 0.375, 0.256, 0.019), (-8.945, 3.853, 0.337, 0.252, 0.018),
         (-8.851, 4.124, 0.363, 0.244, 0.016), (-9.127, 3.520, 0.381, 0.239, 0.022),
         (-8.888, 3.847, 0.377, 0.270, 0.018), (-9.767, 4.165, 0.0, 0.011, 0.015)]
for r, (az, v, sp, cl, scl) in zip(REC, TABLE):
    assert abs(r["az"] - az) < 6e-4 and abs(r["v"] - v) < 6e-4 and abs(r["S"] - sp) < 6e-4, r
    assert abs(r["cl"] - cl) < 6e-4 and abs(r["scl"] - scl) < 6e-4 and abs(r["saz"] - 0.062) < 6e-4
MEAN = float(np.mean([r["cl"] for r in REC[:5]]))
assert abs(MEAN - 0.252) < 6e-4

ALT = ("Two graphs of a simulated record. The left graph shows the height in metres, from 1.9 to 2.7, against the "
       "time from the top in seconds, from minus 0.2 to 0.2. Two sets of dots lie on two downward parabolas: the "
       "throw with spin, with a flatter top, and the throw with no spin, which curves more. The right graph shows "
       "the lift coefficient, from minus 0.05 to 0.3, for the throws 1 to 6. Throws 1 to 5 lie between about 0.24 "
       "and 0.27 with error bars, around a horizontal line at about 0.25. Throw 6, with no spin, lies near zero.")


@figure("b1-01-lab-record", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def lab_record(a, b):
    ph.plot_frame(a, -0.2, 0.2, 1.9, 2.7, x="t", xunit="s", y="z", yunit="m", xticks=[-0.2, 0, 0.2],
                  yticks=[2.0, 2.2, 2.4, 2.6])
    for r, col, name in ((REC[0], "series1", "spin"), (REC[5], "series2", "no spin")):
        a.curve([(t, float(np.polyval(r["cz"], t))) for t in np.linspace(-0.2, 0.2, 41)], color=col)
        for t, z in zip(r["tt"], r["zs"]):
            a.point((t, z), color=col, r=1.6)
        a.text((0.0, float(np.polyval(r["cz"], 0.0))), name, pos="above")
    a.caption = "fit windows"
    ph.plot_frame(b, 0.5, 6.5, -0.05, 0.3, x=r"\text{throw}", y=r"C_\mathrm{L}", xticks=[1, 2, 3, 4, 5, 6],
                  yticks=[0, 0.1, 0.2, 0.3])
    b.segment((0.5, MEAN), (5.5, MEAN), color="series1", width=0.6, dash="dashed")
    b.segment((0.5, 0), (6.5, 0), color="muted", width=0.4)
    ph.errorbars(b, [1, 2, 3, 4, 5, 6], [r["cl"] for r in REC], [r["scl"] for r in REC])
    b.caption = "lift coefficients"
