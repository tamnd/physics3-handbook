"""S14, Chapter 7, fig:snd-skater. The skater of ex:snd-skater (SKATER_* of _s14_07b: 60 kg, from 5.0 m/s to rest in
2.0 s, a = -2.5 m/s^2, net force 150 N backward, 5.0 m), made-up values. One canvas in inches.

(a) The skater on the ice, her velocity (open arrow, forward) and her acceleration (thin arrow, backward). (b) The
skater as a box with her forces from its middle: the push of the ice on the blades, backward; the weight, down; the
push of the ice up (equal to the weight). A sketch, not to scale. (c) Her velocity against the time, a straight line
from 5.0 m/s at 0 to 0 at 2.0 s; the triangle under it is shaded (its area is the 5.0 m she slides).
"""

from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_07b import SKATER_T, SKATER_V0

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Three drawings. (a) A stick person stands on ice and slides to the right. Above her an open arrow points "
       "forward, marked v, and a thin arrow points backward, marked a. (b) The skater as a box on the ice with "
       "three arrows from its middle: friction of the ice pointing backward, weight pointing down, and push of the ice "
       "pointing up, as long as the weight. (c) A graph of the velocity v in metres per second against the time t "
       "in seconds: a straight line falls from 5 at 0 s to 0 at 2 s, and the triangle under it is shaded.")


@figure("s14-07-skater", size=(5.3, 1.9), alt=ALT)
def skater(c):
    c.text((-0.1, 1.55), "(a)")
    ph.ground(c, -0.1, 1.0, 0.0)
    ph.person(c, (0.45, 0.0), h=0.95, arm=-25.0, lean=-0.04)
    c.path([(0.3, 0.0), (0.62, 0.0)], color="ink", width=1.6)
    open_arrow(c, (0.15, 1.2), (0.85, 1.2), color="ink", w=0.035, head=0.13)
    c.label((0.85, 1.2), r"\mathbf{v}", pos="right", gap=3)
    acc_arrow(c, (0.8, 1.45), (0.3, 1.45))
    c.label((0.3, 1.45), "a", pos="left", gap=2)

    c.text((1.2, 1.55), "(b)")
    m = (2.2, 0.5)
    ph.ground(c, 1.85, 2.6, m[1] - 0.15)
    ph.block(c, m, 0.36, 0.3)
    tip = ph.force(c, m, (-0.62, 0.0), kind="friction")
    c.text((1.84, 0.47), "friction of the ice", pos="below left", gap=2, color="series2")
    tip = ph.force(c, m, (0.0, -0.5), kind="weight")
    c.text(tip, "weight", pos="right", gap=3, color="series1")
    tip = ph.force(c, m, (0.0, 0.5), kind="normal")
    c.text(tip, "push of the ice", pos="right", gap=3, color="series3")
    c.point(m, r=1.4)

    c.text((3.15, 1.55), "(c)")
    f = ph.Frame(c, (0, 2.5), (0, 6), box=(3.6, 0.0, 4.75, 1.3))
    f.axes("t", "v", "s", "m/s", xticks=[0, 1, 2], yticks=[0, 1, 2, 3, 4, 5, 6], over=(0.1, 0.08))
    c.region([f(0, 0), f(0, SKATER_V0), f(SKATER_T, 0)], color="muted", k=0.75)
    f.curve(lambda t: SKATER_V0 * (1 - t / SKATER_T), 0, SKATER_T, color="ink")
