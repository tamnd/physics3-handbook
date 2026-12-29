"""R1, Chapter 11, fig:emr-opening. A charge beside a wire with a current, in two frames.

(a) The frame of the wire. The ions (dots) are at rest and the electrons (open circles) drift to the left at v, with
the same spacing, so the wire is neutral. The current I flows to the right. The charge q moves to the right at u;
the field B of the current points out of the page above the wire, and the magnetic force F on q points toward the
wire. (b) The frame of the charge. The ions move to the left at u and the electrons move to the left faster. The
ions are closer together than in (a) and the electrons closer still, so the wire is negative; its field E' pulls
the charge, at rest, toward the wire with the force F'. The spacings are 0.20 in (a), 0.18 for the ions and 0.15
for the electrons in (b): the difference is drawn far larger than it is.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X0, X1 = -1.25, 1.25
WY = 0.11          # the half width of the wire
QY = 0.85          # the height of the charge

ALT = ("Two drawings side by side of a horizontal wire with a point charge q above it. In each, a row of dots and "
       "a row of open circles lie inside the wire. In the first, the frame of the wire, the dots and circles have "
       "the same spacing. A short arrow labelled v points to the left beside an open circle below the wire, and an "
       "arrow labelled I points to the right. The charge has an arrow u to the right; a small circle with a dot in "
       "it, labelled B, stands beside it, and an accent arrow F points from the charge down toward the wire. In the "
       "second, the frame of the charge, the dots are a little closer together and the circles closer still. Below "
       "the wire, an arrow labelled u starts at a dot and points to the left, and a longer arrow starts at an open "
       "circle and points to the left. An arrow labelled E prime points down toward the wire at the left, and an "
       "accent arrow F prime points from the charge down toward the wire.")


def wire(c, ion: float, el: float, shift: float = 0.0):
    c.path([(X0, WY), (X1, WY)], color="ink", width=style.AXIS)
    c.path([(X0, -WY), (X1, -WY)], color="ink", width=style.AXIS)
    n = int((X1 - X0) / ion)
    for i in range(n + 1):
        x = X0 + 0.5 * (X1 - X0 - n * ion) + i * ion
        c.point((x, 0.045), r=1.5)
    n = int((X1 - X0 - 0.1) / el)
    for i in range(n + 1):
        x = X0 + 0.05 + 0.5 * (X1 - X0 - 0.1 - n * el) + i * el + shift
        c.point((x, -0.045), hollow=True, r=1.5)


@figure("r1-11-opening", size=(FULL, 1.9), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(X0 - 0.05, X1 + 0.05, -0.62, 1.2)
    wire(a, 0.20, 0.20, shift=0.1)
    ph.particle(a, (0.0, QY), "q", pos="left")
    a.arrow((0.0, QY), (0.55, QY), color="ink", width=style.VECTOR, label="u", pos="above")
    a.circle((-0.75, QY), 0.07, color="ink", width=style.AXIS)
    a.point((-0.75, QY), r=0.9)
    a.label((-0.75, QY), r"\mathbf{B}", pos="left", gap=7)
    a.arrow((0.0, QY - 0.08), (0.0, 0.32), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="right")
    a.point((-0.95, -0.36), hollow=True, r=1.5)
    a.arrow((-1.02, -0.36), (-1.22, -0.36), color="ink", width=style.VECTOR)
    a.label((-0.95, -0.36), "v", pos="right", gap=4)
    a.arrow((0.35, -0.36), (0.95, -0.36), color="ink", width=style.VECTOR, label="I", pos="right")
    a.caption = "the frame of the wire"
    wire(b, 0.18, 0.15)
    ph.particle(b, (0.0, QY), "q", pos="left")
    b.arrow((0.0, QY - 0.08), (0.0, 0.32), color="accent", width=style.CURVE, label=r"\mathbf{F}'", pos="right")
    b.arrow((-0.8, QY), (-0.8, 0.32), color="ink", width=style.VECTOR, label=r"\mathbf{E}'", pos="left")
    b.point((0.9, -0.30), r=1.5)
    b.arrow((0.83, -0.30), (0.43, -0.30), color="ink", width=style.VECTOR)
    b.label((0.43, -0.30), "u", pos="left", gap=3)
    b.point((0.9, -0.50), hollow=True, r=1.5)
    b.arrow((0.83, -0.50), (0.13, -0.50), color="ink", width=style.VECTOR)
    b.caption = "the frame of the charge"
