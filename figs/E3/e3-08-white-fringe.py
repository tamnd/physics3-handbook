"""E3, Chapter 8, fig:coh-white-fringe. The white-light fringe in a Michelson, against the path difference x from
-6 to 6 um (the same x in both panels).

(a) The fringes of three colours, I / I_max = (1 + cos(2 pi x / lambda)) / 2 for lambda = 450 nm (blue, series1,
dashed), 550 nm (green, series3, solid) and 650 nm (red, series5, dotted). All three are 1 at x = 0 and agree
nowhere else: for 0.1 um < |x| < 6 um the smallest of the three stays below 0.86 (asserted; it comes closest at
x = +-2.68 um). At x = 1.1 um, for example, the 550 nm fringe is bright again (two fringes) while the 450 and 650 nm
ones are at 0.03 and 0.32 (asserted).

(b) White light with equal power from 400 to 700 nm in steps of 1 nm: each wavelength adds its own fringes,
(1 + cos(2 pi x / lambda)) / 2, and the strip shows the colour of the sum as the eye sees it, by the CIE 1931
matching functions (cie of _e3_07, the fit of Wyman, Sloan and Shirley) and sRGB (XYZ_TO_RGB and the gamma of
_encode), as e3-07-white-fringes.py does. Each channel is divided by its value for the source itself (x = 0), so the
centre is white (#FFFFFF, asserted). On each side come a dark band and a few coloured fringes (the linear channels
spread by more than 0.5 at x = 1 um, asserted); past about 3.7 um they spread by less than 0.1, and beyond 4.5 um by
less than 0.08 (asserted): an even grey, the colour of half the source (each channel 1/2, gamma encoded: #BCBCBC).
The strip is 960 slices.
"""

import math

import numpy as np

from _e3_07 import XYZ_TO_RGB, W, _encode, cie, hexcol
from phb.figlib import figure, style
from phb.figlib import physics as ph

XM = 6.0                    # um
NSL = 960
H = 0.6                     # the drawn height of the strip
COLOURS = [(450.0, "series1", "dashed"), (550.0, "series3", "solid"), (650.0, "series5", "dotted")]

LAMS1 = np.arange(400.0, 701.0, 1.0)
CMF1 = cie(LAMS1)
REF = XYZ_TO_RGB @ CMF1.sum(axis=0)              # linear sRGB of the source, x = 0
assert np.all(REF > 0)


def fringe(x, lam):
    """(1 + cos(2 pi x / lambda)) / 2, x in um and lambda in nm."""
    return 0.5 * (1 + np.cos(2 * math.pi * np.asarray(x, float) * 1000 / lam))


def white_lin(x):
    return (XYZ_TO_RGB @ (CMF1 * fringe(x, LAMS1)[:, None]).sum(axis=0)) / REF


def white(x):
    return hexcol(tuple(_encode(v) for v in white_lin(x)))


def spread(x):
    v = np.clip(white_lin(x), 0, 1)
    return float(v.max() - v.min())


assert white(0.0) == "#FFFFFF" and hexcol((_encode(0.5),) * 3) == "#BCBCBC"
assert round(float(fringe(1.1, 550.0)), 9) == 1.0
assert [round(float(fringe(1.1, lam)), 2) for lam in (450.0, 650.0)] == [0.03, 0.32]
_xs = np.linspace(-XM, XM, 24001)
_low = np.min([fringe(_xs, lam) for lam, _, _ in COLOURS], axis=0)
assert np.all(_low[np.abs(_xs) > 0.1] < 0.86)
assert spread(1.0) > 0.5
assert max(spread(x) for x in np.linspace(3.7, XM, 231)[1:]) < 0.1
assert max(spread(x) for x in np.linspace(4.5, XM, 151)) < 0.08

ALT = ("Two panels against the path difference, from minus 6 to 6 micrometres. (a) Three cosine fringe patterns, "
       "for blue light of 450 nanometres, green of 550 and red of 650, each between 0 and 1. All three peak together "
       "at 0; elsewhere their peaks fall at different places. (b) A strip of colour, the sum over the visible band "
       "as the eye sees it: a white fringe at the centre, then dark bands and a few fringes with coloured edges on "
       "each side, fading into an even grey beyond about 4 micrometres.")

BOX = 5.4


@figure("e3-08-white-fringe", size=(W(1.0), 2.9), panels=2, cols=1, share=True, alt=ALT)
def white_fringe(a, b):
    # ------------------------------------------------------------------------------------- (a) three colours
    f = ph.Frame(a, (-XM, XM), (0, 1), box=(0, 0, BOX, 1.3))
    f.axes(r"x\;(\mu\mathrm{m})", r"I/I_\mathrm{max}", xticks=list(range(-6, 7)), yticks=[0, 0.5, 1], grid=False,
           xticklabels=[str(t) if t % 2 == 0 else "" for t in range(-6, 7)])
    xs = np.linspace(-XM, XM, 3601)
    for lam, col, dash in COLOURS:
        f.curve((xs, fringe(xs, lam)), color=col, width=style.VECTOR, dash=dash)
    for i, (lam, col, dash) in enumerate(COLOURS):
        y = 1.3 - 0.3 * i
        a.segment((BOX + 0.5, y), (BOX + 0.85, y), color=col, width=style.CURVE, dash=dash)
        a.label((BOX + 0.85, y), rf"{lam:.0f}\ \mathrm{{nm}}", pos="right", gap=3)
    a.caption = "three colours"
    # ------------------------------------------------------------------------------------- (b) white light
    g = ph.Frame(b, (-XM, XM), (0, 1), box=(0, 0, BOX, H))
    edges = np.linspace(-XM, XM, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        x0, x1 = g(e0, 0)[0], g(min(XM, e1 + 0.008), 0)[0]
        b.path([(x0, 0), (x1, 0), (x1, H), (x0, H)], color=None, fill=white(0.5 * (e0 + e1)), closed=True)
    b.path([g(-XM, 0), g(XM, 0), g(XM, 1), g(-XM, 1)], color="ink", width=style.CONSTR, closed=True)
    b.path([g(-XM, 0), g(XM, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(-6, 7):
        b.tick(g(t, 0), (0, 1))
        if t % 2 == 0:
            b.label(g(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    b.label(g(XM, 0) + (0.25, 0), r"x\;(\mu\mathrm{m})", pos="right", gap=3)
    b.caption = "white light, 400 to 700 nm"
