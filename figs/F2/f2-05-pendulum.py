"""F2, Chapter 5, fig:bdg-pendulum. The quantities of the model of the phone pendulum, not to scale.

(a) A thread of length ell hangs from the pivot to the top of the bag; the distance d runs from there to the centre
of mass of the phone, marked by a cross, and L = ell + d runs from the pivot to the cross. The swing is drawn at the
amplitude theta_0 (exaggerated) from the dashed vertical. (b) The phone, of sides a = 160 mm and b = 75 mm, drawn to
scale, with a curved arrow for its turn about the centre of mass and a circle of radius r_g = sqrt((a^2 + b^2)/12)
about that centre; the assert checks r_g^2 against K2 of _f2_05.
"""

import math

import numpy as np

from _f2_05 import K2

from phb.figlib import figure, style, tint

A, B = 0.160, 0.075
RG = math.sqrt((A ** 2 + B ** 2) / 12)
assert abs(RG ** 2 - K2) < 1e-12 and round(RG * 1e3, 1) == 51.0
TH = math.radians(16)

ALT = ("Two panels. (a) From a pivot at the top, a thread tilted from a dashed vertical by the angle theta 0 runs "
       "down to the top of a bag that holds a phone. A cross marks the centre of mass inside the phone. Brackets "
       "beside the thread mark ell from the pivot to the top of the bag, d from there to the cross, and L from the "
       "pivot to the cross. (b) A rectangle with sides labelled a and b, a cross at its centre, a circle about the "
       "cross with a radius labelled r g, and a curved arrow round the cross.")


@figure("f2-05-pendulum", size=(4.7, 2.5), panels=2, share=False, ratios=(1.1, 0.9), alt=ALT)
def pendulum(a, b):
    piv = np.array([0.0, 0.0])
    u = np.array([math.sin(TH), -math.cos(TH)])
    v = np.array([math.cos(TH), math.sin(TH)])
    ell, dd = 1.6, 0.4
    a.segment((-0.4, 0), (0.4, 0), color="ink", width=style.CURVE)
    for x in np.linspace(-0.35, 0.35, 6):
        a.segment((x, 0), (x + 0.07, 0.09), color="muted", width=style.CONSTR)
    a.segment(piv, piv + (0, -2.3), color="muted", width=style.CONSTR, dash="dashed")
    top = piv + ell * u
    a.segment(piv, top, color="ink", width=style.CTRL)
    cen = top + dd * u

    def quad(hw, h0, h1):
        return [top + s * hw * v + t * u for s, t in ((-1, h0), (1, h0), (1, h1), (-1, h1))]
    a.polygon(quad(0.22, 0.0, 0.85), color="ink", width=style.CTRL, fill=tint("muted", 0.95), dash="dashed")
    a.polygon(quad(0.16, 0.05, 0.8), color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    for s in (-1, 1):
        a.segment(cen + 0.06 * (v + s * u), cen - 0.06 * (v + s * u), color="ink", width=style.VECTOR)
    a.arc(piv, 0.75, -90, -90 + math.degrees(TH), color="ink", width=style.AXIS)
    a.label(piv + 0.75 * np.array([math.sin(TH / 2), -math.cos(TH / 2)]), r"\theta_0", pos="below", gap=3)
    off1, off2 = -0.38 * v, -0.75 * v
    a.arrow(piv + off1, top + off1, both=True, color="ink", width=style.VECTOR)
    a.arrow(top + off1, cen + off1, both=True, color="ink", width=style.VECTOR)
    a.arrow(piv + off2, cen + off2, both=True, color="accent", width=style.VECTOR)
    for p in (top, cen):
        a.segment(p - 0.18 * v, p + off2 - 0.05 * v, color="muted", width=style.CONSTR)
    a.label(piv + off1 + 0.45 * ell * u, r"\ell", pos="right", gap=3)
    a.label(top + off1 + 0.5 * dd * u, "d", pos="right", gap=3)
    a.label(piv + off2 + 0.5 * (ell + dd) * u, r"L = \ell + d", pos="left", gap=3, color="accent")
    a.label(piv + (0.4, 0), r"\text{pivot}", pos="right", gap=3)
    a.caption = "the lengths"
    s = 10.0                                 # drawing units per metre
    w, h = B * s, A * s
    b.rounded_rect(-w / 2, -h / 2, w / 2, h / 2, 0.06, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    b.circle((0, 0), RG * s, color="accent", width=style.VECTOR)
    for t in (1, -1):
        b.segment((-0.06, -0.06 * t), (0.06, 0.06 * t), color="ink", width=style.VECTOR)
    q = RG * s * np.array([math.cos(math.radians(35)), math.sin(math.radians(35))])
    b.arrow((0, 0), q, color="accent", width=style.VECTOR)
    b.label(q / 2, r"r_\mathrm{g}", pos="above left", gap=2, color="accent")
    b.arc((0, 0), 0.25, 200, 330, color="ink", width=style.AXIS, arrow="->")
    b.label((0, -h / 2), "b", pos="below", gap=3)
    b.label((w / 2, 0), "a", pos="right", gap=3)
    b.caption = "the phone"
