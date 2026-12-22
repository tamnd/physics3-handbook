"""S14, Chapter 6, fig:fst-mis-puck. A puck that slides to the right on ice, for mis:fst-force-of-motion.

(a) The wrong idea: a dashed arrow forward, a "force of motion" in the puck, with the velocity of the puck (open
arrow). (b) The forces that act: the weight down and the push of the ice up, with the same length, and a small
friction of the ice backward, with the same velocity (open arrow). No force points forward. Not to scale.
"""

from _s14_02a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

W, H = 0.36, 0.16        # the puck as a flat box
UP = 0.45                # the length of the up and down arrows
FR = 0.3                 # the length of the friction arrow (small, not to scale)
VY = 0.78                # the height of the velocity arrow

ALT = ("Two drawings of a flat puck that slides to the right, each with an open arrow above it pointing to the "
       "right, marked velocity. (a) The puck on a line of ice, with a dashed arrow from its centre pointing to the "
       "right, marked force of motion. (b) The puck by itself, with three arrows from its centre: push of the ice "
       "points up, weight points down with the same length, and a short arrow marked friction points to the left. "
       "No arrow points to the right.")


def velocity(c):
    open_arrow(c, (-0.3, VY), (0.35, VY), color="ink", w=0.035, head=0.13)
    c.text((-0.3, VY), "velocity", pos="left", gap=4)


@figure("s14-06-mis-puck", size=(4.6, 1.75), panels=2, share=True, alt=ALT)
def mis_puck(a, b):
    ph.ground(a, -0.8, 0.9, y=0.0)
    a.text((-0.8, 0.0), "ice", pos="above right", gap=3)
    ph.block(a, (0.0, H / 2), w=W, h=H, fill="ink", k=0.45)
    a.path([(0.0, H / 2), (0.75, H / 2)], color="ink", width=style.VECTOR, dash="dashed", arrow="->")
    a.text((0.75, H / 2), "force of motion", pos="above", gap=6)
    velocity(a)
    ph.block(b, (0.0, 0.0), w=W, h=H, fill="ink", k=0.45)
    up = ph.force(b, (0.0, 0.0), (0.0, UP), kind="normal")
    dn = ph.force(b, (0.0, 0.0), (0.0, -UP), kind="weight")
    fr = ph.force(b, (0.0, 0.0), (-FR, 0.0), kind="friction")
    b.text(up, "push of the ice", pos="right", gap=4, color="series3")
    b.text(dn, "weight", pos="right", gap=4, color="series1")
    b.text(fr, "friction", pos="left", gap=4, color="series2")
    velocity(b)
