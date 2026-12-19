"""M1, Chapter 13, fig:plumb-deviation-vs-latitude. (a) The angle delta = (Omega^2 R / 2 g0) sin 2 lambda between the
plumb line and the line to the centre of a round Earth, against the latitude. (b) The free fall g at sea level
against the latitude: the round model g0 - Omega^2 R cos^2 lambda with g0 = 9.81 m/s^2, and the normal gravity of
the reference Earth GRS 80 from the formula of Somigliana with the constants of moritz2000. The model has 65 percent
of the rise from the equator to the pole; the flat shape of the Earth gives the rest."""

import math

from phb.figlib import FULL, figure, style

from _m1_13 import CF_EQ, G, GAMMA_EQ, GAMMA_POLE, Frame, plumb_dev

ALT = ("Two graphs against the latitude from 0 to 90 degrees. Left: the angle of the plumb line from the line to the "
       "centre, a hump that is zero at the equator and at the pole and largest, 0.099 degrees, at 45 degrees. Right: "
       "the free fall at sea level. A dashed line, the round model, rises from 9.776 metres per second squared at the "
       "equator to 9.810 at the pole. A solid line, the reference Earth GRS 80, rises from 9.780 to 9.832, more "
       "steeply, with the same shape.")

K_SOM = 0.001931851353     # the constant k of the formula of Somigliana for GRS 80 (moritz2000)
E2 = 0.00669438002290      # the square of the first eccentricity of GRS 80


def model(lat):
    return G - CF_EQ * math.cos(math.radians(lat)) ** 2


def grs80(lat):
    s2 = math.sin(math.radians(lat)) ** 2
    return GAMMA_EQ * (1 + K_SOM * s2) / math.sqrt(1 - E2 * s2)


assert abs(grs80(90) - GAMMA_POLE) < 2e-6 and abs(model(0) - 9.776) < 0.0005 and abs(model(90) - 9.810) < 1e-9
assert abs((model(90) - model(0)) / (grs80(90) - grs80(0)) - 0.65) < 0.005


@figure("m1-13-plumb-deviation-vs-latitude", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def plumb(a, b):
    f = Frame(a, (0, 90), (0, 0.12), (0.0, 0.0, 4.2, 2.4))
    f.axes(xlabel="\\lambda\\,(^\\circ)", ylabel="\\delta\\,(^\\circ)", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[0, 0.05, 0.1], yticklabels=["0", "0.05", "0.10"])
    a.curve(f.fn(lambda x: math.degrees(plumb_dev(x)), 0, 90))
    top = math.degrees(plumb_dev(45))
    assert abs(top - 0.099) < 0.0005
    a.point(f(45, top), color="accent", r=2.0)
    a.label(f(45, top), "0.099^\\circ", pos="above", gap=3)
    a.caption = "the tilt of the plumb line"
    f = Frame(b, (0, 90), (9.77, 9.84), (0.0, 0.0, 4.2, 2.4))
    f.axes(xlabel="\\lambda\\,(^\\circ)", ylabel="g\\,(\\mathrm{m/s^2})", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[9.78, 9.80, 9.82, 9.84], yticklabels=["9.78", "9.80", "9.82", "9.84"], xat=9.77)
    b.curve(f.fn(grs80, 0, 90))
    b.curve(f.fn(model, 0, 90), color="ink", width=style.VECTOR, dash="dashed")
    b.text(f(62, grs80(62)), "GRS 80", pos="above left", color="accent")
    b.text(f(55, model(55)), "round model", pos="below right")
    b.caption = "the free fall at sea level"
