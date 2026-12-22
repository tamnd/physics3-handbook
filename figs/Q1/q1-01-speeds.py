"""Q1, Chapter 1, fig:cri-speeds. Maxwell's distribution of the speeds of nitrogen at 300 K.

f(v) = 4 pi (m / 2 pi k T)^(3/2) v^2 exp(-m v^2 / 2 k T), with m the mass of N2 (28.0134 u). The program checks the
three speeds of the caption: 422, 476 and 517 m/s, and that f integrates to 1.
"""

import math

import numpy as np

from _q1_01 import K_B, M_U

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T, M = 300.0, 28.0134 * M_U
V_P = math.sqrt(2 * K_B * T / M)
V_MEAN = math.sqrt(8 * K_B * T / (math.pi * M))
V_RMS = math.sqrt(3 * K_B * T / M)
assert (round(V_P), round(V_MEAN), round(V_RMS)) == (422, 476, 517)


def f(v: float) -> float:
    a = M / (2 * K_B * T)
    return 4 * math.pi * (a / math.pi) ** 1.5 * v * v * math.exp(-a * v * v)


VS = np.linspace(0, 3000, 30001)
assert abs(sum(f(v) for v in VS) * 0.1 - 1) < 1e-6
FMAX = f(V_P) * 1e3                  # per km/s ... drawn in units of 1e-3 s/m

ALT = ("A curve of the fraction of molecules per unit speed against the speed from 0 to 1500 m/s, for nitrogen "
       "at 300 K. The curve rises from zero, peaks at 422 m/s, and falls with a long tail to the right. Vertical"
       " marks show the most probable speed 422 m/s, the mean speed 476 m/s and the root-mean-square speed 517 "
       "m/s.")


@figure("q1-01-speeds", size=(WIDE, 2.2), alt=ALT)
def speeds(c):
    g = ph.Frame(c, (0, 1500), (0, 2.2), box=(0, 0, 4.0, 2.0))
    g.axes("v", r"f(v)", "m/s", r"10^{-3}\,s/m", xticks=[0, 500, 1000, 1500], yticks=[0, 1, 2])
    g.curve(lambda v: f(v) * 1e3, 0, 1500, color="accent")
    for v, name, side in ((V_P, r"v_\mathrm{p}", "left"), (V_MEAN, r"\bar v", "above"), (V_RMS, r"v_\mathrm{rms}", "right")):
        c.segment(g(v, 0), g(v, f(v) * 1e3), color="muted", width=style.CTRL, dash="dashed")
        c.label(g(v, f(v) * 1e3 + 0.12), name, pos=side, size="footnotesize")
    c.label(g(1100, 1.95), r"\mathrm{N_2},\ 300\ \mathrm{K}", pos="center")
    for k, (name, v) in enumerate(((r"v_\mathrm{p}", V_P), (r"\bar v", V_MEAN), (r"v_\mathrm{rms}", V_RMS))):
        c.label(g(900, 1.6 - 0.28 * k), rf"{name} = {v:.0f}\ \mathrm{{m/s}}", pos="right", size="footnotesize")
