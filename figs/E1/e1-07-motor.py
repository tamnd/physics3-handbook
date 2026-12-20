"""E1, Chapter 7, fig:mag-motor. A direct current motor with one coil and a commutator.

(a) The coil turns about a vertical axis between the poles N and S of a magnet, B = B x. Its two ends go to the two
halves of a split ring on the axis, and two fixed brushes connect the halves to a battery. (b) The torque on the
coil in the direction of the turn, in units of m B, against the turn angle phi, where phi is the angle from the
position in which the torque is zero. Without the commutator it is sin(phi), which changes sign each half turn, so
the coil only rocks. With the commutator the current reverses at phi = pi, and the torque is |sin(phi)|, with the
average (1/pi) int_0^pi sin = 2/pi = 0.637.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

AVG = 2 / math.pi
phi = np.linspace(0, 2 * math.pi, 20001)
assert abs(np.trapezoid(np.abs(np.sin(phi)), phi) / (2 * math.pi) - AVG) < 1e-6
assert abs(np.trapezoid(np.sin(phi), phi)) < 1e-6

TH = math.radians(60)
A_, B_ = 1.1, 1.2
T = np.array([-math.sin(TH), math.cos(TH), 0.0])
Z = np.array([0, 0, 1.0])
K, PHI = 0.55, math.radians(32)
Z0 = 0.75                       # the height of the centre of the coil
ZR = -0.35                      # the height of the split ring

ALT = ("Two panels. The first shows a simple electric motor. A rectangular coil turns about a vertical axis between "
       "the north pole of a magnet on the left and the south pole on the right, with the field B from left to right. "
       "The two ends of the coil go down to a ring on the axis that is cut into two halves. Two brushes press on the "
       "ring from the sides and connect it to a battery below. The second panel is a graph of the torque, in units "
       "of m B, against the turn angle from 0 to 2 pi. A dashed sine curve goes up and then down below zero: "
       "without the commutator. A solid curve of two positive arches stays above zero: with the commutator. A dotted "
       "line at 2 over pi marks its average.")


def P(p):
    """The oblique drawing of the point p = (x, y, z): y goes into the page, up and to the left."""
    x, y, z = p
    return np.array([x - K * y * math.cos(PHI), z + K * y * math.sin(PHI)])


def ring_half(a0, a1, r=0.32, n=40):
    t = np.radians(np.linspace(a0, a1, n))
    return np.array([P((r * math.cos(u), r * math.sin(u), ZR)) for u in t])


@figure("e1-07-motor", size=(FULL * 0.95, 2.6), panels=2, share=False, alt=ALT)
def motor(a, b):
    # (a) the motor
    for x0, x1, name in ((-2.25, -1.5, "N"), (1.5, 2.25, "S")):
        a.polygon([(x0, -0.05), (x1, -0.05), (x1, 1.6), (x0, 1.6)], fill=tint("ink", 0.82), color="ink",
                  width=style.VECTOR)
        a.text(((x0 + x1) / 2, 0.78), name, pos="center")
    for z in (0.25, 1.3):
        a.arrow((-1.45, z), (1.45, z), color="accent", width=style.CTRL)
    a.label((1.45, 1.3), r"\mathbf{B}", pos="above left", color="accent")
    a.segment(P((0, 0, ZR - 0.25)), P((0, 0, Z0 + A_ / 2 + 0.3)), color="muted", width=style.CONSTR, dash="dashed")
    s1, s2, h, c0 = B_ / 2 * T, -B_ / 2 * T, A_ / 2 * Z, Z0 * Z
    a.polygon([P(c0 + p) for p in (s1 - h, s1 + h, s2 + h, s2 - h)], color="ink", width=1.4)
    ph.current(a, P(c0 + s1 - h), P(c0 + s1 + h), side=1, label="I")
    # the split ring: two halves with gaps along the plane of the coil
    g = math.degrees(math.atan2(T[1], T[0]))
    h1, h2 = ring_half(g + 12, g + 168), ring_half(g + 192, g + 348)
    a.path(h1, color="ink", width=2.2)
    a.path(h2, color="ink", width=2.2)
    # the leads from the coil to the halves
    e1, e2 = h1[len(h1) // 2], h2[len(h2) // 2]
    a.path([P(c0 + s1 - h), P((0.6 * s1[0], 0.6 * s1[1], ZR + 0.25)), e2], color="ink", width=style.VECTOR)
    a.path([P(c0 + s2 - h), P((0.6 * s2[0], 0.6 * s2[1], ZR + 0.25)), e1], color="ink", width=style.VECTOR)
    # the brushes on the sides and the battery below
    left, right = P((-0.32, 0, ZR)), P((0.32, 0, ZR))
    for p, d in ((left, -1), (right, 1)):
        x = p[0] + d * 0.02
        a.polygon([(x, p[1] - 0.07), (x + d * 0.22, p[1] - 0.07), (x + d * 0.22, p[1] + 0.07), (x, p[1] + 0.07)],
                  fill=tint("ink", 0.6), color="ink", width=style.CTRL)
    a.text((left[0] - 0.55, left[1] + 0.2), "brush", pos="center", size="footnotesize")
    a.text((0.0, ZR - 0.42), "commutator", pos="center", size="footnotesize")
    yb = -1.25
    ph.wire(a, [(left[0] - 0.24, left[1]), (-0.9, left[1]), (-0.9, yb), (-0.3, yb)])
    ph.wire(a, [(right[0] + 0.24, right[1]), (0.9, right[1]), (0.9, yb), (0.3, yb)])
    ph.battery(a, (-0.3, yb), (0.3, yb))
    a.caption = "the motor"

    # (b) the torque against the turn angle
    f = ph.Frame(b, (0, 2 * math.pi), (-1.1, 1.1), box=(0, 0, 3.2, 2.4))
    f.axes(r"\varphi", r"\tau/mB", xticks=[0, math.pi, 2 * math.pi], yticks=[-1, 0, 1],
           xticklabels=["0", r"\pi", r"2\pi"], grid=True)
    f.curve(lambda x: 0.0, color="ink", width=style.AXIS)
    f.curve(lambda x: math.sin(x), color="muted", dash="dashed")
    f.curve(lambda x: abs(math.sin(x)), color="accent")
    f.curve(lambda x: AVG, color="ink", width=style.CONSTR, dash="dotted")
    b.label(f(2 * math.pi, AVG), r"2/\pi", pos="right", size="footnotesize")
    b.text(f(0.52 * math.pi, -0.55), "without the commutator", pos="center", size="footnotesize", color="muted")
    b.text(f(1.5 * math.pi, 1.0), "with the commutator", pos="above", size="footnotesize", color="accent")
    b.caption = "the torque"
