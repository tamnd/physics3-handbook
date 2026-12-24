"""F4, Chapter 9, fig:lgd-polys. The Legendre polynomials as patterns on a sphere.

(a) P1 to P4 of cos(theta) against theta from 0 to 180 degrees (P2 in accent), each labelled where it is apart from
the others (P2 below its least value at 90, P3 above its peak at 116.6, P4 above its peak at 90, P1 below at 150
degrees), with their zeros as dots on the thin line P = 0 (the axis is at -1.25):
90; 54.7, 125.3; 39.2, 90, 140.8; 30.6, 70.1, 109.9, 149.4 degrees (asserted, from the roots of the polynomials).
(b) The bands of P3 on the unit sphere, seen from the elevation 20 degrees: the visible part of {z >= z0} is bounded
by the near arc of the circle of latitude z0 and the outline above its ends. Four such regions are filled in turn,
the whole disc (grey, P3 < 0 below 140.8 degrees), then from z0 = -0.7746 (accent), 0 (grey) and 0.7746 (accent),
lightened; the near arcs of the three circles are thin lines and labelled with their angles on the right.
"""

import math

import numpy as np
from _f4_09 import legendre

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TH = np.linspace(0, 180, 361)
X = np.cos(np.radians(TH))
ZEROS = {l: sorted(float(math.degrees(math.acos(r))) for r in np.polynomial.legendre.legroots([0] * l + [1]))
         for l in (1, 2, 3, 4)}
assert [round(z, 1) for z in ZEROS[3]] == [39.2, 90.0, 140.8]
assert [round(z, 1) for z in ZEROS[4]] == [30.6, 70.1, 109.9, 149.4]
assert [round(z, 1) for z in ZEROS[2]] == [54.7, 125.3]
EL = math.radians(20)
LABELS = {1: (150.0, "below left"), 2: (90.0, "below"), 3: (116.57, "above"), 4: (90.0, "above")}
Z3 = math.cos(math.radians(ZEROS[3][0]))
assert round(Z3, 4) == 0.7746


def near_arc(theta):
    """The visible arc of the circle of latitude at the polar angle theta, from its left end to its right end."""
    s, c = math.sin(theta), math.cos(theta)
    f = math.acos(max(-1.0, min(1.0, -c / s * math.tan(EL))))
    ph_ = np.linspace(-f, f, 121)
    return np.stack([s * np.sin(ph_), c * math.cos(EL) - s * np.cos(ph_) * math.sin(EL)], axis=1)


def cap(theta):
    """The visible part of the cap above the circle theta: its near arc, then the outline back over the top."""
    arc = near_arc(theta)
    a0 = math.atan2(arc[-1, 1], arc[-1, 0])
    a1 = math.atan2(arc[0, 1], arc[0, 0])
    if a1 < a0:
        a1 += 2 * math.pi
    al = np.linspace(a0, a1, 121)
    return np.vstack([arc, np.stack([np.cos(al), np.sin(al)], axis=1)])


ALT = ("(a) The Legendre polynomials P1 to P4 against the angle theta from 0 to 180 degrees. All start at 1 at the "
       "north pole. P1 falls straight through zero at 90 degrees to -1; the highlighted P2 dips to -0.5 at 90 "
       "degrees and comes back to 1; P3 and P4 swing three and four times through zero, and the zeros are dots on a "
       "thin line at zero. (b) A sphere seen a little from above, painted in four bands by the sign of P3: a "
       "highlighted cap at the top down to 39.2 degrees, a grey band down to the equator at 90 degrees, a "
       "highlighted band down to 140.8 degrees and a small grey cap at the bottom.")


@figure("f4-09-polys", size=(FULL, 2.0), panels=2, share=False, ratios=(1.6, 1), alt=ALT)
def polys(a, b):
    f = ph.Frame(a, (0, 180), (-1.25, 1.1), box=(0, 0, 2.6, 1.6))
    f.axes("\\theta", "P_\\ell", "{}^\\circ", "", xticks=[0, 90, 180], yticks=[-1, 0, 1], grid=False, xat=-1.25)
    a.path([f(0, 0), f(180, 0)], color="ink", width=style.CONSTR)
    for l in (1, 2, 3, 4):
        acc = l == 2
        f.curve((TH, legendre(l, X)), color="accent" if acc else "ink", width=style.CURVE if acc else style.VECTOR)
        for z in ZEROS[l]:
            f.point(z, 0.0, r=1.5)
        t0, pos = LABELS[l]
        a.label(f(t0, float(legendre(l, math.cos(math.radians(t0))))), f"P_{l}", pos=pos, size="small", gap=2.5,
                color="accent" if acc else "ink")
    a.caption = "the first four"

    dark, light = tint("ink", 0.78), tint("accent", 0.6)
    b.circle((0, 0), 1.0, color=None, fill=dark, layer=1)
    for th, fill in ((ZEROS[3][2], light), (90.0, dark), (ZEROS[3][0], light)):
        b.path(cap(math.radians(th)), color=None, closed=True, fill=fill, layer=1)
    for th in ZEROS[3]:
        arc = near_arc(math.radians(th))
        b.path(arc, color="ink", width=style.CTRL)
        b.label(arc[-1], f"{th:.1f}^\\circ" if th != 90 else "90^\\circ", pos="right", size="small", gap=3)
    b.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    b.caption = "the bands of $P_3$"
