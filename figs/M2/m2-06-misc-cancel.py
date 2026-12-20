"""M2, Chapter 6, fig:weq-misc-cancel. Two pulses that cancel for an instant.

An upward pulse moves to +x and the same pulse turned upside down moves to -x. At the instant when they overlap
exactly, the string is straight, but it is not at rest: the velocity -v f'(x - vt) + v f'(x + vt) of the sum is
twice the velocity of one pulse: down to the left of the middle and up to the right. The arrows show this velocity.
After the instant the two pulses come out again, each with its own shape. The pulse is a Gaussian of half-width 0.5.
"""

import numpy as np

from _m2_06 import gauss

from phb.figlib import FULL, figure, style

ALT = ("Three rows for three times, growing downward. Top: an upward bump on the left moves right, and the same bump "
       "upside down on the right moves left. Middle: the two overlap exactly and the string is straight, but arrows "
       "on it point down to the left of the middle and up to the right of it, showing that the string moves. "
       "Bottom: the upward bump is on the right and the downward bump is on the left, each with its first shape.")

ROW = 1.2
TIMES = (-1.6, 0.0, 1.6)
W, HGT = 0.5, 0.45


def f(x):
    return HGT * gauss(x, W)


def fprime(x):
    return -2 * x / W ** 2 * f(x)


@figure("m2-06-misc-cancel", size=(FULL * 0.8, 2.4), alt=ALT)
def cancel(c):
    xs = np.linspace(-3.0, 3.0, 601)
    for i, s in enumerate(TIMES):
        y0 = -i * ROW
        c.segment((-3.0, y0), (3.0, y0), color="muted", width=style.CONSTR)
        y = f(xs - s) - f(xs + s)
        c.path([(x, y0 + q) for x, q in zip(xs, y)], color="ink", width=1.5)
        if s == 0:
            for x in np.linspace(-0.75, 0.75, 7):
                u = -fprime(x) - fprime(x)        # the velocity with v = 1, in the units of the drawing
                if abs(u) > 0.05:
                    c.arrow((x, y0), (x, y0 + 0.35 * u), color="series1")
        else:
            c.arrow((s + 0.6, y0 + 0.45), (s + 1.1, y0 + 0.45), color="ink")
            c.arrow((-s - 0.6, y0 - 0.45), (-s - 1.1, y0 - 0.45), color="ink")
        c.label((-3.1, y0), f"t_{i + 1}", pos="left")
