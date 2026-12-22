"""F1, Chapter 4, fig:dan-lab-loglog. The simulated periods of lab:dan-pendulum-exponent, the mean of three times of
10 swings divided by 10, against the length, on log-log axes, with the line of the fit by least squares to the
logarithms (slope 0.497). A dotted guide marks the period T1 of the line at 1 m.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_04 import L_ICPT, L_SLOPE, LAB_T, T1

XR, YR = (0.15, 2.0), (0.8, 3.0)


def line(L):
    return 10**L_ICPT * L**L_SLOPE


ALT = ("A graph on log axes of the period in seconds, from 0.8 to 3 up, against the length in metres, from 0.15 to "
       "2 across. Five dots at 0.2, 0.5, 0.8, 1.1 and 1.5 metres lie on a straight line in the accent marked fit. "
       "Dotted lines from 1 metre on the length axis and from the line at that length to the period axis mark T one. "
       "The words simulated readings are at the lower right.")


@figure("f1-04-lab-loglog", size=(WIDE, 2.6), alt=ALT)
def lab_loglog(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    f.axes(xlabel="L (m)", ylabel="T (s)", xticks=[0.2, 0.5, 1, 2], yticks=[1, 1.5, 2, 3],
           xticklabels=["0.2", "0.5", "1", "2"], yticklabels=["1", "1.5", "2", "3"])
    c.path([f(0.17, line(0.17)), f(1.9, line(1.9))], color="accent", width=1.0)
    f.vline(1.0, color="muted", width=0.6, dash="dotted", y1=T1)
    f.hline(T1, color="muted", width=0.6, dash="dotted", x1=1.0)
    c.label(f(0.15, T1), "T_1", pos="above right", gap=2, color="mutedtext")
    for L, t in LAB_T:
        f.mark(L, t, color="ink", r=2.0)
    c.text(f(1.5, line(1.5)), "fit", pos="above left", gap=6, color="accent")
    c.text(f(2.0, 0.8), "simulated readings", pos="above left", gap=4, color="mutedtext")
