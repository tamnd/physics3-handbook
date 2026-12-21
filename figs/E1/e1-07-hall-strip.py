"""E1, Chapter 7, fig:mag-hall-strip. The strip of the Hall effect in space: which length is the width w and which
is the thickness h.

The strip has its length along x, its width w along y and its thickness h along z. The current I goes along +x and
the field B along +z, through the thickness, as in fig:mag-hall (there B is out of the page). Positive carriers
drift with v_d = +v x, and q v_d x B = q v B (x x z) = -q v B y pushes them toward the front face y = 0, which
becomes positive (+ signs), and the back face y = w negative. The Hall field E_H points from the front face to the
back face, across the width. A voltmeter between contacts in the middle of the two faces reads V_H = E_H w; with
v_d = I/(n q w h) this is V_H = I B/(n q h) (@eq:mag-hall-voltage): w drops out, and h is the length along B. The
thickness is drawn larger than to scale (in ex:mag-hall-copper, w/h = 1.0 cm / 0.10 mm = 100).
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, W, T = 3.0, 1.2, 0.32                 # length, width w, thickness h, in the units of the drawing
X, Y, Z = np.eye(3)
assert np.cross(X, Z)[1] < 0             # q > 0 drifting along +x in B along +z: force toward -y, the front face
assert abs(1.0e-2 / 1.0e-4 - 100) < 1e-9  # w/h of the copper strip of ex:mag-hall-copper

ALT = ("A flat strip drawn in space, long from left to right, wide from front to back, and thin from bottom to top. "
       "The current I flows along its length, to the right, shown by an arrow on its top face. Arrows of the field "
       "B point straight up through the strip, along its thickness h. The width w is marked along the end of the "
       "strip, from its front face to its back face, and the thickness h along the short vertical edge. The front "
       "face carries plus signs. An arrow E H on the top face points from the front face to the back face. Wires "
       "from the middle of the front face and of the back face go up to a voltmeter V H above the strip, which "
       "reads the Hall voltage across the width.")


@figure("e1-07-hall-strip", size=(WIDE * 0.85, 2.4), view=(-62, 26), alt=ALT)
def hall_strip(c):
    cam = c.camera
    pr = cam.project
    # the field: arrows along +z through the strip, two at each end
    for x, y in ((0.35, 0.3), (0.35, 0.9), (1.95, 0.3), (1.95, 0.9)):
        c.segment3((x, y, -0.75), (x, y, T + 0.85), color="accent", width=style.VECTOR, arrow=True)
    c.label((1.95, 0.9, T + 0.85), r"\mathbf{B}", pos="right", color="accent")
    # the three faces that the eye sees: the top z = h, the front y = 0, the end x = L
    c.polygon3([(0, 0, T), (L, 0, T), (L, W, T), (0, W, T)], fill="ink", k=0.93, opacity=0.92, edge="ink",
               width=1.0)
    c.polygon3([(0, 0, 0), (L, 0, 0), (L, 0, T), (0, 0, T)], fill="ink", k=0.8, opacity=0.92, edge="ink",
               width=1.0)
    c.polygon3([(L, 0, 0), (L, W, 0), (L, W, T), (L, 0, T)], fill="ink", k=0.86, opacity=0.92, edge="ink",
               width=1.0)
    # the leads and the current along +x
    c.segment3((-0.55, W / 2, T / 2), (0, W / 2, T / 2), color="ink", width=style.VECTOR)
    c.segment3((L, W / 2, T / 2), (L + 0.55, W / 2, T / 2), color="ink", width=style.VECTOR)
    c.segment3((0.65, W / 2, T), (1.15, W / 2, T), color="accent", width=style.VECTOR, arrow=True)
    c.label((0.9, W / 2, T), "I", pos="above", color="accent")
    # the charges on the front face (positive carriers) and the Hall field across the width
    for x in (0.6, 1.05, 2.25, 2.7):
        c.text(pr((x, 0, T / 2)), "+", pos="center", size="footnotesize")
    c.segment3((2.5, 0.12, T), (2.5, W - 0.12, T), color="ink", width=1.1, arrow=True)
    c.label((2.5, W / 2, T), r"\mathbf{E}_\mathrm{H}", pos="below right")
    # the voltmeter across the width, from contacts in the middle of the front face and of the back face
    zt = T + 0.95
    front, back = np.array([1.5, 0, T / 2]), np.array([1.5, W, T / 2])
    c.point(pr(front), r=1.6)
    c.segment3(front, front + (0, -0.25, 0), color="ink", width=style.CTRL)
    c.segment3(front + (0, -0.25, 0), (1.5, -0.25, zt), color="ink", width=style.CTRL)
    c.segment3(back, back + (0, 0.25, 0), color="ink", width=style.CTRL)
    c.segment3(back + (0, 0.25, 0), (1.5, W + 0.25, zt), color="ink", width=style.CTRL)
    ph.meter(c, pr((1.5, -0.25, zt)), pr((1.5, W + 0.25, zt)), kind="V", label=r"V_\mathrm{H}", r=0.16)
    # the width and the thickness, at the end of the strip
    ph.dimension(c, pr((L, 0, 0)), pr((L, W, 0)), "w", offset=-0.18)
    ph.dimension(c, pr((0, 0, 0)), pr((0, 0, T)), "h", offset=0.2)
