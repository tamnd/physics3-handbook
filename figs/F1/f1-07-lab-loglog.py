"""F1, Chapter 7, fig:scl-lab-loglog. The simulated readings of lab:scl-singing-ruler: the mean frequency of five
plucks against the free length L, on log-log axes, with bars of one standard uncertainty of the mean. The line in the
accent is the fit by least squares to the logarithms of the five means; the dashed line has the slope -2 and passes
through the point at 10 cm, where the clamp matters least.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_07 import LAB_FIT, LAB_PTS

XR, YR = (0.045, 0.115), (50.0, 260.0)
L10, F10 = LAB_PTS[-1][0], LAB_PTS[-1][1]


def line(L):
    return 10 ** LAB_FIT[2] * L ** LAB_FIT[0]


ALT = ("A graph on log axes of the frequency f in hertz, from 50 to 260 up, against the free length L in "
       "centimetres, from 4.5 to 11.5 across, with ticks at 5, 6, 7, 8 and 10. Five black dots with short vertical "
       "bars fall from about 221 at 5 cm to about 60 at 10 cm and lie on a straight line in the accent marked fit. "
       "A dashed grey line marked slope minus 2 passes through the last dot and runs above the other dots, most at "
       "5 cm. The words simulated readings are at the upper right.")


@figure("f1-07-lab-loglog", size=(WIDE, 2.6), alt=ALT)
def lab_loglog(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$L$ (cm)", ylabel=r"$f$ (Hz)", xticks=[0.05, 0.06, 0.07, 0.08, 0.10],
           yticks=[60, 100, 150, 200], xticklabels=["5", "6", "7", "8", "10"],
           yticklabels=["60", "100", "150", "200"])
    c.path([f(0.047, F10 * (0.047 / L10) ** -2), f(0.11, F10 * (0.11 / L10) ** -2)], color="muted", width=0.8,
           dash="dashed")
    c.path([f(0.047, line(0.047)), f(0.11, line(0.11))], color="accent", width=1.0)
    for L, fm, df in LAB_PTS:
        c.path([f(L, fm - df), f(L, fm + df)], color="ink", width=0.7)
        f.mark(L, fm, color="ink", r=2.0)
    c.text(f(0.065, line(0.065)), "fit", pos="below left", gap=6, color="accent")
    c.text(f(0.055, F10 * (0.055 / L10) ** -2), "slope $-2$", pos="above right", gap=6, color="mutedtext")
    c.text(f(0.115, 260), "simulated readings", pos="below left", gap=4, color="mutedtext")
