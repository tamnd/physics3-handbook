"""E3, Chapter 12, fig:grt-n-slits. The pattern of a grating of N slits, computed, for N = 2, 5 and 20.

The slits are a quarter of a period wide, a = d/4, lit square on. Each panel is I/I_0 of eq:grt-pattern,
sinc^2(pi a sin(theta)/lambda) [sin(N phi/2)/(N sin(phi/2))]^2 with phi = 2 pi d sin(theta)/lambda (pattern of
_e3_12), against u = d sin(theta)/lambda (sin theta in units of lambda/d) from -5 to 5, in units of the order 0.
The envelope of one slit, sinc^2(pi u/4), is dashed. The curves are sampled at 4001 points (0.0025 in u), so the
orders of N = 20, 0.05 wide from their top to their first zero, keep their shape.

Asserted: the orders lie at whole u, where the factor of the array is 1 and the curve touches the envelope; N = 5
has 4 zeros between the orders 0 and 1 (at u = 0.2, 0.4, 0.6, 0.8) and 3 weak tops between them; the highest side top
of N = 20 has 0.048 of the order next to it before the envelope (the factor of the array by itself); the orders 1, 2, 3
carry 0.81, 0.41 and 0.090 of the order 0, and the orders +-4 fall on the first zero of the envelope (missing).
(b) The weak tops of N = 5 are a few hundredths high, so a small inset at the upper right draws u from 0 to 1 with the
vertical scale ten times larger (0 to 0.1), and the words "weak tops, x 10" above it. (c) An open circle and the
word "missing" mark the orders +-4.
The value of N stands in the upper left part of each frame, left of the order -2. This figure has a moving version
(interactive=grt-slits).
"""

import math

import numpy as np

from _e3_12 import W, array_factor, maxima, order_share, pattern, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

A_D = 0.25
NS = (2, 5, 20)
UR = 5.0
BOX = (0.0, 0.0, 7.0, 0.70)
US = np.linspace(-UR, UR, 4001)
ENV = sinc2(math.pi * A_D * US)

assert all(abs(pattern(m, n, A_D) - float(sinc2(math.pi * A_D * m))) < 1e-12 for n in NS for m in range(-5, 6))
_u = np.linspace(1e-6, 1 - 1e-6, 200001)
_s = np.sign(np.sin(5 * math.pi * _u))
assert int(np.count_nonzero(_s[1:] != _s[:-1])) == 4
_u = np.linspace(0.1, 0.9, 80001)          # between the orders 0 and 1, clear of their flat tops
_y5 = pattern(_u, 5, A_D)
_top = maxima(_y5)
assert len(_top) == 3 and all(_y5[i] < 0.07 for i in _top)
_p = np.linspace(2 * math.pi / 20, 4 * math.pi / 20, 100001)
assert round(float(array_factor(_p, 20).max()), 3) == 0.048
assert [round(order_share(m, A_D), 2) for m in (1, 2)] == [0.81, 0.41] and round(order_share(3, A_D), 3) == 0.090
assert order_share(4, A_D) < 1e-30 and pattern(4, 20, A_D) < 1e-30
XT = list(range(-5, 6))
# the inset of (b): u from 0 to 1 and I from 0 to 0.1, in the box IN of the frame (data units of the main frame)
IN = (3.0, 0.45, 4.7, 0.85)
IN_Y = 0.1
assert all(_y5[i] < IN_Y for i in _top)

ALT = ("Three graphs, one above the other, of the irradiance of a grating whose slits are a quarter of a period "
       "wide, against d sin theta over lambda from minus 5 to 5, each in units of the order 0, with the envelope "
       "of one slit dashed. (a) N = 2: broad smooth fringes with tops at the whole numbers under the envelope. "
       "(b) N = 5: narrower tops at the whole numbers; a small inset, ten times taller, shows that between the "
       "orders 0 and 1 the curve falls to zero 4 times, with 3 weak tops between the zeros. (c) N = 20: sharp "
       "narrow orders at the whole numbers, each touching the envelope, with a nearly flat floor between them; the "
       "orders 4 and minus 4 fall on the zeros of the envelope and are marked missing.")


@figure("e3-12-n-slits", size=(W(1.0), 3.6), panels=3, cols=1, share=False, alt=ALT)
def n_slits(*panels):
    for c, n in zip(panels, NS, strict=True):
        f = ph.Frame(c, (-UR, UR), (0, 1.0), box=BOX)
        f.axes(r"d\sin\theta/\lambda", r"I/I_0", xticks=XT, yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.1))
        f.curve((US, ENV), color="ink", width=style.VECTOR, dash="dashed")
        f.curve((US, pattern(US, n, A_D)), color="accent", width=style.CURVE)
        c.label(f(-2.2, 0.97), f"N = {n}", pos="left", gap=2)
        if n == 5:
            x0, y0, x1, y1 = IN
            g = ph.Frame(c, (0.0, 1.0), (0.0, IN_Y), box=(*f(x0, y0), *f(x1, y1)))
            c.polygon([g(0, 0), g(1, 0), g(1, IN_Y), g(0, IN_Y)], color="ink", width=style.AXIS, fill="white")
            ui = np.linspace(0.0, 1.0, 2001)
            yi = np.minimum(pattern(ui, 5, A_D), IN_Y)
            keep = pattern(ui, 5, A_D) <= IN_Y
            # the curve, cut where it leaves the top of the inset (near the orders 0 and 1)
            run = []
            for k in range(len(ui)):
                if keep[k]:
                    run.append(g(ui[k], yi[k]))
                elif len(run) > 1:
                    c.path(run, color="accent", width=style.CURVE)
                    run = []
                else:
                    run = []
            if len(run) > 1:
                c.path(run, color="accent", width=style.CURVE)
            for t in (0.0, 1.0):
                c.tick(g(t, 0), (0, 1))
                c.label(g(t, 0), f"{t:.0f}", pos="below", size="footnotesize", gap=2.2, tick=True)
            c.text(g(0.5, IN_Y), r"weak tops, $\times 10$", pos="above", gap=2)
        if n == 20:
            for m in (-4, 4):
                c.point(f(m, 0.0), hollow=True, r=2.2)
                c.text(f(m - 0.12 * math.copysign(1, m), 0.0), "missing", pos="above", gap=3)
