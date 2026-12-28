"""M3, Chapter 3, fig:act-integrand. The kinetic energy K = (m/2)(v_x^2 + v_z^2), the potential energy U = m g z and
the Lagrangian L = K - U along the true throw of @ex:act-throw, against time. The shaded area under L is the action:
the parts above zero (two lobes near the hands) less the part below it, 0.599 J s in all. The integrals of K and U
over the throw are 1.80 J s and 1.20 J s."""

import numpy as np

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def kin(t):
    return 0.5 * k.M * (k.VX ** 2 + (k.G * (k.T / 2 - t)) ** 2)


def pot(t):
    return k.M * k.G * k.z_true(t)


def lag(t):
    return kin(t) - pot(t)


TS = np.linspace(0, k.T, 4001)
LS = np.array([lag(t) for t in TS])
INT = float(np.trapezoid(LS, TS))
assert abs(INT - 0.599) < 1e-3 and abs(np.trapezoid([kin(t) for t in TS], TS) - 1.80) < 2e-3
assert abs(np.trapezoid([pot(t) for t in TS], TS) - 1.20) < 5e-3
assert abs(kin(0) - 3.005) < 1e-3 and abs(lag(0.5) + 0.605) < 1e-3
ALT = ("A graph of energy in joules, from minus 1 to 3.5, against the time from 0 to 1 second. The kinetic energy K "
       "falls from 3 joules at the start to 1.2 at the middle and rises back to 3. The potential energy U rises from "
       "0 to 1.8 at the middle and falls back. The Lagrangian, K minus U, starts and ends at 3 joules and dips to "
       "minus 0.6 at the middle. The area between it and zero is shaded, above zero near the two ends and below "
       "zero in the middle.")


def lobe(f, sign):
    """The shaded part of the area under L where L has the sign `sign`, as polygons in the drawing."""
    out, cur = [], []
    for t, v in zip(TS, LS):
        if v * sign > 0:
            cur.append((t, v))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [[f(p[0][0], 0)] + [f(t, v) for t, v in p] + [f(p[-1][0], 0)] for p in out]


@figure("m3-03-integrand", size=(0.8 * FULL, 2.4), alt=ALT)
def integrand(c):
    f = ph.Frame(c, (0, 1), (-1, 3.5), box=(0, 0, 3.0, 2.0))
    f.axes("t", "E", xunit="s", yunit="J", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-1, 0, 1, 2, 3])
    for pts in lobe(f, 1):
        c.region(pts, color="series3")
    for pts in lobe(f, -1):
        c.region(pts, color="series5")
    c.segment(f(0, 0), f(1, 0), color="ink", width=style.CTRL)
    f.curve(kin, 0, 1, color="series1", width=style.CTRL, dash="dashed")
    f.curve(pot, 0, 1, color="series2", width=style.CTRL, dash="dashed")
    f.curve(lag, 0, 1, color="ink", width=style.VECTOR)
    c.label(f(0.2, kin(0.2)), "K", pos="above right", gap=2, color="series1")
    c.label(f(0.5, pot(0.5)), "U", pos="above", gap=2, color="series2")
    c.label(f(0.2, lag(0.2)), r"\mathcal{L}", pos="below left", gap=2)
