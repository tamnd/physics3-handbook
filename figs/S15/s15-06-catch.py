"""S15, Chapter 6, fig:imp-catch (ex:imp-egg), the still of the moving figure imp-catch. (a) An egg flies level
to the right (the positive direction) into a cupped hand. The hand moves back a distance d with the egg (the dashed
hand and egg show where they stop), and the push of the hand on the egg points back, starting where the hand
touches the egg. (b) The speed of the egg against the time for a give of 2 cm and of 20 cm: with a steady slowing
each graph is a triangle of height v_initial = 5.0 m/s and base Delta t = 2 d / v_initial (EGG_DT of _s15_06d.py),
0.0080 s and 0.080 s, and its area is the give d.
"""

from _s15_03a import open_arrow
from _s15_06d import EGG_D, EGG_DT, EGG_V, egg, hand, positive

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert EGG_V == 5.0 and EGG_D == (0.02, 0.20)
YE = 0.55          # the height of the line of the egg in (a)
D = 0.6            # the give d in the drawing of (a)
RX, RY = 0.16, 0.12  # the half axes of the egg in (a)
PALM = 0.17        # the palm of the cupped hand, from the centre of its cup: it touches the egg at 1.06 RX

ALT = ("Two panels. (a) An egg moves right into a cupped hand at the end of an arm. An open arrow above the egg "
       "points right, marked v initial. An arrow from the point where the hand touches the egg points left, "
       "marked push of the hand. A dashed hand and a dashed egg further right show where they stop, and a double "
       "arrow between the two palms is marked d. A thin arrow at the lower left points right, marked positive. "
       "(b) A graph of the speed v of the egg in metres per second, from 0 to 6, against the time t in "
       "milliseconds, from 0 to 90. Two shaded triangles start at 5 metres per second at time zero. The narrow "
       "one falls to zero at 8 milliseconds and is marked 2 cm. The wide one falls to zero at 80 milliseconds and "
       "is marked 20 cm.")


@figure("s15-06-catch", size=(4.7, 1.9), panels=2, ratios=(1.2, 1.0), alt=ALT)
def catch(a, b):
    a.view(-1.4, 1.15, -0.22, 1.05)
    a.caption = "the catch"
    egg(a, (D, YE), rx=RX, ry=RY, color="muted", dash="dashed")
    hand(a, D, YE, r=PALM, color="muted", dash="dashed")
    egg(a, (0.0, YE), rx=RX, ry=RY)
    hand(a, 0.0, YE, r=PALM)
    for x in (PALM, D + PALM):
        a.path([(x, YE + 0.24), (x, 0.92)], color="muted", width=style.CONSTR)
    a.path([(PALM, 0.86), (D + PALM, 0.86)], color="muted", width=style.CONSTR, arrow="<->")
    a.label((PALM + D / 2, 0.86), "d", pos="above")
    open_arrow(a, (-0.7, 0.86), (-0.16, 0.86))
    a.label((-0.43, 0.9), r"v_\text{initial}", pos="above")
    tip = ph.force(a, (1.06 * RX, YE), (-0.8, 0.0), color="ink")
    a.text((tip[0] - 0.12, YE - 0.08), "push of the hand", pos="below")
    positive(a, (-1.3, -0.14))

    b.caption = "speed and time"
    f = ph.Frame(b, (0, 90), (0, 6), box=(0.0, 0.0, 1.9, 1.35))
    f.axes("t", "v", "ms", "m/s", xticks=range(0, 81, 20), yticks=[0, 2, 4, 6], grid=False, over=(0.2, 0.12))
    for dt, col in ((EGG_DT[1], "muted"), (EGG_DT[0], "accent")):
        tri = [tuple(f(0, 0)), tuple(f(0, EGG_V)), tuple(f(1000 * dt, 0))]
        b.region(tri, color=col)
        b.path([tri[1], tri[2]], color="accent" if col == "accent" else "ink", width=style.CURVE)
    b.text(f(11, 1.0), "2 cm", pos="right")
    b.text(f(46, 2.7), "20 cm", pos="right")
