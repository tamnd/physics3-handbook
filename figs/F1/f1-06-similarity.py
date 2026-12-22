"""F1, Chapter 6, fig:smy-similarity. The three kinds of similarity for a body and its model. The body is an ellipse
at an angle of 12 degrees to the flow. The streamlines are those of the flow without viscosity past the ellipse, from
the flow past a circle and the map z = zeta + c^2/zeta; they serve only to show that the pattern is the same in the
two sizes. The model is drawn at 0.55 of the size of the body. Not to scale.
"""

import cmath
import math

from phb.figlib import FULL, figure, tint

A, CJ, ALPHA = 1.0, 0.8, math.radians(12)
COLS = (0.95, 2.7, 4.45)
ROWS = ((1.75, 0.33, "full size", "", "v", "F"), (0.45, 0.33 * 0.55, "model", r"_\text{m}", r"v_\text{m}",
                                                    r"F_\text{m}"))

ALT = ("Three columns of drawings, marked geometric, kinematic and dynamic, each with a long flat body at a small "
       "angle in the upper row and a smaller copy of it, marked model, in the lower row. In the first column a "
       "double arrow along each body is marked L and L m. In the second column thin lines of flow bend around each "
       "body in the same pattern, and arrows ahead of the bodies are marked v and v m. In the third column an arrow "
       "from the centre of each body points to the right and up, marked F and F m, at the same angle in the two "
       "rows.")


def to_page(z, x0, y0, s):
    z = z * cmath.exp(-1j * ALPHA)
    return (x0 + s * z.real, y0 + s * z.imag)


def body(c, x0, y0, s):
    pts = [to_page(A * cmath.exp(1j * t) + CJ**2 / (A * cmath.exp(1j * t)), x0, y0, s)
           for t in [2 * math.pi * k / 120 for k in range(120)]]
    c.path(pts, color="ink", width=0.8, closed=True, fill=tint("accent", 0.7))


def streamlines(c, x0, y0, s, half_w, half_h):
    # the lines psi = +-1.2 cross the box only in one corner, so they are left out
    for psi in (-0.75, -0.35, 0.35, 0.75):
        lo, hi = (0.01, math.pi - 0.01) if psi > 0 else (math.pi + 0.01, 2 * math.pi - 0.01)
        runs, pts = [], []
        for k in range(401):
            th = lo + (hi - lo) * k / 400
            q = psi / math.sin(th)
            r = (q + math.sqrt(q * q + 4 * A * A)) / 2
            zeta = r * cmath.exp(1j * th) * cmath.exp(1j * ALPHA)
            z = zeta + CJ**2 / zeta
            p = to_page(z, 0, 0, 1)
            if abs(p[0]) <= half_w and abs(p[1]) <= half_h:
                pts.append((x0 + s * p[0], y0 + s * p[1]))
            elif pts:
                runs.append(pts)
                pts = []
        runs.append(pts)
        # a line that leaves the box and comes back gives short stray pieces: draw only its longest whole run
        c.path(max(runs, key=len), color="muted", width=0.5)


@figure("f1-06-similarity", size=(FULL, 2.6), alt=ALT)
def similarity(c):
    for x, word in zip(COLS, ("geometric", "kinematic", "dynamic")):
        c.text((x, 2.45), word, pos="center")
    for y, s, name, sub, v, f in ROWS:
        x = COLS[0]
        body(c, x, y, s)
        p0, p1 = to_page(-1.64 - 0.75j, x, y, s), to_page(1.64 - 0.75j, x, y, s)
        c.arrow(p0, p1, both=True, width=0.5)
        c.label(((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), "L" + sub, pos="below", gap=3)
        c.text((x, y + 0.75 * s + 0.08), name, pos="above", gap=2)
        x = COLS[1]
        streamlines(c, x, y, s, 2.4, 1.25)
        body(c, x, y, s)
        c.arrow((x - 2.45 * s - 0.32, y), (x - 2.45 * s - 0.04, y), width=0.8)
        c.label((x - 2.45 * s - 0.32, y), v, pos="left", gap=2)
        x = COLS[2]
        body(c, x, y, s)
        tip = (x + 2.2 * s * math.cos(math.radians(55)), y + 2.2 * s * math.sin(math.radians(55)))
        c.arrow((x, y), tip, width=1.0, color="accent")
        c.label(tip, f, pos="right", gap=3)
