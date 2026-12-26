"""R1, Chapter 3, fig:tdl-two-frames and sec:tdl-length-contraction. The fall of a muon of gamma = 9 through 15 km
of air, in two frames, on one scale.

(a) The frame of the ground: the air is 15 km thick, the muon falls at 0.994c, the fall takes 50.3 us on the clocks
of the ground, and the muon clock goes from 0 to 5.6 us.
(b) The frame of the muon: the air is 15/9 = 1.67 km thick and moves up at 0.994c; the muon clock again goes from 0
to 5.6 us when the ground arrives (_r1_03). The moving figure tdl-two-frames lets the reader change gamma.
"""

from _r1_03 import B_AIR, G_AIR, H_AIR, L_AIR, T_AIR, T_MU

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = 2.6 / (H_AIR / 1e3)           # inches of drawing per km
W = 0.5                           # the width of the column of air
US = r"\ \mu\mathrm{s}"
assert f"{T_AIR * 1e6:.1f}" == "50.3" and f"{T_MU * 1e6:.1f}" == "5.6" and f"{B_AIR:.3f}" == "0.994"
assert f"{L_AIR / 1e3:.2f}" == "1.67" and G_AIR == 9.0

ALT = ("Two panels side by side on one scale. In the first, the frame of the ground, a tall column of air 15 "
       "kilometres high stands on the ground, with a muon at its top falling at 0.994 c. Its clock reads 0 at the top "
       "and 5.6 microseconds when it reaches the ground, while the clocks of the ground count 50.3 microseconds for "
       "the fall. In the second, the frame of the muon, the column of air is only 1.67 kilometres high, a ninth of "
       "the first, and moves up at 0.994 c towards the muon, which stays at its top. The muon clock again goes from "
       "0 to 5.6 microseconds by the time the ground arrives.")


def column(c, h):
    """The air from the ground at height 0 up to h (drawing units), with the muon at its top."""
    c.region([(0.0, 0.0), (W, 0.0), (W, h), (0.0, h)], color="muted", k=0.8)
    ph.ground(c, -0.35, W + 0.35, 0.0)


@figure("r1-03-two-frames", size=(FULL, 3.3), panels=2, alt=ALT)
def two_frames(a, b):
    h = S * H_AIR / 1e3
    column(a, h)
    a.text((W, 0.4 * h), "air", pos="right", gap=4)
    a.point((W / 2, h), color="accent", r=3.2, hollow=True)
    a.label((W / 2, h), r"0", pos="right", color="accent", gap=6)
    a.arrow((W / 2, h - 0.12), (W / 2, h - 0.7), color="accent", width=style.VECTOR, label=r"0.994c", pos="right")
    a.point((W / 2, 0.08), color="accent", r=3.2)
    a.label((W / 2, 0.08), r"5.6" + US, pos="right", color="accent", gap=6)
    a.label((W / 2, 0.0), r"t = 50.3" + US, pos="below", gap=14)
    ph.dimension(a, (-0.2, 0.0), (-0.2, h), r"15\ \mathrm{km}")
    a.caption = "the frame of the ground"
    k = S * L_AIR / 1e3
    column(b, k)
    b.path([(0.0, 0.0), (0.0, h)], color=None)    # no line: it keeps the ground of (b) level with that of (a)
    b.point((W / 2, k), color="accent", r=3.2)
    b.label((W / 2, k), r"0 \to 5.6" + US, pos="above", color="accent", gap=6)
    b.arrow((W + 0.2, -0.05), (W + 0.2, 0.55), color="ink", width=style.VECTOR, label=r"0.994c", pos="right")
    ph.dimension(b, (-0.2, 0.0), (-0.2, k), r"1.67\ \mathrm{km}")
    b.caption = "the frame of the muon"
