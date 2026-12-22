"""S14, Chapter 10, fig:frc-faces (sec:frc-friction, why the area matters little). The same brick (seen from the
side, 0.66 by 0.2 units, about 22 cm by 6.5 cm) pulled at a steady speed along the same floor by a force meter.
(a) It lies on its large face. (b) It stands on its small face (seen from the side, 0.3 by 0.66 units). The face in contact is drawn in the accent. The two
force meters show the same reading (the pointers are drawn alike). No numbers.
"""

from _s14_08b import spring_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

BL, BS = 0.66, 0.2            # the long and the short side of the brick, as drawn
HOOK = 0.08                   # the height of the hook above the floor

ALT = ("Two panels. In each, a brick stands on a level floor, and a force meter pulls it to the right from a hook "
       "low on its right side. (a) The brick lies flat on its large face. (b) The brick stands on its small face. "
       "The face that touches the floor is marked in colour. The pointers of the two force meters are in the same "
       "place.")


@figure("s14-10-faces", size=(5.3, 1.3), panels=2, share=True, alt=ALT)
def faces(a, b):
    for p, (w, h), cap in ((a, (BL, BS), "on its large face"), (b, (0.3, BL), "on its small face")):
        p.caption = cap
        x0 = -0.2 - w
        ph.ground(p, x0 - 0.15, 0.75, 0.0)
        ph.block(p, (x0 + w / 2, h / 2), w, h)
        p.path([(x0, 0.0), (x0 + w, 0.0)], color="accent", width=style.CURVE)
        spring_scale(p, (0.6, HOOK), (x0 + w + 0.005, HOOK))
