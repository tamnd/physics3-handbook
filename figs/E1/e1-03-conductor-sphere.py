"""E1, Chapter 3, fig:gau-conductor-sphere. A metal sphere in a uniform field E0. (a) The field lines, traced from
the field of the sphere: the uniform field plus the field of the dipole of the surface charge, p = 4 pi eps0 R^3 E0.
Inside the metal the field is zero. On the surface the field has no part along the surface and its normal part is
3 E0 cos(theta) (assert), so by E = sigma/eps0 the surface charge is sigma = 3 eps0 E0 cos(theta). The + and - signs
sit at equal steps of the charge of each half of the sphere. (b) sigma/(eps0 E0) against theta."""

import math

import numpy as np
from _e1_03 import Frame, draw_lines
from _e1_03b import sphere_in_field, trace_fn

from phb.figlib import FULL, figure, style, tint

R = 1.0
BOX = (-3.0, 3.0, -2.2, 2.2)

for th in np.linspace(0.05, math.pi - 0.05, 25):
    x, y = (R + 1e-9) * math.cos(th), (R + 1e-9) * math.sin(th)
    ex, ey = sphere_in_field(x, y)
    en = ex * math.cos(th) + ey * math.sin(th)
    et = -ex * math.sin(th) + ey * math.cos(th)
    assert abs(et) < 1e-6 and abs(en - 3 * math.cos(th)) < 1e-6


def keep(x, y):
    return BOX[0] - 0.01 <= x <= BOX[1] + 0.01 and abs(y) <= BOX[3] and x * x + y * y > (R + 0.004) ** 2


def field_lines():
    out = []
    for y0 in np.linspace(-2.0, 2.0, 11):
        pts = trace_fn(sphere_in_field, (BOX[0], y0), h=0.01, nmax=2000, keep=keep)
        out.append(pts)
        x1, y1 = pts[-1]
        if x1 * x1 + y1 * y1 < (R + 0.05) ** 2:
            back = pts[::-1].copy()
            back[:, 0] *= -1              # the line that leaves the right side: the mirror of the line that arrives
            out.append(back)
    return out


def sign_angles(n):
    """n angles on the right half (-90 to 90 degrees) at equal steps of the charge 3 cos(theta), so that the signs
    are dense where sigma is large."""
    s = -1 + (2 * np.arange(n) + 1) / n
    return np.arcsin(s)


ALT = ("(a) A circle, the cut through a metal sphere, in a field that points to the right. Field lines come from the "
       "left, bend toward the sphere and end on it at right angles; on the right they leave the sphere at right "
       "angles and straighten out. Minus signs crowd on the left side of the sphere and plus signs on the right; "
       "inside the sphere there are no lines. (b) A graph of the surface charge against the angle from the field "
       "direction: a cosine curve from 3 at 0 degrees through 0 at 90 degrees to minus 3 at 180 degrees.")


@figure("e1-03-conductor-sphere", size=(FULL, 2.4), panels=2, ratios=(1.35, 1), share=False, alt=ALT)
def sphere(a, b):
    a.circle((0, 0), R, color="ink", width=style.VECTOR, fill=tint("muted", 0.75))
    draw_lines(a, field_lines(), width=style.CTRL, heads=(0.18, 0.85), clip=BOX)
    for th in sign_angles(9):
        for side, sym, col in ((1, "+", "accent"), (-1, "-", "ink")):
            p = (side * 1.13 * R * math.cos(th), 1.13 * R * math.sin(th))
            a.label(p, sym, pos="center", color=col, gap=0)
    a.label((0, 0), r"\mathbf{E} = 0", pos="center")
    a.label((BOX[1], BOX[3]), r"\mathbf{E}_0", pos="above left")
    a.caption = "the field lines"

    f = Frame(b, (0, 180), (-3.3, 3.3), (0, 0, 2.6, 2.2))
    f.axes(r"\theta\ (°)", r"\sigma/(\varepsilon_0 E_0)", xticks=(0, 90, 180), yticks=(-3, 0, 3), xaxis_at=0)
    th = np.linspace(0, 180, 181)
    f.curve(th, 3 * np.cos(np.radians(th)), color="accent")
    b.label(f(40, 3 * math.cos(math.radians(40))), r"3\cos\theta", pos="above right", color="accent", halo=True)
    b.caption = "the surface charge"
