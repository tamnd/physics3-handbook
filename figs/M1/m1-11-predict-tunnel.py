"""M1, Chapter 11, fig:predict-tunnel. The question of the chapter opening: a ball is dropped into a straight tunnel
from one side of the Earth to the other, through the centre. Where is the pull on it large, and where small?"""

from _m1_11 import ball, earth

from phb.figlib import HALF, figure, style

ALT = ("A cross-section of the Earth with a straight tunnel through its centre from top to bottom. A ball sits at the "
       "top opening, ready to fall in. Question marks stand at the centre and halfway down.")


@figure("m1-11-predict-tunnel", size=(HALF, 1.9), alt=ALT)
def predict(c):
    earth(c, (0, 0), 1.0)
    c.polygon([(-0.06, -1.0), (0.06, -1.0), (0.06, 1.0), (-0.06, 1.0)], fill="white", color="ink", width=style.CTRL)
    ball(c, (0, 1.12), 0.1, color="accent", k=0.4)
    c.point((0, 0), color="ink", r=1.4)
    c.text((0.12, 0.0), "centre: ?", pos="right", size="small")
    c.helper((0.08, 0.5), (1.1, 0.5))
    c.text((1.1, 0.5), "halfway: ?", pos="right", size="small", gap=3)
    c.text((0.12, 1.12), "drop here", pos="right", size="small")
