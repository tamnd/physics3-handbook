"""E1, Chapter 4, fig:pot-axis-potential. The potential along the axis of a dipole, exact and far away.

q = 1.0 nC at x = +2 cm and -q at x = -2 cm, so p = 4.0e-11 C m. With x in cm, the exact potential is
V = 899 (1/|x - 2| - 1/|x + 2|) volts, and the far-field formula is V = kp/x^2 = 3596/x^2 volts with the sign of x.
At x = 10 cm they are 37.5 V and 36.0 V (ex:pot-dipole-axis). The curves are cut at |V| = 100 V.
"""

import numpy as np
from _e1_04 import K

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

Q, D = 1.0e-9, 0.04
KQ = K * Q * 100                  # kq in V cm, 899
KP = K * Q * D * 1e4              # kp in V cm^2, 3595


def exact(x):
    return KQ * (1 / abs(x - 2) - 1 / abs(x + 2))


def far(x):
    return np.sign(x) * KP / x**2


assert abs(exact(10) - 37.45) < 0.01 and abs(far(10) - 35.95) < 0.02
VMAX = 100.0


POLES = (-2.0, 2.0)                # the charges, where the exact potential has no value


def pieces(fn, x0, x1, n=600):
    """The parts of the graph of fn on [x0, x1] where |fn| <= VMAX, as lists of (x, V).

    Sample points at a charge are left out: they end a part, as a value beyond VMAX does, and fn is not called there.
    """
    out, cur = [], []
    for x in np.linspace(x0, x1, n):
        at_pole = any(abs(x - p) < 1e-9 for p in POLES)
        v = None if at_pole else fn(x)
        if v is not None and abs(v) <= VMAX:
            cur.append((x, v))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


ALT = ("A graph of the potential V in volts against the position x in centimetres along the axis of a dipole, with "
       "the positive charge at plus 2 cm and the negative charge at minus 2 cm. The solid curve rises to plus "
       "infinity at the positive charge and falls to minus infinity at the negative charge, and crosses zero at the "
       "centre. Outside the charges it falls toward zero on both sides. A dashed curve for the far-field formula "
       "lies close to it beyond about 10 cm. A dot marks 37.5 volts at 10 cm.")


@figure("e1-04-axis-potential", size=(WIDE, 2.7), alt=ALT)
def axis_potential(c):
    f = ph.Frame(c, (-20, 20), (-100, 100), box=(0, 0, 4.4, 3.0))
    f.axes("x", "V", "cm", "V", xticks=[-20, -10, 0, 10, 20], yticks=[-100, -50, 0, 50, 100], yat=-20)
    c.path([f(-20, 0), f(20, 0)], color="ink", width=style.CONSTR)          # V = 0
    for x in (-2, 2):
        c.path([f(x, -100), f(x, 100)], color="muted", width=style.CONSTR, dash="dotted")
    for part in pieces(exact, -20, 20, 2001):
        xs, vs = zip(*part, strict=True)
        f.curve((list(xs), list(vs)), color="accent")
    for x0, x1 in ((-20, -3), (3, 20)):
        for part in pieces(far, x0, x1):
            xs, vs = zip(*part, strict=True)
            f.curve((list(xs), list(vs)), color="ink", dash="dashed", width=style.VECTOR)
    ph.charge(c, f(2, 0), 1.0, r=0.09)
    ph.charge(c, f(-2, 0), -1.0, r=0.09)
    f.point(10, exact(10), color="ink")
    c.label(f(10, exact(10)), r"37.5\ \mathrm{V}", pos="below left")
    c.path([f(12.5, 62), f(11.6, far(11.6) + 3)], color="ink", width=style.CONSTR)
    c.label(f(12.5, 62), r"kp/x^2", pos="above right", color="ink")
