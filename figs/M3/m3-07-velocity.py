"""M3, Chapter 7, fig:rgd-velocity. (a) The phone seen face on, in units of 10 cm (scale 14 per metre), turning about
axis 3 (out of the page) while its centre C moves with v_C. At each corner, v = v_C + omega x (r - r_C): the copy of
v_C (grey), the turning part (ink), at right angles to the line from C, and their sum (accent). The turning part
is drawn with omega = 0.45 per unit of the drawing, so its length is 0.45 times the distance from C.
(b) ex:rgd-wheel seen from behind, the car moving into the page and turning left. The wheel of radius r = 0.30 m
stands on the road; the axis of the bend is rho = 50 m to the left, drawn nearer (the road is broken). The spin v/r
along the axle points left, the turn v/rho of the car points up, and omega is their sum. The points at rest lie on
the line from the contact point along omega; in the drawing the two parts of omega are in the ratio of the drawn
r to the drawn rho, so the line meets the axis of the bend at the height of the hub, as in the text."""

import numpy as np

import _m3_07 as k
from phb.figlib import FULL, figure, style, tint

S = 14.0
VC = np.array([0.75, 0.30])
OM = 0.45
R, RHO = 0.5, 3.2            # the drawn radius of the wheel and the drawn distance to the axis of the bend
SPIN = 1.25                  # the drawn length of v/r
TURN = SPIN * R / RHO        # the drawn length of v/rho, so that omega points along the line of rest
assert abs(TURN / SPIN - R / RHO) < 1e-12
ALT = ("(a) A phone seen face on with its centre C. An arrow v C leaves the centre, up and to the right. At each of "
       "the four corners three arrows start: a grey copy of v C, an ink arrow at right angles to the line from C, "
       "the turning part, and the highlighted sum v. Omega points out of the page. (b) A wheel seen from behind, "
       "standing on a road. Far to its left, past a break in the road, an upright dashed line is the axis of the "
       "bend. From the hub, a long arrow v over r points left along the axle, a short arrow v over rho points up, "
       "and their sum omega points left and a little up. A dashed line runs from the contact point under the "
       "wheel up to the axis of the bend, reaching it at the height of the hub.")


def corner_arrows(c, p):
    """The three arrows at the corner p of the phone: v_C, the turning part and the sum."""
    turn = OM * np.array([-p[1], p[0]])
    c.arrow(tuple(p), tuple(p + VC), color="muted", width=style.CTRL)
    c.arrow(tuple(p + VC), tuple(p + VC + turn), color="ink", width=style.CTRL)
    c.arrow(tuple(p), tuple(p + VC + turn), color="accent", width=style.VECTOR)
    return p + VC + turn


def broken(c, p, d=0.07, h=0.09):
    """Two short slanted strokes across a line at p: the line is broken there."""
    for dx in (-d / 2, d / 2):
        c.segment((p[0] + dx - 0.03, p[1] - h), (p[0] + dx + 0.03, p[1] + h), color="ink", width=style.CTRL)


@figure("m3-07-velocity", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def velocity(a, b):
    w, h = S * k.PA, S * k.PB
    k.phone_face(a, w, h)
    a.point((0, 0), r=1.4)
    a.label((0, 0), "C", pos="below left", gap=2)
    a.arrow((0, 0), tuple(VC), color="ink", width=style.VECTOR)
    a.label(tuple(VC), r"\mathbf{v}_C", pos="below", gap=3)
    tips = [corner_arrows(a, np.array([sx * w / 2, sy * h / 2])) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    a.label(tuple(tips[0]), r"\mathbf{v}", pos="above", color="accent", gap=2)
    p = np.array([w / 2, -h / 2])
    a.label(tuple(p + VC + 0.5 * OM * np.array([-p[1], p[0]])), r"\boldsymbol\omega\times(\mathbf{r} - "
            r"\mathbf{r}_C)", pos="right", gap=3, size="small")
    k.out_of_page(a, (-w / 2 - 0.55, h / 2 + 0.55))
    a.label((-w / 2 - 0.55, h / 2 + 0.55), r"\boldsymbol\omega", pos="right", gap=4)
    a.caption = "a phone in flight"

    b.path([(-RHO - 0.5, 0), (0.7, 0)], color="ink", width=style.CTRL)
    broken(b, (-2.4, 0))
    b.rounded_rect(-0.09, 0.0, 0.09, 2 * R, 0.06, color="ink", width=style.CTRL, fill=tint("ink", 0.6))
    b.segment((-0.35, R), (0.35, R), color="ink", width=style.CTRL)
    b.path([(-RHO, -0.15), (-RHO, 2 * R + 0.55)], color="muted", width=style.CTRL, dash="dash dot")
    b.label((-RHO, 2 * R + 0.55), "axis of the bend", pos="above", math=False, gap=2, size="small")
    b.path([(0, 0), (-RHO, R)], color="accent", width=style.CTRL, dash="dashed")
    broken(b, (-2.4, R * 2.4 / RHO))
    b.point((0, 0), r=1.4)
    hub = np.array([0.0, R])
    b.arrow(tuple(hub), tuple(hub + (-SPIN, 0)), color="ink", width=style.VECTOR)
    b.label(tuple(hub + (-0.5 * SPIN, 0)), r"v/r", pos="below", gap=3)
    b.arrow(tuple(hub + (-SPIN, 0)), tuple(hub + (-SPIN, TURN)), color="ink", width=style.VECTOR)
    b.label(tuple(hub + (-SPIN, TURN)), r"v/\rho", pos="left", gap=2)
    b.arrow(tuple(hub), tuple(hub + (-SPIN, TURN)), color="accent", width=style.VECTOR)
    b.label(tuple(hub + (-0.6 * SPIN, 0.6 * TURN)), r"\boldsymbol\omega", pos="above", color="accent", gap=3)
    k.out_of_page(b, (0.55, R), toward=False)
    b.label((0.55, R), r"\mathbf{v}", pos="right", gap=4)
    b.label((-RHO / 2, 0), r"\rho = 50\,\mathrm{m}", pos="below", gap=6)
    b.caption = "a wheel in a bend"
