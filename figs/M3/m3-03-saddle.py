"""M3, Chapter 3, fig:act-saddle. Lines of equal change of the action, Delta S = A eps_1^2 + B eps_2^2, for the bend
eps_1 sin(pi t/T) + eps_2 sin(2 pi t/T) of the oscillator of @ex:act-oscillator (m = 1.0 kg, omega_0 = pi rad/s).
(a) T = 0.8 s: A = 1.110 and B = 10.36 J s/m^2, ellipses for Delta S = 0.002, 0.006 and 0.012 J s. (b) T = 1.2 s:
A = -0.905 and B = 5.26 J s/m^2, hyperbolas for Delta S = +-0.002 and +-0.004 J s (rises solid in series1, falls in
series2), and the two dashed lines of no change, eps_2 = +-0.415 eps_1."""

import math

import numpy as np

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A8, B8 = k.osc_bend(1, 0.8), k.osc_bend(2, 0.8)
A12, B12 = k.osc_bend(1, 1.2), k.osc_bend(2, 1.2)
SLOPE = math.sqrt(-A12 / B12)
assert abs(SLOPE - 0.415) < 1e-3
E = 0.12
LEVELS = (0.002, 0.006, 0.012)
ALT = ("Two panels, each a plane of epsilon 1 across and epsilon 2 up, in metres, from minus 0.12 to 0.12. (a) Three "
       "flat ellipses around the centre, long along epsilon 1 and short along epsilon 2. (b) Two families of "
       "hyperbolas around the centre: one pair opens up and down, marked rises, and one pair opens left and right, "
       "marked falls. Two dashed lines cross at the centre between them.")


def frame(cv):
    f = ph.Frame(cv, (-E, E), (-E, E), box=(0, 0, 2.2, 2.2))
    f.axes(r"\varepsilon_1", r"\varepsilon_2", xunit="m", yunit="m", xticks=[-0.1, 0, 0.1], yticks=[-0.1, 0, 0.1])
    return f


@figure("m3-03-saddle", size=(FULL, 2.6), panels=2, alt=ALT)
def saddle(a, b):
    f = frame(a)
    th = np.linspace(0, 2 * math.pi, 241)
    for lev in LEVELS:
        f.curve((math.sqrt(lev / A8) * np.cos(th), math.sqrt(lev / B8) * np.sin(th)), color="series1",
                width=style.CTRL)
    f.point(0, 0, color="ink", r=1.8)
    a.caption = r"$T = 0.8$ s, a minimum"
    g = frame(b)
    xs = np.linspace(-E, E, 241)
    for lev in (0.002, 0.004):
        for sgn in (1, -1):
            g.curve((xs, sgn * np.sqrt((lev - A12 * xs ** 2) / B12)), color="series1", width=style.CTRL)
        top = math.sqrt((-A12 * E * E - lev) / B12)
        ys = np.linspace(-top, top, 241)
        for sgn in (1, -1):
            g.curve((sgn * np.sqrt((lev + B12 * ys ** 2) / -A12), ys), color="series2", width=style.CTRL)
    for sgn in (1, -1):
        g.curve((xs, sgn * SLOPE * xs), color="muted", width=style.CTRL, dash="dashed")
    g.point(0, 0, color="ink", r=1.8)
    b.text(g(0, 0.1), "rises", color="series1")
    b.text(g(0.1, 0), "falls", color="series2")
    b.caption = r"$T = 1.2$ s, a saddle"
