"""F1, Chapter 12, fig:san-exr-square (exr:san-lab-square). The time by which a neutrino of energy E would arrive
before the light of SN 1987A, eps(E) T with T = 5.10e12 s, for two laws that give the claim of OPERA at 17 GeV:
eps in proportion to E (solid) and to E^2 (dashed), from 5 to 40 MeV on a log axis of time. The dotted line is the
3.04 h by which the first neutrino came before the photographs (lab:san-neutrino-speed), and the two light vertical
lines mark 7.5 MeV and 35.4 MeV, the lowest and the highest energy of Kamiokande II.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame, log_ticks
from _f1_12 import DT_LIGHT, T_SN, eps_power, sn_events

E0, E1 = 5.0, 40.0
KII = [e["energy_mev"] for e in sn_events() if e["detector"] == "Kamiokande II" and not e["background"]]
assert (min(KII), max(KII)) == (7.5, 35.4)
ALT = ("A graph on a log axis of the time by which a neutrino would arrive before the light, from 1 second to 10 to "
       "the 6 seconds up, against the energy of the neutrino from 5 to 40 MeV across. A solid curve, for a speed "
       "above c in proportion to the energy, rises from about 4 times 10 to the 4 seconds to about 3 times 10 to the 5"
       " seconds. A dashed curve, for a speed above c in proportion to the square of the energy, rises from about 11 "
       "seconds to about 700 seconds. A dotted horizontal line near 10 to the 4 seconds marks 3.04 hours. Light "
       "vertical lines mark 7.5 and 35.4 MeV.")


def lead(e, n):
    return eps_power(e, n) * T_SN


@figure("f1-12-exr-square", size=(WIDE, 2.6), alt=ALT)
def exr_square(c):
    f = Frame(c, (E0, E1), (1.0, 1e6), (0.55, 0.4, 3.2, 2.3), logy=True)
    yt, yl = log_ticks(0, 6)
    f.axes(xlabel="energy (MeV)", ylabel="lead over the light (s)", xticks=[5, 10, 20, 30, 40], yticks=yt,
           yticklabels=yl, grid=False)
    f.vline(min(KII))
    f.vline(max(KII))
    es = [E0 + (E1 - E0) * i / 100 for i in range(101)]
    c.path([f(e, lead(e, 1)) for e in es], color="ink", width=style.VECTOR)
    c.path([f(e, lead(e, 2)) for e in es], color="ink", width=style.VECTOR, dash="dashed")
    f.hline(DT_LIGHT, color="accent", width=style.CTRL, dash="dotted")
    c.text(f(E1, DT_LIGHT), f"{DT_LIGHT / 3600:.2f} h", pos="right", gap=3, color="accent")
    c.label(f(E1, lead(E1, 1)), r"\propto E", pos="right", gap=3)
    c.label(f(E1, lead(E1, 2)), r"\propto E^{2}", pos="right", gap=3)
