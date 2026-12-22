"""S14, Chapter 7, fig:snd-mis-kick (mis:snd-last-push). A puck slides east on smooth ice, seen from above, and gets a
short kick to the north. (a) The wrong idea: after the kick it moves north (dashed). (b) What happens: the kick adds a
change of velocity to the north, the velocity to the east stays, and the puck moves off along the sum (accent), with
the triangle of the velocities: before (east), the change (north), after (the slant). No numbers: the slant drawn is
east 4, north 3.
"""

from phb.figlib import figure, style

R = 0.07          # the radius of the puck
E, N = 0.6, 0.45  # the velocity before (east) and the change (north) in the triangle, in inches

ALT = ("Two drawings seen from above, with a small compass that marks north up and east to the right. In each, a "
       "dashed line comes from the left to a puck, and an arrow from below, marked kick, points up at the puck. "
       "(a) A dashed arrow goes straight up from the puck. (b) A solid arrow goes from the puck up and to the right "
       "at a slant. Beside it, a triangle of three arrows: before, pointing right; change, pointing up from its "
       "head; and after, from the first tail to the last head, along the slant.")


def approach(c, x0, letter):
    """The path before the kick, the puck at the kick and the kick; gives back the place of the kick."""
    k = (x0 + 1.0, 0.45)
    c.text((x0 - 0.1, 1.45), letter)
    c.path([(x0, k[1]), (k[0] - R, k[1])], color="muted", width=style.CTRL, dash="dashed")
    c.circle(k, R, color="ink", width=style.CTRL, fill="muted!45")
    c.path([(k[0], k[1] - 0.5), (k[0], k[1] - R - 0.02)], color="ink", width=1.4, arrow="->")
    c.text((k[0], k[1] - 0.35), "kick", pos="left", gap=4)
    return k


@figure("s14-07-mis-kick", size=(5.3, 1.7), alt=ALT)
def mis_kick(c):
    k = approach(c, 0.0, "(a)")
    c.path([(k[0], k[1] + R + 0.02), (k[0], 1.4)], color="ink", width=style.CURVE, dash="dashed", arrow="->")

    k = approach(c, 2.2, "(b)")
    c.path([(k[0] + 0.8 * R, k[1] + 0.6 * R), (k[0] + 1.25, k[1] + 1.25 * N / E)], color="accent", width=style.CURVE,
           arrow="->")
    # the triangle of the velocities, below the path
    p = (k[0] + 0.75, -0.05)
    c.path([p, (p[0] + E, p[1])], color="ink", width=style.VECTOR, arrow="->")
    c.path([(p[0] + E, p[1]), (p[0] + E, p[1] + N)], color="ink", width=style.VECTOR, arrow="->")
    c.path([p, (p[0] + E, p[1] + N)], color="accent", width=style.VECTOR, arrow="->")
    c.text((p[0] + E / 2, p[1]), "before", pos="below", gap=3)
    c.text((p[0] + E, p[1] + N / 2), "change", pos="right", gap=3)
    c.text((p[0] + E / 2, p[1] + N / 2), "after", pos="above left", gap=2, color="accent")

    # the compass
    o = (5.0, 0.95)
    c.path([o, (o[0], o[1] + 0.3)], color="ink", width=style.CTRL, arrow="->")
    c.path([o, (o[0] + 0.3, o[1])], color="ink", width=style.CTRL, arrow="->")
    c.text((o[0], o[1] + 0.3), "N", pos="above", gap=2)
    c.text((o[0] + 0.3, o[1]), "E", pos="right", gap=2)
