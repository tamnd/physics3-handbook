"""E3, Chapter 11, fig:fop-mtf. The transfer function of a lens with no faults, in green light of 550 nm, computed.

(a) The contrast M = (2/pi)[acos u - u sqrt(1 - u^2)], u = f_x/f_c (eq:fop-mtf, mtf of _e3_11b), against f_x from 0
    to 1100 mm^-1, for f/1.8 (f_c = 1/(LAM N) = 1010 mm^-1, series1, solid) and f/8 (f_c = 227 mm^-1, series2,
    dashed), with LAM = 550e-6 mm; a key names the curves. Each cut-off has a short dotted mark on the axis and its
    value. Dots on each curve at 100, 250 and 500 mm^-1.
(b) A 2 x 3 grid of small patches of bars, rows f/1.8 and f/8, columns 100, 250 and 500 mm^-1 (the heading
    f_x (mm^-1) at the top left). Each patch is 20 um of the image across, so it holds 2, 5 and 10 periods; its
    irradiance is I = (1/2)[1 + M cos(2 pi f_x x)], drawn in vertical strips of grey (grey of _e3_07, gamma
    encoded), with the same mean grey 1/2 in all patches. The contrast M is printed under each patch with two
    decimals (0 where the bars are gone).
Asserted: f_c = 1010 and 227 mm^-1; M = 0.874, 0.688, 0.397 at f/1.8 and 0.458, 0, 0 at f/8.
"""

import numpy as np

from _e3_07 import grey
from _e3_11b import W, key, mtf
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM = 550e-6                       # mm
NS = (1.8, 8)
FC = [1 / (LAM * n) for n in NS]
assert [round(f) for f in FC] == [1010, 227]
FX = (100, 250, 500)
MV = [[float(mtf(f / fc)) for f in FX] for fc in FC]
assert [round(m, 3) for m in MV[0]] == [0.874, 0.688, 0.397]
assert [round(m, 3) for m in MV[1]] == [0.458, 0, 0]
STY = (("series1", "solid"), ("series2", "dashed"))
BOX = (0.0, 0.0, 3.2, 1.9)
PW, PH, PX, PY = 0.9, 0.62, 1.1, 1.05      # a patch, and the steps between the columns and rows
SPAN = 0.020                               # mm of the image across one patch
NSTRIP = 160

ALT = ("Two panels. (a) The contrast M against the spatial frequency f x, from 0 to 1100 per millimetre, for two "
       "lenses with no faults in green light of 550 nanometres. Both curves start at 1 and fall smoothly to 0: the "
       "solid curve of f/1.8 reaches 0 at its cut-off, 1010 per millimetre, and the dashed curve of f/8 already at "
       "227 per millimetre. Dots on the curves at 100, 250 and 500 per millimetre. (b) Six small patches of "
       "vertical grey bars in two rows, f/1.8 above and f/8 below, and three columns, 100, 250 and 500 per "
       "millimetre, with 2, 5 and 10 bars across each patch. The contrast is printed under each: 0.87, 0.69 and "
       "0.40 for f/1.8, where the bars fade but stay; 0.46, 0 and 0 for f/8, where only the bars of 100 per "
       "millimetre are left and the other two patches are plain grey.")


def patch(c, x0, y0, m, fx):
    """Bars of contrast m and frequency fx (mm^-1) in the patch with its lower left corner at (x0, y0)."""
    w = PW / NSTRIP
    xs = (np.arange(NSTRIP) + 0.5) / NSTRIP - 0.5
    cols = [grey(0.5 * (1 + m * np.cos(2 * np.pi * fx * SPAN * x))) for x in xs]
    k = 0
    while k < NSTRIP:
        j = k
        while j + 1 < NSTRIP and cols[j + 1] == cols[k]:
            j += 1
        a, b = x0 + k * w, min(x0 + PW, x0 + (j + 1.25) * w)
        c.polygon([(a, y0), (b, y0), (b, y0 + PH), (a, y0 + PH)], fill=cols[k], color=None)
        k = j + 1
    c.polygon([(x0, y0), (x0 + PW, y0), (x0 + PW, y0 + PH), (x0, y0 + PH)], color="ink", width=style.AXIS)


@figure("e3-11-mtf", size=(W(1.0), 2.3), panels=2, share=True, ratios=(1.1, 1), alt=ALT)
def transfer(a, b):
    # --------------------------------------------------------------------------------------- (a) the curves
    f = ph.Frame(a, (0, 1100), (0, 1.0), box=BOX)
    f.axes(r"f_x\;(\mathrm{mm^{-1}})", "M", xticks=[0, 250, 500, 750, 1000], yticks=[0, 0.5, 1], grid=False,
           over=(0.2, 0.15))
    xs = np.linspace(0, 1100, 1101)
    for fc, mv, (col, dash) in zip(FC, MV, STY, strict=True):
        f.curve((xs, mtf(xs / fc)), color=col, width=style.CURVE, dash=dash)
        for fx, m in zip(FX, mv, strict=True):
            a.point(f(fx, m), color=col, r=1.8)
        a.segment(f(fc, 0), f(fc, 0.14), color="ink", width=style.CONSTR, dash="dotted")
    a.label(f(FC[0], 0.14), str(round(FC[0])), pos="above", gap=1)
    a.label(f(FC[1], 0.14), str(round(FC[1])), pos="above right", gap=1)
    key(a, 2.15, 1.75, [(col, dash, nm) for (col, dash), nm in zip(STY, ("f/1.8", "f/8"), strict=True)],
        step=0.3)
    a.caption = "the contrast"
    # --------------------------------------------------------------------------------------- (b) the patches
    for i, (n, mv) in enumerate(zip(NS, MV, strict=True)):
        y0 = (1 - i) * PY
        b.label((-0.08, y0 + PH / 2), f"f/{n}", pos="left", gap=1)
        for j, (fx, m) in enumerate(zip(FX, mv, strict=True)):
            patch(b, j * PX, y0, m, fx)
            b.label((j * PX + PW / 2, y0), "0" if m < 0.005 else f"{m:.2f}", pos="below", gap=1.5)
    for j, fx in enumerate(FX):
        b.label((j * PX + PW / 2, PY + PH), str(fx), pos="above", gap=1.5)
    b.label((-0.08, PY + PH), r"f_x\;(\mathrm{mm^{-1}})", pos="above left", gap=1.5)
    b.caption = "the bars"
