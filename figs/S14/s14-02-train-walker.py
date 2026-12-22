"""S14, Chapter 2, fig:vel-train-walker. A walker toward the back of a train (ex:vel-train-walker), not to scale.

The train moves to the right at v_TG = 20 m/s over the ground; the walker moves to the left along the train at
v_WT = -1.5 m/s; the sum v_WG = 18.5 m/s is the velocity of the walker over the ground. The arrows are not to scale.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

V_TG, V_WT = 20.0, -1.5
assert V_WT + V_TG == 18.5

ALT = ("A train car seen from the side on a track, with windows and a person standing inside. A long arrow above the "
       "train points to the right and is marked v_TG = 20 m/s. A short arrow at the person points to the left and is "
       "marked v_WT = -1.5 m/s. An arrow under the track points to the right, a little shorter than the top one, and "
       "is marked v_WG = 18.5 m/s.")


@figure("s14-02-train-walker", size=(4.6, 2.2), alt=ALT)
def train(c):
    ph.ground(c, -0.4, 5.4, 0.0)
    c.path([(-0.4, 0.06), (5.4, 0.06)], color="ink", width=style.VECTOR)
    c.rounded_rect(0.0, 0.3, 5.0, 1.85, 0.12, color="ink", width=style.VECTOR, fill="accent!12")
    for x in (0.25, 1.25, 3.25, 4.25):
        c.rounded_rect(x, 1.25, x + 0.55, 1.65, 0.05, color="ink", width=style.CTRL, fill="white")
    for x in (0.7, 1.3, 3.7, 4.3):
        c.circle((x, 0.2), 0.14, color="ink", width=style.VECTOR, fill="white")
    ph.person(c, (2.5, 0.4), h=1.15, arm=-110, lean=-0.04)
    c.arrow((2.35, 0.95), (1.75, 0.95), color="accent", width=style.VECTOR)
    c.label((1.75, 0.95), r"v_\text{WT} = -1.5\,\mathrm{m/s}", pos="left", color="accent", gap=3)
    c.arrow((0.4, 2.15), (4.6, 2.15), color="ink", width=style.VECTOR)
    c.label((2.5, 2.15), r"v_\text{TG} = 20\,\mathrm{m/s}", pos="above", gap=3)
    c.arrow((0.55, -0.4), (4.4, -0.4), color="accent", width=style.VECTOR)
    c.label((2.5, -0.4), r"v_\text{WG} = 18.5\,\mathrm{m/s}", pos="below", color="accent", gap=3)
