"""T1, Chapter 13, fig:rgs-exr-stretch. Three isotherms of the reduced van der Waals equation at low temperature.

p_r = 8 T_r/(3 V_r - 1) - 3/V_r^2 at T_r = 0.95, 27/32 and 0.75. At 27/32 the minimum of the loop just touches p = 0,
as exr:rgs-stretch shows; asserted here.
"""

from _t1_13 import reduced, turns

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

TOUCH = 27 / 32
assert abs(reduced(TOUCH, turns(TOUCH)[0])) < 1e-9 and round(turns(TOUCH)[0], 3) == 0.667

ALT = ("Three isotherms of the van der Waals equation, the reduced pressure from minus 1 to 1.5 against the reduced "
       "volume from 0.4 to 3. At a reduced temperature of 0.95 the loop stays above zero. At 27 over 32 its minimum "
       "touches zero at two thirds. At 0.75 the minimum lies below zero, at about minus 0.8, and that part is "
       "shaded.")


@figure("t1-13-exr-stretch", size=(4.6, 2.6), alt=ALT)
def stretch(c):
    f = ph.Frame(c, (0.3, 3), (-1, 1.5), box=(0, 0, 3.3, 2.05))
    f.axes(r"V_\mathrm{r}", r"p_\mathrm{r}", "", "", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[-1, -0.5, 0, 0.5, 1, 1.5],
           over=0.12)
    c.path([f(0.3, 0), f(3, 0)], color="ink", width=style.CTRL)
    xs = [0.42 + 0.005 * k for k in range(517)]
    neg = [x for x in xs if reduced(0.75, x) < 0]
    c.polygon([f(neg[0], 0), *(f(x, reduced(0.75, x)) for x in neg), f(neg[-1], 0)],
              fill=tint("series1", 0.8), color=None)
    for t, col, dash in ((0.95, "series2", "dashed"), (TOUCH, "ink", "solid"), (0.75, "series1", "solid")):
        d = [(x, reduced(t, x)) for x in xs if reduced(t, x) <= 1.5]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color=col, dash=dash, width=style.VECTOR)
    f.point(2 / 3, 0, color="ink", r=1.9)
    c.label(f(1.9, reduced(0.95, 1.9)), r"T_\mathrm{r} = 0.95", pos="above right", gap=2, color="series2",
            size="footnotesize")
    c.label(f(1.3, reduced(TOUCH, 1.3)), "27/32", pos="above", gap=3, size="footnotesize")
    c.label(f(0.86, reduced(0.75, 0.86)), "0.75", pos="right", gap=4, color="series1", size="footnotesize")
