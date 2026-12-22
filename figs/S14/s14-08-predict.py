"""S14, Chapter 8, fig:trd-predict (index.md, the Predict). A truck moves to the right (open arrow, its velocity) and
a fly hangs in the air in front of it. The question of the Predict: during the hit, which force is larger, the
force of the truck on the fly or the force of the fly on the truck? Not to scale (the fly is drawn far too large);
no values here (sec:trd-third-law gives them).
"""

from _s14_02a import open_arrow
from _s14_08a import fly, truck

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A truck seen from the side drives to the right on a road. Above it an open arrow to the right is marked v. "
       "In front of the truck, at the height of the windscreen, a small fly hangs in the air, with the word fly "
       "above it.")


@figure("s14-08-predict", size=(4.7, 1.5), alt=ALT)
def predict(c):
    ph.ground(c, -0.1, 3.3, 0.0)
    front = truck(c, 0.0, 0.0, L=2.0, H=0.75)
    open_arrow(c, (0.5, 1.15), (1.5, 1.15), color="ink", w=0.035, head=0.13)
    c.label((1.5, 1.15), r"\mathbf{v}", pos="right", gap=3)
    fly(c, (front[0] + 0.75, front[1] + 0.05), s=0.3)
    c.text((front[0] + 0.78, front[1] + 0.25), "fly", pos="above", gap=2)
