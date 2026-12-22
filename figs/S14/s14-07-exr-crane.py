"""S14, Chapter 7, fig:snd-exr-crane. The crate of exr:snd-crane (CRANE_* of _s14_07c, made up: 500 kg, the weight
4.91 kN, the pull of the cable 5.41 kN). One canvas in inches. (a) The scene: the arm of a crane, the cable and the
hook, the crate in the air, the ground below, and a thin arrow marked up. (b) The crate as a box with its two forces
from the centre, drawn to scale (K in for each newton): the pull of the cable up and the weight down.
"""

from _s14_07c import CRANE_T, CRANE_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.8 / 5.5e3             # in for each newton in (b)
MB = (2.3, 0.85)            # the centre of the box in (b)
assert (CRANE_W, CRANE_T) == (4.91e3, 5.41e3)

ALT = ("Two drawings. (a) A crate hangs from the cable of a crane, above the ground. A thin arrow beside it points "
       "up, marked up. (b) The crate as a box with two arrows from its centre. The arrow marked pull of the cable "
       "points up, and the arrow marked weight points down. The upward arrow is a little longer.")


@figure("s14-07-exr-crane", size=(3.6, 1.9), alt=ALT)
def crane(c):
    c.text((-0.05, 1.75), "(a)")
    c.path([(0.0, 1.62), (1.35, 1.62)], color="ink", width=style.CURVE)
    c.path([(0.0, 1.55), (1.35, 1.55)], color="ink", width=style.CTRL)
    for x in (0.15, 0.4, 0.65, 0.9, 1.15):
        c.path([(x, 1.55), (x + 0.12, 1.62)], color="ink", width=style.CTRL)
    ph.rope(c, [(0.85, 1.55), (0.85, 0.95)])
    c.path([(0.85, 0.95), (0.62, 0.8)], color="ink", width=style.CTRL)
    c.path([(0.85, 0.95), (1.08, 0.8)], color="ink", width=style.CTRL)
    ph.block(c, (0.85, 0.6), w=0.6, h=0.4, fill="muted")
    ph.ground(c, 0.0, 1.5, y=0.0)
    c.arrow((1.35, 0.45), (1.35, 1.0), color="muted", width=style.CTRL)
    c.text((1.35, 1.0), "up", pos="above", color="muted")

    c.text((1.75, 1.75), "(b)")
    ph.block(c, MB, w=0.36, h=0.26, fill="muted")
    up = ph.force(c, MB, (0.0, K * CRANE_T), kind="tension")
    dn = ph.force(c, MB, (0.0, -K * CRANE_W), kind="weight")
    c.text(up, "pull of the cable", pos="right", gap=3, color="series4")
    c.text(dn, "weight", pos="right", gap=3, color="series1")
