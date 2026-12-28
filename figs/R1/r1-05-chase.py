"""R1, Chapter 5, fig:std-chase and ex:std-chase. A signal after a ship, on the diagram of the Earth, in years and light
years.

The ship leaves at 0.8c, x = 0.8 ct, and its clock runs slow by gamma = 5/3, so its year k is the event
(4k/3, 5k/3); dots for k = 1, 2, 3 with the readings. The signal leaves the Earth at ct = 1 along x = ct - 1 and meets
the ship at (4, 5) (CT_MEET of _r1_05), when its clock reads 3. The answer runs back along x = 4 - (ct - 5) and
reaches the Earth at ct = 9. The names of the axes carry their units.
"""

from _r1_02 import gamma

from _r1_05 import B_SHIP, CT_MEET, axes_st, light, ticks_st

from phb.figlib import figure, style

G = gamma(B_SHIP)
X_MEET = B_SHIP * CT_MEET
CT_BACK = CT_MEET + X_MEET
TOP = 9.6
assert abs(X_MEET - 4) < 1e-12 and abs(CT_BACK - 9) < 1e-12

ALT = ("A spacetime diagram of the frame of the Earth, with x across from 0 to 5 light years and c t up from 0 to 9 "
       "years. The world line of the Earth runs up the time axis. The world line of the ship leaves the origin and "
       "leans to the right. Dots on it mark the years 1, 2 and 3 of the clock of the ship; they are farther apart "
       "than the years on the time axis. A ray of light leaves the Earth at c t equal to 1 and meets the ship at x "
       "equal to 4 and c t equal to 5, at the dot for year 3. A second ray runs back from there to the Earth and "
       "arrives at c t equal to 9.")


@figure("r1-05-chase", size=(3.0, 3.4), alt=ALT)
def chase(c):
    c.view(-1.0, 9.2, -0.9, TOP + 0.6)
    axes_st(c, -0.4, 5.7, -0.4, TOP, xname="", yname="")
    c.text((5.95, 0.0), "$x$ (light years)", pos="right", gap=3)
    c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
    ticks_st(c, xs=(1, 2, 3, 4, 5), ys=(1, 2, 3, 4, 5, 6, 7, 8, 9))
    c.path([(0.0, 0.0), (0.0, TOP)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (B_SHIP * 7.0, 7.0)], color="accent", width=style.CURVE)
    light(c, (0.0, 1.0), (X_MEET, CT_MEET))
    light(c, (X_MEET, CT_MEET), (0.0, CT_BACK))
    for k in (1, 2, 3):
        p = (B_SHIP * G * k, G * k)
        c.point(p, color="accent", r=2.2)
        c.label(p, str(k), pos="right", color="accent", gap=4)
    c.point((0.0, 1.0), color="ink", r=2.0)
    c.point((0.0, CT_BACK), color="ink", r=2.0)
    c.text((B_SHIP * 7.0, 7.0), "ship", pos="above", color="accent", gap=3)
    c.text((2.0, 3.0), "signal", pos="above left", gap=2)
    c.text((2.0, 7.0), "answer", pos="above right", gap=2)
