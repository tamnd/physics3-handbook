"""E3, Chapter 6, fig:frs-pile. A pile of plates at Brewster's angle for glass, n = 1.5168.

(a) Four thin plates seen from the side, not to scale, each tilted so that a horizontal beam meets it at 56.6 degrees
from the normal. The beam is traced exactly: it refracts to 33.4 degrees inside each plate and leaves parallel to
itself. Unpolarized light (double arrows in the page for p light and dots for s light) comes in from the left; the
light that passes carries all of the p light and less s light; at each of the eight surfaces a beam of s light
reflects (dots only), up and to the right at 2 x 56.6 - 90 = 23.2 degrees from the vertical. The plates are short
and far enough apart that the reflected beams miss the plates before them (asserted).

(b) The degree of polarization P = (1 - T_s)/(1 + T_s) of the light that passes, against the number of plates N from
1 to 20, with R_s = 0.15529: with the bounces, T_s = (1 - R)/(1 + (2N - 1)R) (eq:frs-pile, dots joined by a line),
and without them, T_s = (1 - R)^(2N) (dashed). The dot at N = 10 marks P = 0.65 (0.648, asserted in _e3_06b).
"""

import math

import numpy as np

from _e3_06 import BREWSTER, N_GLASS, W, ray, snell
from _e3_06b import R_B, degree, p_arrows, pile, pile_plain, s_dots
from phb.figlib import figure, style
from phb.figlib import physics as ph

TB = BREWSTER
T2 = snell(TB, 1.0, N_GLASS)
assert round(TB, 1) == 56.6 and abs(TB + T2 - 90) < 1e-9
NRM = np.array([math.cos(math.radians(TB)), -math.sin(math.radians(TB))])   # the normal, toward the light
NRM = -NRM if NRM[0] > 0 else NRM
U = np.array([-NRM[1], NRM[0]])                     # along the plate
U = U if U[1] > 0 else -U
D = np.array([1.0, 0.0])                            # the beam
REF = D - 2 * (D @ NRM) * NRM                       # the reflected direction
assert REF[1] > 0 and abs(math.degrees(math.atan2(REF[0], REF[1])) - (2 * TB - 90)) < 1e-9
INSIDE = math.cos(math.radians(T2)) * (-NRM) + math.sin(math.radians(T2)) * U * np.sign(D @ U)
TH, GAP, L = 0.07, 0.62, 1.25                       # thickness, spacing along x, length of a plate
XS = [k * GAP for k in range(4)]
assert GAP > 0.3 * L + 0.05                         # the reflected beams clear the plates before them


def _trace():
    """The points where the beam meets the eight surfaces, starting at (0, 0)."""
    hits, p = [], np.array([0.0, 0.0])
    for x in XS:
        # the front face through (x, 0) along U; the beam meets it going along D
        p = p + D * ((np.array([x, 0.0]) - p) @ NRM) / (D @ NRM)
        hits.append(p)
        # cross the plate along INSIDE to the back face, a distance TH along -NRM
        q = p + INSIDE * TH / (INSIDE @ -NRM)
        hits.append(q)
        p = q
    return hits


HITS = _trace()
assert all(abs(h[1]) < 0.2 for h in HITS)

ALT = ("Two panels. (a) Four thin glass plates seen from the side, tilted so that a horizontal beam meets each at 56.6 "
       "degrees from its normal. Unpolarized light comes in from the left, marked by double arrows for p light and "
       "dots for s light. The light that passes on the right carries all of the p light and fewer dots. At each of "
       "the eight surfaces a thin beam of s light, marked by dots only, reflects up and to the right. (b) A graph of "
       "the degree of polarization P of the light that passes, from 0 to 1, against the number of plates N, from 0 to "
       "20. With the bounces between the plates, the dots rise slowly, through 0.65 at ten plates, which is marked. "
       "Without the bounces, a dashed curve rises much faster toward 1.")


@figure("e3-06-pile", size=(W(1.0), 2.5), panels=2, ratios=(1.0, 1.05), share=False, alt=ALT)
def pile_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the plates
    for x in XS:
        f0 = np.array([x, 0.0])
        b0 = f0 - TH * NRM
        a.path([f0 - L / 2 * U, f0 + L / 2 * U, b0 + L / 2 * U, b0 - L / 2 * U], color="ink", width=style.CTRL,
               closed=True, fill="muted!35")
    x_in, x_out = -2.6, XS[-1] + 1.4
    p_in = np.array([x_in, 0.0])
    ray(a, p_in, HITS[0], width=style.CURVE, at=0.5)
    p_arrows(a, p_in, p_in + 0.62 * (HITS[0] - p_in), k=2, size=0.13, ends=0.15)
    s_dots(a, p_in, HITS[0], k=2, ends=0.35)
    a.text(p_in + (0.05, -0.66), "unpolarized", pos="right", gap=0)   # below the lower ends of the plates
    for h0, h1 in zip(HITS[1:-1:2], HITS[2::2]):
        a.segment(h0, h1, color="accent", width=style.CURVE)
    for h0, h1 in zip(HITS[0::2], HITS[1::2]):
        a.segment(h0, h1, color="accent", width=style.CURVE)
    p_out = np.array([x_out, HITS[-1][1]])
    ray(a, HITS[-1], p_out, width=style.CURVE, at=0.75)
    p_arrows(a, HITS[-1], p_out, k=2, size=0.13, ends=0.2)
    s_dots(a, HITS[-1], p_out, k=1, ends=0.5)
    a.text(p_out + (-0.1, -0.66), "mostly p", pos="left", gap=0)
    for i, h in enumerate(HITS):
        ln = 1.35 if i % 2 == 0 else 1.25
        q = h + ln * REF
        ray(a, h, q, width=style.CTRL, at=0.85)
        if i % 2 == 0:
            s_dots(a, h, q, k=2, r=1.1, ends=0.55)
    a.text(HITS[-1] + 1.35 * REF, "s only", pos="above", gap=3)
    # the angle of incidence at the first surface
    n_end = HITS[0] + 0.55 * NRM
    a.segment(HITS[0], n_end, color="muted", width=style.CONSTR, dash="dashed")
    a.angle(HITS[0], n_end, HITS[0] - 0.5 * D, r"56.6^\circ", r=14)
    a.caption = "four plates"
    # ------------------------------------------------------------------------------------- (b) the degree
    f = ph.Frame(b, (0, 20), (0, 1), box=(0, 0, 3.0, 2.3))
    f.axes("N", "P", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.25, 0.5, 0.75, 1])
    ns = np.arange(1, 21)
    with_b = [degree(pile(int(n), R_B)) for n in ns]
    plain = [degree(pile_plain(int(n), R_B)) for n in ns]
    f.curve((ns, plain), color="ink", dash="dashed", width=style.CURVE)
    f.curve((ns, with_b), color="accent", width=style.VECTOR)
    for n, v in zip(ns, with_b):
        f.point(n, v, r=1.6, color="accent")
    p10 = degree(pile(10, R_B))
    b.segment(f(10, 0), f(10, p10), color="muted", width=style.CONSTR, dash="dotted")
    b.segment(f(0, p10), f(10, p10), color="muted", width=style.CONSTR, dash="dotted")
    f.point(10, p10, r=2.4)
    b.label(f(10, p10), f"{p10:.2f}", pos="below right", gap=3)
    b.text(f(13.5, 0.36), "with bounces", pos="center")
    b.text(f(14.8, 0.865), "without bounces", pos="center")
    b.caption = "degree of polarization"
