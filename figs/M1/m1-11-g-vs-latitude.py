"""M1, Chapter 11, fig:g-vs-latitude. The normal gravity at sea level against the latitude, from the formula of the
Geodetic Reference System 1980 (refs/moritz2000.yaml): g = 9.780327 (1 + 0.0053024 sin^2 L - 0.0000058 sin^2 2L)
m/s^2. Dashed: the value at the poles minus the part of the centripetal acceleration along the vertical,
omega^2 a cos^2 L, with omega = 7.292115e-5 rad/s and a = 6 378 137 m. The gap between the curves is the effect of the
flattened shape: 0.018 m/s^2 at the equator."""

import math

from _m1_11 import Frame

from phb.figlib import WIDE, figure, style

OMEGA, A = 7.292115e-5, 6378137.0


def normal(lat):
    s = math.sin(math.radians(lat))
    s2 = math.sin(math.radians(2 * lat))
    return 9.780327 * (1 + 0.0053024 * s * s - 0.0000058 * s2 * s2)


G_POLE = normal(90)
W2A = OMEGA ** 2 * A


def spin_only(lat):
    return G_POLE - W2A * math.cos(math.radians(lat)) ** 2


assert f"{normal(0):.3f}" == "9.780" and f"{G_POLE:.3f}" == "9.832" and f"{normal(45):.3f}" == "9.806"
assert f"{W2A:.4f}" == "0.0339" and f"{spin_only(0) - normal(0):.3f}" == "0.018"

ALT = ("A graph of the gravity at sea level against the latitude, from 0 degrees at the equator to 90 degrees at the "
       "poles. The solid curve grows from 9.780 metres per second squared at the equator to 9.832 at the poles, "
       "fastest near 45 degrees. A dashed curve, the value at the poles minus the effect of the rotation alone, "
       "starts at 9.798 at the equator and meets the solid curve at the poles. The gap of 0.018 at the equator is "
       "the effect of the flattened shape; the rest, 0.034, is the effect of the rotation.")


@figure("m1-11-g-vs-latitude", size=(WIDE, 2.3), alt=ALT)
def latitude(c):
    F = Frame(c, (0, 90), (9.775, 9.835), (0, 0, 3.4, 1.9))
    F.axes(xlabel=r"\lambda / {}^\circ", ylabel=r"g / (\mathrm{m/s^2})", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[9.78, 9.79, 9.80, 9.81, 9.82, 9.83], yticklabels=["9.78", "9.79", "9.80", "9.81", "9.82", "9.83"],
           over=0.25)
    c.path(F.fn(spin_only, 0, 90), color="ink", width=style.VECTOR, dash="dashed")
    c.curve(F.fn(normal, 0, 90), color="accent")
    c.point(F(0, normal(0)), color="accent")
    c.point(F(90, G_POLE), color="accent")
    c.label(F(20, 9.7795), r"9.780", pos="right", size="small", gap=0)
    c.label(F(90, G_POLE), r"9.832", pos="below", size="small", gap=6)
    c.arrow(F(4, normal(0)), F(4, spin_only(0)), color="ink", width=style.VECTOR, both=True)
    c.text(F(5, (normal(0) + spin_only(0)) / 2), "shape", pos="right", size="small")
    c.arrow(F(10, spin_only(10)), F(10, G_POLE), color="mutedtext", width=style.VECTOR, both=True)
    c.text(F(11, 9.822), "rotation", pos="right", size="small", color="mutedtext")
    c.helper(F(0, G_POLE), F(90, G_POLE))
