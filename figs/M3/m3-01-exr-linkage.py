"""M3, Chapter 1, fig:cns-exr-linkage. Two linkages in a plane, for exr:cns-linkage. (a) A four-bar linkage: the
fixed pins O and C on the ground, the moving joints A and B, the rods OA, AB and BC. (b) A five-bar linkage: the
fixed pins O and C, the moving joints A, B and D, the rods OA, AB, BD and DC."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Two pins O and C on the ground, with rods from O up to a joint A, across to a joint B, and down to C. "
       "(b) Two pins O and C on the ground, with rods from O up to A, to B at the top, down to D, and down to C.")


def linkage(c, fixed, moving, rods, names):
    pts = {**fixed, **moving}
    ph.ground(c, min(p[0] for p in fixed.values()) - 0.3, max(p[0] for p in fixed.values()) + 0.3, 0.0)
    for i, j in rods:
        c.segment(pts[i], pts[j], color="ink", width=style.CURVE)
    for key, p in pts.items():
        c.point(p, hollow=True, r=2.4)
        c.label(p, key, pos=names[key], gap=4)


@figure("m3-01-exr-linkage", size=(0.9 * FULL, 1.9), panels=2, alt=ALT)
def linkages(a, b):
    for cv in (a, b):
        cv.view(-0.5, 2.9, -0.3, 1.75)
    linkage(a, {"O": (0, 0), "C": (2.0, 0)}, {"A": (0.35, 1.05), "B": (1.75, 1.25)},
            [("O", "A"), ("A", "B"), ("B", "C")],
            {"O": "above left", "C": "above right", "A": "left", "B": "right"})
    a.caption = "four bars"
    linkage(b, {"O": (0, 0), "C": (2.4, 0)}, {"A": (0.2, 1.0), "B": (1.2, 1.45), "D": (2.25, 1.0)},
            [("O", "A"), ("A", "B"), ("B", "D"), ("D", "C")],
            {"O": "above left", "C": "above right", "A": "left", "B": "above", "D": "right"})
    b.caption = "five bars"
