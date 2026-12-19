"""E1, Chapter 9, fig:mmt-stern-gerlach. The experiment of Gerlach and Stern (1922), drawn as a sketch, not to
scale. Silver atoms leave an oven, a slit makes a narrow beam, and the beam passes between the poles of a magnet
whose north pole is a sharp edge, so that the field is stronger near the edge and B_z grows upward. The force
m_z dB_z/dz pushes each atom up or down according to its m_z. On the glass plate at the end, classical physics
expects one filled band (every m_z from -m to +m), widest at the middle of the slit, where the gradient is largest;
the plate showed two separate lines that meet only at the ends, where the gradient is small."""

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALT = ("A sketch of the Stern-Gerlach experiment. Silver atoms leave an oven on the left and pass through a slit. "
       "The beam goes between two magnet poles: the upper pole is a sharp edge and the lower pole is flat with a "
       "groove. The beam splits into an upper and a lower beam that reach a plate on the right. Two small views of "
       "the plate compare the classical expectation, one filled band, with the result, two separate curved lines that meet only at their ends.")


@figure("e1-09-stern-gerlach", size=(FULL, 1.9), panels=2, ratios=(3.0, 1.15), share=True, alt=ALT)
def sg(a, b):
    a.view(-0.4, 10.6, -1.7, 1.7)
    a.path([(0, -0.5), (1.1, -0.5), (1.1, 0.5), (0, 0.5)], color="ink", width=style.CTRL, closed=True,
           fill=tint("accent", 0.8))
    a.text((0.55, -0.55), "oven", pos="below", color="mutedtext")
    a.segment((2.0, 0.08), (2.0, 0.6), color="ink", width=style.CURVE)
    a.segment((2.0, -0.08), (2.0, -0.6), color="ink", width=style.CURVE)
    a.text((2.0, -0.65), "slit", pos="below", color="mutedtext")
    # the poles: a wedge above, a grooved block below
    a.path([(3.5, 1.45), (7.0, 1.45), (7.0, 0.95), (5.25, 0.35), (3.5, 0.95)], color="ink", width=style.CTRL,
           closed=True, fill=tint("accent", 0.55))
    a.label((5.25, 1.05), "N", pos="center", math=False, gap=0)
    a.path([(3.5, -1.45), (7.0, -1.45), (7.0, -0.45), (5.6, -0.45), (5.6, -0.7), (4.9, -0.7), (4.9, -0.45),
            (3.5, -0.45)], color="ink", width=style.CTRL, closed=True, fill="white")
    a.label((5.25, -1.1), "S", pos="center", math=False, gap=0)
    # the beam, then the two beams
    a.path([(1.1, 0), (5.0, 0)], color="ink", width=style.VECTOR)
    xs = np.linspace(5.0, 9.6, 30)
    for s in (1, -1):
        ys = s * 0.03 * (xs - 5.0) ** 2
        a.path(np.column_stack([xs, ys]), color="ink", width=style.VECTOR)
    a.path([(9.6, -1.35), (9.95, -1.35), (9.95, 1.35), (9.6, 1.35)], color="ink", width=style.CTRL, closed=True,
           fill=tint("muted", 0.85))
    a.text((9.8, 1.4), "plate", pos="above", color="mutedtext")
    a.arrow((8.0, -1.4), (8.0, -0.85), color="ink", width=style.CTRL)
    a.label((8.0, -1.3), "z", pos="right")
    a.caption = "the set-up"

    b.view(-0.3, 3.6, -1.7, 1.7)
    for x0, name in ((0.0, "expected"), (1.9, "observed")):
        b.path([(x0, -1.2), (x0 + 1.4, -1.2), (x0 + 1.4, 1.2), (x0, 1.2)], color="ink", width=style.CTRL,
               closed=True, fill=tint("muted", 0.85))
        b.text((x0 + 0.7, -1.25), name, pos="below", color="mutedtext")
    t = np.linspace(-1, 1, 41)
    lip = 0.72 * (1 - t**2)
    lens = np.concatenate([np.column_stack([0.7 + 0.5 * t, lip]), np.column_stack([0.7 - 0.5 * t, -lip])])
    b.path(lens, color="ink", width=style.CTRL, closed=True, fill="ink")
    for s in (1, -1):
        b.path(np.column_stack([2.6 + 0.5 * t, s * lip]), color="ink", width=2.0)
    b.caption = "the plate"
