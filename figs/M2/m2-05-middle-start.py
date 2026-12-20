"""M2, Chapter 5, fig:chn-middle-start. ex:chn-middle, N = 5: (a) y_3 = y_0, the others 0. (b) The modes 1, 3 and 5
with the amplitudes y_0/3, -y_0/3, y_0/3: block j gets (1/3) sin(j pi/6), -(1/3) sin(j pi/2), (1/3) sin(5 j pi/6),
which add up to (a). (c) The energy shares omega_n^2/sum = 4.5 %, 0, 33.3 %, 0, 62.2 %."""

import math

from _m2_05 import S1, S2, S3, bars, omega, shape
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three bar charts for a chain of five masses. a: one bar of height y 0 at block 3, and zero at the other "
       "blocks. b: at each block three thin bars side by side, for the modes 1, 3 and 5, with the amplitudes one "
       "third of y 0, minus one third and one third. At blocks 1, 2, 4 and 5 they cancel; at block 3 they are all "
       "up and add to y 0. c: the share of the energy in the modes 1 to 5: 4.5 percent, 0, 33.3 percent, 0 and "
       "62.2 percent.")

N = 5


@figure("m2-05-middle-start", size=(FULL, 1.9), panels=3, alt=ALT)
def middle_start(a, b, c):
    K = 2.2                     # units of the drawing per y_0
    for cv in (a, b):
        cv.view(0.1, 6.0, -1.0, 2.45)
    fa = ph.Frame(a, (0, 6), (-1, 1), box=(0, -K, 6, K))
    a.path([fa(0.4, 0), fa(5.6, 0)], color="ink", width=style.AXIS)
    bars(a, fa, range(1, N + 1), [0, 0, 1, 0, 0], w=0.5, color="muted")
    a.label(fa(3, 1), "y_0", pos="above right")
    fb = ph.Frame(b, (0, 6), (-1, 1), box=(0, -K, 6, K))
    b.path([fb(0.4, 0), fb(5.6, 0)], color="ink", width=style.AXIS)
    for k, (n, amp, col) in enumerate(((1, 1 / 3, S1), (3, -1 / 3, S2), (5, 1 / 3, S3))):
        xs = [j + (k - 1) * 0.25 for j in range(1, N + 1)]
        bars(b, fb, xs, amp * shape(n, N), w=0.22, color=col)
    for k, (n, col) in enumerate(((1, S1), (3, S2), (5, S3))):
        b.label(fb(1.4 + 1.6 * k, 0.75), f"n = {n}", pos="center", color=col)
    w2 = [omega(n, N) ** 2 for n in (1, 3, 5)]
    share = {1: w2[0] / sum(w2), 2: 0.0, 3: w2[1] / sum(w2), 4: 0.0, 5: w2[2] / sum(w2)}
    c.view(0.1, 6.0, -1.0, 2.45)
    fc = ph.Frame(c, (0, 6), (0, 0.7), box=(0, 0, 6, 2.0))
    c.path([fc(0.4, 0), fc(5.6, 0)], color="ink", width=style.AXIS)
    bars(c, fc, range(1, N + 1), [share[n] for n in range(1, N + 1)], w=0.5, color="muted")
    for n in range(1, N + 1):
        c.label(fc(n, 0), str(n), pos="below")
        c.label(fc(n, share[n]), f"{100 * share[n]:.1f}\\%" if share[n] else "0", pos="above")
    a.caption, b.caption, c.caption = "the start", "modes 1, 3, 5", "energy"
