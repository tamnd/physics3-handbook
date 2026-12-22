"""S14, Chapter 7, fig:snd-a-against-m, the still of the moving figure snd-a-against-m. Part B of the class experiment
(SIMULATED, B_MASSES and B_A in _s14_07a.py): the pull about 0.40 N on 0.50 to 1.50 kg, error bars 0.02 m/s^2.
(a) The acceleration against the mass, with the curve a = k/m, k = 0.398 N the slope of FIT_B. (b) The acceleration
against 1/m, with the least squares line FIT_B (slope 0.398, intercept 0.001 m/s^2).
"""

from _s14_07a import B_A, B_INV, B_MASSES, ERR, FIT_B

from phb.figlib import figure
from phb.figlib import physics as ph

K, A0 = FIT_B
assert f"{K:.3f} {A0:.3f}" == "0.398 0.001"
assert max(B_A) + ERR < 1.0 and max(B_INV) < 2.2

ALT = ("Two graphs of the acceleration a in metres per second squared, from 0 to 1.0. (a) Against the mass m in "
       "kilograms, from 0 to 1.6: five dots with short error bars at 0.50, 0.75, 1.00, 1.25 and 1.50 kg fall along "
       "a curve that drops steeply and then less steeply. (b) Against 1/m in inverse kilograms, from 0 to 2.2: the "
       "same five dots lie close to a straight line that starts at the origin.")


@figure("s14-07-a-against-m", size=(5.2, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def a_against_m(a, b):
    yt = dict(yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"])
    f = ph.Frame(a, (0, 1.6), (0, 1.0))
    f.axes("m", "a", "kg", "m/s^2", xticks=[0, 0.5, 1.0, 1.5], xticklabels=["0", "0.5", "1.0", "1.5"],
           over=(0.12, 0.06), **yt)
    f.curve(lambda m: K / m, K / 0.98, 1.58, color="accent")
    f.errorbars(B_MASSES, B_A, yerr=ERR, r=1.8)

    g = ph.Frame(b, (0, 2.2), (0, 1.0))
    g.axes("1/m", "a", "kg^{-1}", "m/s^2", xticks=[0, 0.5, 1.0, 1.5, 2.0],
           xticklabels=["0", "0.5", "1.0", "1.5", "2.0"], over=(0.12, 0.06), **yt)
    g.curve(lambda x: K * x + A0, 0, 2.15, color="accent")
    g.errorbars(B_INV, B_A, yerr=ERR, r=1.8)
