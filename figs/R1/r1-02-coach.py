"""R1, Chapter 2, fig:pst-coach and ex:pst-coach. The flash in the coach in two frames, three moments in each.

(a) The frame of the coach: the coach is at rest, and the light reaches both doors at (L/2)/c = 40.0 ns.
(b) The frame of the platform: the coach, 24 m long there, moves at 0.6c. The light reaches the rear door at
25.0 ns and the front door at 100.1 ns (eq:pst-arrivals, _r1_02). The dashed mark is the place of the flash on the
platform. To scale along x: 0.12 units of the drawing per metre.
"""

from _r1_02 import BETA, C, L_COACH, T_F, T_R

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

S = 0.12                          # drawing units per metre
DY = 0.62                         # from one moment to the next
H = 0.26                          # the height of the coach
T_A = L_COACH / 2 / C             # the arrival at both doors in the frame of the coach
assert round(T_A * 1e9, 1) == 40.0
# in the frame of the platform each arrival is at a door: rear at -L/2 + vt = -ct, front at L/2 + vt = ct
assert abs(-L_COACH / 2 + BETA * C * T_R + C * T_R) < 1e-9 and abs(L_COACH / 2 + BETA * C * T_F - C * T_F) < 1e-9

ALT = ("Two panels, one above the other, each with three moments of the coach, top to bottom. In the first, in the "
       "frame of the coach, the coach is at rest: at t equal to 0 the lamp flashes, at 20.0 nanoseconds two pulses "
       "are halfway to the doors, and at 40.0 nanoseconds they reach both doors at once. In the second, in the "
       "frame of the platform, the coach moves to the right at 0.6 c: at t equal to 0 the lamp flashes, at 25.0 "
       "nanoseconds the left pulse meets the rear door, which has come toward it, and at 100.1 nanoseconds the "
       "right pulse catches the front door, which has run away from it.")


def moment(c, y, t, v, read, first=False):
    """The coach and the light at the time t (s), for a coach moving at v (m/s) on the platform."""
    shift = v * t
    xr, xf = S * (-L_COACH / 2 + shift), S * (L_COACH / 2 + shift)
    c.segment((S * -14, y), (S * 32, y), color="muted", width=style.CONSTR)
    c.segment((0.0, y - 0.08), (0.0, y + H + 0.1), color="muted", width=style.CONSTR, dash="dashed")
    c.polygon([(xr, y), (xf, y), (xf, y + H), (xr, y + H)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.85))
    for x in (xr, xf):
        c.segment((x, y), (x, y + H), color="ink", width=2.0)
    xl, xg = S * (-C * t), S * (C * t)
    if t == 0:
        c.point((0.0, y + H / 2), color="accent", r=3.4)
    else:
        # a pulse that reached its door before this moment is gone; one that reaches it now is drawn larger
        for x, door in ((xl, xr), (xg, xf)):
            if abs(x - door) < 1e-6:
                c.point((x, y + H / 2), color="accent", r=3.4)
            elif xr < x < xf:
                c.point((x, y + H / 2), color="accent", r=2.4)
    c.label((S * -14, y + H / 2), read, pos="left", gap=6)
    if first:
        c.text((xr, y + H), "rear", pos="above", gap=3)
        c.text((xf, y + H), "front", pos="above", gap=3)


@figure("r1-02-coach", size=(FULL, 3.6), panels=2, cols=1, alt=ALT)
def coach(a, b):
    for i, (t, read) in enumerate(((0.0, r"t = 0"), (T_A / 2, r"t = 20.0\ \mathrm{ns}"),
                                   (T_A, r"t = 40.0\ \mathrm{ns}"))):
        moment(a, -i * DY, t, 0.0, read, first=(i == 0))
    a.caption = "frame of the coach"
    v = BETA * C
    for i, (t, read) in enumerate(((0.0, r"t = 0"), (T_R, r"t = 25.0\ \mathrm{ns}"),
                                   (T_F, r"t = 100.1\ \mathrm{ns}"))):
        moment(b, -i * DY, t, v, read, first=(i == 0))
    b.arrow((S * 18, 0.45), (S * 26, 0.45), color="ink", width=style.VECTOR)
    b.label((S * 26, 0.45), r"0.6c", pos="right")
    b.caption = "frame of the platform"
