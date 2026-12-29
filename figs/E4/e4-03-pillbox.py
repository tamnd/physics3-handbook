"""E4, Chapter 3, fig:fim-pillbox. The pillbox and the thin loop that give the conditions on D and E at a surface.

A flat surface (y = 0) between material 1 below (the darker tint) and material 2 above, with the normal n from 1 into
2, pointing up. Units of the drawing, not to scale.
(a) A flat pillbox across the surface: a short cylinder of radius 0.8 and height 0.6, drawn in a slight perspective.
It cuts the patch of area A of the surface (dashed ellipse), which carries the free charge sigma_f A (plus signs).
D_1 enters through the lower face and D_2 leaves through the upper face, both along the normal; D_2 is drawn longer,
0.75 against 0.5, since D_2perp - D_1perp = sigma_f > 0 (eq:fim-boundary).
(b) A thin rectangular loop of length l across the surface, run counterclockwise. The field E_1 below and E_2 above
have the same part along the surface (accent arrows, 0.9 long each) and different normal parts (dashed): 0.3 below
and 0.9 above, as for no free charge and eps_1 = 3 eps_2. Asserted: the parallel parts are equal, eps_1 E_1perp =
eps_2 E_2perp, and the sign of the jump of D in (a).
"""

import numpy as np

from _e4_03a import plus
from phb.figlib import FULL, figure, style, tint

R, RY, HB = 0.8, 0.22, 0.3
D1, D2 = 0.5, 0.75
E1, E2 = (0.9, 0.3), (0.9, 0.9)
EPS1, EPS2 = 3.0, 1.0
assert D2 - D1 > 0
assert E1[0] == E2[0] and abs(EPS1 * E1[1] - EPS2 * E2[1]) < 1e-12
X0, X1, Y0, Y1 = -2.1, 2.1, -1.3, 1.3


def ell(cx, cy, a0, a1, n=60):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + R * np.cos(t), cy + RY * np.sin(t)], axis=1)


def materials(c):
    c.polygon([(X0, Y0), (X1, Y0), (X1, 0), (X0, 0)], fill=tint("muted", 0.72), color=None, layer=0)
    c.polygon([(X0, 0), (X1, 0), (X1, Y1), (X0, Y1)], fill=tint("muted", 0.93), color=None, layer=0)
    c.segment((X0, 0), (X1, 0), color="ink", width=style.CURVE)
    c.text((X0 + 0.08, Y1 - 0.18), "material 2", pos="right", size="footnotesize")
    c.text((X0 + 0.08, Y0 + 0.18), "material 1", pos="right", size="footnotesize")
    c.arrow((1.75, 0), (1.75, 0.6), color="ink", width=style.VECTOR)
    c.label((1.75, 0.6), "\\hat{\\mathbf{n}}", pos="above")


ALT = ("Two drawings of a horizontal surface between a darker material 1 below and a lighter material 2 above, with "
       "an arrow n pointing up from the surface. (a) A flat cylinder, a pillbox, straddles the surface; a dashed "
       "ellipse marks the patch of area A that it cuts from the surface, with plus signs for the free charge on it. "
       "An arrow D1 points up into the lower face and a longer arrow D2 points up out of the upper face; below, the "
       "equation D2 perpendicular minus D1 perpendicular, times A, equals sigma f times A. (b) A thin rectangular "
       "loop of length l straddles the surface, with arrows round it. Below the surface an arrow E1 leans to the "
       "right at a low slope and above it an arrow E2 leans to the right more steeply; each has an accent arrow for "
       "its part along the surface, the two of the same length, and a dashed line for its normal part. Below, the "
       "equation: the integral of E round the loop is zero.")


@figure("e4-03-pillbox", size=(FULL, 2.1), panels=2, alt=ALT)
def pillbox(a, b):
    for c in (a, b):
        c.view(X0, X1, Y0 - 0.45, Y1)
        materials(c)
    # (a) the pillbox
    a.path(ell(0, 0, 0, 360), color="ink", width=style.CTRL, dash="dashed", closed=True)
    for x, y in ((-0.45, 0.0), (0.0, 0.08), (0.45, 0.0), (-0.2, -0.1), (0.25, -0.1)):
        plus(a, (x, y), 0.06)
    a.path(ell(0, -HB, 180, 360), color="ink", width=style.VECTOR)
    a.path(ell(0, -HB, 0, 180), color="ink", width=style.CTRL, dash="dashed")
    a.path(ell(0, HB, 0, 360), color="ink", width=style.VECTOR, closed=True)
    for s in (-1, 1):
        a.segment((s * R, -HB), (s * R, HB), color="ink", width=style.VECTOR)
    xd = 0.5
    a.arrow((xd, -HB - RY - D1 - 0.05), (xd, -HB - RY * 0.6), color="ink", width=style.CURVE)
    a.label((xd, -HB - RY - D1 * 0.55), "\\mathbf{D}_1", pos="right")
    a.arrow((xd, HB - RY * 0.6), (xd, HB - RY * 0.6 + D2 + 0.12), color="ink", width=style.CURVE)
    a.label((xd, HB + 0.42), "\\mathbf{D}_2", pos="right")
    a.label((-0.3, HB + 0.02), "A", pos="above", size="footnotesize")
    a.label((-R, 0), "\\sigma_\\mathrm{f}", pos="left", size="footnotesize", halo=True)
    a.label((0, Y0), "(D_{2\\perp} - D_{1\\perp})A = \\sigma_\\mathrm{f}A", pos="below", gap=3)
    a.caption = "a pillbox"

    # (b) the loop
    w, h = 0.95, 0.1
    b.path([(-w, -h), (w, -h), (w, h), (-w, h)], color="ink", width=style.VECTOR, closed=True)
    b.arrow((-0.2, -h), (0.25, -h), color="ink", width=style.VECTOR)
    b.arrow((0.2, h), (-0.25, h), color="ink", width=style.VECTOR)
    b.label((w - 0.25, -h), "\\ell", pos="below", size="footnotesize")
    for (ex, ey), y0, name, par in ((E1, -1.1, "\\mathbf{E}_1", "E_{1\\parallel}"),
                                    (E2, 0.32, "\\mathbf{E}_2", "E_{2\\parallel}")):
        x0 = -0.45
        b.arrow((x0, y0), (x0 + ex, y0), color="accent", width=style.CURVE)
        b.segment((x0 + ex, y0), (x0 + ex, y0 + ey), color="muted", width=style.CTRL, dash="dashed")
        b.arrow((x0, y0), (x0 + ex, y0 + ey), color="ink", width=style.VECTOR)
        b.label((x0 + ex, y0 + ey), name, pos="right")
        b.label((x0, y0), par, pos="left", color="accent", size="footnotesize")
    b.label((0, Y0), "\\oint\\mathbf{E}\\cdot\\mathrm{d}\\boldsymbol{\\ell} = 0", pos="below", gap=3)
    b.caption = "a thin loop"
