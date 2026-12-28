"""E3, Chapter 11, exercise figure for the slot along a diagonal. The Fourier plane of the mesh, with a slot.

f = 200 mm, lambda = 650 nm, and the mesh of the opening (period d = 0.10 mm, open squares 0.07 mm wide; MESH_D,
MESH_A of _e3_11). The Fourier plane, X and Y from -4.2 to 4.2 mm (ticks at -4, 0, 4): the dots of the mesh at
X, Y = lambda f m/d, lambda f n/d, 1.3 mm apart (asserted), with the irradiance mesh_env(m) mesh_env(n) on the
logarithmic scale of logshade (mesh_dots of _e3_11), each a soft spot with sigma = 0.08 mm, as in fig:fop-lowpass.

The slot runs along the diagonal Y = X through the middle, 0.8 mm wide: its edges are two dashed white lines at
45 degrees, 0.4 mm on either side of the diagonal, and the card outside them is drawn grey over the dots (CARD at
CARD_OPACITY). The dots inside the slot are the diagonal ones (m, m) (asserted): the nearest dots off the diagonal
lie lambda f/(d sqrt 2) = 0.92 mm from it, outside the half-width 0.4 mm. The image is not drawn; the exercise
asks for it.
"""

import math

from _e3_11 import CARD, CARD_OPACITY, LAM_MM, MESH_D, W, mesh_dots
from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 200.0
SP = LAM_MM * F / MESH_D
assert round(SP, 1) == 1.3
XM, SIG, HW = 4.2, 0.08, 0.4
K = HW * math.sqrt(2)                     # the edges are the lines Y = X + K and Y = X - K


def inside(x, y):
    return abs(y - x) / math.sqrt(2) < HW


_orders = [(m, n) for m in range(-3, 4) for n in range(-3, 4)]
assert [(m, n) for m, n in _orders if inside(m * SP, n * SP)] == [(m, m) for m in range(-3, 4)]
assert round(SP / math.sqrt(2), 2) == 0.92 and SP / math.sqrt(2) > HW

ALT = ("A square Fourier plane, X and Y from minus 4.2 to 4.2 mm, shaded on a logarithmic scale: on black, a square "
       "grid of small dots 1.3 mm apart, brightest in the middle. A slot 0.8 mm wide runs along the diagonal from "
       "the bottom left to the top right through the middle, between two dashed white lines; the card outside it "
       "is grey, so that only the dots on the diagonal show at full strength.")


@figure("e3-11-exr-slot", size=(W(0.75), 2.6), alt=ALT)
def exr_slot(c):
    f = ph.Frame(c, (-XM, XM), (-XM, XM), box=(0.0, 0.0, 2.4, 2.4))
    drawn = mesh_dots(f, XM, SP, SIG)
    assert len(drawn) == 49
    up = [(-XM, -XM + K), (XM - K, XM), (-XM, XM)]          # the card above the slot
    down = [(-XM + K, -XM), (XM, XM - K), (XM, -XM)]        # the card below it
    for pts in (up, down):
        c.polygon([f(x, y) for x, y in pts], fill=CARD, color=None, opacity=CARD_OPACITY)
    for p, q in ((up[0], up[1]), (down[0], down[1])):
        c.segment(f(*p), f(*q), color="white", width=style.CTRL, dash="dashed")
    f.axes("X", "Y", "mm", "mm", xticks=[-4, 0, 4], yticks=[-4, 0, 4], grid=False, over=0.12)
    c.text(f(XM, XM), "log scale", pos="above left", gap=2)
