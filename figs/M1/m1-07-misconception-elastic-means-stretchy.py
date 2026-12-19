"""M1, Chapter 7, fig:misconception-elastic-means-stretchy (mis:elastic-means-stretchy). A soft ball (e = 0.8, the
value of the text for a soft rubber ball) and a hard ball (e = 0.95, close to 1 as the text says of hard steel balls)
dropped from the same height h onto a hard floor. (a) During the contact the soft ball is squashed much more. (b) The
bounce heights e^2 h: 0.64 h and 0.90 h (eq:e-from-heights)."""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

E_SOFT, E_HARD = 0.8, 0.95
H_SOFT, H_HARD = E_SOFT ** 2, E_HARD ** 2                    # bounce heights in units of h
assert round(H_SOFT, 2) == 0.64 and round(H_HARD, 2) == 0.90 and H_SOFT < H_HARD

ALT = ("Two panels. (a) A soft ball and a hard ball of the same size during the contact with a hard floor. The soft "
       "ball is squashed flat into a wide ellipse. The hard ball stays nearly round. (b) Both balls are dropped from "
       "the same height h. The soft ball, with e equal to 0.8, bounces to 0.64 h. The hard ball, with e equal to 0.95, "
       "bounces to 0.90 h.")

R = 0.42          # the radius of a ball at rest, in the units of panel (a)
SQUASH = 0.62     # the soft ball: its height during the contact, as a fraction of 2R
DENT = 0.97       # the hard ball


@figure("m1-07-misconception-elastic-means-stretchy", size=(FULL, 2.3), panels=2, ratios=(0.42, 0.58), alt=ALT)
def stretchy(a, b):
    # (a) the contact: an ellipse of the same area as the circle, flattened on the floor
    ph.ground(a, -0.8, 2.8)
    for x, k, fill, name in ((0.0, SQUASH, "accent", "soft"), (2.0, DENT, "muted", "hard")):
        hb, wa = R * k, R / k
        ph.ellipse(a, (x, hb), wa, hb, color="ink", width=style.VECTOR, fill=tint(fill, 0.75))
        a.text((x, -0.3), name, pos="below")
    # (b) the drop and the bounce of each ball
    H, r = 2.2, 0.16
    ph.ground(b, -0.9, 3.9)
    b.segment((-0.6, H), (2.0 + r, H), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(b, (-0.6, 0), (-0.6, H), "h", offset=0.0)
    for x0, e, hk, fill, name in ((0.0, E_SOFT, H_SOFT, "accent", "soft"), (2.0, E_HARD, H_HARD, "muted", "hard")):
        x1, x2 = x0 + 0.35, x0 + 0.7
        ph.ball(b, (x0, H + r), r, fill=fill)
        b.arrow((x0 + 0.02, H - 0.05), (x1 - 0.02, 0.05), color="muted", width=style.CTRL, dash="dashed")
        b.arrow((x1 + 0.02, 0.05), (x2 - 0.02, hk * H - 0.05), color="muted", width=style.CTRL, dash="dashed")
        ph.ball(b, (x2, hk * H + r), r, fill=fill)
        b.label((x2 + r, hk * H + r), rf"{hk:.2f}\,h", pos="right", gap=3)
        b.text((x1, -0.3), name, pos="below")
        b.label((x1, -0.75), rf"e = {e:g}", pos="below")
