"""M1, Chapter 10, fig:stability-energy and def:tipping-angle. A box of width b = 0.40 m and height h = 0.80 m, with
its centre of gravity at its centre, tilted by phi about its lower right edge. The height of the centre of gravity is
y(phi) = (h/2) cos(phi) + (b/2) sin(phi): 0.40 m at phi = 0, a maximum of sqrt(b^2 + h^2)/2 = 0.447 m at
tan(phi_tip) = b/h, phi_tip = 26.6 degrees, and b/2 = 0.20 m at 90 degrees, where the box lies on its side.
(a) The box at 0, 15 and 26.6 degrees, with the vertical through its centre of gravity. (b) y against phi. The moving
version on the site lets the reader tilt the box."""

import math

from _m1_10 import BODY, GROUND, Frame, add, cg_mark, ground, rot

from phb.figlib import FULL, figure, style

B, H = 0.40, 0.80
TIP = math.degrees(math.atan(B / H))


def y_cg(deg):
    a = math.radians(deg)
    return H / 2 * math.cos(a) + B / 2 * math.sin(a)


assert abs(TIP - 26.565) < 1e-3 and abs(y_cg(TIP) - 0.4472) < 1e-4 and abs(y_cg(0) - 0.40) < 1e-12
assert abs(y_cg(15) - 0.4381) < 1e-4 and abs(y_cg(90) - 0.20) < 1e-12
assert all(y_cg(TIP) >= y_cg(d / 10) for d in range(0, 901))
S = 1.9      # units of the drawing for each metre

ALT = ("(a) Three copies of a tall box, side by side on a floor, each tilted to the right about its lower right edge: "
       "upright, at 15 degrees and at 26.6 degrees. Each has its centre of gravity marked, with a dashed vertical line "
       "through it. For the first two the line falls inside the base, to the left of the edge. For the third it "
       "passes through the edge. (b) A graph of the height y of the centre of gravity against the tilt phi, from 0 to "
       "90 degrees. The curve rises from 0.40 metres to a maximum of 0.447 metres at 26.6 degrees and then falls to "
       "0.20 metres at 90 degrees. Left of the maximum it says falls back, and right of it falls over.")


def box(c, edge, deg, col):
    """The box tilted by deg about its lower right edge at the point edge; gives its centre of gravity."""
    w, h = B * S, H * S
    pts = [add(edge, rot(v, deg)) for v in ((-w, 0), (0, 0), (0, h), (-w, h))]
    c.polygon(pts, fill=BODY, color=col, width=style.VECTOR)
    g = add(edge, rot((-w / 2, h / 2), deg))
    cg_mark(c, g, r=0.06)
    c.segment((g[0], g[1] + 0.15), (g[0], 0.0), color=col, width=style.CTRL, dash="dashed")
    return g


@figure("m1-10-stability-energy", size=(FULL, 2.5), alt=ALT)
def energy(c):
    ground(c, -0.1, 4.3, 0.0, step=0.2, depth=0.12, color=GROUND)
    for i, (deg, col, lab) in enumerate(((0, "ink", "0^\\circ"), (-15, "ink", "15^\\circ"),
                                         (-TIP, "accent", "26.6^\\circ"))):
        edge = (0.9 + i * 1.3, 0.0)
        box(c, edge, deg, col)
        c.label((edge[0] - 0.3, -0.14), lab, pos="below", color=col)   # below the hatch
    c.text((2.1, -0.55), "(a)", pos="center")
    # (b) the graph
    f = Frame(c, (0, 90), (0, 0.5), (4.9, 0.0, 7.7, 2.0))
    f.axes(xlabel="\\phi", ylabel="y\\,(\\mathrm{m})", xticks=[0, 30, 60, 90],
           xticklabels=["0", "30^\\circ", "60^\\circ", "90^\\circ"], yticks=[0, 0.2, 0.4])
    c.curve(f.fn(y_cg, 0, 90), color="accent")
    f.point(TIP, y_cg(TIP), color="accent", r=2.4)
    c.curve([f(TIP, 0), f(TIP, y_cg(TIP))], color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(TIP, y_cg(TIP)), "0.447", pos="above", color="accent")
    c.label(f(TIP, 0), "\\phi_\\text{tip}", pos="above right", color="mutedtext")
    # the smaller size lets the words fit between the y axis and the dotted line
    c.text(f(TIP / 2, 0.1), "falls back", pos="center", color="mutedtext", size="small")
    c.text(f(62, 0.1), "falls over", pos="center", color="mutedtext", size="small")
    c.text((6.3, -0.55), "(b)", pos="center")
