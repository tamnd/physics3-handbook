"""E1, Chapter 10, fig:far-betatron. The betatron (not to scale).

(a) A cut through the machine in a plane through its axis: the two poles of the electromagnet, whose faces come
closer near the axis, so that the field there is stronger (the B lines are closer together), and the cut of the
ring-shaped vacuum tube at the distance r0 on each side. (b) Seen from above: B points out of the page and grows,
so the induced field E goes round clockwise (Lenz's rule, as in fig:far-solenoid-e). The electrons are negative,
so they go round counterclockwise, the force -eE points along v, and the field at the orbit gives the inward force
-e v x B that keeps them on the circle.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph
from _e1_10 import out_of_page

R0 = 1.25                      # the radius of the orbit, in the units of the drawing
XP = 2.1                       # the half width of a pole
TOP = 1.45                     # the height of the back of a pole


def gap(x):
    """The half gap between the pole faces at the distance |x| from the axis: smaller near the axis."""
    return 0.34 + 0.3 * (abs(x) / XP) ** 1.4


# the field across the gap goes as 1/gap: stronger near the axis
assert gap(0) < gap(R0) < gap(XP)

# the electron: B = +z (out of the page), v counterclockwise, F = -e v x B points inward
_t = math.radians(35)
_v = np.array([-math.sin(_t), math.cos(_t), 0.0])
_f = -np.cross(_v, np.array([0.0, 0.0, 1.0]))
assert np.dot(_f[:2], [math.cos(_t), math.sin(_t)]) < 0
# the induced E is clockwise when B out of the page grows; the force -eE is along v
_e = np.array([math.sin(_t), -math.cos(_t)])
assert np.dot(-_e, _v[:2]) > 0

ALT = ("Two panels. (a) A cut through the betatron: an upper and a lower pole whose faces come closer near the vertical "
       "axis. Vertical B lines between them are closer together near the axis. The cut of the vacuum "
       "tube is on each side at the distance r0 from the axis. (b) The view from above: an electron moves "
       "counterclockwise on a circle of radius r0, with dots inside for B out of the page. The arrows of the induced "
       "field E along the orbit point clockwise, against the velocity v.")


@figure("e1-10-betatron", size=(FULL, 2.6), panels=2, ratios=(1.15, 1.0), alt=ALT)
def betatron(a, b):
    # (a) the poles, cut through the axis
    xs = np.linspace(-XP, XP, 81)
    face = [(x, gap(x)) for x in xs]
    for s in (1, -1):
        pts = [(x, s * y) for x, y in face] + [(XP, s * TOP), (-XP, s * TOP)]
        a.polygon(pts, fill=tint("muted", 0.75), color="ink", width=style.VECTOR)
    a.text((0.0, TOP - 0.42), "pole", size="small")
    a.text((0.0, -TOP + 0.42), "pole", size="small")
    # the B lines across the gap, closer near the axis
    for x in (0.12, 0.32, 0.58, 0.92, 1.65, 1.98):
        for s in (1, -1):
            g = gap(x)
            a.arrow((s * x, -g), (s * x, g), color="accent", width=style.VECTOR)
    a.label((1.98, 0), r"\mathbf{B}", pos="right", color="accent", gap=3)
    # the vacuum tube at +-r0
    for s in (1, -1):
        a.circle((s * R0, 0), 0.17, color="ink", width=style.VECTOR, fill="white")
        a.point((s * R0, 0), r=1.4)
    # the label of the tube above the upper pole, with a thin leader down to the left tube
    a.segment((-R0, 0.17), (-R0, TOP + 0.12), color="muted", width=style.CONSTR)
    a.text((-R0, TOP + 0.12), "vacuum tube", pos="above", size="small", gap=1)
    a.segment((0, -TOP - 0.25), (0, TOP + 0.25), color="muted", width=style.CTRL, dash="dash dot")
    ph.dimension(a, (0, -TOP - 0.35), (R0, -TOP - 0.35), "r_0", offset=0, ext=False)
    a.segment((R0, -0.17), (R0, -TOP - 0.45), color="muted", width=style.CONSTR, dash="dotted")
    a.caption = "a cut"

    # (b) seen from above
    for x in (-0.825, -0.275, 0.275, 0.825):
        for y in (-0.825, -0.275, 0.275, 0.825):
            if math.hypot(x, y) < R0 - 0.2:
                out_of_page(b, (x, y), r=0.07)
    b.circle((0, 0), R0, color="ink", width=style.CURVE)
    b.segment((0, 0), (-R0, 0), color="muted", width=style.CONSTR)
    b.point((0, 0), r=1.2, color="muted")
    b.label((-0.55, 0), "r_0", pos="below", gap=1)
    t = _t
    pe = np.array([R0 * math.cos(t), R0 * math.sin(t)])
    ut = np.array([-math.sin(t), math.cos(t)])                  # counterclockwise
    b.point(pe, r=2.4)
    b.label(pe, "e^-", pos=math.degrees(t), gap=4)
    b.arrow(pe, pe + 0.65 * ut, color="ink", width=style.CURVE, label=r"\mathbf{v}", pos="above")
    # the induced field: clockwise arrows along the orbit, a little outside it
    for k, deg in enumerate((-60, 160, 250)):
        tt = math.radians(deg)
        p = np.array([(R0 + 0.16) * math.cos(tt), (R0 + 0.16) * math.sin(tt)])
        u = np.array([math.sin(tt), -math.cos(tt)])
        b.arrow(p - 0.28 * u, p + 0.28 * u, color="ink", width=style.VECTOR,
                label=r"\mathbf{E}" if k == 0 else None, pos="below right", at=0.5)
    out_of_page(b, (-1.75, 1.35), r=0.07)
    b.label((-1.75, 1.35), r"\mathbf{B}", pos="right", color="accent", gap=5)
    b.caption = "from above"
