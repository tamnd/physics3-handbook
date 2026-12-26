"""F4, Chapter 10, fig:bsl-strike. The energy a sharp strike gives to the six modes of fig:bsl-opening, eq:bsl-strike.

E_{n,k} is J_n(j_{n,k} r0)^2/(eps J_{n+1}(j_{n,k})^2) with eps = 2 for n = 0 and 1 otherwise (the integral of the
mode over the unit disc, over pi/2), each over the value for (0, 1) at the same r0. (a) r0 = 0: 1, 0, 0, 2.33, 0, 0.
(b) r0 = 1/2: 1, 2.50, 2.16, 0.15, 1.57, 0.24 (asserted to two digits). Bars in accent with their values on top; a
small disc at the upper right of each panel shows the struck point.
"""

from _f4_10 import jn, zero

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

SIX = [(0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2)]


def energy(n, k, r0):
    j = zero(n, k)
    return float(jn(n, j * r0)) ** 2 / ((2 if n == 0 else 1) * float(jn(n + 1, j)) ** 2)


def shares(r0):
    e = [energy(n, k, r0) for n, k in SIX]
    return [v / e[0] for v in e]


C, H = shares(0.0), shares(0.5)
assert [round(v, 2) for v in C] == [1.0, 0.0, 0.0, 2.33, 0.0, 0.0]
assert [round(v, 2) for v in H] == [1.0, 2.5, 2.16, 0.15, 1.57, 0.24]

ALT = ("Two bar charts of the energy of the six modes after a strike, over that of the lowest mode. (a) A strike at "
       "the centre: only two bars, 1 for (0, 1) and 2.33 for (0, 2); the other four are zero. (b) A strike halfway "
       "out: 1, 2.50, 2.16, 0.15, 1.57 and 0.24 for the modes in the same order, so (0, 2) is weak. A small disc in "
       "each chart marks where the stick hits.")


def chart(c, vals, r0):
    f = ph.Frame(c, (0.4, 6.6), (0, 3.0), box=(0, 0, 2.5, 1.6))
    f.axes("", "E/E_{01}", "", "", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=[f"({n},{k})" for n, k in SIX], yticks=[0, 1, 2, 3], grid=True)
    for i, v in enumerate(vals, start=1):
        if v > 0.005:
            c.path([f(i - 0.3, 0), f(i + 0.3, 0), f(i + 0.3, v), f(i - 0.3, v)], color="accent",
                   width=style.CONSTR, closed=True, fill=tint("accent", 0.35))
            c.label(f(i, v), f"{v:.2f}", pos="above", size="small", gap=1.5)
    cx, cy = f(5.6, 2.55)
    c.circle((cx, cy), 0.22, color="ink", width=style.CTRL, fill=tint("ink", 0.92))
    c.point((cx + 0.22 * r0, cy), color="accent", r=1.6)


@figure("f4-10-strike", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def strike(a, b):
    chart(a, C, 0.0)
    a.caption = "a strike at the centre"
    chart(b, H, 0.5)
    b.caption = "a strike halfway out"
