"""F1, Chapter 4, fig:dan-amplitude. The period of a pendulum at the amplitude theta0 divided by its period for small
swings, 2K(k)/pi with k = sin(theta0/2), from 0 to 150 degrees. A dashed line marks the factor 1.01, one percent
above the period for small swings.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_04 import amp_factor

XR, YR = (0, 150), (1.0, 1.85)
assert amp_factor(20) < 1.01 < amp_factor(25)

ALT = ("A graph of the period ratio, from 1.0 to 1.8 up, against the amplitude theta zero in degrees, from 0 to "
       "150 across, with grid lines every 0.1 up. A curve in the accent starts flat at 1 and rises slowly, then "
       "faster: it is near 1.07 at 60 degrees, near 1.18 at 90 degrees and near 1.76 at 150 degrees. A grey dashed "
       "horizontal line marked 1 % lies a little above 1.")


@figure("f1-04-amplitude", size=(WIDE, 2.6), alt=ALT)
def amplitude(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1))
    yt = [1.0 + 0.1 * i for i in range(9)]
    f.axes(xlabel=r"$\theta_0$ (°)", ylabel="period ratio", xticks=[0, 30, 60, 90, 120, 150], yticks=yt,
           yticklabels=["1.0", "", "1.2", "", "1.4", "", "1.6", "", "1.8"])
    f.hline(1.01, color="muted", width=0.6, dash="dashed")
    c.text(f(150, 1.01), r"1 \%", pos="above left", gap=2, color="mutedtext")
    c.path([f(t, amp_factor(t)) for t in range(0, 151)], color="accent", width=1.2)
