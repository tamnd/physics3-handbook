"""E1, Chapter 9, fig:mmt-curie-temp. (a) The mean-field model of a ferromagnet with moments that have two states:
the fraction s = M/M_0 of the magnetization at zero temperature solves s = tanh(s T_C/T) for T < T_C and is zero
above T_C. It is a model, not a measurement. The root comes from fixed-point steps from s = 1 (assert: it solves
the equation). (b) The Curie temperatures of the table of the section [kittel2005] on one axis, with room
temperature, 293 K."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style


def s_of(t):
    """The root of s = tanh(s/t) with s > 0 for t = T/T_C < 1, by Newton steps from s = 1."""
    if t >= 1:
        return 0.0
    s = 1.0
    for _ in range(200):
        f = s - np.tanh(s / t)
        df = 1 - (1 - np.tanh(s / t) ** 2) / t
        s -= f / df
    assert abs(s - np.tanh(s / t)) < 1e-12 and s > 0
    return float(s)


T = np.concatenate([np.linspace(0.01, 0.95, 95), np.linspace(0.951, 0.99999, 120)])
S = np.array([s_of(t) for t in T])
assert S[0] > 0.999 and s_of(0.5) > 0.95

TC = [("cobalt", 1388), ("iron", 1043), ("nickel", 627), ("gadolinium", 292)]

ALT = ("(a) The magnetization at saturation as a fraction of its value at zero temperature, against T over T C, "
       "from the mean-field model. It stays near 1 up to about half of T C, then falls steeply to zero at T C, "
       "and is zero above. (b) A temperature axis from 0 to 1500 kelvin with the Curie temperatures of "
       "gadolinium, 292, nickel, 627, iron, 1043, and cobalt, 1388, and room temperature, 293, marked.")


@figure("e1-09-curie-temp", size=(FULL, 2.3), panels=2, alt=ALT)
def curie_temp(a, b):
    f = Frame(a, (0, 1.4), (0, 1.1), (0, 0, 2.4, 1.6))
    f.axes(r"T/T_\mathrm{C}", r"M/M_0", xticks=(0, 0.5, 1.0), yticks=(0, 0.5, 1.0), nd=1)
    f.curve(np.concatenate([T, [1.0, 1.4]]), np.concatenate([S, [0.0, 0.0]]), color="accent")
    a.text(f(1.02, 0.12), "paramagnet", pos="above right", color="mutedtext")
    a.text(f(0.3, 0.88), "ferromagnet", pos="below", color="mutedtext")
    a.caption = "a model"

    c = b
    c.view(-0.3, 3.0, -0.9, 1.1)
    k = 2.5 / 1500
    c.path([(0, 0), (2.6, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (0, 500, 1000, 1500):
        c.tick((t * k, 0), (0, 1))
        c.label((t * k, 0), f"{t}", pos="below", gap=2.6, tick=True)
    c.label((2.6, 0), r"T\ (\mathrm{K})", pos="right", gap=2)
    for i, (name, t) in enumerate(TC):
        c.point((t * k, 0), color="accent", r=2.0)
        h = 0.3 + 0.4 * (i % 2)
        c.segment((t * k, 0), (t * k, h), color="accent", width=style.GRID)
        c.text((t * k, h), name, pos="above", color="accent")
    c.segment((293 * k, 0), (293 * k, -0.42), color="muted", width=style.GRID, dash="dashed")
    c.text((293 * k, -0.42), "room temperature", pos="below")
    c.caption = "four Curie temperatures"
