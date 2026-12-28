"""E3, Chapter 11, fig:fop-abbe. Abbe's view of a dry objective, NA = 0.65, in green light of 550 nm, computed.

Three panels, one per column. Top of each, not to scale: the grating, a short horizontal line with marks, at the
bottom; the cone that the objective takes in, two lines at the half-angle alpha = asin(0.65) = 40.5 degrees from the
vertical axis with a light shading between them; and the orders, at their true angles from the vertical, sin(theta)
= sin(theta_0) + m LAM/d, as rays from the grating of one length with the name m = ... at the tip. An order inside
the cone (|sin theta| <= NA) is an accent arrow; an order outside it is a grey dashed line. An order with |sin theta|
> 1 does not exist and is not drawn. The light comes in from below as an accent arrow, along theta_0.
(a) Axial light (sin theta_0 = 0), d = 1.0 um: the orders 0 and +-1 at sin theta = 0, +-0.55, inside (the orders
    +-2 would have sin theta = +-1.10, so they do not exist).
(b) Axial light, d = 0.70 um: the orders +-1 at sin theta = +-0.786, outside the cone; only order 0 enters.
(c) Oblique light at sin theta_0 = -0.60, d = 0.70 um: order 0 leaves at -0.60 (inside), order 1 at +0.186
    (inside), order 2 at +0.971 (outside, a dark order of equal bars, drawn as missed), order -1 at -1.386 (does not
    exist, not drawn).
Bottom of each: the image, the irradiance |sum of c_m exp(-i 2 pi m x/d)|^2 over the orders that enter (bar_image
of _e3_11b, the coherent sum, equal bars open for |x'| < d/4, c_0 = 1/2 and c_1 = 1/pi), across three periods,
x/d from -1.5 to 1.5, in units of the irradiance with no grating, from 0 to 1.4: (a) bars between 0 and
(1/2 + 2/pi)^2 = 1.29; (b) the plain level 1/4; (c) bars between (1/2 - 1/pi)^2 = 0.033 and (1/2 + 1/pi)^2 = 0.67.
Asserted: LAM/NA = 846 nm and LAM/(2 NA) = 423 nm (the text), sin theta = 0.55 and 0.786 for the first orders, and
0.186 for order 1 in oblique light.
"""

import math

import numpy as np

from _e3_11b import W, bar_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, NA = 0.55, 0.65               # um
ALPHA = math.asin(NA)
assert round(LAM / NA * 1e3) == 846 and round(LAM / (2 * NA) * 1e3) == 423
assert round(math.degrees(ALPHA), 1) == 40.5
CASES = [(0.0, 1.0), (0.0, 0.70), (-0.60, 0.70)]      # (sin theta_0, d in um)
assert round(LAM / 1.0, 2) == 0.55 and round(LAM / 0.70, 3) == 0.786 and round(-0.60 + LAM / 0.70, 3) == 0.186
RC, RO, RIN = 1.25, 1.7, 1.05      # the cone, the orders, the incoming light (units of the drawing)
BOX = (-1.5, -2.85, 1.5, -1.55)    # the frame of the image (x0, y0, x1, y1)


def orders(s0, d):
    """The orders that exist, as (m, sin theta, inside the cone), and the orders that enter."""
    out = []
    for m in range(-4, 5):
        s = s0 + m * LAM / d
        if abs(s) <= 1:
            out.append((m, s, abs(s) <= NA + 1e-12))
    return out, [m for m, _, ins in out if ins]


assert [m for m, _, _ in orders(0.0, 1.0)[0]] == [-1, 0, 1] and orders(0.0, 1.0)[1] == [-1, 0, 1]
assert orders(0.0, 0.70)[1] == [0] and orders(-0.60, 0.70)[1] == [0, 1]
assert [m for m, _, _ in orders(-0.60, 0.70)[0]] == [0, 1, 2]

ALT = ("Three panels, one per column, for a dry objective of numerical aperture 0.65 in green light of 550 "
       "nanometres. The top of each shows a grating at the bottom, the cone that the objective takes in, opening "
       "upward at 40.5 degrees on each side of the axis and lightly shaded, and the orders of the grating as rays "
       "from it, each named by its m: the rays inside the cone are red arrows, those outside it grey dashed lines. "
       "The bottom of each shows the image, the irradiance across three periods. (a) Light along the axis, period "
       "1.0 micrometres: the orders 0, 1 and minus 1 all lie inside the cone, and the image shows bars. (b) Light "
       "along the axis, period 0.70 micrometres: the orders 1 and minus 1 lie outside the cone, only order 0 "
       "enters, and the image is a plain level line. (c) Oblique light, coming in from the lower right so that "
       "order 0 leaves near the left edge of the cone, period 0.70 micrometres: the orders 0 and 1 enter, order 2 "
       "lies outside, and the image shows bars again.")


def panel(c, s0, d):
    out, enter = orders(s0, d)
    # the cone of the objective
    a = np.linspace(-ALPHA, ALPHA, 41)
    c.region([(0.0, 0.0)] + [(RC * math.sin(t), RC * math.cos(t)) for t in a], color="muted", k=0.85)
    for sg in (-1, 1):
        c.segment((0, 0), (sg * RC * math.sin(ALPHA), RC * math.cos(ALPHA)), color="ink", width=style.CTRL)
    # the grating
    c.segment((-0.6, 0), (0.6, 0), color="ink", width=style.CTRL)
    for x in np.linspace(-0.5, 0.5, 6):
        c.segment((x, 0), (x - 0.07, -0.09), color="ink", width=style.CONSTR)
    # the incoming light, along theta_0
    t0 = math.asin(s0)
    u = np.array([math.sin(t0), math.cos(t0)])
    c.arrow(-RIN * u, -0.14 * u, color="accent", width=style.CURVE)
    # the orders
    for m, s, inside in out:
        v = np.array([s, math.sqrt(1 - s * s)])
        tip = RO * v
        if inside:
            c.arrow((0, 0), tip, color="accent", width=style.CURVE)
        else:
            c.path([(0, 0), tip], color="muted", width=style.CURVE, dash="dashed")
        c.label(tip, f"m = {m}", pos=math.degrees(math.atan2(v[1], v[0])), gap=1.5)
    # the image
    f = ph.Frame(c, (-1.5, 1.5), (0, 1.4), box=BOX)
    f.axes("x/d", "I", xticks=[-1, 0, 1], yticks=[0, 1], grid=False, over=(0.2, 0.15))
    xs = np.linspace(-1.5, 1.5, 601)
    f.curve((xs, bar_image(xs, enter)), color="accent", width=style.CURVE)
    return enter


@figure("e3-11-abbe", size=(W(1.0), 2.45), panels=3, share=True, alt=ALT)
def abbe(a, b, c):
    caps = [r"axial, $d = 1.0\ \text{µm}$", r"axial, $d = 0.70\ \text{µm}$", r"oblique, $d = 0.70\ \text{µm}$"]
    for cv, (s0, d), cap in zip((a, b, c), CASES, caps, strict=True):
        panel(cv, s0, d)
        cv.caption = cap
