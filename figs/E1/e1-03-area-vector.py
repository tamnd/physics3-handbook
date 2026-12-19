"""E1, Chapter 3, fig:gau-area-vector. (a) A flat patch of area A in a uniform field E, with its unit normal n at the
angle theta = 40 degrees to E. (b) The flux through the patch, Phi_E = E A cos(theta), as a fraction of E A, against
theta from 0 to 180 degrees: positive while the field crosses the patch in the direction of n, zero when the field
runs along the patch, and negative when it crosses against n."""

import math

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style

THETA = 40.0
T = math.radians(THETA)
N = np.array([math.cos(T), 0.0, math.sin(T)])
U = np.array([0.0, 1.0, 0.0])
V = np.cross(N, U)
S = 0.8
PATCH = [s * U * S + t * V * S for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
assert abs(np.linalg.norm(np.cross(U, V)) - 1) < 1e-12 and abs(N @ np.array([1, 0, 0]) - math.cos(T)) < 1e-12

ALT = ("(a) A square patch in space with an arrow n-hat at right angles to it, and parallel arrows of a uniform "
       "field E that cross the patch at the angle theta to n-hat. (b) A graph of the flux over E A against theta "
       "from 0 to 180 degrees: a cosine curve, 1 at 0 degrees, 0.5 at 60, 0 at 90, minus 0.5 at 120 and minus 1 at "
       "180.")


@figure("e1-03-area-vector", size=(FULL, 2.3), panels=2, ratios=(1, 1.25), share=False, view=(-62, 16), alt=ALT)
def area(a, b):
    a.polygon3(PATCH, fill="accent", k=0.75, opacity=0.85, edge="accent", width=style.VECTOR)
    for y in (-0.5, 0.5):
        for z in (-0.45, 0.45):
            a.segment3((-1.7, y, z), (1.7, y, z), color="ink", width=style.CTRL, arrow=True)
    a.segment3((-1.7, 0, 0), (0, 0, 0), color="ink", width=style.VECTOR)
    a.segment3((0, 0, 0), (1.8, 0, 0), color="ink", width=style.VECTOR, arrow=True)
    a.label((1.8, 0, 0), r"\mathbf{E}", pos="right")
    a.segment3((0, 0, 0), 1.25 * N, color="accent", width=style.VECTOR, arrow=True)
    a.label(1.25 * N, r"\hat{\mathbf{n}}", pos="above", color="accent")
    a.angle((0, 0, 0), (1, 0, 0), N, r=18, label=r"\theta")
    a.label(PATCH[3], r"A", pos="above left", color="accent")
    a.caption = r"a flat patch in a uniform field"

    f = Frame(b, (0, 180), (-1.1, 1.1), (0, 0, 4.2, 2.6))
    f.axes(r"\theta", r"\Phi_E/(EA)", xticks=(0, 30, 60, 90, 120, 150, 180), yticks=(-1, -0.5, 0, 0.5, 1),
           xticklabels=["0", "30°", "60°", "90°", "120°", "150°", "180°"], xaxis_at=-1.1)
    f.hline(0, color="muted", width=style.CTRL)
    xs = np.linspace(0, 180, 200)
    f.curve(xs, np.cos(np.radians(xs)), color="accent")
    for x in (0, 60, 90, 120, 180):
        f.mark(x, math.cos(math.radians(x)), color="ink")
    b.text(f(20, 0.25), "flux out", pos="center", color="mutedtext")
    b.text(f(160, -0.25), "flux in", pos="center", color="mutedtext")
    b.caption = r"$\Phi_E = EA\cos\theta$"
