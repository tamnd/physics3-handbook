"""M3, Chapter 1, fig:cns-exr-config-paths. Three paths in the configuration space of a double pendulum, for
exr:cns-config-paths. A: a small closed loop about the centre, small swings with no fixed ratio. B: a straight
segment through the centre with the slope sqrt 2, the slow normal mode of equal bobs and rods. C: a path that
reaches the top edge theta_2 = pi and comes back at the bottom edge, a whirl of the lower rod over the top."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALT = ("A square with theta 1 across and theta 2 up, each from minus pi to pi. Path A is a small tilted loop "
       "round the centre. Path B is a straight segment through the centre, steeper than 45 degrees. Path C "
       "rises on the right to the top edge, and goes on from the bottom edge at the same theta 1.")


@figure("m3-01-exr-config-paths", size=(0.6 * FULL, 2.6), alt=ALT)
def paths(c):
    p = math.pi
    c.view(-4.3, 4.0, -4.0, 3.9)
    c.polygon([(-p, -p), (p, -p), (p, p), (-p, p)], color="ink", width=style.CURVE, fill=tint("muted", 0.92))
    c.segment((-p, 0), (p, 0), color="muted", width=style.CONSTR)
    c.segment((0, -p), (0, p), color="muted", width=style.CONSTR)
    for t, name in ((-p, r"-\pi"), (0, "0"), (p, r"\pi")):
        c.label((t, -p), name, pos="below", gap=3, tick=True)
        c.label((-p, t), name, pos="left", gap=3, tick=True)
    c.label((p, -p), r"\theta_1", pos="below right", gap=8)
    c.label((-p, p), r"\theta_2", pos="above left", gap=4)
    s = np.linspace(0, 2 * math.pi, 120)
    loop = np.stack([0.7 * np.cos(s), 0.45 * np.sin(s) + 0.35 * np.cos(s)], axis=1)
    c.curve(loop, color="accent")
    c.label((-0.75, 0.0), "A", pos="left", color="accent", gap=2)
    c.curve([(-1.1, -1.1 * math.sqrt(2)), (1.1, 1.1 * math.sqrt(2))], color="accent")
    c.label((1.1, 1.1 * math.sqrt(2)), "B", pos="above", color="accent", gap=2)
    up = [(1.6 + 0.25 * math.sin(t), 1.2 + t) for t in np.linspace(0, p - 1.2, 30)]
    down = [(up[-1][0] + 0.1 * t, -p + t) for t in np.linspace(0, 1.1, 15)]
    c.curve(up, color="accent")
    c.curve(down, color="accent")
    c.point(up[-1], color="accent")
    c.point(down[0], color="accent", hollow=True)
    c.label(up[0], "C", pos="below", color="accent", gap=2)
