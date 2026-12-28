"""E3, Chapter 11, fig:fop-highpass. A dark spot in the Fourier plane of the 4f system, computed.

f_1 = f_2 = 200 mm and lambda = 650 nm, as in fig:fop-lowpass.

(a) The mask: a bright square 1.0 mm wide on a dark ground, x' and y' from -1 to 1 mm.

(b) Its transform in the Fourier plane, X and Y from -1 to 1 mm: |T|^2 / T(0)^2 = sinc^2(pi a f_x) sinc^2(pi a f_y)
with f = X/(lambda f) and a = 1.0 mm (slit_T of _e3_11), on 120 x 120 cells, shaded on the logarithmic scale of
logshade (the caption of the panel says log scale). Its zeros lie lambda f/a = 0.13 mm apart. The dark spot, 0.5 mm
across on the axis, is drawn as a card (CARD at CARD_OPACITY, edge in the accent colour); it stops the frequencies
with f_r < 0.25 mm/(lambda f) = 1.92 mm^-1 (asserted).

(c) The image, x and y from -1 to 1 mm, computed: the mask sampled on 800 x 800 points over 8 mm (0.01 mm apart,
no sample on an edge), its 2D FFT, the frequencies with f_r < 1.92 mm^-1 set to zero, the inverse FFT, and the
irradiance |E|^2, shaded on a linear grey scale (linshade) in units of its top, on cells of two by two samples.
In units of the irradiance 1 of the bright square of the mask (asserted, rounded): the middle of the square is at
0.05, the bright lines close inside the edges reach 0.30 at the middle of each side, and the corners 0.57, the top
of the image. So the middle goes dark, and the edges, brightest at the corners, stay bright.
"""

import math

import numpy as np

from _e3_11 import CARD, CARD_OPACITY, LAM_MM, W, filtered, linshade, logshade, shade_grid, slit_T
from phb.figlib import figure, style
from phb.figlib import physics as ph

F, A, DS = 200.0, 1.0, 0.5
FC = DS / 2 / (LAM_MM * F)
assert round(FC, 2) == 1.92 and round(LAM_MM * F / A, 2) == 0.13
XM = 1.0
NC = 120
XC = -XM + (np.arange(NC) + 0.5) * 2 * XM / NC
L, N = 8.0, 800
STEP = L / N
XI = (np.arange(N) - N / 2 + 0.5) * STEP


def spectrum():
    fx = XC / (LAM_MM * F)
    s = slit_T(fx, A) / A
    return np.outer(s * s, s * s)


def image():
    X, Y = np.meshgrid(XI, XI)
    t = ((np.abs(X) < A / 2) & (np.abs(Y) < A / 2)).astype(float)
    irr = np.abs(filtered(t, STEP, lambda fx, fy: (np.hypot(fx, fy) >= FC).astype(float))) ** 2
    mid = N // 2
    centre = irr[mid - 1:mid + 1, mid - 1:mid + 1].mean()
    side = irr[mid, (np.abs(XI) > 0.3) & (np.abs(XI) < 0.7)].max()
    assert round(float(centre), 2) == 0.05 and round(float(side), 2) == 0.30 and round(float(irr.max()), 2) == 0.57
    sel = np.abs(XI) < XM
    win = irr[np.ix_(sel, sel)]
    k = win.shape[0] // 2
    cells = win.reshape(k, 2, k, 2).mean(axis=(1, 3))
    return XI[sel].reshape(-1, 2).mean(axis=1), cells / irr.max()


ALT = ("Three square panels, each 2 mm across. (a) The mask: a white square 1.0 mm wide on black. (b) Its transform "
       "in the Fourier plane, shaded on a logarithmic scale: a bright centre with arms of spots along the two axes, "
       "and over the centre a grey disc 0.5 mm across, the dark spot. (c) The image, computed: the middle of the "
       "square is dark, its edges are bright lines, brightest at the four corners, and faint ripples lie outside.")


def frame(c, name):
    f = ph.Frame(c, (-XM, XM), (-XM, XM), box=(0.0, 0.0, 2.4, 2.4))
    return f, lambda: f.axes(name[0], name[1], "mm", "mm", xticks=[-1, 0, 1], yticks=[-1, 0, 1], grid=False,
                             over=(0.12, 0.32))


@figure("e3-11-highpass", size=(W(1.0), 2.1), panels=3, share=False, alt=ALT)
def highpass(a, b, c):
    fa, ax = frame(a, ("x'", "y'"))
    a.polygon([fa(-XM, -XM), fa(XM, -XM), fa(XM, XM), fa(-XM, XM)], fill="#000000", color=None)
    h = A / 2
    a.polygon([fa(-h, -h), fa(h, -h), fa(h, h), fa(-h, h)], fill="white", color=None)
    ax()
    a.caption = "the mask"
    fb, bx = frame(b, ("X", "Y"))
    shade_grid(fb, XC, XC, spectrum(), logshade)
    r = DS / 2 * (fb(1.0, 0.0)[0] - fb(0.0, 0.0)[0])
    b.circle(fb(0.0, 0.0), r, fill=CARD, color="accent", width=style.CTRL, opacity=CARD_OPACITY)
    bx()
    b.caption = "the Fourier plane, log scale"
    fc, cx = frame(c, ("x", "y"))
    xs, cells = image()
    shade_grid(fc, xs, xs, cells, linshade)
    cx()
    c.caption = "the image"
