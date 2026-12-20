"""F3, Chapter 1, fig:vec-boat. A boat crosses a river 80 m wide that flows at u = 1.2 m/s (ex:vec-boat).

(a) The boat points straight across at v = 2.0 m/s through the water; over the bed it moves at (1.2, 2.0) m/s and
lands 80 x 1.2/2.0 = 48 m downstream after 40 s. (b) It points beta = 36.9 degrees upstream, v = (-1.2, 1.6) m/s,
and the sum is (0, 1.6) m/s, straight across. The drawing is in metres; a velocity of 1 m/s is drawn 15 m long.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

W, U, V = 80.0, 1.2, 2.0
K = 15.0                                      # metres of the drawing per m/s
BETA = math.degrees(math.asin(U / V))
assert abs(BETA - 36.87) < 0.01 and abs(W * U / V - 48) < 1e-9 and abs(math.sqrt(V**2 - U**2) - 1.6) < 1e-9

ALT = ("Two views of a river from above, with banks at the top and the bottom and the water flowing to the right. "
       "(a) At the start on the lower bank, an arrow points straight across, the velocity of the boat through the "
       "water; from its tip a short arrow points to the right, the velocity of the water; their sum points up and "
       "to the right. A dashed path goes from the start to the far bank, 48 m downstream. (b) The boat points up "
       "and to the left, upstream at 36.9 degrees from straight across; the arrow of the water from its tip brings "
       "the sum to a point straight above the start, and the dashed path goes straight across.")


def river(c):
    for y in (0, W):
        c.segment((-35, y), (75, y), color="ink", width=style.CURVE)
    for x in (-25, 15, 55):
        c.arrow((x, 0.5 * W), (x + 12, 0.5 * W), color="muted", width=style.CTRL)
    c.text((61, 0.5 * W - 7), "1.2 m/s", size="footnotesize", color="mutedtext")
    c.view(-36, 76, -8, W + 8)


@figure("f3-01-boat", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def boat(a, b):
    river(a)
    vw = np.array([0.0, V]) * K
    u = np.array([U, 0.0]) * K
    a.helper((0, 0), (W * U / V, W))
    a.arrow((0, 0), vw, label="\\mathbf{v}", at=0.5, pos="left")
    a.arrow(vw, vw + u, label="\\mathbf{u}", at=0.5, pos="above")
    a.arrow((0, 0), vw + u, color="accent", width=style.CURVE, at=0.45, pos="right",
            label="\\mathbf{v} + \\mathbf{u}")
    a.point((W * U / V, W), r=2.2)
    a.label((W * U / V, W), "48\\ \\mathrm{m}", pos="above")
    a.caption = "pointed across"

    river(b)
    vw = np.array([-U, math.sqrt(V**2 - U**2)]) * K
    b.helper((0, 0), (0, W))
    b.arrow((0, 0), vw, label="\\mathbf{v}", at=0.5, pos="left")
    b.arrow(vw, vw + u, label="\\mathbf{u}", at=0.5, pos="above")
    b.arrow((0, 0), vw + u, color="accent", width=style.CURVE, at=0.5, pos="right",
            label="\\mathbf{v} + \\mathbf{u}")
    b.angle((0, 0), (0, 1), vw, label="\\beta", r=20)
    b.point((0, W), r=2.2)
    b.caption = "pointed upstream"
