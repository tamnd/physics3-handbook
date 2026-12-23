"""F2, Chapter 12, fig:sys-neutron-methods. The two ways to measure the neutron lifetime, as schematics, not to scale.

(a) A bottle: ultracold neutrons are held by walls, gravity or a magnetic field for a storage time t, and the
survivors are counted. Any other loss, such as through the walls, empties the bottle faster. (b) A beam: cold
neutrons pass through a trap that collects the protons of their decays in a known length of beam; a detector counts
the protons, and a thin monitor downstream counts the neutrons. The lifetime is the number of neutrons in the length
divided by the rate of decays in it.
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Two schematics side by side. (a) A bowl drawn as three walls, open at the top, holds eight dots labelled "
       "neutrons. The words store for t, then count sit above it. A grey arrow leaves through the right wall, labelled "
       "loss. (b) A long horizontal arrow labelled neutron beam passes from left to right through a rectangle "
       "labelled proton trap. An arrow goes up from the rectangle to a small box labelled proton detector. Further "
       "right the beam crosses a thin vertical bar labelled neutron monitor.")

NEUTRONS = np.array([[0.35, 0.25], [0.7, 0.18], [1.05, 0.3], [1.4, 0.2], [0.5, 0.55], [0.9, 0.62], [1.25, 0.5],
                    [1.55, 0.45]])
assert len(NEUTRONS) == 8 and NEUTRONS[:, 0].min() > 0.2 and NEUTRONS[:, 0].max() < 1.7


def box(c, x0, y0, x1, y1):
    """The outline of a rectangle."""
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    for p, q in zip(pts, pts[1:]):
        c.segment(p, q, color="ink", width=style.VECTOR)


@figure("f2-12-neutron-methods", size=(FULL, 1.8), aspect="equal", alt=ALT)
def methods(c):
    wall = dict(color="ink", width=2.2)
    # (a) the bottle
    c.label((-0.2, 1.45), r"\text{(a)}", pos="right")
    c.segment((0.1, 1.0), (0.1, 0.0), **wall)
    c.segment((0.1, 0.0), (1.8, 0.0), **wall)
    c.segment((1.8, 0.0), (1.8, 1.0), **wall)
    for p in NEUTRONS:
        c.point(p, r=1.8, color="accent")
    c.label((0.95, 0.75), r"\text{neutrons}", pos="above")
    c.label((0.95, 1.05), r"\text{store for } t\text{, then count}", pos="above")
    c.arrow((1.6, 0.35), (2.25, 0.35), color="muted", width=style.CTRL)
    c.label((2.25, 0.35), r"\text{loss}", pos="right")
    # (b) the beam
    x0 = 2.95
    c.label((x0 - 0.15, 1.45), r"\text{(b)}", pos="right")
    c.arrow((x0 - 0.15, 0.3), (x0 + 3.55, 0.3), color="accent", width=style.CURVE)
    c.label((x0 - 0.15, 0.3), r"\text{neutron beam}", pos="above right", gap=4)
    box(c, x0 + 1.3, 0.1, x0 + 2.4, 0.5)
    c.label((x0 + 1.85, 0.1), r"\text{proton trap}", pos="below")
    c.arrow((x0 + 1.85, 0.5), (x0 + 1.85, 0.95), color="ink", width=style.CTRL)
    box(c, x0 + 1.55, 0.95, x0 + 2.15, 1.2)
    c.label((x0 + 2.15, 1.08), r"\text{proton detector}", pos="right")
    c.segment((x0 + 3.1, 0.05), (x0 + 3.1, 0.55), color="ink", width=2.2)
    c.label((x0 + 3.1, 0.55), r"\text{neutron monitor}", pos="above")
