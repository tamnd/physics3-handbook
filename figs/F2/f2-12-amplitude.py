"""F2, Chapter 12, fig:sys-amplitude. The error of g from the period at a finite amplitude (sec:sys-finding).

The relative error of g = 4 pi^2 L/T^2, in percent, against the amplitude from 0 to 30 degrees, computed from the exact
period (g_err), without the correction and with the factor (1 + theta0^2/16)^2. Computed from a formula, not measured.
The asserts check the numbers of the caption.
"""

from _f2_12 import g_err

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert (f"{g_err(10):.2f}", f"{g_err(30):.2f}", f"{g_err(30, True):.3f}") == ("-0.38", "-3.39", "-0.054")
assert all(abs(g_err(d / 2, True)) < 0.06 for d in range(61))

ALT = ("A plot of the relative error of g in percent, from -3.6 to 0.4, against the amplitude in degrees from 0 to 30."
       " A red curve, labelled without correction, starts at 0 and bends down to -3.39 at 30 degrees, with a dot at "
       "-0.38 at 10 degrees. A black curve, labelled with the correction, stays on the line at 0 and lies a little "
       "below it at 30 degrees.")


@figure("f2-12-amplitude", size=(FULL, 2.4), aspect="auto", alt=ALT)
def amplitude(c):
    f = ph.Frame(c, (0, 30), (-3.6, 0.4), box=(0, 0, 3.6, 1.9))
    f.axes(r"\theta_0", r"\Delta g/g", r"^\circ", r"\%", xticks=(0, 10, 20, 30), yticks=(-3, -2, -1, 0), grid=False,
           over=0.1)
    c.segment(f(0, 0), f(30, 0), color="muted", width=style.GRID)
    f.curve(lambda d: g_err(d), 0, 30, color="accent")
    c.label(f(17, -2.6), r"\text{without correction}", pos="left", color="accent")
    f.point(10, g_err(10), color="accent", r=2.0)
    f.curve(lambda d: g_err(d, True), 0, 30, color="ink", label=r"\text{with the correction}", at=0.55,
            pos="above")
