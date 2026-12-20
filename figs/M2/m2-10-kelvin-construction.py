"""M2, Chapter 10, fig:dsp-kelvin-construction. The boat moves from O to B (the distance U t) along the track. A wave
made at O that keeps its place in the pattern moves at an angle theta to the track with v_p = U cos(theta): in the
time t its crest reaches P, on the circle with the diameter OB (the angle OPB is a right angle), and the crest line
is PB. Its energy moves at v_g = v_p/2 and is only at E, half way from O to P. For all theta the points E lie on a
circle of radius U t/4 with its centre at 3 U t/4 behind B. The wake is the cone from B that touches this circle:
sin(theta_K) = (U t/4)/(3 U t/4) = 1/3, theta_K = 19.47 deg."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _m2_10c import HALF_ANGLE

ALT = ("A boat moved along a straight track from a point O to its present place B. A large circle has the segment "
       "from O to B as its diameter: the crests of waves made at O reach this circle. A small circle, a quarter of "
       "the distance across, sits three quarters of the way back from B: the energy of the waves reaches only "
       "this circle, half way along each line from O. Two lines from B touch the small circle. Each makes an "
       "angle of 19.47 degrees with the track, so the wake has a full angle of about 39 degrees.")

L = 4.0
assert abs(math.degrees(math.asin((L / 4) / (3 * L / 4))) - HALF_ANGLE) < 1e-9


@figure("m2-10-kelvin-construction", size=(FULL, 2.9), alt=ALT)
def construction(c):
    O, B = np.array([-L, 0.0]), np.array([0.0, 0.0])
    c.path([(-L - 0.6, 0), (0.9, 0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.circle((-L / 2, 0), L / 2, color="ink", width=style.CTRL, dash="dashed")
    c.circle((-3 * L / 4, 0), L / 4, color="accent", width=style.VECTOR, fill=tint("accent", 0.88))
    a = math.radians(HALF_ANGLE)
    r = math.sqrt(8) * L / 4
    for s in (1, -1):
        T = np.array([-r * math.cos(a), s * r * math.sin(a)])
        c.path([B, B + 1.75 * (T - B)], color="accent", width=style.CURVE)
    T = np.array([-r * math.cos(a), r * math.sin(a)])
    c.right_angle(T, B, (-3 * L / 4, 0))
    c.path([T, (-3 * L / 4, 0)], color="accent", width=style.CONSTR)
    th = math.radians(50)
    P = O + L * math.cos(th) * np.array([math.cos(th), math.sin(th)])
    E = O + L * math.cos(th) / 2 * np.array([math.cos(th), math.sin(th)])
    c.path([O, P], color="ink", width=style.CTRL)
    c.path([P, B], color="ink", width=style.VECTOR)
    c.right_angle(P, O, B)
    c.angle(O, (0, 0), P, label="\\theta", r=16)
    c.angle(B, T, (-L, 0), label="\\theta_\\mathrm{K}", r=40)
    c.point(O, "O", pos="below left")
    c.point(B, "B", pos="below right")
    c.point(P, "P", pos="above")
    c.point(E, "E", pos="above left", color="accent")
    c.label((P + B) / 2, "\\text{crest}", pos="below left")
    c.label((O + E) / 2 + np.array([-0.03, 0.0]), "v_\\mathrm{g}t", pos="above left", size="footnotesize")
    c.label((E + P) / 2, "v_\\mathrm{p}t = Ut\\cos\\theta", pos="above left", gap=10)
    c.arrow((0.15, 0.0), (0.85, 0.0), color="ink", label="U", pos="above")
    c.path([O - (0, 0.35), B - (0, 0.35)], color="ink", width=style.CONSTR, arrow="<->")
    c.label((-L / 2, -0.35), "Ut", pos="below")
