"""Q1, Chapter 4, fig:pho-v0-nu. The stopping potential against the frequency for potassium, from Einstein's
equation with the work function 2.30 eV of Michaelson (1977): zero below the threshold frequency 5.56e14 Hz, then a
straight line of slope h/e."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import H_E, WF, threshold  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NU0 = threshold(WF["K"]) / 1e14


def v0(nu: float) -> float:
    """The stopping potential (V) at the frequency nu (1e14 Hz)."""
    return max(0.0, H_E * nu * 1e14 - WF["K"])


assert f"{NU0:.2f}" == "5.56" and f"{v0(12):.2f}" == "2.66"

ALT = ("A plot of the stopping potential V0 in volts, from 0 to 3, against the frequency nu of the light from 0 "
       "to 12 times 10 to the 14 hertz. The potential is zero from 0 up to the threshold nu0 at 5.56 times 10 to "
       "the 14 hertz, where the words no electrons are written above the axis. From nu0 a straight line rises to "
       "2.66 volts at 12 times 10 to the 14 hertz; it is labelled slope h over e.")


@figure("q1-04-v0-nu", size=(WIDE, 2.4), alt=ALT)
def v0_nu(c):
    g = ph.Frame(c, (0, 12), (0, 3), box=(0, 0, 5.0, 2.8))
    g.axes(r"\nu", r"V_0", r"10^{14}\ \mathrm{Hz}", "V", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 1, 2, 3])
    g.curve(v0, NU0, 12, color="accent", n=2)
    c.segment(g(0, 0), g(NU0, 0), color="accent", width=style.CURVE)
    g.point(NU0, 0, color="accent", r=2.2)
    c.label(g(NU0, 0), r"\nu_0", pos="above left", color="accent")
    c.text(g(NU0 / 2, 0.35), "no electrons", pos="center", size="footnotesize")
    c.text(g(8.6, v0(8.6)), "slope $h/e$", pos="above left")
