"""M1, Chapter 11, fig:g-vs-height. The field g = g_s R^2/(R + h)^2 against the height h, with g_s = 9.81 m/s^2 and the
mean radius R = 6371 km. Dashed: the straight line g_s (1 - 2h/R), good near the ground. Dots: the International Space
Station at 420 km (8.63 m/s^2, 0.880 of g_s), the navigation satellites (GPS) at about 20 200 km, and the geostationary
orbit at 35 786 km."""

from _m1_11 import G_SURF, R_MEAN, Frame

from phb.figlib import WIDE, figure, style

R = R_MEAN / 1e3


def g(h):
    return G_SURF * (R / (R + h)) ** 2


ORBITS = [("ISS", 420.0), ("GPS", 20200.0), ("geostationary", 35786.0)]
assert f"{g(420):.3g}" == "8.63" and f"{g(420) / G_SURF:.3f}" == "0.880"
assert f"{g(20200):.2f}" == "0.56" and f"{g(35786):.2f}" == "0.22"

ALT = ("A graph of the field of gravity against the height above the ground, from 0 to 40 000 kilometres. The curve "
       "falls from 9.81 metres per second squared at the ground: to 8.63 at the space station, 420 kilometres up, to "
       "0.56 at the navigation satellites, 20 200 kilometres up, and to 0.22 at the geostationary orbit, 35 786 "
       "kilometres up. A dashed straight line follows the curve near the ground and falls to zero at 3186 "
       "kilometres.")


@figure("m1-11-g-vs-height", size=(WIDE, 2.3), alt=ALT)
def height(c):
    F = Frame(c, (0, 40000), (0, 10), (0, 0, 3.4, 1.9))
    F.axes(xlabel=r"h / \mathrm{km}", ylabel=r"g / (\mathrm{m/s^2})", xticks=[0, 10000, 20000, 30000, 40000],
           xticklabels=["0", "10\\,000", "20\\,000", "30\\,000", "40\\,000"], yticks=[0, 2, 4, 6, 8, 10],
           over=0.25)
    c.path(F.fn(lambda h: G_SURF * (1 - 2 * h / R), 0, R / 2), color="ink", width=style.VECTOR, dash="dashed")
    c.curve(F.fn(g, 0, 40000, n=400), color="accent")
    for name, h in ORBITS:
        c.point(F(h, g(h)), color="accent", r=2.2)
    c.label(F(420, g(420)), r"\text{ISS: } 8.63", pos="right", size="small", gap=6)
    c.label(F(20200, g(20200)), r"\text{GPS: } 0.56", pos="above", size="small", gap=12)
    c.label(F(35786, g(35786)), r"\text{geostationary: } 0.22", pos="above left", size="small", gap=5)
    c.label(F(R / 2, 0), r"g_\text{s}(1 - 2h/R)", pos="above right", size="small", gap=4)
