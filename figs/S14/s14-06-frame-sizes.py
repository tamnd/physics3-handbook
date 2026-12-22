"""S14, Chapter 6, fig:fst-frame-sizes. The accelerations of some frames on a log scale (SIZES of _s14_06a, in
m/s^2, as the text gives them): the turn of the Earth at the equator, about 0.03 (ex:fst-earth-spin); the orbit of
the Earth round the Sun, about 0.005; the braking bus of sec:fst-frames, 3.0; free fall, 9.81. Bars from 10^-3.
"""

import math

from _s14_01 import log_axis
from _s14_06a import SIZES

from phb.figlib import figure, style

U = 0.85            # units for each power of ten
BAR = 0.16          # the thickness of a bar
STEP = 0.32         # the distance between the bars

ALT = ("Four horizontal bars on a log scale of acceleration from 10 to the minus 3 to 10 to the 1 metres per second "
       "squared. From the top: the turn of the Earth, about 0.03; the orbit of the Earth, about 0.005; a bus that "
       "brakes, 3.0; free fall, 9.81. The two bars of the Earth are much shorter than the other two.")


@figure("s14-06-frame-sizes", size=(5.2, 1.9), alt=ALT)
def frame_sizes(c):
    X = log_axis(c, -3, 1, unit=U)
    c.label((U + 0.3 * U, 0.0), r"a\;(\mathrm{m/s^2})", pos="right", gap=4)
    x0 = X(1e-3)
    for k, (words, a) in enumerate(SIZES):
        y = (len(SIZES) - k) * STEP
        color = "accent" if k < 2 else "muted"
        c.path([(x0, y - BAR / 2), (X(a), y - BAR / 2), (X(a), y + BAR / 2), (x0, y + BAR / 2)], color="ink",
               width=style.CTRL, closed=True, fill=f"{color}!45")
        c.text((x0 - 0.12, y), words, pos="left")
    assert math.isclose(X(10.0), U)
