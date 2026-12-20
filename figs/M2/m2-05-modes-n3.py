"""M2, Chapter 5, fig:chn-modes-n3. The three modes of a chain of three blocks (ex:chn-three) as bars: the shapes
(1, sqrt 2, 1), (1, 0, -1) and (1, -sqrt 2, 1), scaled to the largest bar 1, i.e. u_j = sin(j n pi/4)
(eq:chn-sine-shape). The walls are the zero bars at x = 0 and 4. omega/omega_0 = 2 sin(n pi/8) = 0.765, 1.414,
1.848."""

from _m2_05 import S1, bars, omega, shape
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three bar charts, one for each mode of a chain of three blocks, with a short wall mark at each end. Mode 1, "
       "at 0.765 omega 0: three bars up, the middle one 1.41 times as tall as the outer ones. Mode 2, at 1.414 omega "
       "0: the left bar up, the middle bar zero, the right bar down. Mode 3, at 1.848 omega 0: the outer bars up and "
       "the middle bar down, 1.41 times as long.")

N = 3


@figure("m2-05-modes-n3", size=(FULL, 1.55), panels=3, alt=ALT)
def modes_n3(*cs):
    for n, cv in enumerate(cs, start=1):
        cv.view(-0.3, N + 1.3, -1.55, 1.25)
        f = ph.Frame(cv, (0, N + 1), (-1.15, 1.15))
        cv.path([f(0, 0), f(N + 1, 0)], color="ink", width=style.AXIS)
        for x in (0, N + 1):
            cv.path([f(x, -0.6), f(x, 0.6)], color="ink", width=1.6)
        bars(cv, f, range(1, N + 1), shape(n, N), w=0.45, color=S1)
        for j in range(1, N + 1):
            cv.label(f(j, -1.2), str(j), pos="below", size="footnotesize", color="mutedtext")
        cv.caption = f"mode {n}, $\\omega_{n} = {omega(n, N):.3f}\\,\\omega_0$"
