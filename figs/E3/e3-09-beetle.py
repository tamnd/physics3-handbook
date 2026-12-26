"""E3, Chapter 9, fig:fpi-beetle. The colour of a beetle as a quarter-wave stack.

(a) A sketch of a cut through the outer shell, not to scale: twenty thin layers, of the indices 1.7 and 1.5 in turn
(drawn darker and lighter, 1.7 outside), bent with the shell, on the darker body below, with air above. The drawn
thicknesses keep the ratio of the quarter waves at 530 nm, 530 / (4 x 1.7) = 77.9 nm to 530 / (4 x 1.5) = 88.3 nm.
White light comes in from the upper left and green light goes back up.

(b) The reflectance of the model of the text, ten pairs (1.7, 1.5), 1.7 outside, quarter waves at lambda_0 = 530 nm,
on a body of index 1.56, from air, from 400 to 700 nm on a grid of 0.1 nm, by the matrices of _e3_09b (the same as
calc3.py of the writer). Solid: along the normal; the peak is 0.81 at 530.0 nm (asserted, the value of
eq:fpi-stack) and 70 nm wide at half height (69.6 nm, from 497.5 to 567.1 nm; asserted). Dashed: at 45 degrees in
air, for unpolarized light, the mean of s and p; its peak is 0.76 at 475 nm (0.763 at 474.8 nm, asserted).
"""

import math

import numpy as np

from _e3_09b import W, quarter, stack, unpolarized
from phb.figlib import figure, style
from phb.figlib import physics as ph

NA, NB, NS, L0 = 1.7, 1.5, 1.56, 530.0
LAY = quarter(10, NA, NB)
XS = np.arange(400.0, 700.0 + 1e-9, 0.1)
R0 = stack(LAY, NS, XS, L0)[0]
R45 = unpolarized(LAY, NS, XS, L0, th0=45.0)[0]


def peak(xs, rs):
    i = int(np.argmax(rs))
    half = xs[rs >= rs[i] / 2]
    return float(xs[i]), float(rs[i]), float(half[0]), float(half[-1])


P0 = peak(XS, R0)
P45 = peak(XS, R45)
assert abs(P0[0] - 530.0) < 0.05 and round(P0[1], 2) == 0.81 and round(P0[3] - P0[2]) == 70
assert round(P45[0]) == 475 and round(P45[1], 2) == 0.76
assert round(L0 / (4 * NA), 1) == 77.9 and round(L0 / (4 * NB), 1) == 88.3

ALT = ("Two panels. (a) A sketch of a cut through the outer shell of a beetle: twenty thin curved layers, darker and "
       "lighter in turn, of the indices 1.7 and 1.5, lie on the dark body below, with air above. White light comes "
       "in from the upper left and green light goes back up to the upper right. (b) The reflectance, from 0 to 1, "
       "against the wavelength from 400 to 700 nanometres. Along the normal, a solid curve, it rises to one peak "
       "of 0.81 at 530 nanometres, 70 nanometres wide at half height, with low side lobes on either side. At 45 "
       "degrees, a dashed curve, the peak moves to 475 nanometres and falls to 0.76.")

RC = 5.0                                     # the radius of the outer face of the shell in (a)
DA = 0.05                                    # the drawn thickness of a layer of 1.7
DB = DA * (L0 / (4 * NB)) / (L0 / (4 * NA))  # and of 1.5
A0, A1 = 74.0, 106.0                         # the arc of the cut, in degrees about (0, -RC)


def band(c, r0, r1, fill):
    a = np.radians(np.linspace(A0, A1, 61))
    outer = [(r0 * math.cos(t), r0 * math.sin(t) - RC) for t in a]
    inner = [(r1 * math.cos(t), r1 * math.sin(t) - RC) for t in a[::-1]]
    c.path(outer + inner, color=None, fill=fill, closed=True)


def at(r, deg):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t) - RC])


@figure("e3-09-beetle", size=(W(1.0), 2.3), panels=2, ratios=(1.0, 1.3), share=False, alt=ALT)
def beetle(a, b):
    # ------------------------------------------------------------------------------------- (a) the shell
    r = RC
    radii = [r]
    for n, _ in LAY:
        r -= DA if n == NA else DB
        radii.append(r)
    rb = r - 0.55
    band(a, r, rb, "ink!70")
    for k, (n, _) in enumerate(LAY):
        band(a, radii[k], radii[k + 1], "muted!65" if n == NA else "muted!15")
    a.arc((0, -RC), RC, A0, A1, color="ink", width=style.CTRL)
    a.arc((0, -RC), radii[-1], A0, A1, color="ink", width=style.CONSTR)
    a.text(at(0.5 * (r + rb), 90.0), "body", pos="center", color="white")
    a.text(at(RC, 102.0) + (0.0, 0.12), "air", pos="above left", gap=2)
    # two leaders to the outer pair of layers
    for k, txt, dy in ((0, r"n = 1.7", 0.32), (1, r"n = 1.5", -0.05)):
        p = at(0.5 * (radii[k] + radii[k + 1]), A0 + 3.0)
        q = np.array([p[0] + 0.35, at(RC, A0)[1] + dy])
        a.segment(p, q, color="muted", width=style.CONSTR)
        a.label(q, txt, pos="right", gap=2)
    # the light in and out
    top = at(RC, 90.0)
    a.arrow(top + (-0.85, 0.85), top, color="ink", width=style.VECTOR)
    a.arrow(top, top + (0.85, 0.85), color="accent", width=style.CURVE)
    a.text(top + (-0.85, 0.85), "white light", pos="above", gap=2)
    a.text(top + (0.85, 0.85), "green light", pos="above", gap=2)
    a.caption = "the shell"
    # ------------------------------------------------------------------------------------- (b) the reflectance
    f = ph.Frame(b, (400, 700), (0, 1), box=(0, 0, 3.0, 2.0))
    f.axes(r"\lambda", "R", r"\mathrm{nm}", "", xticks=[400, 475, 530, 600, 700], yticks=[0, 0.5, 1],
           grid=False, over=0.15)
    f.curve((XS, R0), color="accent", width=style.CURVE)
    f.curve((XS, R45), color="ink", width=style.VECTOR, dash="dashed")
    h = P0[1] / 2
    b.segment(f(P0[2], h), f(P0[3], h), color="muted", width=style.CONSTR, arrow="<->")
    b.label(f(P0[3], h), r"70\ \mathrm{nm}", pos="right", gap=3)
    b.label(f(P0[0], P0[1]), "0.81", pos="above right", gap=2)
    b.label(f(P45[0], P45[1]), "0.76", pos="above left", gap=2)
    b.label(f(560, 0.68), r"0^\circ", pos="right", gap=2, color="accent")
    b.label(f(448, 0.62), r"45^\circ", pos="left", gap=2)
    b.caption = "the reflectance"
