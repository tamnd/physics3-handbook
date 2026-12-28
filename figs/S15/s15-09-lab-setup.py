"""S15, Chapter 9, fig:trq-lab-setup (lab:trq-ladder). The set-up of the ruler ladder, not to scale in its details.
(a) Side view: a box of books, taller than the ruler, on a table; a plastic sheet (the file pocket) on its face; the
bare ruler of 31 cm leans on the sheet at 60 degrees, its foot on a tape measure that lies flat on the table with its
zero at the face. The angle theta of the ruler to the table, the distance d of the foot from the face and the height
h of the top are marked. (b) View from above: the box, the tape measure square to its face with the zero at the
face, and the ruler with its edge along the tape. Drawn in decimetres.
"""

import math

from _s15_09e import DM, L, ruler

from phb.figlib import figure, style
from phb.figlib import physics as ph

TH = 60.0                                   # a place in the middle of a run
LD = L * DM
D = LD * math.cos(math.radians(TH))         # the foot is at x = 0, the face of the box at x = D
H = LD * math.sin(math.radians(TH))
BW, BH = 1.6, 3.4                           # the box, wider and taller than it needs
TAPE = 0.18                                 # the width of the tape measure (b), its thickness in (a) is drawn 0.03
RW = 0.30                                   # the width of the ruler (b)
assert BH > LD                              # the box is taller than the whole ruler

ALT = ("Two panels. (a) A side view. A tall box filled with books stands on a table on the right, and a plastic "
       "sheet is taped on its face. A ruler leans up to the right from the table to the sheet. Its foot rests on a "
       "tape measure that lies flat on the table and ends at the face of the box. The angle between the ruler and the "
       "table is marked theta. The distance from the foot to the face is marked d, and the height of the top of "
       "the ruler above the table is marked h. (b) A view from above. The box is a rectangle on the right. The tape "
       "measure runs to the left from the face of the box, at right angles to it, with its zero at the face. The "
       "ruler lies beside it, with one long edge along the tape.")


def tape_ticks(c, x0, x1, y, up, every=0.1):
    """The marks of the tape measure, a long one every 5 cm, from the zero at x1 toward x0."""
    k = 0
    while x1 - k * every >= x0 - 1e-9:
        x = x1 - k * every
        c.segment((x, y), (x, y + up * (0.6 if k % 5 == 0 else 0.35)), color="ink", width=style.GRID)
        k += 1


@figure("s15-09-lab-setup", size=(4.6, 2.5), panels=2, ratios=(1.15, 0.85), share=False, alt=ALT)
def lab_setup(a, b):
    # (a) the side view
    a.caption = "side view"
    a.polygon([(D, 0.0), (D + BW, 0.0), (D + BW, BH), (D, BH)], fill="series2!12", color="ink", width=style.VECTOR)
    for i, (x, w, top) in enumerate(((0.14, 0.24, 1.5), (0.44, 0.32, 1.7), (0.82, 0.20, 1.35), (1.08, 0.30, 1.6))):
        a.polygon([(D + x, 0.0), (D + x + w, 0.0), (D + x + w, top), (D + x, top)], fill="muted!25", color="ink",
                  width=style.CTRL)
    a.text((D + BW / 2, BH + 0.04), "box of books", pos="above")
    a.segment((D - 0.03, 0.9), (D - 0.03, BH - 0.15), color="series3", width=2.2)
    a.arrow((0.55, 3.25), (D - 0.08, 3.0), color="muted", width=style.CTRL)
    a.text((0.55, 3.25), "plastic sheet", pos="left")
    a.polygon([(-1.6, 0.0), (D, 0.0), (D, 0.03), (-1.6, 0.03)], fill="series4!50", color="ink", width=style.CTRL)
    a.text((-1.08, 0.05), "tape measure", pos="above")
    ph.ground(a, -1.8, D + BW + 0.2, 0.0, depth=0.08, gap=0.09)
    u, n = ruler(a, (0.0, 0.03), TH)
    a.text(tuple(0.82 * LD * u + (0.0, 0.03) + 0.22 * n), "ruler", pos="left")
    a.angle((0.0, 0.03), (1.0, 0.03), tuple(u + (0.0, 0.03)), r"\theta", r=16)
    ph.dimension(a, (0.0, -0.3), (D, -0.3), "d", offset=-0.001, ext=False)
    a.segment((0.0, 0.0), (0.0, -0.38), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((D - 0.03, H + 0.03), (-0.37, H + 0.03), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (-0.3, 0.0), (-0.3, H + 0.03), "h", offset=0.001, ext=False)

    # (b) the view from above: x along the tape, y across it
    b.caption = "from above"
    b.polygon([(D, -0.95), (D + BW, -0.95), (D + BW, 0.95), (D, 0.95)], fill="series2!12", color="ink",
              width=style.VECTOR)
    b.text((D + BW / 2, 0.0), "box")
    b.polygon([(-0.6, -TAPE), (D, -TAPE), (D, 0.0), (-0.6, 0.0)], fill="series4!50", color="ink", width=style.CTRL)
    tape_ticks(b, -0.6, D, -TAPE, TAPE)
    b.label((D - 0.08, -TAPE), "0", pos="below left", gap=1.5)
    b.text((-0.1, -TAPE - 0.05), "tape measure", pos="below")
    b.polygon([(0.0, 0.0), (D, 0.0), (D, RW), (0.0, RW)], fill="series5!20", color="ink", width=style.VECTOR)
    b.text((D / 2, RW + 0.05), "ruler", pos="above")
    s = 0.14
    b.path([(D - s, -TAPE - 0.0), (D - s, -TAPE - s), (D, -TAPE - s)], color="ink", width=style.CTRL)
