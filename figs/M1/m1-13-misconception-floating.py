"""M1, Chapter 13, fig:misconception-floating. Why the astronauts of the International Space Station float
(mis:astronaut-feels-no-gravity). (a) The frame of the Earth, to scale: the station flies 420 km above the ground,
where gravity is (R_E / (R_E + h))^2 = 0.88 of its value on the ground. Gravity bends its path into the orbit; with no
gravity it would fly off along the tangent. (b) The frame of the station, which falls with A = g: on an astronaut,
the weight m g and the inertial force -m A cancel, so the floor does not push (F_N = 0) and the astronaut floats."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import G_ISS, GM_E, H_ISS, R_E, box, person

ALT = ("Two panels. Left: the Earth as a disc and the orbit of the space station close outside it, 420 kilometres up, "
       "to scale. At the station an arrow g points to the centre of the Earth, with g equal to 0.88 of g on the "
       "ground. A grey dashed line leaves the station along the tangent: with no gravity the station would fly "
       "off on it. Right: the cabin of the station with an astronaut who floats above the floor. On the astronaut "
       "the weight m g points down and the inertial force minus m A, of the same size, points up; the push of the "
       "floor F N is zero.")

RATIO = G_ISS / (GM_E / R_E ** 2)
assert abs(RATIO - (R_E / (R_E + H_ISS)) ** 2) < 1e-12 and round(100 * RATIO) == 88
RO = (R_E + H_ISS) / R_E


@figure("m1-13-misconception-floating", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def floating(a, b):
    # (a) the frame of the Earth, to scale
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    a.text((0, -0.2), "Earth")
    a.circle((0, 0), RO, color="accent", width=style.CURVE, fill=None)
    s = (0.0, RO)
    a.segment(s, (1.75, RO), color="muted", width=style.CTRL, dash="dashed")
    a.label((1.2, RO), "\\text{with no gravity}", pos="above", gap=3, color="mutedtext")
    t = math.radians(-25)
    a.arrow((RO * math.sin(t) - 0.06, RO * math.cos(t) + 0.03), (RO * math.sin(t), RO * math.cos(t)),
            color="accent", width=style.CURVE)
    a.label((RO * math.sin(-0.8), RO * math.cos(-0.8)), "\\text{orbit}", pos="above left", gap=3, color="accent")
    a.arrow(s, (0.0, RO - 0.5), color="ink", width=1.2, label="\\mathbf{g}", pos="left")
    a.point(s, r=2.4)
    a.label((0.0, RO - 0.5), f"g = {RATIO:.2f}\\,g_\\text{{ground}}", pos="below", gap=3)
    a.caption = "frame of the Earth"
    # (b) the frame of the station
    box(b, 0.0, 0.0, 3.4, 2.4, fill=tint("muted", 0.92))
    person(b, 1.2, 0.5, h=1.3)
    c = (1.2, 0.5 + 0.55 * 1.3)
    b.arrow((c[0] + 0.55, c[1]), (c[0] + 0.55, c[1] - 0.75), color="ink", width=1.2, label="m\\mathbf{g}",
            pos="right")
    b.arrow((c[0] + 0.55, c[1]), (c[0] + 0.55, c[1] + 0.75), color="accent", width=1.2,
            label="-m\\mathbf{A}", pos="right")
    b.label((1.2, 0.0), "F_N = 0", pos="above", gap=3)
    b.label((3.4, 2.4), "\\mathbf{A} = \\mathbf{g}", pos="below left", gap=5)
    b.arrow((3.15, 1.6), (3.15, 0.5), color="muted", width=style.CTRL)
    b.label((3.15, 1.05), "\\text{to the Earth}", pos="left", gap=3, color="mutedtext")
    b.caption = "frame of the station"
