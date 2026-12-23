"""E3, Chapter 6, fig:frs-ftir. Frustrated total internal reflection between two right-angled prisms of glass with
n = 1.51509 (N-BK7 at 632.8 nm), at 45 degrees.

(a) Seen from the side, not to scale: the light enters the first prism along the normal of its left face and meets
the long face at 45 degrees, past the critical angle 41.3 degrees (asserted). Most of it reflects down and leaves
through the bottom face; across a gap of width d the second prism catches part of the light, which goes on in its
first direction (thinner, since less light crosses). In the gap the evanescent field falls as e^(-kappa z) from the
first face (drawn as a shaded profile, with d = 1.2 / kappa so that e^-1.2 = 0.30 of the field reaches the second
prism).

(b) The transmittance against d from 0 to 1000 nm, from the boundary conditions at both faces (ftir in _e3_06b):
T = 1 / (1 + ((q1^2 + kappa^2)^2 / (4 q1^2 kappa^2)) sinh^2(kappa d)), with 1/kappa = 262 nm, for s light (accent)
and p light (ink). The dots mark the s light at 100 nm, 0.726 = 73 percent, and at 400 nm, 0.0775 = 8 percent
(asserted in _e3_06b); dotted lines carry their values out to the right.
"""

import math

import numpy as np

from _e3_06 import W, ray
from _e3_06b import LAM_HENE, N_HENE, ftir
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

assert 45.0 > math.degrees(math.asin(1 / N_HENE)) and round(math.degrees(math.asin(1 / N_HENE)), 1) == 41.3
assert round(ftir(100.0) * 100) == 73 and round(ftir(400.0) * 100) == 8

S = 2.0                                     # the short sides of each prism
G = 0.34                                    # the gap, drawn far wider than to scale
NRM = np.array([1.0, 1.0]) / math.sqrt(2)   # the normal of the long faces, from the first prism to the second
ALONG = np.array([1.0, -1.0]) / math.sqrt(2)
SH = G * NRM
Y = 0.8                                     # the height of the beam
P1 = np.array([S - Y, Y])                   # where the beam meets the first long face
P2 = P1 + np.array([G * math.sqrt(2), 0.0])  # where it meets the second long face
assert abs((P2 - SH) @ NRM - S / math.sqrt(2)) < 1e-12 and abs((P1 @ NRM) - S / math.sqrt(2)) < 1e-12

ALT = ("Two panels. (a) Two right-angled glass prisms seen from the side, their long faces parallel with a narrow "
       "gap of width d between them. Light of 632.8 nanometres enters the first prism from the left and meets the "
       "long face at 45 degrees. Most of it reflects down and leaves through the bottom. A shaded profile in the gap "
       "shows the evanescent field dying away from the first face; it still reaches the second prism, and a thinner "
       "beam goes on to the right through it. (b) A graph of the transmittance, from 0 to 1, against the width d of "
       "the gap, from 0 to 1000 nanometres. T p and T s both fall from 1, T p above T s. Dots on T s mark 73 percent "
       "at 100 nanometres and 8 percent at 400 nanometres.")


@figure("e3-06-ftir", size=(W(1.0), 2.4), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def ftir_fig(a, b):
    # ------------------------------------------------------------------------------------- (a) the prisms
    a.path([(0, 0), (0, S), (S, 0)], color="ink", width=style.CTRL, closed=True, fill="muted!35")
    a.path([(0, S) + SH, (S, S) + SH, (S, 0) + SH], color="ink", width=style.CTRL, closed=True, fill="muted!35")
    # the evanescent field in the gap: a profile e^(-1.2 z / G) across it, at the beam
    zs = np.linspace(0, G, 30)
    amp = 0.42
    prof = [P1 + z * NRM + amp * math.exp(-1.2 * z / G) * ALONG for z in zs]
    a.path([P1] + prof + [P1 + G * NRM], color="accent", width=style.CTRL, fill="accent!25", closed=True)
    # the beams
    x_in = -1.9
    ray(a, (x_in, Y), (0, Y), width=style.CURVE, at=0.55)
    a.segment((0, Y), P1, color="accent", width=style.CURVE)
    ray(a, P1, (P1[0], -1.0), width=style.CURVE, at=0.75)
    x_out = S + G * math.sqrt(2) + 1.45
    a.segment(P2, (S + G / math.sqrt(2), Y), color="accent", width=style.VECTOR)
    ray(a, (S + G / math.sqrt(2), Y), (x_out, Y), width=style.VECTOR, at=0.6)
    a.text((x_in / 2 - 0.05, Y), "incident", pos="above", gap=3)
    a.text((P1[0], -0.75), "reflected", pos="left", gap=4)
    a.text((x_out, Y), "transmitted", pos="above left", gap=3)
    # the angle at the face, between the normal (back into the first prism) and the incoming beam
    nb = P1 - 0.6 * NRM
    a.segment(P1, nb, color="muted", width=style.CONSTR, dash="dashed")
    a.angle(P1, P1 + (-0.6, 0.0), nb, r"45^\circ", r=16)
    # the leader to the evanescent field, along the gap and out of its lower end
    q0 = P1 + 0.5 * G * NRM + 0.12 * ALONG
    q1 = np.array([S, 0.0]) + 0.5 * SH + 0.35 * ALONG
    a.segment(q0, q1, color="muted", width=style.CONSTR)
    a.text(q1, "evanescent wave", pos="below", gap=2)
    # the width of the gap, near the upper end
    g0 = np.array([0.45, S - 0.45])
    a.arrow(g0, g0 + SH, color="muted", width=style.CONSTR, both=True)
    a.label(g0 + SH, "d", pos=45, gap=3)
    a.label((0, S), r"n = 1.51509", pos="above left", gap=3)
    a.label((-0.08, 1.4), r"\lambda_0 = 632.8\ \mathrm{nm}", pos="left", gap=0)
    a.caption = "the two prisms"
    # ------------------------------------------------------------------------------------- (b) the transmittance
    f = ph.Frame(b, (0, 1000), (0, 1), box=(0, 0, 3.0, 2.3))
    f.axes("d", "T", r"\mathrm{nm}", "", xticks=[0, 200, 400, 600, 800, 1000], yticks=[0, 0.25, 0.5, 0.75, 1])
    ds = np.linspace(0, 1000, 401)
    f.curve((ds, [ftir(d, pol="p") for d in ds]), color="ink", width=style.CURVE)
    f.curve((ds, [ftir(d) for d in ds]), color="accent", width=style.CURVE)
    b.label(f(230, ftir(230.0)), r"T_\mathrm{s}", pos="below left", color="accent", gap=3)
    b.label(f(330, ftir(330.0, pol="p")), r"T_\mathrm{p}", pos="above right", gap=3)
    for d, x_lab, text in ((100.0, 600.0, r"73\%"), (400.0, 820.0, r"8\%")):
        v = ftir(d)
        b.segment(f(d, v), f(x_lab, v), color="muted", width=style.CONSTR, dash="dotted")
        f.point(d, v, r=2.2, color="accent")
        b.label(f(x_lab, v), text, pos="right", gap=2)
    b.caption = "the transmittance"
