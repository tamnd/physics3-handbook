"""S14, Chapter 13, fig:nla-exr-tow (exr:nla-tow). A car of 1200 kg tows a broken car of 1000 kg with a level rope
along a level road (TW_* of _s14_13c.py). A thin arrow shows the acceleration. A drawing, not to scale, with no
forces.
"""

from _s14_03a import acc_arrow
from _s14_13c import TW_M1, TW_M2, car

from phb.figlib import figure
from phb.figlib import physics as ph

assert (TW_M1, TW_M2) == (1200.0, 1000.0)

ALT = ("Two cars face right on a level road, one behind the other. The front car is marked 1200 kg, and the car "
       "behind it is marked 1000 kg. A level rope, marked rope, joins the back of the front car to the front of the "
       "other car. A thin arrow above the cars points right, marked a.")


@figure("s14-13-exr-tow", size=(5.0, 1.3), alt=ALT)
def tow(c):
    ph.ground(c, -0.1, 3.6, 0.0)
    front2, _ = car(c, 0.65, w=1.15, label=r"1000\,\mathrm{kg}")
    _, rear1 = car(c, 2.75, w=1.3, label=r"1200\,\mathrm{kg}")
    c.path([tuple(front2), tuple(rear1)], color="ink", width=ph.PART)
    c.text(((front2[0] + rear1[0]) / 2, front2[1]), "rope", pos="above", gap=4)
    acc_arrow(c, (1.4, 0.72), (2.0, 0.72))
    c.label((2.0, 0.72), "a", pos="right", gap=3)
    c.view(-0.15, 3.65, -0.15, 0.85)
