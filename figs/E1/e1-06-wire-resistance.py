"""E1, Chapter 6, fig:cur-wire-resistance. The resistance of a uniform wire, R = rho L / A.

(a) A wire of length L and cross-section area A with the potential difference V between its ends, a uniform field
E = V/L inside and the current I. (b) Two such wires end to end carry the same current, each with the voltage V: the
double length needs 2V, so R doubles. (c) Two wires side by side share the voltage V, each with the current I: the
double area carries 2I, so R halves.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALT = ("Three panels. The first shows a cylinder of length L and cross section A with the potential V at the left "
       "end and 0 at the right end. Arrows of the field E point to the right inside it, and an arrow marks the "
       "current I. The second shows two such cylinders end to end, with 2V across both: the current is still I, so "
       "the resistance is 2R. The third shows two cylinders side by side between the same ends at V and 0: the "
       "current is 2I, so the resistance is R over 2.")

H, E = 0.22, 0.07
T = np.linspace(0, 2 * np.pi, 80)


def cyl(c, x0, x1, y):
    c.region([(x0, y - H), (x1, y - H), (x1, y + H), (x0, y + H)], color="muted", k=0.9)
    c.path([(x0, y + H), (x1, y + H)], color="ink", width=style.VECTOR)
    c.path([(x0, y - H), (x1, y - H)], color="ink", width=style.VECTOR)
    for x in (x0, x1):
        c.path(np.stack([x + E * np.cos(T), y + H * np.sin(T)], axis=1), color="ink", width=style.CTRL)


@figure("e1-06-wire-resistance", size=(FULL, 1.5), panels=3, share=False, alt=ALT)
def wires(a, b, c):
    cyl(a, 0, 1.6, 0)
    for x in (0.35, 1.25):
        a.arrow((x - 0.15, 0), (x + 0.15, 0), color="ink", width=style.CTRL)
    a.label((0.8, 0), r"\mathbf{E}", pos="center", size="footnotesize")
    a.arrow((0.2, -0.45), (1.4, -0.45), color="ink", width=style.CTRL, both=True, label="L", pos="below", at=0.5)
    a.label((1.6 + E, 0), "A", pos="right")
    a.label((0, H), "V", pos="above left")
    a.label((1.6, H), "0", pos="above right")
    a.arrow((0.5, 0.45), (1.1, 0.45), color="accent", width=style.VECTOR, label="I", pos="above", at=0.5)
    a.caption = r"$R$"

    cyl(b, 0, 1.0, 0)
    cyl(b, 1.0, 2.0, 0)
    b.label((0, H), "2V", pos="above left")
    b.label((2.0, H), "0", pos="above right")
    b.arrow((0.7, 0.45), (1.3, 0.45), color="accent", width=style.VECTOR, label="I", pos="above", at=0.5)
    b.arrow((0, -0.45), (2.0, -0.45), color="ink", width=style.CTRL, both=True, label="2L", pos="below", at=0.5)
    b.caption = r"$2R$"

    cyl(c, 0, 1.4, 0.3)
    cyl(c, 0, 1.4, -0.3)
    c.label((0, 0.3 + H), "V", pos="above left")
    c.label((1.4, 0.3 + H), "0", pos="above right")
    c.arrow((0.4, 0.85), (1.0, 0.85), color="accent", width=style.VECTOR, label="2I", pos="above", at=0.5)
    c.label((0.7, -0.3 - H), r"\text{area } 2A", pos="below", size="footnotesize")
    c.caption = r"$R/2$"
