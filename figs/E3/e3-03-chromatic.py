"""E3, Chapter 3, fig:lns-chromatic (eq:lns-chromatic, eq:lns-achromat). Chromatic aberration, thin lenses in units of
the drawing. Here colour is the point: the blue rays are light of the F line (486.1 nm) and the red rays light of the
C line (656.3 nm); the incoming white light is in ink.

(a) A single lens of crown glass. For N-BK7 (V_d = 64.17) and f = 100 mm the blue focus lies f/V_d = 1.56 mm closer than
the red one (asserted). The drawing exaggerates the spread about ten times: f_C = 2.0 and f_F = 1.7.
(b) An achromat, a crown converging lens cemented to a weaker flint diverging lens: both colours have f = 2.0 and meet
at one focus. The red ray is drawn solid and the blue ray dashed on top of it.
Each ray after the lens is the line from the lens to the focus of its colour (thin_image with s_o at infinity).
"""

import numpy as np

from _e3_03 import W, axis, glass, lens, thin_image
from phb.figlib import figure, style

V_BK7, F_D = 64.17, 100.0
assert round(F_D / V_BK7, 2) == 1.56
F_C, F_F = 2.0, 1.7
assert F_F < F_C and (F_C - F_F) / F_C > 5 * (1 / V_BK7)
HS = (0.72, -0.72)
X0, X1 = -1.25, 2.45
BLUE, RED = "series1", "series5"


def leave(c, h, f, color, dash="solid"):
    """The ray that leaves the lens at the height h towards the focus at f, drawn to x = X1."""
    fx = thin_image(1e12, f)
    assert abs(fx - f) < 1e-9
    end = np.array([X1, h - h * X1 / fx])
    c.path([(0.0, h), (fx, 0.0)], color=color, width=style.VECTOR, dash=dash)
    c.path([(fx, 0.0), end], color=color, width=style.VECTOR, dash=dash)


def enter(c, h):
    c.arrow((X0, h), (X0 + 0.6, h), color="ink", width=style.VECTOR)
    c.segment((X0 + 0.6, h), (0.0, h), color="ink", width=style.VECTOR)


ALT = ("Two drawings of parallel white light through a lens. (a) A single lens of crown glass. After the lens the "
       "light splits: the blue rays of the F line, 486.1 nanometres, cross the axis closer to the lens than the red "
       "rays of the C line, 656.3 nanometres. The drawing exaggerates the spread. (b) An achromat: a converging lens "
       "of crown glass cemented to a weaker diverging lens of flint glass. The blue and the red rays leave together "
       "and meet the axis at one focus.")


@figure("e3-03-chromatic", size=(W(1.0), 1.95), panels=2, alt=ALT)
def chromatic(a, b):
    a.view(-1.3, 2.5, -1.28, 1.12)
    axis(a, -1.28, 2.48)
    lens(a, 0.0, 1.0, bulge=0.16)
    for h in HS:
        enter(a, h)
        leave(a, h, F_C, RED)
        leave(a, h, F_F, BLUE)
    a.text((0.0, -1.07), "crown", pos="below")
    a.text((1.45, 0.95), "spread exaggerated", pos="center")
    for y, color, name in ((-0.74, BLUE, r"\mathrm{F},\ 486.1\ \mathrm{nm}"),
                           (-1.04, RED, r"\mathrm{C},\ 656.3\ \mathrm{nm}")):
        a.segment((0.72, y), (1.0, y), color=color, width=style.VECTOR)
        a.label((1.0, y), name, pos="right")
    a.caption = "crown lens"

    b.view(-1.3, 2.5, -1.28, 1.12)
    axis(b, -1.28, 2.48)
    rc, half, edge, tf = 2.2, 1.0, 0.04, 0.05
    ys = np.linspace(-half, half, 61)
    sag = rc - np.sqrt(rc * rc - half * half)
    x_front = -sag - edge / 2

    def front(y):
        return x_front + rc - np.sqrt(rc * rc - y * y)

    def cem(y):
        return x_front + 2 * sag + edge - rc + np.sqrt(rc * rc - y * y)

    x_back = cem(0.0) + tf
    crown = [(front(y), y) for y in ys] + [(cem(y), y) for y in ys[::-1]]
    flint = [(cem(y), y) for y in ys] + [(x_back, half), (x_back, -half)]
    glass(b, crown, k=0.82)
    glass(b, flint, k=0.55)
    b.polygon(crown, color="ink", width=style.VECTOR)
    b.polygon(flint, color="ink", width=style.VECTOR)
    for h in HS:
        enter(b, h)
        leave(b, h, F_C, RED)
        leave(b, h, F_C, BLUE, dash="densely dashed")
    b.point((F_C, 0.0))
    b.segment((front(-0.7) + 0.1, -0.85), (-0.55, -1.05), color="muted", width=style.CONSTR)
    b.text((-0.55, -1.05), "crown", pos="left")
    b.segment((x_back - 0.06, -0.92), (0.55, -1.05), color="muted", width=style.CONSTR)
    b.text((0.55, -1.05), "flint", pos="right")
    b.caption = "achromat"
