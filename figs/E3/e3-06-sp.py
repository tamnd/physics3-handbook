"""E3, Chapter 6, fig:frs-sp. The reference directions of the fields for s- and p-polarization (sec:frs-boundary), with
theta_1 = 50 degrees, n1 = 1.00 and n2 = 1.50, so that theta_2 = 30.7 degrees (asserted). The conventions of _e3_06:
material 1 above, x to the right, z down, y out of the page.
(a) s: E of each wave points out of the page (+y, a circled dot); H lies in the page along k x E, so (in page vectors)
H_I ~ (-cos t1, -sin t1), H_R ~ (cos t1, -sin t1), H_T ~ (-cos t2, -sin t2) (asserted with the cross product).
(b) p: E lies in the page, e_I = (cos t1, sin t1), e_R = (cos t1, -sin t1), e_T = (cos t2, sin t2), each at a right
angle to its wave vector (asserted); H = k x E points out of the page for I and T and into it for R (asserted).
At normal incidence the three arrows of E in (b) are all (1, 0), along the surface (asserted).
E is drawn in the accent, H in ink; the rays are grey.
"""

import math

import numpy as np

from _e3_06 import W, cross_in, dot_out, k_inc, k_ref, k_tra, mark, ray, snell
from phb.figlib import figure, style

N1, N2, T1 = 1.00, 1.50, 50.0
T2 = snell(T1, N1, N2)
assert round(T2, 1) == 30.7
C1, S1 = math.cos(math.radians(T1)), math.sin(math.radians(T1))
C2, S2 = math.cos(math.radians(T2)), math.sin(math.radians(T2))
KI, KR, KT = k_inc(T1), k_ref(T1), k_tra(T2)
Y = np.array([0.0, 0.0, 1.0])                # +y, out of the page, in (right, up, out)


def cross(k, e):
    return np.cross(np.append(k, 0.0), e if len(e) == 3 else np.append(e, 0.0))


# s: E = +y for all three; H along k x E, in the page
HS = {"I": np.array([-C1, -S1]), "R": np.array([C1, -S1]), "T": np.array([-C2, -S2])}
for name, k in (("I", KI), ("R", KR), ("T", KT)):
    h = cross(k, Y)
    assert abs(h[2]) < 1e-12 and np.allclose(h[:2], HS[name])
# p: E in the page, at a right angle to k; H = k x E out of the page (+1) or into it (-1)
EP = {"I": np.array([C1, S1]), "R": np.array([C1, -S1]), "T": np.array([C2, S2])}
HP = {"I": 1, "R": -1, "T": 1}
for name, k in (("I", KI), ("R", KR), ("T", KT)):
    assert abs(float(np.dot(k, EP[name]))) < 1e-12
    assert np.allclose(cross(k, EP[name]), (0, 0, HP[name]))
# at normal incidence the three arrows of E in (b) point the same way along the surface
assert np.allclose([1, 0], [math.cos(0), math.sin(0)]) and np.allclose([1, 0], [math.cos(0), -math.sin(0)])

L = 2.05                                     # the length of a drawn ray
AT = {"I": 1.2, "R": 1.2, "T": 1.3}          # where the fields sit, from the point of incidence
FL = 0.5                                     # the length of a field arrow
O = np.array([0.0, 0.0])
START, R_END, T_END = -L * KI, L * KR, L * KT
P = {"I": -AT["I"] * KI, "R": AT["R"] * KR, "T": AT["T"] * KT}

ALT = ("Two drawings of a horizontal boundary, with n 1 above and n 2 below, the plane of incidence in the page, x to "
       "the right, z down and y out of the page. In each the incident wave I comes down from the upper left at theta 1 "
       "from the dashed normal, the reflected wave R goes up to the right at theta 1, and the transmitted wave T goes "
       "down to the right at the smaller angle theta 2. (a) s-polarization: on each ray a circled dot shows E out of "
       "the page, and an arrow H lies in the page at a right angle to the ray. (b) p-polarization: on each ray an arrow "
       "E lies in the page at a right angle to the ray, pointing up and to the right for I and T and down and to the "
       "right for R; H is a circled dot, out of the page, for I and T and a circled cross, into the page, for R.")


def _scene(c):
    c.region([(-2.35, 0.0), (2.35, 0.0), (2.35, -2.0), (-2.35, -2.0)], color="muted", k=0.86)
    c.segment((-2.35, 0.0), (2.35, 0.0), color="ink", width=style.VECTOR)
    c.segment((0.0, 1.35), (0.0, -0.95), color="muted", width=style.CTRL, dash="dashed")
    ray(c, START, O, color="muted", width=style.VECTOR, at=0.3)
    ray(c, O, R_END, color="muted", width=style.VECTOR, at=0.8)
    ray(c, O, T_END, color="muted", width=style.VECTOR, at=0.42)
    c.label(START, r"\mathrm{I}", pos="above left", gap=1.5)
    c.label(R_END, r"\mathrm{R}", pos="above right", gap=1.5)
    c.label(T_END, r"\mathrm{T}", pos="below right", gap=1.5)
    mark(c, O, (0.0, 1.0), START, r"\theta_1", r=17)
    mark(c, O, (0.0, -1.0), T_END, r"\theta_2", r=19)
    c.label((2.35, 0.0), "n_1", pos="above left", gap=3)
    c.label((2.35, -2.0), "n_2", pos="above left", gap=3)
    # the axes: x along the surface, z down, y out of the page
    o = np.array([-1.85, -0.72])
    c.arrow(o, o + (0.55, 0.0), color="ink", width=style.AXIS)
    c.arrow(o, o + (0.0, -0.55), color="ink", width=style.AXIS)
    c.label(o + (0.55, 0.0), "x", pos="right", gap=1.5)
    c.label(o + (0.0, -0.55), "z", pos="below", gap=1.5)
    dot_out(c, o, r=0.06, width=style.AXIS)
    c.label(o, "y", pos="left", gap=4)


@figure("e3-06-sp", size=(W(1.0), 2.3), panels=2, alt=ALT)
def sp(a, b):
    # (a) s-polarization: E out of the page, H in the page
    _scene(a)
    side = {"I": 50, "R": 130, "T": 30}      # where the label of E sits round its dot (degrees)
    for name in ("I", "R", "T"):
        p = P[name]
        a.arrow(p, p + FL * HS[name], color="ink", width=style.VECTOR)
        a.label(p + FL * HS[name], r"\mathbf{H}", pos=float(np.degrees(np.arctan2(*HS[name][::-1]))), gap=1.5)
        dot_out(a, p, r=0.075, color="accent", width=style.CURVE)
        a.label(p, r"\mathbf{E}", pos=side[name], color="accent", gap=5)
    a.caption = "s-polarization"
    # (b) p-polarization: E in the page, H out of the page (I, T) or into it (R)
    _scene(b)
    side = {"I": 230, "R": 130, "T": 210}
    for name in ("I", "R", "T"):
        p = P[name]
        b.arrow(p, p + FL * EP[name], color="accent", width=style.CURVE)
        b.label(p + FL * EP[name], r"\mathbf{E}", pos=float(np.degrees(np.arctan2(*EP[name][::-1]))),
                color="accent", gap=1.5)
        (dot_out if HP[name] > 0 else cross_in)(b, p, r=0.075, color="ink", width=style.VECTOR)
        b.label(p, r"\mathbf{H}", pos=side[name], gap=5)
    b.caption = "p-polarization"
