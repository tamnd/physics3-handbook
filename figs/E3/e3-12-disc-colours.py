"""E3, Chapter 12, fig:grt-disc-colours. The wavelength that reaches the eye from a disc under a lamp, computed.

The lamp stands straight above the disc (theta_i = 0) and the eye looks at the angle theta from its normal, so by
eq:grt-equation it sees the wavelength lambda = d sin(theta) / m in each order m. Each panel plots lambda (nm) from
380 to 750 against theta (degrees) from 0 to 90, each order as far as it stays inside that range.
(a) A CD, d = 1600 nm, the orders m = 1, 2, 3. With the visible range of the text, 400 to 700 nm, the first order runs
    from 14.48 to 25.94 degrees, the second from 30.00 to 61.04 degrees, and the third starts at 48.59 degrees and
    reaches d/3 = 533 nm at 90 degrees (all asserted). The band from 48.59 to 61.04 degrees, where the second and the
    third orders both send visible light, is shaded.
(b) A DVD, d = 740 nm, the order 1 only: 400 to 700 nm from 32.7 to 71.1 degrees (asserted); the order 2 would need
    lambda <= d/2 = 370 nm.

The strip above each frame is the colour seen at each angle, in cells of 0.5 degrees: the additive mix (mix_hex of
_e3_12b, the same simple colours as wl_lin and mix_rgb of _e3_12) of the lines lambda = d sin(theta)/m of every order
m that gives a wavelength from 380 to 780 nm at the middle of the cell, each line with the same weight; black where
no order gives such a wavelength (the CD below 13.7 degrees, the DVD below 30.9 degrees, asserted). The share of the
light each order gets, and the spread of each order over the angles, are left out: the strip shows the hues, not
their brightness. Between 48.6 and 61.0 degrees the CD adds a red or orange of the order 2 to a blue or green of the
order 3 (two lines at 55 degrees, asserted).
"""

import math

import numpy as np

from _e3_12b import W, mix_hex, order_angle
from phb.figlib import figure, style
from phb.figlib import physics as ph

D_CD, D_DVD = 1600.0, 740.0
LO, HI = 380.0, 750.0                 # the range of the axis
BOX = (0.0, 0.0, 3.0, 2.0)
STRIP = (2.07, 2.27)
STEP = 0.5

assert [round(order_angle(D_CD, lam, 1), 2) for lam in (400, 700)] == [14.48, 25.94]
assert [round(order_angle(D_CD, lam, 2), 2) for lam in (400, 700)] == [30.00, 61.04]
assert round(order_angle(D_CD, 400, 3), 2) == 48.59 and order_angle(D_CD, 700, 3) is None
assert round(D_CD / 3) == 533
assert [round(order_angle(D_DVD, lam, 1), 1) for lam in (400, 700)] == [32.7, 71.1] and D_DVD / 2 < 380
OVER = (order_angle(D_CD, 400, 3), order_angle(D_CD, 700, 2))


def seen(d, th):
    """The wavelengths (nm) from 380 to 780 that reach the angle th (degrees), one per order."""
    s = d * math.sin(math.radians(th))
    return [s / m for m in range(1, 12) if 380.0 <= s / m <= 780.0]


def branch(d, m):
    """The samples (theta, lambda) of the order m inside the frame."""
    t0 = order_angle(d, LO, m)
    t1 = order_angle(d, HI, m)
    ts = np.linspace(t0, 90.0 if t1 is None else t1, 300)
    return ts, d * np.sin(np.radians(ts)) / m


ALT = ("Two graphs of the wavelength from 380 to 750 nanometres against the angle theta from the normal, from 0 to 90 "
       "degrees, for a white lamp straight above a disc, each with a coloured strip along its top. (a) A CD: three "
       "rising curves, the order 1 steep from 380 nanometres at about 14 degrees to 750 at about 28 degrees, the "
       "order 2 from about 28 to 70 degrees, and the order 3 from about 45 degrees, reaching 533 nanometres at 90 "
       "degrees. A shaded band from 48.6 to 61.0 degrees marks where the orders 2 and 3 overlap. The strip runs "
       "violet, blue, green, yellow and red over the first order, then turns dark, then a second rainbow, which "
       "turns pink, purple and pale where the third order adds its violet, blue and green, and ends in green. (b) A DVD: one curve, the "
       "order 1, from 380 nanometres at about 31 degrees to 740 at 90 degrees; its strip is black up to about 31 "
       "degrees and then one broad rainbow from violet to red.")


def panel(c, d, orders, labels):
    f = ph.Frame(c, (0.0, 90.0), (LO, HI), box=BOX)
    if len(orders) > 1:
        c.region([f(OVER[0], LO), f(OVER[1], LO), f(OVER[1], HI), f(OVER[0], HI)], color="muted", k=0.75)
    f.axes(r"\theta", "", r"^\circ", "", xticks=[0, 15, 30, 45, 60, 75, 90], yticks=[400, 500, 600, 700],
           grid=False, over=(0.18, 0.0))
    c.label(f(0.0, HI), r"\lambda\;(\mathrm{nm})", pos="above left", gap=1)
    for m, (x, y, pos) in zip(orders, labels, strict=True):
        f.curve(branch(d, m), color="accent", width=style.CURVE)
        c.label(f(x, y), f"m = {m}", pos=pos, gap=2)
    # the strip of colours
    y0, y1 = STRIP
    c.polygon([f(0, LO) * (1, 0) + (0, y0), f(90, LO) * (1, 0) + (0, y0), f(90, LO) * (1, 0) + (0, y1),
               f(0, LO) * (1, 0) + (0, y1)], fill="#000000", color=None)
    ths = np.arange(STEP / 2, 90.0, STEP)
    cols = [mix_hex(seen(d, th)) for th in ths]
    runs = []
    for th, col in zip(ths, cols, strict=True):
        if runs and runs[-1][2] == col:
            runs[-1][1] = th
        else:
            runs.append([th, th, col])
    for a, b, col in runs:
        if col == "#000000":
            continue
        xa = f(a - STEP / 2, LO)[0]
        xb = f(min(90.0, b + 0.75 * STEP), LO)[0]
        c.polygon([(xa, y0), (xb, y0), (xb, y1), (xa, y1)], fill=col, color=None)
    c.polygon([(f(0, LO)[0], y0), (f(90, LO)[0], y0), (f(90, LO)[0], y1), (f(0, LO)[0], y1)], color="ink",
              width=style.CONSTR)
    return cols


@figure("e3-12-disc-colours", size=(W(1.0), 2.35), panels=2, share=True, alt=ALT)
def disc_colours(a, b):
    cols = panel(a, D_CD, (1, 2, 3), ((24.5, 700.0, "left"), (44.0, 590.0, "above left"),
                                       (78.0, 515.0, "below")))
    assert cols[int(10.0 / STEP)] == "#000000" and cols[int(20.0 / STEP)] != "#000000"
    assert len(seen(D_CD, 55.0)) == 2 and len(seen(D_CD, 20.0)) == 1
    a.caption = "CD"
    cols = panel(b, D_DVD, (1,), ((55.0, 606.0, "above left"),))
    assert cols[int(20.0 / STEP)] == "#000000" and cols[int(50.0 / STEP)] != "#000000"
    b.caption = "DVD"
