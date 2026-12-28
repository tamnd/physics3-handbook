"""R1, Chapter 3, fig:tdl-survival and ex:tdl-fs. The fraction of muons of gamma = 9 left after a fall from the
summit of Mount Washington, 1907 m above sea level, against the height.

A muon at the height h has fallen 1907 - h metres in the time t = (1907 - h)/(beta c) of the ground. The solid curve
is e^{-t/(gamma tau_mu)} (eq:tdl-decay-moving) and the dashed curve e^{-t/tau_mu}; at sea level they are 0.723 and
0.054 (_r1_03). The dot with its error bar is the measured fraction (408 - 11)/(563 - 13) = 0.722 +- 0.021
[frisch1963]. The moving figure tdl-muon-fall lets the reader change gamma.
"""

from _r1_03 import B_FS, C, F_ERR, F_MEAS, G_FS, H_FS, S_DIL, S_NO, survival

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def left(h: float, g: float) -> float:
    """The fraction left at the height h (m) for the Lorentz factor g, or 1 at rest (g = 1)."""
    return survival((H_FS - h) / (B_FS * C), g)


assert round(left(0.0, G_FS), 3) == round(S_DIL, 3) == 0.723 and round(left(0.0, 1.0), 3) == round(S_NO, 3)

ALT = ("A graph of the fraction of muons left, from 0 to 1, against the height above sea level, from 0 to 2000 "
       "metres. Both curves start at 1 at the summit, 1907 metres, and fall towards sea level on the left. The solid "
       "curve, with time dilation for gamma equal to 9, falls gently to 0.72 at sea level. The dashed curve, without "
       "dilation, falls steeply to 0.05. A dot with a short error bar at sea level, at 0.722, marks the measurement of "
       "Frisch and Smith and lies on the solid curve.")


@figure("r1-03-survival", size=(FULL, 2.5), aspect="auto", alt=ALT)
def survival_plot(c):
    f = ph.Frame(c, (-100, 2000), (0, 1.0), box=(0, 0, 3.6, 1.9))
    f.axes("h", r"N/N_0", xunit="m", xticks=[0, 500, 1000, 1500, 2000], yticks=[0, 0.25, 0.5, 0.75, 1.0])
    f.curve(lambda h: left(h, G_FS), 0, H_FS, color="accent", n=120)
    f.curve(lambda h: left(h, 1.0), 0, H_FS, color="ink", width=style.VECTOR, dash="dashed", n=200)
    f.point(H_FS, 1.0, color="ink", r=2.2)
    c.text(f(H_FS, 1.0), "summit", pos="below right", gap=4)
    c.text(f(300, left(300, G_FS)), "with dilation", pos="below right", color="accent", gap=4)
    c.text(f(1300, left(1300, 1.0)), "without dilation", pos="above left", gap=3)
    f.errorbars([0.0], [F_MEAS], yerr=[F_ERR], color="ink", r=2.4)
    c.text(f(0.0, F_MEAS), "measured", pos="below right", gap=7)
