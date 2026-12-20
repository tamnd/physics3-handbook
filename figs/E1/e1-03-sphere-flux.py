"""E1, Chapter 3, fig:gau-sphere-flux. (a) A point charge q at the centre of two spheres of radii r and 2r (cross
section). On each sphere E is along the outward normal and the same size at every point; on the larger sphere E is a
quarter as large. (b) As r grows, E = kq/r^2 falls as 1/r^2 and the area 4 pi r^2 grows as r^2: the flux E 4 pi r^2 =
q/eps0 stays the same (assert)."""

import math

import numpy as np
from _e1_03 import EPS0, K, Frame, charge, gauss_curve

from phb.figlib import FULL, figure, style

Q = 1.0e-9
RS = np.linspace(0.4, 3.0, 50)
FLUX = [K * Q / r**2 * 4 * math.pi * r**2 for r in RS]
assert max(abs(f - Q / EPS0) for f in FLUX) < 1e-9 * Q / EPS0

ALT = ("(a) A positive point charge at the centre of two dashed circles, the cross-sections of two spheres of radii "
       "r and 2r. Field arrows point out along the normal; on the larger sphere they are a quarter as long. (b) A "
       "graph against r: the field falls as one over r squared, the area grows as r squared, and their product, "
       "the flux, is a flat line.")


@figure("e1-03-sphere-flux", size=(FULL, 2.4), panels=2, ratios=(1, 1.3), share=False, alt=ALT)
def sphere(a, b):
    for r, lab in ((0.9, "r"), (1.8, "2r")):
        circ = np.array([(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 200,
                                                                                    endpoint=False)])
        gauss_curve(a, circ)
        ln = 0.8 / (r / 0.9) ** 2
        for k in range(8):
            t = 2 * math.pi * (k + 0.5) / 8
            u = np.array([math.cos(t), math.sin(t)])
            a.arrow(r * u, (r + ln) * u, color="accent", width=style.VECTOR)
        a.label((r, 0.0), lab, pos="above right", color="accent", halo=True)
    u8 = np.array([math.cos(math.pi / 8), math.sin(math.pi / 8)])
    a.label(1.35 * u8 + 0.15 * np.array([-u8[1], u8[0]]), r"\mathbf{E}", pos="center", color="accent")
    charge(a, (0, 0), 1, r=0.15, label="q", pos="below left")
    a.caption = "two spheres round one charge"

    f = Frame(b, (0, 3.0), (0, 4.0), (0, 0, 4.2, 2.6))
    f.axes(r"r", "", xticks=(0, 1, 2, 3), yticks=(0, 1, 2, 3, 4), xticklabels=["0", "r_0", "2r_0", "3r_0"])
    xs = np.linspace(0.5, 3.0, 200)
    b.path(f.pts(xs, 1 / xs**2), color="ink", width=style.VECTOR, dash="dashed")
    xs2 = np.linspace(0, 2.0, 200)
    b.path(f.pts(xs2, xs2**2), color="ink", width=style.VECTOR, dash="dotted")
    f.curve([0.0, 3.0], [1.0, 1.0], color="accent")
    b.label(f(0.62, 2.6), r"E/E_0", pos="right")
    b.label(f(2.0, 3.6), r"A/A_0", pos="right")
    b.label(f(2.3, 1.0), r"\Phi_E/\Phi_0", pos="above", color="accent")
    b.caption = r"field, area and flux against $r$"
