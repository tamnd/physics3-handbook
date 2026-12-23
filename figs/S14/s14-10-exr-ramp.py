"""S14, Chapter 10, fig:frc-exr-ramp (exr:frc-wheelchair, made up). A ramp seen from the side, rising to the right
0.50 m over a base of 6.0 m (CH_H, CH_D of _s14_10c), drawn to scale at S units of the drawing for each metre. At the
top a level landing leads to a door; a wheelchair stands on the ramp near its middle, facing up the ramp. A dimension
line beside the landing gives the height, and one under the floor gives the base. The length along the ramp is not
given: the problem asks for it.
"""

from _s14_10a import ramp
from _s14_10c import CH_D, CH_H, CH_L

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (CH_H, CH_D) == (0.50, 6.0)

S = 0.75                       # units of the drawing for each metre
H, D, L = S * CH_H, S * CH_D, S * CH_L
LAND = 0.85                    # the length of the landing

ALT = ("A side view of a long, low ramp that rises to the right, from the floor to a level landing. A door stands on "
       "the landing, marked library door. A wheelchair stands on the ramp near its middle, facing up the ramp. A "
       "double arrow beside the landing, from the floor to the top of the ramp, is marked h = 0.50 m. A double arrow "
       "under the floor, from the foot of the ramp to the point under its top, is marked d = 6.0 m.")


def chair(c, s, at, r=0.22):
    """A wheelchair on the slope s, its big wheel touching it at `at` along the slope, facing up the slope."""
    def q(x, y):
        return tuple(s.at(at + x, y))
    c.circle(q(0.0, r), r, color="ink", width=style.VECTOR, fill="white")
    c.circle(q(0.0, r), 0.03, color="ink", width=style.CTRL, fill="ink")
    c.circle(q(0.36, 0.05), 0.05, color="ink", width=style.CTRL, fill="white")
    frame = [q(-0.14, 0.68), q(-0.04, 0.68), q(-0.08, 0.34), q(0.3, 0.34), q(0.36, 0.1)]
    c.path(frame, color="ink", width=style.CURVE)
    c.path([q(0.0, r), q(0.06, 0.34)], color="ink", width=style.CTRL)


@figure("s14-10-exr-ramp", size=(5.0, 1.35), alt=ALT)
def ramp_fig(c):
    s = ramp(c, 0.0, L, H, ground=(0.3, LAND + 0.25))
    c.path([(D, 0.0), (D + LAND, 0.0), (D + LAND, H), (D, H)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!20")
    x0, x1 = D + 0.3, D + 0.62
    c.path([(x0, H), (x0, H + 0.85), (x1, H + 0.85), (x1, H)], color="ink", width=style.VECTOR, fill="muted!10")
    c.circle((x1 - 0.06, H + 0.42), 0.018, color="ink", fill="ink")
    c.text(((x0 + x1) / 2, H + 0.85), "library door", pos="above", gap=3)
    chair(c, s, 0.45 * L)
    ph.dimension(c, (D + LAND, 0.0), (D + LAND, H), None, offset=-0.18)
    c.text((D + LAND + 0.2, H / 2), "$h = 0.50$ m", pos="right", gap=3)
    ph.dimension(c, (0.0, 0.0), (D, 0.0), None, offset=-0.28)
    c.text((D / 2, -0.28), "$d = 6.0$ m", pos="below", gap=3)
