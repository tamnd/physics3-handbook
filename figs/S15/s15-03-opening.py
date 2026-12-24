"""S15, Chapter 3, fig:kpe-opening (the opening). A ball let go from rest 2.0 m above the floor, beside two metre sticks
stood end to end, drawn in metres at seven instants 0.1 s apart (FALL_DT of _s15_03a.py): it has fallen
y = g t^2 / 2 = 0, 4.9, 19.6, 44.1, 78.5, 122.6 and 176.6 cm. Beside each image a level bar shows the kinetic energy
of the ball at that instant, m g y by the work of gravity: its length is in step with the distance fallen (1.4 units
of the drawing for each metre, no numbers), so the ends of the bars lie on a straight dashed line while the images
crowd together at the top. The ball is drawn larger than a tennis ball (radius 5 cm), so the first two images
overlap, as in a photograph with a flash.
"""

from _s15_03a import COL_K, FALL_DT, G

from phb.figlib import figure, style
from phb.figlib import physics as ph

H0 = 2.0                                       # m, the height of the start above the floor
TS = [i * FALL_DT for i in range(7)]
YS = [H0 - 0.5 * G * t * t for t in TS]        # m, the height of the centre at each instant
assert [f"{100 * (H0 - y):.1f}" for y in YS] == ["0.0", "4.9", "19.6", "44.1", "78.5", "122.6", "176.6"]
assert YS[-1] > 0.1                            # the last image is still above the floor

R = 0.05                                       # the ball drawn (m)
XS, SW = 0.0, 0.1                              # the right edge of the sticks and their width
XB = 0.3                                       # the line of the ball
X0, S, BH = 0.6, 1.4, 0.06                     # the start of the bars, units per metre fallen, bar height

ALT = ("A ball falls beside two metre sticks that stand end to end on the floor, numbered every half metre up to 2. "
       "The ball is drawn at seven instants: the images crowd together near the top and spread out lower down. Beside each "
       "image a level bar, marked kinetic energy, shows the kinetic energy of the ball at that instant. The first "
       "image has no bar, and the bars grow longer down the fall. A dashed straight line runs through the ends of "
       "all the bars.")


@figure("s15-03-opening", size=(5.2, 3.0), alt=ALT)
def opening(c):
    ph.ground(c, -0.55, X0 + S * (H0 - YS[-1]) + 0.45, 0.0)
    for y0 in (0.0, 1.0):
        c.path([(XS - SW, y0), (XS, y0), (XS, y0 + 1.0), (XS - SW, y0 + 1.0)], color="ink", width=style.CTRL,
               closed=True, fill="series2!12")
    for i in range(21):
        y = 0.1 * i
        big = i % 5 == 0
        c.path([(XS, y), (XS - (0.06 if big else 0.035), y)], color="ink", width=style.CONSTR)
        if big and i:
            c.label((XS - SW, y), f"{y:g}", pos="left", size="footnotesize", gap=2)
    c.text((XS - SW / 2, H0 + 0.08), "m", pos="above", gap=2)
    for y in YS:
        ph.ball(c, (XB, y), R, fill="muted", k=0.55)
    for y in YS:
        L = S * (H0 - y)
        if L > 1e-9:
            c.path([(X0, y - BH / 2), (X0 + L, y - BH / 2), (X0 + L, y + BH / 2), (X0, y + BH / 2)], color=COL_K,
                   width=style.CTRL, closed=True, fill=f"{COL_K}!35")
    c.path([(X0, H0 + 0.05), (X0, YS[-1] - 0.12)], color="ink", width=style.AXIS)
    c.path([(X0, H0), (X0 + S * (H0 - YS[-1]) + 0.15, YS[-1] - 0.15 * H0 / (S * H0))], color="muted",
           width=style.CTRL, dash="dashed")
    c.text((X0 + 0.25, H0 + 0.02), "kinetic energy", pos="right", color=COL_K)
