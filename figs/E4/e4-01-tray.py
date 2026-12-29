"""E4, Chapter 1, fig:bnd-tray. The real tray: 36 cm by 30 cm with a bare tin of 73 mm at its centre.

(a) The potential from tray_series of _e4_01 (sec:bnd-relaxation): the foils at x = -+0.18 m at V = -+1/2, side
walls at y = +-0.15 m, the tin of radius 36.5 mm. Equipotentials (muted) at V = -0.45, -0.4, ..., 0.45, lines of
current (ink) at psi = +-0.04, ..., +-0.40 from the conjugate series; the foils (accent) and the walls (ink).
Asserted: the misfit on the boundary is below 1e-4, and the field at the front, E/E0 with E0 = 1/L, is 2.064; the
taped tin at its side gives 1.946 (the grid of sec:bnd-relaxation gives the same to 0.01 %).
(b) The change from 2 E0 in per cent of tbl:bnd-tray: the side walls only (-4.51, +5.27), the foils only (+3.57,
-3.21), the tray with both (+3.20, -2.70); bars for the bare tin at its front (ink) and the taped tin at its side
(accent). The walls-only and foils-only values are those of rowcol.py (exact image sums); the foils-only pair is
asserted against the series in a tray 0.90 m wide to 0.02 %. A tray must be metres long to reach the walls only.
"""


from functools import lru_cache

import numpy as np

from _e4_01 import keep, tray_series
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

L, W, A = 0.36, 0.30, 0.0365
V_BARE, PSI_BARE, RES = tray_series(L, W, A, -1)
V_TAPE, _, RES_T = tray_series(L, W, A, +1)
H = 1e-7


def ex(v, x, y):
    return abs(float(v(np.array(x + H), np.array(y)) - v(np.array(x - H), np.array(y)))) / (2 * H) * L


FRONT = ex(V_BARE, -A - 2e-7, 0.0)
SIDE = ex(V_TAPE, 0.0, A + 2e-7)
assert RES < 1e-4 and RES_T < 1e-4
assert abs(FRONT - 2.064) < 0.0006 and abs(SIDE - 1.946) < 0.0006

CHANGE = {"walls": (-4.511, 5.272), "foils": (3.572, -3.206)}
VB, _, _ = tray_series(L, 3 * W, A, -1)
VT, _, _ = tray_series(L, 3 * W, A, +1)
assert abs((ex(VB, -A - 2e-7, 0.0) / 2 - 1) * 100 - CHANGE["foils"][0]) < 0.02
assert abs((ex(VT, 0.0, A + 2e-7) / 2 - 1) * 100 - CHANGE["foils"][1]) < 0.02
BOTH = ((FRONT / 2 - 1) * 100, (SIDE / 2 - 1) * 100)
BARS = [("walls", CHANGE["walls"]), ("foils", CHANGE["foils"]), ("both", BOTH)]

BOX = (-L / 2, L / 2, -W / 2, W / 2)


@lru_cache(maxsize=None)
def v_out(x, y):
    return float(V_BARE(np.array(x), np.array(y))) if x * x + y * y > A * A else 0.0


@lru_cache(maxsize=None)
def psi_out(x, y):
    return float(PSI_BARE(np.array(x), np.array(y))) if x * x + y * y > A * A else 0.0


def outside(x, y):
    return x * x + y * y > A * A


ALT = ("(a) The tray from above, a rectangle with accent foils at its two short ends and a dark disc, the bare "
       "tin, at its centre. Grey equipotentials run across the tray from wall to wall, crowding at the front and "
       "back of the tin; dark lines of current run from foil to foil, bend into the tin, and the outer ones run "
       "along the side walls. (b) Bars of the change of the field at the surface in per cent, in three groups: "
       "with the side walls only, the bare tin falls by 4.5 and the taped tin rises by 5.3; with the foils only, "
       "the bare tin rises by 3.6 and the taped tin falls by 3.2; in the tray with both, the bare tin is up by 3.2 "
       "and the taped tin down by 2.7, close to the foils only.")


@figure("e4-01-tray", size=(FULL, 2.1), panels=2, ratios=(1.1, 0.9), share=False, alt=ALT)
def tray(a, b):
    a.view(-0.19, 0.19, -0.16, 0.16)
    for k in range(-9, 10):
        for p in keep(ph.contour(v_out, BOX, 0.05 * k, n=200), outside):
            a.path(p, color="muted", width=style.GRID)
    for k in [j for j in range(-10, 11) if j != 0]:
        for p in keep(ph.contour(psi_out, BOX, 0.04 * k, n=200), outside):
            a.path(p, color="ink", width=style.VECTOR)
    a.segment((-L / 2, 0.0), (-A, 0.0), color="ink", width=style.VECTOR)
    a.segment((A, 0.0), (L / 2, 0.0), color="ink", width=style.VECTOR)
    a.segment((-L / 2, -W / 2), (L / 2, -W / 2), color="ink", width=style.CURVE)
    a.segment((-L / 2, W / 2), (L / 2, W / 2), color="ink", width=style.CURVE)
    for x in (-L / 2, L / 2):
        a.segment((x, -W / 2), (x, W / 2), color="accent", width=style.CURVE * 2)
    a.circle((0, 0), A, color="ink", width=style.CURVE, fill=tint("ink", 0.6))
    a.caption = "the tray, bare tin"

    f = ph.Frame(b, (0.0, 3.0), (-6.0, 6.0), box=(0, 0, 2.4, 2.0))
    f.axes("", "\\Delta E/2E_0", "", "\\%", xticks=[], yticks=[-6, -3, 0, 3, 6], grid=False, xat=-6.0)
    b.segment(f(0, 0), f(3, 0), color="ink", width=style.AXIS)
    for i, (name, (bare, taped)) in enumerate(BARS):
        for j, (val, col) in enumerate(((bare, "ink"), (taped, "accent"))):
            x0 = i + 0.18 + 0.33 * j
            b.polygon([f(x0, 0), f(x0 + 0.3, 0), f(x0 + 0.3, val), f(x0, val)], fill=tint(col, 0.4), color=col,
                      width=style.VECTOR)
        b.text(f(i + 0.5, -6.0), name, pos="below", size="footnotesize")
    b.caption = "change of the field"
