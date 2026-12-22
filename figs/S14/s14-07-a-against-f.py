"""S14, Chapter 7, fig:snd-a-against-f. Part A of the class experiment (SIMULATED, A_F and A_A in _s14_07a.py): the
acceleration against the mean pull at the mass 0.500 kg, five points with error bars of 0.02 m/s^2, and the least
squares line (FIT_A, slope 1.98 m/s^2 for each newton, intercept 0.005 m/s^2) drawn from F = 0.
"""

from _s14_07a import A_A, A_F, ERR, FIT_A

from phb.figlib import figure
from phb.figlib import physics as ph

B, A0 = FIT_A
assert f"{B:.2f} {A0:.3f}" == "1.98 0.005" and A0 < ERR
assert max(A_A) + ERR < 1.1 and max(A_F) < 0.55

ALT = ("A graph of the acceleration a in metres per second squared, from 0 to 1.0, against the pull F in newtons, "
       "from 0 to 0.5. Five dots with short vertical error bars, at pulls near 0.1, 0.2, 0.3, 0.4 and 0.5 N, lie "
       "close to a straight line that starts at the origin, marked slope 1.98 m/s squared per N.")


@figure("s14-07-a-against-f", size=(4.6, 2.4), aspect="auto", alt=ALT)
def a_against_f(c):
    f = ph.Frame(c, (0, 0.55), (0, 1.1))
    f.axes("F", "a", "N", "m/s^2", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], over=(0.03, 0.06))
    f.curve(lambda x: B * x + A0, 0, 0.53, color="accent")
    f.errorbars(A_F, A_A, yerr=ERR, r=1.8)
    c.label(f(0.33, B * 0.33 + A0), r"\text{slope } 1.98\,\mathrm{(m/s^2)/N}", pos="below right", color="accent",
            gap=7)
