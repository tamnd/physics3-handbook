"""E1, Chapter 7, fig:mag-lab-circle. A computed example of the data of lab:mag-earth-field. It is not a measurement.

The field of the Earth is the IGRF-14 model field at Hanoi in 2026.0 (data/E1/igrf-site/extract/sites.csv):
H = 38.79 microtesla, Z = 24.11 microtesla down. The phone adds the offset B0 = (26.4, -8.1, -30.0) microtesla in
its own frame, and each reading has a random scatter of 0.5 microtesla (a fixed seed). (a) The phone lies flat, screen
up, and turns two times about a vertical axis in 30 s, at 20 readings per second, a little unevenly: the points
(Bx, By) lie on a circle with its centre at (B0x, B0y) and the radius H. (b) Bz for 10 s screen up, a turn over,
and 10 s screen down: the levels are B0z - Z and B0z + Z. The numbers of ex:mag-lab-analysis are computed here.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, Z = 38.79, 24.11
B0 = np.array([26.4, -8.1, -30.0])
SIG = 0.5
rng = np.random.default_rng(7)

# (a) two turns, screen up
n = 600
t = np.linspace(0, 30, n)
ang = 4 * math.pi * t / 30 + 0.3 * np.sin(2 * math.pi * t / 30) + 0.4
BX = B0[0] + H * np.cos(ang) + rng.normal(0, SIG, n)
BY = B0[1] - H * np.sin(ang) + rng.normal(0, SIG, n)

# (b) screen up, a turn over in 3 s, screen down
tu = np.arange(0, 10, 0.05)
tf = np.arange(10, 13, 0.05)
td = np.arange(13, 23, 0.05)
ZU = B0[2] - Z + rng.normal(0, SIG, len(tu))
ZF = B0[2] - Z * np.cos(math.pi * (tf - 10) / 3) + rng.normal(0, SIG, len(tf))
ZD = B0[2] + Z + rng.normal(0, SIG, len(td))

# the analysis of ex:mag-lab-analysis, by the extremes and by a fit of a circle
r1 = lambda v: round(float(v), 1)        # noqa: E731
EXT = dict(xmin=r1(BX.min()), xmax=r1(BX.max()), ymin=r1(BY.min()), ymax=r1(BY.max()), up=r1(ZU.mean()),
           down=r1(ZD.mean()))
assert EXT == dict(xmin=-13.1, xmax=66.0, ymin=-47.8, ymax=31.5, up=-54.1, down=-5.9), EXT
M = np.c_[BX, BY, np.ones(n)]
cf = np.linalg.lstsq(M, BX ** 2 + BY ** 2, rcond=None)[0]
CX, CY = cf[0] / 2, cf[1] / 2
RFIT = math.sqrt(cf[2] + CX ** 2 + CY ** 2)
assert abs(RFIT - H) < 0.05 and abs(CX - B0[0]) < 0.1 and abs(CY - B0[1]) < 0.1

ALT = ("Two panels of computed data, not measured. The first is a plot of By against Bx in microtesla. About six "
       "hundred points lie close to a circle with its centre, marked by a cross, at about 26 and minus 8, far from "
       "the origin, and a radius of about 39, the horizontal part of the field. The second is a plot of Bz against "
       "time: about minus 54 for the first 10 seconds with the screen up, a quick change while the phone turns over, "
       "and about minus 6 for 10 seconds with the screen down.")


@figure("e1-07-lab-circle", size=(FULL * 0.95, 2.6), panels=2, share=False, alt=ALT)
def lab_circle(a, b):
    f = ph.Frame(a, (-20, 70), (-55, 35), box=(0, 0, 2.6, 2.6))
    f.axes(r"B_x\;(\mu\mathrm{T})", r"B_y\;(\mu\mathrm{T})", xticks=[-20, 0, 20, 40, 60],
           yticks=[-40, -20, 0, 20], grid=True)
    for x, y in zip(BX[::2], BY[::2], strict=True):
        a.point(f(x, y), r=0.8, color="ink")
    cx, cy = f(CX, CY)
    d = 0.07
    a.segment((cx - d, cy - d), (cx + d, cy + d), color="accent", width=1.2)
    a.segment((cx - d, cy + d), (cx + d, cy - d), color="accent", width=1.2)
    a.segment(f(CX, CY), f(CX + RFIT, CY), color="accent", width=style.CONSTR, dash="dashed")
    a.label(f(CX + RFIT / 2, CY), "H", pos="above", color="accent")
    a.label(f(CX, CY), r"\mathbf{B}_0", pos="below left", color="accent", size="footnotesize")
    a.caption = "two turns, screen up"

    g = ph.Frame(b, (0, 24), (-66, 0), box=(0, 0, 2.8, 2.6))
    g.axes("t", r"B_z\;(\mu\mathrm{T})", xunit="s", xticks=[0, 5, 10, 15, 20], yticks=[-60, -40, -20, 0],
           grid=True)
    tt = np.concatenate([tu, tf, td])
    zz = np.concatenate([ZU, ZF, ZD])
    b.path(g.pts(tt, zz), color="ink", width=0.5)
    # under the trace, where the rise does not reach: the words of vi are wider than the ten seconds above it
    b.text(g(7.5, EXT["up"]), "screen up", pos="below", size="footnotesize", gap=5)
    b.text(g(18, EXT["down"]), "screen down", pos="below", size="footnotesize", gap=6)
    b.caption = "screen up, then down"
