"""Q2, Chapter 4, fig:qho-ex-field. The parabola of the oscillator and its three lowest levels without a force
(dashed) and with a constant force F with F x_0 = hbar omega (solid).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F = 1.0


def bent(x):
    return x * x / 2 - F * x


assert min(bent(i / 100) for i in range(-300, 400)) == bent(F) == -F * F / 2
ALT = ("Two equal parabolas on squared paper, for x from minus 4 to 5 lengths x 0 and energies from minus 1 to 4. The "
       "dashed one has its bottom at x = 0 and the energy 0, with levels at 0.5, 1.5 and 2.5. The solid one has its "
       "bottom at x = 1 and the energy minus 0.5, with levels at 0, 1 and 2.")


@figure("q2-04-ex-field", size=(WIDE, 2.8), alt=ALT)
def ex_field(c):
    g = ph.Frame(c, (-4, 5), (-1, 4), box=(0, 0, 8.0, 4.3))
    for i in range(-4, 6):
        c.segment(g(i, -1), g(i, 4), color="muted", width=0.2)
    for i in range(-2, 9):
        c.segment(g(-4, i / 2), g(5, i / 2), color="muted", width=0.2)
    g.axes("x/x_0", r"E/\hbar\omega", "", "", xticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4, 5], yticks=[-1, 0, 1, 2, 3, 4],
           over=(0.12, 0.1))
    for f, place, low, look in ((lambda x: x * x / 2, 0, 0, {"color": "ink", "dash": "dashed"}),
                                (bent, F, -F * F / 2, {"color": "accent"})):
        xs = [-4 + 9 * i / 450 for i in range(451)]
        c.curve([g(x, f(x)) for x in xs if f(x) <= 4], **look)
        for n in range(3):
            w = math.sqrt(2 * n + 1)
            c.segment(g(place - w, low + n + 0.5), g(place + w, low + n + 0.5), width=style.VECTOR, **look)
