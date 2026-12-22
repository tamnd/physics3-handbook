"""S14, Chapter 3, fig:acc-stopping-vt. The velocity-time graph of a stop from 30 mph (13.4 m/s).

The numbers are the Highway Code row for 30 mph (_s14_03b, data/S14/highway-code-stopping): a thinking distance of
9 m and a braking distance of 14 m. The car keeps its speed for the thinking time t_r = 9 m / v = 0.671 s, then slows
at a steady rate to rest. A triangle of area 14 m and height v has the base 2 x 14 m / v = 2.09 s, so the car stops
at 2.76 s, and the deceleration is v / 2.09 s = 6.42 m/s^2. The rectangle is the thinking distance and the triangle
is the braking distance.
"""

from _s14_03b import VT_TB, VT_TR, VT_V

from phb.figlib import figure
from phb.figlib import physics as ph

T_END = VT_TR + VT_TB
assert f"{VT_V:.1f} {VT_TR:.2f} {T_END:.2f}" == "13.4 0.67 2.76"
assert abs(VT_V * VT_TR - 9) < 1e-9 and abs(0.5 * VT_V * VT_TB - 14) < 1e-9

ALT = ("A graph of velocity v from 0 to 15 m/s against time t from 0 to 3 s. The line is flat at 13.4 m/s from 0 to "
       "0.67 s and then falls in a straight line to zero at 2.76 s. The rectangle under the flat part is grey and is "
       "marked thinking, 9 m. The triangle under the falling part is shaded and is marked braking, 14 m. Words above "
       "the line mark the hazard seen at the start and the brakes on at the corner.")


@figure("s14-03-stopping-vt", size=(4.6, 2.0), aspect="auto", alt=ALT)
def vt(c):
    f = ph.Frame(c, (0, 3.2), (0, 17))
    f.axes("t", "v", "s", "m/s", xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], yticks=[0, 5, 10, 15],
           xticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5", "3.0"], over=(0.12, 1.2))
    c.region([f(0, 0), f(VT_TR, 0), f(VT_TR, VT_V), f(0, VT_V)], color="muted", k=0.55)
    c.region([f(VT_TR, 0), f(T_END, 0), f(VT_TR, VT_V)], color="accent", k=0.6)
    f.curve(([0, VT_TR, T_END], [VT_V, VT_V, 0]), color="accent")
    c.text(f(VT_TR / 2, 0.62 * VT_V), "thinking", pos="center")
    c.label(f(VT_TR / 2, 0.38 * VT_V), r"9\,\mathrm{m}", pos="center")
    cx = (2 * VT_TR + T_END) / 3
    c.text(f(cx, 0.44 * VT_V), "braking", pos="center")
    c.label(f(cx, 0.22 * VT_V), r"14\,\mathrm{m}", pos="center")
    c.text(f(0.02, VT_V), "hazard seen", pos="above right", gap=3)
    c.text(f(VT_TR, VT_V), "brakes on", pos="right", gap=6)
