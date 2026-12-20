"""M1, Chapter 7, fig:summary-collisions (summary.md). (a) The part 1 - e^2 of K_rel = mu v_rel^2/2 that a collision
with the coefficient e turns into other forms (eq:energy-loss-e): all of it when sticky (e = 0), none when elastic
(e = 1). (b) The velocity diagram of an elastic collision with body 2 at rest (eq:velocity-diagram), drawn for
m2 = 2 m1 and theta' = 60 degrees: v_cm ends at the centre C of a circle of radius m2 v/M. (c) A head-on gravity
assist, v in and v + 2U out (eq:gravity-assist-head-on), and the momentum of the DART impact, 1 + (beta - 1) in
units of m U_T with beta = 3.51 (ex:dart-beta)."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def loss(e):
    return 1 - e ** 2


assert loss(0) == 1 and loss(1) == 0 and abs(loss(0.8) - 0.36) < 1e-12

M1, M2, V, TH = 1.0, 2.0, 1.8, 60.0         # the velocity diagram, v in drawing units
VCM = M1 * V / (M1 + M2)
RAD = M2 * V / (M1 + M2)
TIP = (VCM + RAD * math.cos(math.radians(TH)), RAD * math.sin(math.radians(TH)))
assert abs(VCM + RAD - V) < 1e-12           # theta' = 0, no collision: v1f = v
VA, UA = 0.8, 0.5                           # the assist, drawing units
assert abs(-(-VA) + 2 * UA - (VA + 2 * UA)) < 1e-12  # eq:elastic-1d with m2 >> m1: v1f = -v1i + 2 v2i
BETA = 3.51

ALT = ("Three panels. (a) A graph of the part of the energy K rel that a collision loses, against the coefficient of "
       "restitution e from 0 to 1. The curve 1 minus e squared falls from 1 at e equal to 0, sticky, through the "
       "inelastic collisions, to 0 at e equal to 1, elastic. (b) The velocity diagram: the arrow v cm ends at the "
       "centre C of a circle. The arrow v 1f goes from the start of v cm to a point on the circle, at the angle "
       "theta prime from C. (c) Top: a probe meets a planet that moves at U head on, comes in at v and leaves "
       "the other way at v plus 2U. Bottom: a bar of the momentum of the DART impact, one part from DART and beta "
       "minus 1 parts from the ejecta, about 3.5 in total.")


@figure("m1-07-summary-collisions", size=(FULL, 2.2), panels=3, ratios=(1.0, 1.0, 1.0), alt=ALT)
def summary(a, b, c):
    # (a) the lost part of K_rel against e
    f = ph.Frame(a, (0, 1), (0, 1), box=(0, 0, 2.2, 2.0))
    f.axes("e", r"\Delta K/K_\mathrm{rel}", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False, over=0.25)
    f.curve(loss, 0, 1, label="1 - e^2", at=0.62, pos="above right")
    f.point(0, 1, r=2.2)
    f.point(1, 0, r=2.2)
    for e, name in ((0, "sticky"), (1, "elastic")):
        a.text(f(e, 0) - (0, 0.33), name, pos="below", gap=2)
    a.text(f(0.4, 0.12), "inelastic", pos="above", gap=0)   # low under the curve: the vi words are longer
    # (b) the velocity diagram
    o, ctr = (0.0, 0.0), (VCM, 0.0)
    b.circle(ctr, RAD, color="ink", width=style.VECTOR)
    b.arrow(o, ctr, color="ink", width=style.VECTOR, label=r"\mathbf{v}_\mathrm{cm}", pos="below", at=0.5)
    b.point(ctr, "C", pos="below right")
    b.helper(ctr, TIP)
    b.angle(ctr, (VCM + 1, 0), TIP, r"\theta'", r=13)
    ph.force(b, o, TIP, r"\mathbf{v}_{1\mathrm{f}}", at=0.55, pos="above left")
    q = (VCM + RAD * math.cos(math.radians(-45)), RAD * math.sin(math.radians(-45)))
    b.label(q, r"m_2 v/M", pos="below right", gap=3)
    # (c) top: the gravity assist, head on
    y, rp = 1.9, 0.26
    xp = 2.2
    ph.ball(c, (xp, y), rp)
    ph.force(c, (xp + 0.22, y - rp - 0.15), (-UA, 0), "U", pos="below", color="ink", width=style.VECTOR)
    ph.force(c, (xp - rp - 0.12 - VA, y + 0.12), (VA, 0), "v", pos="above", color="ink", width=style.VECTOR,
             at=0.5)
    ph.force(c, (xp - rp - 0.12, y - 0.16), (-(VA + 2 * UA), 0), "v + 2U", pos="below")
    # (c) bottom: the momentum of DART, 1 + (beta - 1)
    k, h, y0, x0 = 0.6, 0.3, 0.0, 0.0
    c.polygon([(x0, y0), (x0 + k, y0), (x0 + k, y0 + h), (x0, y0 + h)], fill=tint("muted", 0.65), color="ink",
              width=style.CTRL)
    c.polygon([(x0 + k, y0), (x0 + k * BETA, y0), (x0 + k * BETA, y0 + h), (x0 + k, y0 + h)],
              fill=tint("accent", 0.65), color="accent", width=style.CTRL)
    c.label((x0 + k / 2, y0), "1", pos="below", gap=3)
    c.label((x0 + k * (1 + BETA) / 2, y0), r"\beta - 1", pos="below", gap=3)
    c.brace((x0, y0 + h + 0.05), (x0 + k * BETA, y0 + h + 0.05), r"\beta \approx 3.5")
