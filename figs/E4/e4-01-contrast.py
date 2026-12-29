"""E4, Chapter 1, fig:bnd-contrast. The field in front of a round body in the tray, in units of E0.

(a) On the axis in front of a bare tin, E/E0 = 1 + a^2/s^2 with s = a + d, against the distance d from the surface,
0 to 40 mm: the tin of 73 mm (a = 36.5 mm, ink) and of 10 mm (a = 5 mm, accent). The dots are ex:bnd-tins at
d = 5, 10 and 20 mm: 5.321, 4.848, 4.252 and 3.75, 3.333, 3.12 V/m in a field of 3 V/m (asserted).
(b) The factor at the front |1 + K| = 2 a/|a + l| (eq:bnd-contrast, eq:bnd-surface-layer) with l = sigma/(i omega C)
against the frequency, 0.1 Hz to 10 kHz on a log scale, for sigma = 0.05 S/m and a double layer of C = 0.1 F/m^2:
the large tin (ink) and the small tin (accent); a dotted line at 1 kHz. The large tin under 10 um of lacquer with
eps_r = 3, C = 2.66 uF/m^2 in series with the double layer (dashed). Asserted: at 1 kHz |l| = 0.080 mm and the
factors are 2.000 and 1.9997; the small tin is at 1.9 at 48.4 Hz and at 1 at 9.19 Hz; the lacquered tin reads 0.024
at 1 kHz and stays below 0.25 up to 10 kHz.
"""

import math

from _e4_01 import EPS0
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIG, CDL = 0.05, 0.1
CLAC = 1 / (1 / CDL + 10e-6 / (3 * EPS0))
BIG, SMALL = 36.5e-3, 5e-3


def factor(a, f, c=CDL):
    ell0 = SIG / (2 * math.pi * f * c)
    return 2 / math.sqrt(1 + (ell0 / a) ** 2)


def axis(a, d):
    return 1 + a * a / (a + d) ** 2


for d, big, small in ((5, 5.321, 3.75), (10, 4.848, 3.333), (20, 4.252, 3.12)):
    assert abs(3 * axis(36.5, d) - big) < 0.0006 and abs(3 * axis(5, d) - small) < 0.0006
assert abs(SIG / (2 * math.pi * 1e3 * CDL) - 0.080e-3) < 0.0005e-3
assert abs(factor(BIG, 1e3) - 2.000) < 0.0005 and abs(factor(SMALL, 1e3) - 1.9997) < 0.00005
assert abs(factor(SMALL, 48.4) - 1.9) < 0.001 and abs(factor(SMALL, 9.19) - 1.0) < 0.001
assert abs(CLAC - 2.66e-6) < 0.005e-6 and abs(factor(BIG, 1e3, CLAC) - 0.024) < 0.0005
assert factor(BIG, 1e4, CLAC) < 0.25

ALT = ("(a) The field in units of E0 against the distance from the surface of a bare tin, from 0 to 40 "
       "millimetres. Both curves start at 2. The curve for the large tin falls slowly, to about 1.2 at 40 "
       "millimetres; the curve for the small tin falls fast, to near 1.1 by 10 millimetres. Dots at 5, 10 and 20 "
       "millimetres lie on both. (b) The factor at the front against the frequency from 0.1 hertz to 10 kilohertz on "
       "a log scale. The ink curve for the large tin rises from near 0.1 to 2 by about 20 hertz; the accent curve "
       "for the small tin rises later, reaching 2 near 200 hertz. Both sit at 2 at the dotted line at 1 kilohertz. "
       "The dashed curve for a lacquered tin stays near zero across the whole range.")


@figure("e4-01-contrast", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def contrast(a, b):
    f = ph.Frame(a, (0.0, 40.0), (1.0, 2.0), box=(0, 0, 2.6, 2.0))
    f.axes("d", "E/E_0", "mm", "", xticks=[0, 10, 20, 30, 40], yticks=[1.0, 1.25, 1.5, 1.75, 2.0], grid=False,
           yticklabels=["1", "1.25", "1.5", "1.75", "2"])
    f.curve(lambda d: axis(36.5, d), color="ink")
    f.curve(lambda d: axis(5.0, d), color="accent", n=400)
    for d in (5, 10, 20):
        f.point(d, axis(36.5, d), color="ink")
        f.point(d, axis(5.0, d), color="accent")
    a.label(f(30, axis(36.5, 30)), "73\\ \\mathrm{mm}", pos="above right", size="footnotesize")
    a.label(f(12, axis(5.0, 12)), "10\\ \\mathrm{mm}", pos="above right", color="accent", size="footnotesize")
    a.caption = "along the axis"

    g = ph.Frame(b, (-1.0, 4.0), (0.0, 2.2), box=(0, 0, 2.6, 2.0))
    g.axes("f", "|1 + K|", "Hz", "", xticks=[-1, 0, 1, 2, 3, 4], yticks=[0, 0.5, 1.0, 1.5, 2.0], grid=False,
           xticklabels=["0.1", "1", "10", "10^2", "10^3", "10^4"], yticklabels=["0", "0.5", "1", "1.5", "2"])
    b.segment(g(3, 0), g(3, 2.2), color="muted", width=style.GRID, dash="dotted")
    g.curve(lambda u: factor(BIG, 10 ** u), color="ink", n=400)
    g.curve(lambda u: factor(SMALL, 10 ** u), color="accent", n=400)
    g.curve(lambda u: factor(BIG, 10 ** u, CLAC), color="ink", dash="dashed", n=400)
    b.caption = "against the frequency"
