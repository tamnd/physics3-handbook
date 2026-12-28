"""R1, Chapter 3, fig:tdl-terrell and ex:tdl-terrell. A cube of side L0 moves to the right at 0.8c past a camera far
to one side of its path, at the same height, so gamma = 5/3 (_r1_03b). The camera looks across the motion. The light that reaches the camera together leaves the near face at one time and
the rear face earlier, the farther the earlier.

(a) From above, with the camera far away beyond the bottom of the drawing: the cube, contracted to L0/gamma = 0.6 L0, when the light leaves its near face; dashed, the cube
L0/c earlier, when the light leaves the far edge of its rear face. The slanted line joins the points at which the
light of the rear face leaves; from there it goes straight down the drawing to the camera, beside the near face,
over the width beta L0 = 0.8 L0.
(b) The photograph: the rear face 0.8 L0 wide beside the near face 0.6 L0 wide.
(c) A cube at rest turned by asin(0.8) = 53.1 deg shows the same two widths, L0 sin(alpha) and L0 cos(alpha).
All three panels use one scale and one window.
"""

import math

from _r1_03b import ALPHA_CAM, BETA_CAM, G_CAM

from phb.figlib import FULL, figure, style, tikz
from phb.figlib import physics as ph

L = 1.4                           # the side of the cube in the drawing
W1 = L / G_CAM                    # the contracted side, 0.6 L
WR = BETA_CAM * L                 # the width of the rear face in the picture, 0.8 L
WIN = (-1.55, 1.3, -0.85, 2.2)
YD = -0.42                        # the dimension lines
A = math.radians(ALPHA_CAM)
assert abs(W1 - 0.6 * L) < 1e-12 and abs(WR - 0.8 * L) < 1e-12
assert abs(L * math.cos(A) - W1) < 1e-12 and abs(L * math.sin(A) - WR) < 1e-12

ALT = ("Three panels on one scale. In the first, seen from above, a cube moves to the right at 0.8 c past a camera "
       "far away beyond the bottom of the drawing. It is drawn contracted, 0.6 L0 wide and L0 deep, at the moment "
       "the light leaves its near face. A dashed copy, 0.8 L0 further left, shows it L0 over c earlier, when the "
       "light leaves the far edge of its rear face. A slanted line joins the points at which the light of the rear "
       "face leaves; from there the light goes straight down the drawing to the camera. Below, the near face spans "
       "0.6 L0, and the rear face 0.8 L0 beside it. The second panel is the photograph: a rectangle 0.8 L0 wide for "
       "the rear face beside one 0.6 L0 wide for the near face. The third shows a cube at rest turned by an angle "
       "alpha of 53 degrees. Seen from the camera, its two faces span L0 sine alpha and L0 cosine alpha, the same "
       "widths.")


def soft():
    return tikz.tint("accent", 0.85)


@figure("r1-03-terrell", size=(FULL, 2.4), panels=3, cols=3, alt=ALT)
def terrell(a, b, c):
    for p in (a, b, c):
        p.view(*WIN)
    # (a) from above
    a.polygon([(-WR, L), (W1 - WR, L), (W1 - WR, 0.0), (-WR, 0.0)], color="ink", width=style.CTRL, dash="dashed")
    a.polygon([(0.0, 0.0), (W1, 0.0), (W1, L), (0.0, L)], fill=soft(), color="ink", width=ph.PART)
    a.segment((0.0, 0.0), (-WR, L), color="accent", width=style.CURVE)
    for x0, y0 in ((-WR, L), (0.0, 0.0), (W1, 0.0)):
        a.segment((x0, y0), (x0, YD + 0.12), color="accent", width=style.CTRL)
    a.arrow((0.1, L + 0.22), (0.65, L + 0.22), color="ink", width=style.VECTOR, label=r"0.8c", pos="right")
    ph.dimension(a, (-WR, YD), (0.0, YD), r"\beta L_0", offset=-0.0001, ext=False)
    ph.dimension(a, (0.0, YD), (W1, YD), r"L_0/\gamma", offset=-0.0001, ext=False)
    a.caption = "from above"
    # (b) the photograph
    b.polygon([(-WR, 0.0), (0.0, 0.0), (0.0, L), (-WR, L)], fill=tikz.tint("accent", 0.7), color="ink",
              width=ph.PART)
    b.polygon([(0.0, 0.0), (W1, 0.0), (W1, L), (0.0, L)], fill=soft(), color="ink", width=ph.PART)
    b.text((-WR / 2, L + 0.18), "rear", pos="center")
    b.text((W1 / 2, L + 0.18), "near", pos="center")
    ph.dimension(b, (-WR, YD), (0.0, YD), r"0.8L_0", offset=-0.0001, ext=False)
    ph.dimension(b, (0.0, YD), (W1, YD), r"0.6L_0", offset=-0.0001, ext=False)
    b.caption = "the photograph"
    # (c) a cube at rest, turned by alpha
    p0, p1 = (0.0, 0.0), (L * math.cos(A), L * math.sin(A))
    p3 = (-L * math.sin(A), L * math.cos(A))
    p2 = (p1[0] + p3[0], p1[1] + p3[1])
    c.polygon([p0, p1, p2, p3], fill=soft(), color="ink", width=ph.PART)
    for x0, y0 in (p3, p0, p1):
        c.segment((x0, y0), (x0, YD + 0.12), color="accent", width=style.CTRL)
    c.segment((0.0, 0.0), (0.55, 0.0), color="ink", width=style.CTRL, dash="dashed")
    c.angle((0.0, 0.0), (0.55, 0.0), p1, label=r"\alpha", r=13.0)
    ph.dimension(c, (p3[0], YD), (0.0, YD), r"L_0\sin\alpha", offset=-0.0001, ext=False)
    ph.dimension(c, (0.0, YD), (p1[0], YD), r"L_0\cos\alpha", offset=-0.0001, ext=False)
    c.caption = "at rest, turned"
