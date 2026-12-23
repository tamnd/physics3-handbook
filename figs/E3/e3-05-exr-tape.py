"""E3, Chapter 5, fig:pol-exr-tape (an exercise, exr:pol-tape-stair). A glass slide with a stair of clear tape between
crossed polarizers, seen from the side and not to scale, x to the right in the page and y out of it. White light
comes from below (four arrows) and passes the lower polarizer, axis along x (short lines along x in the layer), the
slide with the stair, and the upper polarizer, axis along y (marks of a direction out of the page), crossed with the
lower one, on its way to the eye. The steps have 1, 2, 3 and 4 layers of tape (asserted), each layer one strip that
runs from its step to the end of the slide, all with the tape along the same direction, at 45 degrees to the axes of
the polarizers (in the plane of the slide, so it is named and not drawn). The numbers of the steps stand over them.
"""

from _e3_05 import W, out_of_page
from phb.figlib import figure, style

X0, X1 = 0.0, 3.8
POL_LO = (0.0, 0.18)
SLIDE = (0.72, 0.84)
POL_UP = (1.62, 1.8)
T = 0.065                                   # the drawn thickness of one layer of tape
S0, SW = 0.2, 0.85                          # the left end of the stair and the width of a step
STEPS = [1, 2, 3, 4]
CENTRES = [S0 + SW * (k - 0.5) for k in STEPS]
LINE = 0.115
assert S0 + SW * 4 < X1 and SLIDE[1] + T * 4 + 0.35 < POL_UP[0]

ALT = ("A side view, not to scale. White light comes up from below as four arrows. It passes a lower polarizer with "
       "its axis along x, drawn with short horizontal lines, then a glass slide with a stair of clear tape on it: "
       "from left to right the steps have 1, 2, 3 and 4 layers, all with the tape along the same direction, at 45 "
       "degrees to the axes of the polarizers. Above the slide is an upper polarizer with its axis along y, out of "
       "the page, crossed with the lower one. Four arrows go on up from it to the eye.")


def _band(c, lo, hi, fill, x0=X0, x1=X1):
    c.polygon([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], fill=fill, color="ink", width=style.CTRL)


def _name(c, y, first, second=None):
    if second is None:
        c.text((X1 + 0.12, y), first, pos="right", gap=0.0)
    else:
        c.text((X1 + 0.12, y + LINE), first, pos="right", gap=0.0)
        c.text((X1 + 0.12, y - LINE), second, pos="right", gap=0.0)


@figure("e3-05-exr-tape", size=(W(0.9), 2.4), alt=ALT)
def exr_tape(c):
    # the white light from below
    for x in CENTRES:
        c.arrow((x, -0.62), (x, POL_LO[0] - 0.06), color="muted", width=style.VECTOR)
    c.text((0.5 * (X0 + X1), -0.62), "white light", pos="below", gap=2.5)
    # the lower polarizer, axis along x
    _band(c, *POL_LO, fill="muted!12")
    ym = 0.5 * sum(POL_LO)
    for k in range(12):
        x = X0 + 0.16 + k * 0.31
        c.segment((x, ym), (x + 0.15, ym), color="ink", width=style.CTRL)
    # the slide and the stair: layer j runs from step j to the end of the stair
    _band(c, *SLIDE, fill="muted!8")
    x_end = S0 + SW * len(STEPS)
    for j in STEPS:
        lo = SLIDE[1] + (j - 1) * T
        _band(c, lo, lo + T, "accent!14", x0=S0 + SW * (j - 1), x1=x_end)
    layers = [sum(1 for j in STEPS if j <= k) for k in STEPS]
    assert layers == [1, 2, 3, 4]
    for k, x in zip(STEPS, CENTRES, strict=True):
        c.label((x, SLIDE[1] + k * T), f"{k}", pos="above", gap=3.0)
    # the upper polarizer, axis along y, out of the page
    _band(c, *POL_UP, fill="muted!12")
    yu = 0.5 * sum(POL_UP)
    for k in range(7):
        out_of_page(c, (X0 + 0.3 + k * 0.53, yu), r=0.055)
    # on to the eye
    for x in CENTRES:
        c.arrow((x, POL_UP[1] + 0.06), (x, POL_UP[1] + 0.55), color="muted", width=style.VECTOR)
    c.text((0.5 * (X0 + X1), POL_UP[1] + 0.55), "to the eye", pos="above", gap=2.5)
    # the names
    _name(c, yu, "upper polarizer,", r"axis along $y$")
    _name(c, SLIDE[1] + 2 * T + 0.14, "tape at $45^\\circ$", "to the axes")
    _name(c, 0.5 * sum(SLIDE) - 0.1, "glass slide")
    _name(c, ym, "lower polarizer,", r"axis along $x$")
