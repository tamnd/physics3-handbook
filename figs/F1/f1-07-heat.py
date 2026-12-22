"""F1, Chapter 7, fig:scl-heat. The heat made in the volume (proportional to L^3) and the heat lost through the
surface (proportional to L^2, at one temperature), for bodies of one shape, in units of their common value at the
size where they cross, on log-log axes. The slopes are 3 and 2.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, pow10

XR, YR = (0.1, 10.0), (1e-3, 1e3)

ALT = ("A graph on log axes of a power P, from 10 to the minus 3 up to 1000, against the size L, from 0.1 to 10 "
       "across, both in relative units. A steep straight line in the accent, marked made in the volume, and a "
       "less steep black line, marked lost through the surface, cross at a dot at L = 1. To the left of the crossing the "
       "black line is higher; to the right the accent line is higher.")


@figure("f1-07-heat", size=(FULL, 2.6), alt=ALT)
def heat(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$L$", ylabel=r"$P$", xticks=[0.1, 1, 10], yticks=[1e-3, 1e-1, 10, 1e3],
           xticklabels=["0.1", "1", "10"], yticklabels=[f"${pow10(k)}$" for k in (-3, -1, 1, 3)])
    c.path([f(0.1, 1e-3), f(10, 1e3)], color="accent", width=1.2)
    c.path([f(0.1, 1e-2), f(10, 1e2)], color="ink", width=1.0)
    f.mark(1, 1, color="ink", r=2.0)
    c.text(f(4.0, 4.0**3), "made in the volume", pos="above left", gap=6, color="accent")
    c.text(f(0.4, 0.4**2), "lost through the surface", pos="above left", gap=6)
