"""E3, Chapter 9, the opening figure (fig:fpi-opening). Two uses of many beams.

(a) The transmission I_t/I_0 of the interference filter of the chapter against the wavelength from 400 to 700 nm,
along the normal: air | (HL)^5 H | LL | H (LH)^5 | glass, 23 lossless layers of titanium dioxide (n_H = 2.35) and
silica (n_L = 1.46), each H and L a quarter wave thick at 532 nm, on glass of n_s = 1.52, computed by the transfer
matrix of _e3_09 (stack, the model of the writer's calc2.py). The stop band of the two mirrors runs from about 445
to about 655 nm, with T below 0.06 from 450 to 650 nm away from the pass band (asserted), and the colours outside it
pass again. In the middle the filter passes a band at 532 nm with the peak T = 0.957 and the full width at half
height 0.7355 nm, 0.74 nm (asserted in _e3_09). An inset draws the band 25 times wider, from 530.5 to 534.5 nm,
with its width marked at half height.

(b) One arm of LIGO seen from the side, not to scale: two mirrors 4 km apart. The light enters through the first
mirror, goes back and forth between the two (drawn as a zigzag, each pass a little lower, to keep the passes apart;
the real beam runs along one line) and leaves at last back through the first mirror.
"""

import math

import numpy as np

from _e3_07 import W, ray
from _e3_09 import FILTER_FWHM, FILTER_PEAK, LAM0, filter_T
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAMS = np.concatenate([np.linspace(400.0, 529.0, 1291), np.linspace(529.0, 535.0, 3001)[1:],
                       np.linspace(535.0, 700.0, 1651)[1:]])
TS = filter_T(LAMS)
_stop = (np.abs(LAMS - LAM0) > 5) & (LAMS > 450) & (LAMS < 650)
assert float(TS[_stop].max()) < 0.06 and round(FILTER_PEAK, 3) == 0.957 and round(FILTER_FWHM, 2) == 0.74

BOX = (0.0, 0.0, 6.0, 1.4)              # the main plot in the units of the drawing
IX0, IX1 = 530.5, 534.5                 # the range of the inset (nm)
IBOX = (3.0, 0.5, 5.0, 1.35)            # the inset, over the right part of the stop band

# (b) the arm
LA = 5.2                                # the drawn length of the arm
MT, MH = 0.12, 0.62                     # the thickness and the height of a drawn mirror
NPASS = 7                               # passes between the mirrors
Y0, DY = 0.24, 0.08                     # the height of the first pass and the step down per pass

ALT = ("Two panels. (a) A graph of the transmission of an interference filter, from 0 to 1, against the wavelength "
       "from 400 to 700 nanometres. Below about 445 nanometres and above about 655 nanometres the curve swings up "
       "and down near 1. Between them it lies close to 0, the colours that the filter reflects, except for one "
       "narrow spike at 532 nanometres that reaches 0.96. An inset enlarges the spike: a smooth peak whose width "
       "at half height is marked, 0.74 nanometres. (b) A sketch, not to scale, of one arm of LIGO: two mirrors "
       "4 kilometres apart. Light enters through the left mirror, runs back and forth between the two mirrors as a "
       "zigzag, and at last leaves back through the left mirror.")


def mirror(c, x, face):
    """A mirror of the arm: a block of glass with its coated face at x, on the side `face` (+1 right, -1 left)."""
    x0, x1 = (x - MT, x) if face > 0 else (x, x + MT)
    c.path([(x0, -MH / 2), (x1, -MH / 2), (x1, MH / 2), (x0, MH / 2)], color="ink", width=style.CTRL,
           fill="muted!30", closed=True)
    c.segment((x, -MH / 2), (x, MH / 2), color="ink", width=2.0)


@figure("e3-09-opening", size=(W(1.0), 3.3), panels=2, cols=1, share=False, alt=ALT)
def opening(a, b):
    # ------------------------------------------------------------------------------------- (a) the filter
    f = ph.Frame(a, (400, 700), (0, 1), box=BOX)
    f.axes(r"\lambda", r"I_\mathrm{t}/I_0", r"nm", xticks=[400, 450, 500, 550, 600, 650, 700],
           yticks=[0, 0.5, 1], grid=False)
    f.curve((LAMS, TS), color="accent", width=style.VECTOR)
    a.text(f(490, 0.13), "reflected", pos="center", color="muted")
    a.text(f(612, 0.13), "reflected", pos="center", color="muted")
    # the inset
    g = ph.Frame(a, (IX0, IX1), (0, 1), box=IBOX)
    x0, y0, x1, y1 = IBOX
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=style.CONSTR, closed=True,
           fill="white")
    xi = np.linspace(IX0, IX1, 801)
    g.curve((xi, filter_T(xi)), color="accent", width=style.CURVE)
    hh = FILTER_PEAK / 2
    left = LAM0 - FILTER_FWHM / 2
    right = LAM0 + FILTER_FWHM / 2
    a.path([g(left, hh), g(right, hh)], color="ink", width=style.CTRL, arrow="<->")
    a.label(g(right, hh) + (0.04, 0.0), r"0.74\ \mathrm{nm}", pos="right", gap=2)
    a.segment(f(LAM0, FILTER_PEAK) + (0.03, -0.02), (x0, y1 - 0.12), color="muted", width=style.CONSTR,
              dash="dotted")
    a.caption = "an interference filter for 532 nm"
    # ------------------------------------------------------------------------------------- (b) the arm of LIGO
    mirror(b, 0.0, 1)
    mirror(b, LA, -1)
    ys = [Y0 - k * DY for k in range(NPASS + 1)]
    ray(b, (-1.0, ys[0]), (0.0, ys[0]), at=0.6, width=style.VECTOR)
    for k in range(NPASS):
        xa, xb = (0.0, LA) if k % 2 == 0 else (LA, 0.0)
        ray(b, (xa, ys[k]), (xb, ys[k + 1]), at=0.5, width=style.VECTOR)
    ray(b, (0.0, ys[NPASS]), (-1.0, ys[NPASS]), at=0.6, width=style.VECTOR)
    b.text((-1.0, ys[0]), "in", pos="left", gap=3)
    b.text((-1.0, ys[NPASS]), "out", pos="left", gap=3)
    ph.dimension(b, (LA, -MH / 2 - 0.1), (0.0, -MH / 2 - 0.1), r"4\ \mathrm{km}", offset=0)
    b.text((0.0, MH / 2), "mirror", pos="above", gap=3)
    b.text((LA, MH / 2), "mirror", pos="above", gap=3)
    b.text((LA / 2, MH / 2 + 0.05), "not to scale", pos="above", color="muted", gap=2)
    b.caption = "one arm of LIGO"
