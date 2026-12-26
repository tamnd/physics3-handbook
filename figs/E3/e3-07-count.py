"""E3, Chapter 7, fig:ifr-count. The count of fringes, for light of 632.8 nm and two equal beams,
I / I_max = cos^2(2 pi d cos(theta) / lambda) (eq:ifr-michelson-path, eq:ifr-two-beam).

The starting distance is d0 = 158 x 316.4 nm = 49.991 um, so that 2 d0 / lambda = 158 and the centre is bright at
x = 0; the field of view is theta <= 0.30 rad. The moving figure ifr-michelson uses the same d0 and field.

(a) The rings for the moves x = 0, lambda/8, lambda/4 and 3 lambda/8 of M2 (d = d0 + x): the bright centre opens out
into a new ring and the centre turns dark (I/I_max at the centre: 1, 1/2, 0, 1/2).
(b) The irradiance at the centre, I / I_max = cos^2(2 pi x / lambda), against x from 0 to 2 um; its peaks are
lambda/2 = 316.4 nm apart (asserted). The four moves of (a) are marked as dots.
"""

import math

import numpy as np

from _e3_07 import LAM_HENE, W, grey
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM = LAM_HENE              # nm
HALF = LAM / 2
D0 = 158 * 316.4            # nm
TMAX = 0.30                 # rad
MOVES = [(0.0, "x = 0"), (LAM / 8, r"x = \lambda/8"), (LAM / 4, r"x = \lambda/4"), (3 * LAM / 8, r"x = 3\lambda/8")]
assert round(HALF, 1) == 316.4 and round(D0 / 1000, 3) == 49.991 and abs(2 * D0 / LAM - 158) < 1e-9


def irr(theta, d):
    return np.cos(2 * math.pi * d * np.cos(theta) / LAM) ** 2


def centre(x):
    return np.cos(2 * math.pi * x / LAM) ** 2


assert all(abs(float(irr(0.0, D0 + x)) - float(centre(x))) < 1e-9 for x, _ in MOVES)
assert [round(float(centre(x)), 6) for x, _ in MOVES] == [1.0, 0.5, 0.0, 0.5]

ALT = ("Two panels, for light of 632.8 nanometres. (a) Four small pictures of the rings, for moves of the mirror M2 of "
       "0, an eighth, a quarter and three eighths of a wavelength. The bright centre spreads out into a new ring, and "
       "at a quarter wavelength the centre is dark. (b) The irradiance at the centre, from 0 to 1, against the move x "
       "from 0 to 2 micrometres. It is a row of equal peaks, each 316.4 nanometres from the next. Dots mark the four "
       "moves of (a).")

R = 1.0                     # the drawn radius of a picture
GAP = 0.55                  # between the pictures


def rings(c, x0, d):
    """The rings in a disc of radius R about (x0, 0): discs painted from the outside in, 24 to an order."""
    k0, k1 = 2 * d / LAM, 2 * d * math.cos(TMAX) / LAM
    ks = np.append(np.arange(k1, k0, 1.0 / 24), k0)
    for i in range(len(ks) - 1):
        r = math.acos(min(1.0, ks[i] * LAM / (2 * d))) / TMAX * R
        v = float(irr(math.acos(min(1.0, 0.5 * (ks[i] + ks[i + 1]) * LAM / (2 * d))), d))
        c.circle((x0, 0), r, color=None, fill=grey(v))
    c.circle((x0, 0), R, color="ink", width=style.CONSTR)


@figure("e3-07-count", size=(W(1.0), 3.3), panels=2, cols=1, share=False, alt=ALT)
def count(a, b):
    # ------------------------------------------------------------------------------------- (a) four pictures
    for i, (x, lab) in enumerate(MOVES):
        x0 = i * (2 * R + GAP)
        rings(a, x0, D0 + x)
        a.label((x0, -R), lab, pos="below", gap=4)
    a.caption = r"the rings as $M_2$ moves"
    # ------------------------------------------------------------------------------------- (b) the centre
    f = ph.Frame(b, (0, 2.0), (0, 1), box=(0, 0, 6.4, 1.6))
    f.axes(r"x\;(\mu\mathrm{m})", r"I/I_\mathrm{max}", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 0.5, 1], grid=False)
    xs = np.linspace(0, 2.0, 1201)
    f.curve((xs, centre(xs * 1000)), color="accent", width=style.CURVE)
    for x, _ in MOVES:
        f.point(x / 1000, float(centre(x)), color="ink", r=1.8)
    p, q = 2 * HALF / 1000, 3 * HALF / 1000
    for t in (p, q):
        b.segment(f(t, 1.0), f(t, 1.18), color="muted", width=style.CONSTR)
    ph.dimension(b, f(p, 1.14), f(q, 1.14), None)
    b.label(f(q, 1.14), r"\lambda/2 = 316.4\ \mathrm{nm}", pos="right", gap=4)
    b.caption = "the irradiance at the centre"
