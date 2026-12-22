"""S14, Chapter 9, fig:wgt-lab-accel (lab:wgt-phone-lift, SIMULATED). The acceleration of the lift from the phone
(phyphox "Elevator", the z component of the linear acceleration, 25 readings each second) against the time, for the
ride up five floors (LAB of _s14_09b). The thin line joins the readings; each thick short line is the mean of the
readings in one stage (WIN of _s14_09b): at rest 0.02, the flat top of the speeding up 0.93, the steady part 0.03, the
flat bottom of the slowing -0.86, at rest again 0.03 m/s^2.
"""

from _s14_09b import LAB_A, LAB_END, LAB_MEANS, LAB_TA, WIN

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert len(LAB_TA) == 500 and -1.2 < LAB_A.min() and LAB_A.max() < 1.2

ALT = ("A graph of the acceleration in metres per second squared, from minus 1.2 to 1.2, against the time in seconds, "
       "from 0 to 20. A thin jagged line stays near 0 for the first 3 seconds, marked at rest. It then rises to a flat "
       "top near 0.9, marked speeding up, and falls back to near 0. It stays near 0 until 13 seconds, marked steady. "
       "Then it falls to a flat bottom near minus 0.9, marked slowing, comes back to near 0 at about 15 seconds, and "
       "stays there, marked at rest. A short thick line lies along the middle of each stage.")

NAMES = {"rest": ("at rest", "above"), "up": ("speeding up", "right"), "steady": ("steady", "above"),
         "slow": ("slowing", "right"), "after": ("at rest", "above")}


@figure("s14-09-lab-accel", size=(5.0, 2.6), aspect="auto", alt=ALT)
def lab_accel(c):
    f = ph.Frame(c, (0, LAB_END + 0.5), (-1.2, 1.2), box=(0.0, 0.0, 4.0, 2.0))
    f.axes("t", "a", "s", "m/s^2", xticks=range(0, 21, 2), yticks=[-1, -0.5, 0, 0.5, 1], over=(0.05, 0.08))
    c.path([f(t, a) for t, a in zip(LAB_TA, LAB_A)], color="ink!45", width=style.CONSTR)
    for k, (t0, t1) in WIN.items():
        m = LAB_MEANS[k][0]
        c.path([f(t0, m), f(t1, m)], color="accent", width=2.2)
        name, pos = NAMES[k]
        if pos == "right":                          # beside the short flat top or bottom
            c.text(f(t1 + 0.3, m), name, pos="right", gap=1)
        else:
            c.text(f((t0 + t1) / 2, m + 0.17), name, pos="above", gap=1)
