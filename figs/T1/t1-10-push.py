"""T1, Chapter 10, fig:fre-push. The work of one mole of an ideal gas from 10 bar to 1 bar at 298.15 K.

p = RT/V from 2.48 L to 24.8 L. The area is RT ln 10 = 5.71 kJ. The strip below 1 bar is p0 (24.8 - 2.48) L = 2.23 kJ,
which pushes the air away, and 3.48 kJ are left. Asserted: these areas, also by the trapezium rule on the points drawn.
"""

from _t1_10 import GREY, P0, RT, SOFT, V_BAR, W_GAS, W_PUSH

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N = 600
V1, V2 = V_BAR / 10, V_BAR
VS = [V1 + (V2 - V1) * i / N for i in range(N + 1)]
AREA = sum((RT / VS[i] + RT / VS[i + 1]) / 2 * (VS[i + 1] - VS[i]) for i in range(N)) / 1000
assert abs(AREA - W_GAS) < 2e-3 and round(W_PUSH, 2) == 2.23 and round(W_GAS - W_PUSH, 2) == 3.48 and P0 == 100

ALT = ("A graph of the pressure, from 0 to 10 bars, against the volume, from 0 to 25 litres. The curve starts at 10 "
       "bars and 2.5 litres, falls fast and then slowly, and ends at 1 bar and 24.8 litres. The area under it is cut "
       "by a level line at 1 bar. The strip below the line is grey and marked 2.23 kilojoules. The area between the "
       "line and the curve is coloured and marked 3.48 kilojoules.")


@figure("t1-10-push", size=(WIDE, 2.7), alt=ALT)
def push(c):
    f = ph.Frame(c, (0, 25), (0, 10), box=(0, 0, 3.4, 2.2))
    f.axes("V", "p", "L", "bar", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 1, 2, 4, 6, 8, 10], grid=False, over=0.12)
    pts = f.fn(lambda v: RT / v / 100, V1, V2)
    c.path(list(pts) + [f(V2, 1), f(V1, 1)], color=None, fill=SOFT, closed=True)
    c.polygon([f(V1, 0), f(V2, 0), f(V2, 1), f(V1, 1)], fill=GREY, color=None)
    c.path([f(0, 1), f(25, 1)], color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda v: RT / v / 100, V1, V2, color="accent", width=style.CURVE)
    f.point(V1, 10, r=1.9, color="accent")
    f.point(V2, 1, r=1.9, color="accent")
    c.label(f(5.3, 2.3), r"3.48\,\mathrm{kJ}", pos="center")
    c.label(f(12, 0.5), r"2.23\,\mathrm{kJ}", pos="center", size="footnotesize")
    c.text(f(8.4, 4.6), "for the machine", pos="right", gap=2, size="footnotesize")
    c.path([f(8.3, 4.5), f(6.2, 2.9)], color="ink", width=style.CONSTR)
    c.text(f(17.0, 2.6), "for the air", pos="right", gap=2, size="footnotesize")
    c.path([f(17.6, 2.3), f(16.6, 0.6)], color="ink", width=style.CONSTR)
