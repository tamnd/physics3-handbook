"""R1, Chapter 12, fig:eqv-tower. The test of Pound and Rebka (1960), not to scale.

(a) The tower, 22.5 m tall. The source of 14.4 keV gamma rays of iron 57 rides on the cone of a loudspeaker at the
bottom; the rays (dashed) climb to the absorber of iron 57 at the top, and a counter above it counts the rays that
pass. (b) The fraction of the rays that pass against the speed v of the source toward the absorber: a dip of the
shape 1 - D / (1 + ((v - v0)/w)^2). Without gravity (dashed) the dip is centred at v = 0. The rays that climb lose
gh/c^2 = 2.46e-15 of their frequency, and the source makes up for it at v0 = gh/c = 0.74 um/s. That is about 1/130
of the width of the line; the drawing puts the shift at 1/4 of the width, far larger than it is.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C, G, H = 2.99792458e8, 9.81, 22.5
assert round(G * H / C ** 2, 17) == 2.46e-15 and round(G * H / C * 1e6, 2) == 0.74
W = 1.0              # the half width of the dip, in the units of the graph
V0 = 0.5             # the shift as drawn: 1/4 of the full width 2W
D = 0.6


def passing(v: float, v0: float) -> float:
    return 1 - D / (1 + ((v - v0) / W) ** 2)


assert passing(V0, V0) == 1 - D and passing(0, 0) == 1 - D

ALT = ("Two drawings side by side. The first shows a tall narrow tower. At its foot a small source sits on the cone "
       "of a loudspeaker; a dashed arrow, the gamma rays, runs up the tower to a thin absorber at the top, with a "
       "box for the counter above it. A dimension beside the tower gives 22.5 metres. The second is a graph of the "
       "fraction of rays that pass against the speed v of the source. A dashed curve dips to a minimum at v equal "
       "to 0. An accent curve of the same shape dips to its minimum a little to the right, at v equal to g h over "
       "c.")


@figure("r1-12-tower", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def tower(a, b):
    a.view(-1.0, 1.0, -0.25, 2.25)
    a.path([(-0.22, 0.0), (0.22, 0.0), (0.22, 2.0), (-0.22, 2.0)], color="muted", width=style.CONSTR, closed=True)
    ph.ground(a, -0.6, 0.6, 0.0)
    a.polygon([(-0.12, 0.05), (0.12, 0.05), (0.07, 0.17), (-0.07, 0.17)], color="ink", width=style.VECTOR)
    a.point((0.0, 0.2), r=2.4, color="accent")
    a.arrow((0.0, 0.28), (0.0, 1.68), color="accent", width=style.VECTOR, dash="dashed")
    a.segment((-0.14, 1.74), (0.14, 1.74), color="ink", width=style.CURVE)
    a.rounded_rect(-0.12, 1.82, 0.12, 1.96, 0.02, color="ink", width=style.VECTOR)
    a.text((0.22, 0.08), "loudspeaker", pos="right", gap=4)
    a.text((0.22, 0.32), "source", pos="right", gap=4)
    a.text((0.14, 1.74), "absorber", pos="right", gap=6)
    a.text((0.12, 1.89), "counter", pos="right", gap=6)
    ph.dimension(a, (-0.42, 0.0), (-0.42, 2.0), r"22.5\ \mathrm{m}", offset=0.0)
    a.caption = "the tower"
    f = ph.Frame(b, (-3.5, 3), (0.3, 1.1), box=(0, 0, 2.3, 1.9))
    f.axes("v", r"\text{passing}", xticks=[0, V0], yticks=[], xticklabels=["0", ""], grid=False, yat=-3.5)
    b.path([f(V0, 0.3), f(V0, 1 - D)], color="muted", width=style.GRID, dash="dotted")
    b.label(f(V0, 0.33), "gh/c", pos="above right", gap=2)
    f.curve(lambda v: passing(v, 0.0), -3.5, 3, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda v: passing(v, V0), -3.5, 3, color="accent", width=style.CURVE)
    b.text(f(-1.4, passing(-1.4, 0.0)), "no gravity", pos="below left", gap=3)
    b.text(f(1.9, passing(1.9, V0)), "gravity", pos="below right", gap=3, color="accent")
    b.caption = "the rays that pass"
