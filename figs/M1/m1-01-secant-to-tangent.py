"""M1, Chapter 1, fig:secant-to-tangent. Secants through P at t = 0.30 s close in on the tangent at P.

The falling ball d = g t^2 / 2 with g = 9.81 m/s^2. The secant from P to the point at t + dt has the slope
g (t + dt/2): 3.68, 3.43 and 3.19 m/s for dt = 0.15, 0.10 and 0.05 s. The tangent has the slope g t = 2.94 m/s.
This is the static state of the moving figure: the reader drags dt to zero.
"""

from _m1_01 import G_MODEL, Frame

from phb.figlib import WIDE, figure, style


def d(t):
    return G_MODEL * t * t / 2


T0 = 0.30
DTS = (0.15, 0.10, 0.05)
SLOPES = [(d(T0 + h) - d(T0)) / h for h in DTS]
assert all(abs(s - G_MODEL * (T0 + h / 2)) < 1e-9 for s, h in zip(SLOPES, DTS))
assert [round(s, 2) for s in SLOPES] == [3.68, 3.43, 3.19]
V0 = G_MODEL * T0

ALT = ("The curve of distance against time of the falling ball. Three grey straight lines go through the point P at "
       "0.3 seconds and through points further on the curve; the nearer the second point, the closer the line lies "
       "to a coloured line that touches the curve at P.")


@figure("m1-01-secant-to-tangent", size=(WIDE, 2.6), alt=ALT)
def secants(c):
    f = Frame(c, (0.1, 0.5), (0, 1.15), (0, 0, 8.5, 5.2))
    f.axes(ylabel="d\\,(\\mathrm{m})", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[0.25, 0.5, 0.75, 1.0])
    c.curve(f.fn(d, 0.1, 0.48), color="ink")

    def line(s, ta, tb):
        ta, tb = max(ta, T0 - d(T0) / s), min(tb, T0 + (1.15 - d(T0)) / s)
        c.segment(f(ta, d(T0) + (ta - T0) * s), f(tb, d(T0) + (tb - T0) * s), **kw)

    for h, s in zip(DTS, SLOPES):
        kw = dict(color="muted", width=style.CONSTR)
        line(s, T0 - 0.12, T0 + h + 0.04)
        c.point(f(T0 + h, d(T0 + h)), color="muted", r=1.5)
    kw = dict(color="accent", width=style.CURVE)
    line(V0, T0 - 0.15, 0.5)
    c.point(f(T0, d(T0)), label="P", pos="above left")
