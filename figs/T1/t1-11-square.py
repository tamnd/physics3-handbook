"""T1, Chapter 11, fig:mxr-square. The four Maxwell relations read from the square of fig:fre-square.

The corners: V top left, T top right, S bottom left, p bottom right; the potentials on the edges: F on the top, G
on the right, H on the bottom and U on the left. For each potential the rule of sec:mxr-relations runs a solid path
X -> Y -> Z for the slope (dX/dY)_Z and a dashed path W -> Z -> Y for its partner (dW/dZ)_Y, where W is the fourth
corner. Both paths run along the edge Y-Z of the potential, which is drawn bold. The sign is plus when X and W
share the top or the bottom edge and minus when they share a side. Asserted: each potential stands on the shared
edge, and each sign follows the rule.
"""

from phb.figlib import FULL, figure, style

CORNER = {"V": (0.0, 1.0), "T": (1.0, 1.0), "S": (0.0, 0.0), "p": (1.0, 0.0)}
EDGE = {"F": ("V", "T"), "G": ("T", "p"), "H": ("S", "p"), "U": ("V", "S")}
# the potential, the path X Y Z and the relation it gives
CASES = [("U", "TVS", r"(\partial T/\partial V)_S = -(\partial p/\partial S)_V"),
         ("H", "TpS", r"(\partial T/\partial p)_S = (\partial V/\partial S)_p"),
         ("F", "SVT", r"(\partial S/\partial V)_T = (\partial p/\partial T)_V"),
         ("G", "SpT", r"(\partial S/\partial p)_T = -(\partial V/\partial T)_p")]


def fourth(path):
    return next(k for k in CORNER if k not in path)


def sign(path):
    """Plus when X and the fourth corner W lie on the same row (top or bottom), minus when on the same side."""
    x, w = CORNER[path[0]], CORNER[fourth(path)]
    return "+" if x[1] == w[1] else "-"


for pot, path, rel in CASES:
    assert set(EDGE[pot]) == {path[1], path[2]}
    assert ("= -" in rel) == (sign(path) == "-")

OFF = 0.07          # how far each path runs inside the square, so that both show on the shared edge


def run(c, names, inset, color, dash):
    """A path through the corners named, moved inset toward the middle of the square."""
    pts = []
    for n in names:
        x, y = CORNER[n]
        pts.append((x + (inset if x < 0.5 else -inset), y + (inset if y < 0.5 else -inset)))
    c.path(pts, color=color, width=style.CURVE, dash=dash, arrow="->")


ALT = ("Four copies of a square, in two rows of two, each with V at the top left, T at the top right, S at the "
       "bottom left and p at the bottom right, and the letters F, G, H and U on the top, right, bottom and left edges. "
       "In each, a solid path and a dashed path run along two edges, sharing one edge, and the letter on that "
       "shared edge is bold. Under each square stands its relation. (a) From U: the slope of T with V at fixed S "
       "equals minus the slope of p with S at fixed V. (b) From H: the slope of T with p at fixed S equals the "
       "slope of V with S at fixed p. (c) From F: the slope of S with V at fixed T equals the slope of p with T "
       "at fixed V. (d) From G: the slope of S with p at fixed T equals minus the slope of V with T at fixed p.")


@figure("t1-11-square", size=(FULL, 3.4), panels=4, cols=2, alt=ALT)
def square(*cs):
    for c, (pot, path, rel) in zip(cs, CASES):
        c.path([CORNER["V"], CORNER["T"], CORNER["p"], CORNER["S"]], closed=True, color="light",
               width=style.VECTOR)
        a, b = EDGE[pot]
        c.path([CORNER[a], CORNER[b]], color="ink", width=2.0)
        for n, (x, y) in CORNER.items():
            c.label((x, y), n, pos=("above " if y > 0.5 else "below ") + ("left" if x < 0.5 else "right"), gap=1)
        for e, (m, n) in EDGE.items():
            (x0, y0), (x1, y1) = CORNER[m], CORNER[n]
            mid = ((x0 + x1) / 2, (y0 + y1) / 2)
            pos = {"F": "above", "G": "right", "H": "below", "U": "left"}[e]
            c.label(mid, rf"\boldsymbol{{{e}}}" if e == pot else e, pos=pos, gap=3,
                    color="ink" if e == pot else "muted")
        run(c, path, OFF, "series5", "solid")
        run(c, fourth(path) + path[2] + path[1], 2 * OFF, "series1", "dashed")
        c.label((0.5, -0.45), rel, pos="below", size="footnotesize", gap=0)
        c.caption = f"from {pot}"
