"""S14, Chapter 5, fig:tdm-range-height. The range R = v sqrt(2h/g) of a horizontal launch against the height h of the
launch point above a level floor, with no air, for the launch speeds 1.0, 1.5 and 2.0 m/s (RANGE_VS of _s14_05b).
Each curve grows as sqrt(h): four times the height gives twice the range. The dot is the ball of ex:tdm-table-ball,
h = 0.80 m and v = 1.5 m/s, R = 0.606 m.
"""

from _s14_05b import LAUNCH_H, LAUNCH_R, RANGE_VS, range_of

from phb.figlib import figure, style
from phb.figlib import physics as ph

HMAX = 1.2
assert f"{range_of(2.0, HMAX):.3f}" == "0.989"

ALT = ("A graph of the range R in metres, from 0 to 1, against the height h in metres, from 0 to 1.2. Three "
       "curves start at the origin, rise steeply and then more slowly, marked 1.0 m/s, 1.5 m/s and 2.0 m/s from "
       "the lowest to the highest. A dot on the middle curve at h = 0.8 m and R of about 0.6 m has dashed lines "
       "to both axes.")


@figure("s14-05-range-height", size=(4.4, 2.6), aspect="auto", alt=ALT)
def range_height(c):
    f = ph.Frame(c, (0, HMAX), (0, 1.0))
    f.axes("h", "R", "m", "m", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           over=(0.06, 0.06))
    for i, v in enumerate(RANGE_VS):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        f.curve(lambda h, v=v: range_of(v, h), 0, HMAX, n=240, color=col, dash=dash)
        c.label(f(HMAX, range_of(v, HMAX)), rf"{v:.1f}\,\mathrm{{m/s}}", pos="right", gap=3, color=col)
    c.path([f(LAUNCH_H, 0), f(LAUNCH_H, LAUNCH_R), f(0, LAUNCH_R)], color="ink", width=style.CONSTR, dash="dashed")
    f.point(LAUNCH_H, LAUNCH_R, r=2.4)
