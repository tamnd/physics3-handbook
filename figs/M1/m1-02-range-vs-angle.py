"""M1, Chapter 2, fig:range-vs-angle.

The range on level ground in units of its largest value v0^2/g: R / (v0^2/g) = sin(2 theta), largest at 45 degrees and
the same for theta and 90 - theta. The marks show the pair 30 and 60 degrees.
"""

import math

from phb.figlib import HALF, figure

S = 60.0

ALT = ("A curve rises from zero at 0 degrees to 1 at 45 degrees and falls back to zero at 90 degrees. It is "
       "symmetric about 45 degrees. Dashed lines show that 30 and 60 degrees give the same range, 0.87.")


@figure("m1-02-range-vs-angle", size=(HALF + 0.4, 2.0), aspect="auto", alt=ALT)
def range_angle(c):
    # The y values are drawn scaled by S so that the overhang of the axes is the same in both directions.
    c.axes(0, 90, 0, S, xlabel=r"\theta\ (^\circ)", ylabel=r"R/(v_0^2/g)", xticks=(0, 15, 30, 45, 60, 75, 90),
           yticks=(0, S / 2, S), xticklabels=["0", "15", "30", "45", "60", "75", "90"],
           yticklabels=["0", "0.5", "1"], over=6)
    c.function(lambda d: S * math.sin(math.radians(2 * d)), 0, 90, color="accent")
    s = S * math.sin(math.radians(60))
    for d in (30, 60):
        c.helper((d, 0), (d, s))
        c.point((d, s), None, color="accent")
    c.helper((0, s), (60, s))
    c.helper((45, 0), (45, S))
