"""M2, Chapter 5, fig:chn-lab-energy (sec:chn-beaded-string). The energy stored in the elastic cord of the lab,
E = F_T^2/(2 k_b) with k_b = 6.0 N/m (the stretch is F_T/k_b, and the energy is half the tension times the stretch),
for F_T from 0 to 4.5 N. The band is the safe range from 1 N to 4 N. The dot is the tension of the lab, 2.4 N, with
E = 0.48 J; the hollow dot is the top of the range, 4 N, with E = 1.33 J, 2.8 times as much."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the energy stored in the cord in joules, from 0 to 1.8, against the tension F T in newtons, from "
       "0 to 4.5. A curve rises from the origin, slowly at first and then faster, as a parabola. A shaded band covers "
       "the tensions from 1 to 4 newtons. A dot on the curve at 2.4 newtons is at 0.48 joules, and a hollow dot at 4 "
       "newtons, the edge of the band, is at 1.33 joules, almost three times as high.")

KB = 6.0


def energy(F):
    return F ** 2 / (2 * KB)


@figure("m2-05-lab-energy", size=(FULL * 0.75, 2.4), alt=ALT)
def lab_energy(c):
    f = ph.Frame(c, (0, 4.5), (0, 1.8), box=(0, 0, 3.2, 2.1))
    c.region([f(1, 0), f(4, 0), f(4, 1.8), f(1, 1.8)], color="muted")
    f.axes(r"F_\mathrm{T}", "E", "N", "J", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1.0, 1.5], grid=False)
    f.curve(energy, 0, 4.5, color="accent")
    for F, hollow, text, pos in ((2.4, False, r"0.48\ \mathrm{J}", "left"), (4.0, True, r"1.33\ \mathrm{J}", "left")):
        E = energy(F)
        c.path([f(0, E), f(F, E)], color="muted", width=style.CONSTR, dash="dotted")
        c.path([f(F, 0), f(F, E)], color="muted", width=style.CONSTR, dash="dotted")
        f.point(F, E, r=2.2, hollow=hollow)
        c.label(f(F - 0.1, E), text, pos="above left")
    c.text(f(2.5, 1.62), "safe range", pos="center")
