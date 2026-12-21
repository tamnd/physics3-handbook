"""F3, Chapter 6, fig:dvc-pump. The air in a bicycle pump with its outlet closed, ex:dvc-pump.

The column is L = 0.30 m long and the piston moves in at u = 0.40 m/s; the velocity of the air is v_x = -u x/L, zero
at the closed end and -u at the piston (asserted), drawn as arrows at x = L/6, 2L/6, ..., 5L/6 with lengths in
proportion to x. The divergence -u/L = -1.333 1/s is the same at every point (asserted).
"""

from phb.figlib import FULL, figure, style, tint

L, U = 0.30, 0.40


def vx(x):
    return -U * x / L


assert vx(0.0) == 0 and abs(vx(L) + U) < 1e-12 and abs(-U / L + 1.333) < 5e-4

ALT = ("A bicycle pump drawn as a long tube lying on its side, closed at the left end, with a piston near the right "
       "end pushed in by a rod. An arrow on the rod, marked u, points to the left. Inside the tube, arrows of the "
       "air point to the left; they are short near the closed end and grow longer toward the piston. An axis x runs "
       "along the tube from the closed end, with the piston at x equals L.")


@figure("f3-06-pump", size=(FULL, 1.35), alt=ALT)
def pump(c):
    s = 10.0                                   # units of the drawing per metre
    Lw, r = L * s, 0.45
    c.view(-0.5, Lw + 1.9, -0.95, 0.85)
    c.path([(0, -r), (Lw + 1.0, -r)], color="ink", width=style.CURVE)
    c.path([(0, r), (Lw + 1.0, r)], color="ink", width=style.CURVE)
    c.path([(0, -r - 0.08), (0, r + 0.08)], color="ink", width=2.2)
    c.region([(0, -r), (Lw, -r), (Lw, r), (0, r)], color="accent", k=0.93)
    c.path([(Lw, -r + 0.03), (Lw, r - 0.03)], color="ink", width=3.0)
    c.path([(Lw + 0.04, 0.0), (Lw + 1.6, 0.0)], color="ink", width=1.6)
    c.path([(Lw + 1.6, -0.3), (Lw + 1.6, 0.3)], color="ink", width=2.2)
    c.arrow((Lw + 1.25, 0.2), (Lw + 1.25 - 0.55, 0.2), color="accent", width=style.CURVE, label="u", pos="above")
    k = 3.0 / U * 0.25                         # the arrow of the air at the piston is 0.75 long
    for j in range(1, 6):
        x = j * L / 6
        x0 = x * s
        c.arrow((x0, 0.0), (x0 + k * vx(x), 0.0), color="accent", width=style.VECTOR)
    c.arrow((0, -0.72), (Lw + 0.3, -0.72), color="ink", width=style.AXIS)
    c.tick((0, -0.72), (1, 0))
    c.tick((Lw, -0.72), (1, 0))
    c.label((Lw + 0.3, -0.72), "x", pos="right")
    c.label((0, -0.72), "0", pos="below", tick=True)
    c.label((Lw, -0.72), "L", pos="below")
    c.text((-0.05, r + 0.1), "closed end", pos="above right", size="small")
    c.text((Lw, r + 0.1), "piston", pos="above", size="small")
