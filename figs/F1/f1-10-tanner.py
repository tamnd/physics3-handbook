"""F1, Chapter 10, fig:ssm-tanner. The radius of a drop of 1 mm^3 of silicone oil on glass against the time, from
the law of the edge with C = 90 and gs/mu = 0.2 m/s (_f1_10.drop_radius), on log axes, with the angle at the edge at
four times.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import drop_angle, drop_radius

XR, YR = (0.3, 30000), (1, 5)
MARKS = (1, 10, 100, 1000)

ALT = ("A graph on log axes of the radius R of a drop in millimetres, from 1 to 5 up, against the time t in "
       "seconds, from 0.3 to 30000 across. A straight line in the accent rises slowly from about 1.5 mm at 1 s to "
       "about 3.7 mm at 10000 s, and is marked slope 1/10. Four dots on the line at 1, 10, 100 and 1000 s are "
       "marked with the angle at the edge: 23, 12, 5.8 and 2.9 degrees.")


@figure("f1-10-tanner", size=(WIDE, 2.7), alt=ALT)
def tanner(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$R$ (mm)", xticks=[1, 10, 100, 1000, 10000], yticks=[1, 2, 3, 4, 5],
           xticklabels=["1", "10", "100", "1000", "10000"], yticklabels=["1", "2", "3", "4", "5"])
    c.path([f(1, 1e3 * drop_radius(1)), f(10000, 1e3 * drop_radius(10000))], color="accent", width=1.0)
    for t in MARKS:
        f.mark(t, 1e3 * drop_radius(t), r=2.0)
        a = drop_angle(t)
        lab = f"{a:.0f}°" if a >= 10 else f"{a:.1f}°"
        c.text(f(t, 1e3 * drop_radius(t)), lab, pos="above", gap=5)
    c.text(f(3000, 1e3 * drop_radius(3000)), "slope 1/10", pos="below right", gap=6, color="accent")
