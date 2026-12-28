"""Q1, Chapter 12, fig:wpk-sum-waves. Sums of plane waves at t = 0, real part, against x in units of L = 2 pi/dk.
(a) Two waves of equal size at kbar -+ dk/2 with kbar = 10 dk: cos(k1 x) + cos(k2 x) = 2 cos(dk x/2) cos(kbar x),
with the envelope +-2 cos(pi x/L) drawn dashed; its swellings are at x = -1, 0 and 1. (b) Five waves at kbar + n dk,
n = -2..2, with the sizes 1, 2, 3, 2, 1, whose envelope 3 + 4 cos(2 pi x/L) + 2 cos(4 pi x/L) is
(sin(3 pi x/L)/sin(pi x/L))^2: bursts of height 9 at x = -1, 0, 1 and ripples of height 1 between them. The program
checks both identities and the heights.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs side by side, each of a wave against the position from minus 1.5 to 1.5 in units of 2 pi over "
       "delta k. Graph a: the sum of two waves, an oscillation whose size swells and shrinks inside a dashed "
       "envelope; it has three swellings, at minus 1, 0 and 1. Graph b: the sum of five waves, a tall narrow burst of "
       "oscillation at 0 and again at minus 1 and 1, with small ripples between them.")

KB = 10.0                                # kbar / dk
SIZES = {-2: 1, -1: 2, 0: 3, 1: 2, 2: 1}


def two(x):
    return sum(math.cos(2 * math.pi * (KB + s) * x) for s in (-0.5, 0.5))


def env2(x):
    return 2 * abs(math.cos(math.pi * x))


def five(x):
    return sum(w * math.cos(2 * math.pi * (KB + n) * x) for n, w in SIZES.items())


def env5(x):
    return 3 + 4 * math.cos(2 * math.pi * x) + 2 * math.cos(4 * math.pi * x)


for x in (0.013, 0.21, 0.37, 0.77, 1.1):
    assert abs(two(x) - 2 * math.cos(math.pi * x) * math.cos(2 * math.pi * KB * x)) < 1e-9
    assert abs(env5(x) - (math.sin(3 * math.pi * x) / math.sin(math.pi * x)) ** 2) < 1e-9
    assert abs(five(x) - env5(x) * math.cos(2 * math.pi * KB * x)) < 1e-9
assert five(0) == 9 and abs(env5(0.5) - 1) < 1e-12
assert all(abs(five(x) - 9) < 1e-9 for x in (-1, 1))

BOX = (0, 0, 2.3, 1.7)


@figure("q1-12-sum-waves", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def sum_waves(a, b):
    g = ph.Frame(a, (-1.5, 1.5), (-2.2, 2.2), box=BOX)
    g.axes(r"x/L", r"\mathrm{Re}\,\psi", None, None, xticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5), yticks=(),
           grid=False, xat=-2.2)
    for s in (1, -1):
        g.curve(lambda x, s=s: s * env2(x), -1.5, 1.5, color="muted", width=style.CTRL, dash="dashed", n=600)
    g.curve(two, -1.5, 1.5, color="ink", width=style.VECTOR, n=2400)
    a.caption = r"two waves, $L = 2\pi/\delta k$"
    h = ph.Frame(b, (-1.5, 1.5), (-9.9, 9.9), box=BOX)
    h.axes(r"x/L", r"\mathrm{Re}\,\psi", None, None, xticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5), yticks=(),
           grid=False, xat=-9.9)
    h.curve(five, -1.5, 1.5, color="ink", width=style.VECTOR, n=2400)
    b.caption = "five waves"
