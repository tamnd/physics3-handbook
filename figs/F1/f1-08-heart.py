"""F1, Chapter 8, fig:bio-heart. The resting heart rate of mammals against the mass by the law of Brody (1945),
f = 217 (m/kg)^(-0.27) beats per minute, on log-log axes, with the house mouse, the person, the African elephant and
the blue whale marked at the adult masses of AnAge. The law is a fit to measured animals; the marks are the values
of the law, not measurements.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import ELEPHANT, HUMAN, MOUSE, WHALE, heart_rate

XR, YR = (1e-2, 1e6), (3.0, 1500.0)
MARKS = [(MOUSE, "mouse"), (HUMAN, "person"), (ELEPHANT, "elephant"), (WHALE, "blue whale")]

ALT = ("A graph on log axes of the heart rate f in beats per minute, from 3 to 1500 up, against the mass m in "
       "kilograms, from 0.01 to one million across. A straight line in the accent falls from about 750 at 0.01 kg "
       "to about 5 at one million kilograms. Four dots on the line are marked mouse, near 600, person, near 70, "
       "elephant, near 20, and blue whale, near 9.")


@figure("f1-08-heart", size=(WIDE, 2.5), alt=ALT)
def heart(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.0), logx=True, logy=True)
    xt, xl = log_ticks(-2, 6)
    f.axes(xlabel=r"$m$ (kg)", ylabel=r"$f$ (min$^{-1}$)", xticks=xt[::2], yticks=[10, 100, 1000],
           xticklabels=xl[::2], yticklabels=["10", "100", "1000"])
    c.path([f(1.2e-2, heart_rate(1.2e-2)), f(8e5, heart_rate(8e5))], color="accent", width=1.0)
    for row, name in MARKS:
        m = row[3]
        f.mark(m, heart_rate(m), color="ink", r=2.2)
        c.text(f(m, heart_rate(m)), name, pos="above right", gap=5)
