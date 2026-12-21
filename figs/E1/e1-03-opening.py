"""E1, Chapter 3, fig:gau-opening. The field of a charged sphere, summed from 2000 point charges spread evenly over its
surface (the Fibonacci lattice), with Coulomb's law and superposition only. Outside the sphere the sums lie on the
curve kQ/r^2 of one point charge at the centre; inside they are zero to within the graininess of the charges."""

import math

import numpy as np
from _e1_03 import Frame, fib_sphere, field3, sphere3

from phb.figlib import FULL, figure, style

N = 2000
SRC = fib_sphere(N)
Q = np.full(N, 1.0 / N)                       # total charge 1, k = 1, R = 1: the unit of E is kQ/R^2
DIR = np.array([0.31, 0.47, 0.83])
DIR = DIR / np.linalg.norm(DIR)
RS = [0.1 * i for i in range(0, 10)] + [1.15 + 0.15 * i for i in range(13)]
VALS = [float(field3(SRC, Q, r * DIR) @ DIR) for r in RS]
for r, v in zip(RS, VALS):
    if r > 1.05:
        assert abs(v * r * r - 1) < 0.01, (r, v)
    elif r < 0.95:
        assert abs(v) < 0.02, (r, v)

ALT = ("(a) A sphere covered with many small positive charges, and a point P at distance r from its centre. (b) A "
       "graph of the field against r over R from 0 to 3. Dots computed from the 2000 charges are zero inside the "
       "sphere. Outside, they lie on the curve of a single point charge at the centre, which falls as one over r "
       "squared.")


@figure("e1-03-opening", size=(FULL, 2.4), panels=2, ratios=(1, 2.1), share=False, view=(-60, 18), alt=ALT)
def opening(a, b):
    sphere3(a, (0, 0, 0), 1.0, color="ink", width=style.VECTOR)
    cam = a.camera
    pts = fib_sphere(260)
    for p in pts:
        if cam.depth(p) > 0:
            a.point(p, color="accent", r=1.1)
    far = 1.75 * np.array([0.0, 1.0, 0.35]) / np.linalg.norm([0.0, 1.0, 0.35])
    a.path([(0, 0, 0), far], color="muted", width=style.CTRL, dash="dashed")
    a.point((0, 0, 0), color="ink", r=1.3)
    a.point(far, label="P", pos="right", color="ink")
    a.label(0.5 * far, "r", pos="above left", color="ink")
    edge = -cam.right
    a.path([(0, 0, 0), edge], color="ink", width=style.CTRL)
    a.label(0.55 * edge, "R", pos="above")
    a.caption = "the charged sphere"

    f = Frame(b, (0, 3.0), (0, 1.25), (0, 0, 5.4, 2.6))
    f.axes(r"r/R", r"E \,/\, (kQ/R^2)", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(0, 0.25, 0.5, 0.75, 1),
           nd=2)
    xs = np.linspace(0.885, 3.0, 200)
    b.path(f.pts(xs, 1 / xs**2), color="muted", width=style.CTRL, dash="dashed")
    xs = np.linspace(1.0, 3.0, 200)
    f.curve(xs, 1 / xs**2, color="accent")
    f.curve([0, 1], [0, 0], color="accent")
    b.path([f(1, 0), f(1, 1)], color="accent", width=style.CTRL, dash="dotted")
    for r, v in zip(RS, VALS):
        f.mark(r, v, color="ink", r=1.6)
    b.label(f(1.55, 0.62), r"\dfrac{kQ}{r^2}", pos="right", color="accent")
    b.label(f(0.5, 0.05), r"E = 0", pos="above", color="accent")
    b.text(f(0.88, 1.15), "surface", pos="left", color="mutedtext")
    b.caption = "the field on a line from the centre"
