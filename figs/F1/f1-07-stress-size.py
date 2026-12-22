"""F1, Chapter 7, fig:scl-stress-size. The stress in the thigh bone of a person of 70 kg and 1.75 m who stands on one
leg (the bone wall of 4.0 cm^2), scaled in one shape to other heights: sigma = SIGMA_STAND * H / 1.75 m, on log-log
axes. The dashed line is Haldane's estimate of the stress at which the bone breaks: ten times the weight
of the person on the same bone. Tests on compact bone give about ten times more (morgan2018). The dots mark the person and the giant ten times taller of ex:scl-giant.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_07 import GIANT, PERSON_H, SIGMA_STAND

XR, YR = (0.1, 40.0), (0.05, 200.0)
S_BREAK = 10 * SIGMA_STAND / 1e6                     # MPa, Haldane: the thigh bone breaks under ten times the weight


def sigma(h):
    return SIGMA_STAND / 1e6 * h / PERSON_H


ALT = ("A graph on log axes of the stress sigma in the thigh bone in megapascals, from 0.05 to 200 up, against the "
       "height H in metres, from 0.1 to 40 across. A straight line in the accent rises from the lower left to the "
       "upper right. A dot on it is marked person, and a dot further up is marked giant. A dashed grey horizontal "
       "line, marked Haldane's estimate, passes through the dot of the giant.")


@figure("f1-07-stress-size", size=(FULL, 2.6), alt=ALT)
def stress_size(c):
    f = Frame(c, XR, YR, (0, 0, 4.2, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$H$ (m)", ylabel=r"$\sigma$ (MPa)", xticks=[0.1, 1, 10], yticks=[0.1, 1, 10, 100],
           xticklabels=["0.1", "1", "10"], yticklabels=["0.1", "1", "10", "100"])
    c.path([f(XR[0], S_BREAK), f(XR[1], S_BREAK)], color="muted", width=0.8, dash="dashed")
    c.path([f(XR[0], sigma(XR[0])), f(XR[1], sigma(XR[1]))], color="accent", width=1.2)
    for h, name in ((PERSON_H, "person"), (GIANT * PERSON_H, "giant")):
        f.mark(h, sigma(h), color="ink", r=2.2)
        c.text(f(h, sigma(h)), name, pos="below right", gap=5)
    c.text(f(0.12, S_BREAK), "Haldane's estimate", pos="above right", gap=3, color="mutedtext")
