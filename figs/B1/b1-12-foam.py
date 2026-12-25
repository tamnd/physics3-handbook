"""B1, Chapter 12, fig:saf-foam, Section 3 (helmets). The shape of the stress against the strain of a rigid foam
squeezed in one direction, a sketch and not a measurement: a straight stiff rise to the yield stress sigma_y at a
strain of 0.04, a plateau where the stress rises slowly, to 1.4 sigma_y at a strain of 0.7, and a steep rise as the
cells close up near 0.9. The shaded area up to a strain of 0.6 is the energy taken up by each cubic metre."""

from phb.figlib import figure
from phb.figlib import physics as ph

EY, E1, ED = 0.04, 0.7, 0.95  # the yield strain, the end of the slow plateau, and the strain where the cells close


def stress(e):
    """The stress in units of the yield stress."""
    if e <= EY:
        return e / EY
    s = 1.0 + 0.4 * (e - EY) / (E1 - EY)
    if e > E1:
        s += 0.25 * ((e - E1) / (ED - e)) ** 1.5
    return s


assert abs(stress(EY) - 1.0) < 1e-12 and abs(stress(E1) - 1.4) < 1e-12 and 3.0 < stress(0.9) < stress(0.905) < 4.0

ALT = ("A graph of the stress against the strain, from 0 to 1, with no numbers on the stress axis. The curve rises "
       "steeply from the origin to the yield stress, marked on the stress axis, at a small strain. It then runs "
       "along a nearly flat plateau that rises slowly up to a strain of about 0.7, and then turns up steeply near "
       "0.9. The area under the curve from 0 to a strain of 0.6 is shaded. The labels along the curve read yield, "
       "plateau and cells flat.")


@figure("b1-12-foam", size=(4.25, 2.4), aspect="auto", alt=ALT)
def foam(c):
    ph.plot_frame(c, 0, 1.0, 0, 4.0, x=r"\varepsilon", y=r"\sigma", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
                  yticks=[1.0], yticklabels=[r"\sigma_\mathrm{y}"], grid=False)
    n = 300
    xs = [0.6 * k / n for k in range(n + 1)]
    c.region([(0, 0)] + [(x, stress(x)) for x in xs] + [(0.6, 0)], color="accent", k=0.75)
    c.function(stress, 0, 0.905, n=600, color="accent", width=1.2)
    c.segment((0, 1.0), (EY, 1.0), color="muted", width=0.4, dash="dashed")
    c.text((EY - 0.01, 1.12), "yield", pos="above right")
    c.text((0.35, 1.3), "plateau", pos="above", halo=True)
    c.text((0.89, 3.2), "cells flat", pos="left", halo=True)
