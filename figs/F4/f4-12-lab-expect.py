"""F4, Chapter 12, fig:tns-lab-expect. What the lab should give for a uniform box like the phone of the opening.

(a) The gyroscope when the phone hangs from a corner, turned by 10 degrees and let go: the spin about the upright line
has the amplitude (10 degrees) * 2 pi / T = 0.879 rad/s with T = 1.248 s, so the spin about y has the amplitude
0.879 cos 25.9 = 0.791 rad/s and the spin about x, 0.485 times as large, 0.384 rad/s, in step. No damping is drawn.
(b) T(theta) = sqrt(T1^2 cos^2 + T2^2 sin^2) with T1 = 0.983 s and T2 = 2.017 s, the dots at 0, 25.9 and 90 degrees,
and an open circle for the mean of the two edges, 1.500 s, at the diagonal.
"""

import math

from _f4_12 import DIAG, TP1, TP2, TPD

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

W0 = math.radians(10.0) * 2 * math.pi / TPD
WY, WX = W0 * math.cos(math.radians(DIAG)), W0 * math.sin(math.radians(DIAG))
MEAN = (TP1 + TP2) / 2
assert round(W0, 3) == 0.879 and round(WY, 3) == 0.791 and round(WX, 3) == 0.384 and round(WX / WY, 3) == 0.485
assert round(MEAN, 3) == 1.500


def tn(deg):
    t = math.radians(deg)
    return math.sqrt(TP1 ** 2 * math.cos(t) ** 2 + TP2 ** 2 * math.sin(t) ** 2)


assert round(tn(DIAG), 3) == round(TPD, 3) == 1.248

ALT = ("(a) A graph of the spin against time from 0 to 5 seconds: two waves in step with the period 1.248 seconds, "
       "the spin about y, solid, swinging between plus and minus 0.79 radians per second, and the spin about x, "
       "dashed, 0.485 times as large. (b) A graph of the period against the angle theta from 0 to 90 degrees. The "
       "highlighted curve rises from 0.983 seconds at 0 to 2.017 seconds at 90 degrees, with a dot at 25.9 degrees "
       "and 1.248 seconds. An open circle above it, at 1.500 seconds, is the mean of the two ends.")


@figure("f4-12-lab-expect", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def expect(a, b):
    f = ph.Frame(a, (0, 5), (-1, 1), box=(0, 0, 2.6, 1.7))
    f.axes("t", "\\omega", "s", "rad/s", xticks=(0, 1, 2, 3, 4, 5), yticks=(-0.8, 0, 0.8),
           yticklabels=("-0.8", "0", "0.8"))
    w = 2 * math.pi / TPD
    f.curve(lambda t: WY * math.cos(w * t), color="ink", label="\\omega_y", at=1.0, pos="right", n=400)
    f.curve(lambda t: WX * math.cos(w * t), color="ink", dash="dashed", label="\\omega_x", at=1.0, pos="right",
            n=400)
    a.caption = "the gyroscope, from a corner"

    g = ph.Frame(b, (0, 90), (0.6, 2.3), box=(0, 0, 2.6, 1.7))
    g.axes("\\theta", "T", "", "s", xticks=(0, DIAG, 45, 90), yticks=(1.0, 1.5, 2.0),
           xticklabels=("0", f"{DIAG:.1f}^\\circ", "45^\\circ", "90^\\circ"), yticklabels=("1.0", "1.5", "2.0"))
    g.curve(tn, color="accent")
    g.point(0, TP1, f"{TP1:.3f}", pos="below right", size="small")
    g.point(DIAG, TPD, f"{TPD:.3f}", pos="below right", size="small")
    g.point(90, TP2, f"{TP2:.3f}", pos="above left", size="small")
    g.point(DIAG, MEAN, f"{MEAN:.3f}", pos="above left", size="small", hollow=True)
    b.caption = "the period against the angle"
