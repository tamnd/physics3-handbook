"""E3, Chapter 9, fig:fpi-cavity-modes. The longitudinal modes of a laser cavity (eq:fpi-modes, ex:fpi-hene-modes).

(a) Two flat mirrors a distance L apart, with three standing waves stacked in rows: 4, 5 and 6 half wavelengths
    between the mirrors (small m, so the loops show), labelled m, m + 1 and m + 2. Each wave is drawn as sin and
    -sin, so the loops show, with a node at each mirror.
(b) The gain curve of neon against nu - nu_0 (GHz), a Gaussian of peak 1 and full width 1.5 GHz at half height
    (gain of _e3_09; the axis is named gain), and the loss, dashed at 0.5. The modes of a cavity L = 0.300 m long, spaced by
    c / (2 L) = 2.998e8 / 0.600 = 499.7 MHz (500 MHz in the text, asserted), at whole multiples of the spacing,
    one at the centre of the line (as the moving figure fpi-cavity at its start values). The three modes where the
    gain is above the loss (asserted: exactly three in the plot) are drawn in the accent colour up to the gain curve,
    with a dot; the others short and thin. The spacing is marked above the curve.
"""

import math

import numpy as np

from _e3_07 import W
from _e3_09 import C, gain, mirror
from phb.figlib import figure, style
from phb.figlib import physics as ph

L_CAV = 0.300
FS = C / (2 * L_CAV) / 1e9                   # GHz
assert round(FS * 1000) == 500 and round(FS * 1000, 1) == 499.7
LOSS = 0.5
XR = 1.6
MODES = [k * FS for k in range(-5, 6) if abs(k * FS) <= XR]
RUN = [x for x in MODES if gain(x) > LOSS]
assert len(MODES) == 7 and len(RUN) == 3

# (a)
LD = 2.4                                     # the drawn distance between the mirrors
ROWS = [(4, "m", 1.0), (5, "m + 1", 0.4), (6, "m + 2", -0.2)]
AMP = 0.17

ALT = ("Two panels. (a) Two mirrors a distance L apart, with three standing waves between them, one above another: "
       "4, 5 and 6 half wavelengths long, labelled m, m + 1 and m + 2. Each wave has a node at each mirror. "
       "(b) A graph against the frequency offset from the centre of the line, from minus 1.6 to 1.6 gigahertz. A "
       "bell shaped gain curve reaches 1 at the centre and is 1.5 gigahertz wide at half height; a dashed line at "
       "0.5 is the loss. Seven modes stand as vertical lines 500 megahertz apart, from minus 1.5 to 1.5 "
       "gigahertz. The three in the middle, at minus 0.5, 0 and 0.5 gigahertz, where the gain is above the loss, "
       "reach up to the curve and run; the other four are short.")


@figure("e3-09-cavity-modes", size=(W(1.0), 2.0), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def cavity_modes(a, b):
    # ------------------------------------------------------------------------------------- (a) standing waves
    top, bot = ROWS[0][2] + 0.35, ROWS[-1][2] - 0.35
    mh, y0 = top - bot, (top + bot) / 2
    mirror(a, 0.0, 1, mt=0.12, mh=mh, y0=y0)
    mirror(a, LD, -1, mt=0.12, mh=mh, y0=y0)
    xs = np.linspace(0.0, LD, 241)
    for k, lab, y in ROWS:
        s = AMP * np.sin(k * math.pi * xs / LD)
        a.path(np.stack([xs, y + s], axis=1), color="accent", width=style.VECTOR)
        a.path(np.stack([xs, y - s], axis=1), color="accent!45", width=style.CTRL)
        a.label((LD + 0.12, y), lab, pos="right", gap=3)
    ph.dimension(a, (LD, bot - 0.12), (0.0, bot - 0.12), "L")
    a.caption = "standing waves"
    # ------------------------------------------------------------------------------------- (b) gain and modes
    f = ph.Frame(b, (-XR, XR), (0, 1.15), box=(0.0, 0.0, 3.4, 1.55))
    f.axes(r"\nu - \nu_0", "", "GHz", xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=[0, 0.5, 1], grid=False)
    b.text(f(-XR, 1.15) + (0.0, 0.25), "gain", pos="right", gap=4)
    xg = np.linspace(-XR, XR, 401)
    f.curve((xg, gain(xg)), color="ink", width=style.VECTOR)
    b.segment(f(-XR, LOSS), f(XR, LOSS), color="muted", width=style.CTRL, dash="dashed")
    b.text(f(XR, LOSS), "loss", pos="right", gap=3)
    for x in MODES:
        if x in RUN:
            b.segment(f(x, 0), f(x, float(gain(x))), color="accent", width=style.CURVE)
            b.point(f(x, float(gain(x))), r=1.6, color="accent")
        else:
            b.segment(f(x, 0), f(x, 0.25), color="ink", width=style.CTRL)
    yd = 1.1
    b.path([f(0, yd), f(FS, yd)], color="ink", width=style.CTRL, arrow="<->")
    b.label(f(FS, yd) + (0.04, 0.0), r"500\ \mathrm{MHz}", pos="right", gap=2)
    b.caption = "modes under the gain curve"
