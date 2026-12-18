"""M1, Chapter 4, fig:fall-with-drag. The speed against time for a fall from rest with quadratic drag (the static state
of the moving figure fall-with-drag).

v(t) = v_t tanh(g t / v_t) with v_t = sqrt(2 m g/(rho C_D A)), for stacks of 1, 2 and 4 coffee filters of 1.0 g each
with C_D A = 0.0135 m^2 (the filter model of _m1_04): v_t = 1.10, 1.55 and 2.20 m/s. The dashed line is free fall,
v = g t. In the moving figure the reader sets the mass and the area, and the curve and its terminal speed follow.
"""

from _m1_04 import DRAG, G, Frame, filter_vt, tanh_v

from phb.figlib import WIDE, figure, style

NS = [1, 2, 4]
VT = [filter_vt(n) for n in NS]
assert [round(v, 2) for v in VT] == [1.10, 1.55, 2.20]
T1, V1 = 1.0, 2.6

ALT = ("A graph of the speed in metres per second, from 0 to 2.6, against the time in seconds, from 0 to 1. A dashed "
       "straight line from the origin is free fall. Three curves start along it and bend over to level speeds: 1.10 "
       "metres per second for 1 filter, 1.55 for 2 filters and 2.20 for 4 filters. Each level speed is marked by a "
       "dotted line.")


@figure("m1-04-fall-with-drag", size=(WIDE, 2.4), alt=ALT)
def fall_drag(c):
    f = Frame(c, (0, T1), (0, V1), (0, 0, 7.0, 4.0))
    f.axes(xlabel="t\\,(\\mathrm{s})", ylabel="v\\,(\\mathrm{m/s})", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"])
    c.curve([f(0, 0), f(V1 / G, V1)], color="ink", width=style.CURVE, dash="dashed")
    c.text(f(V1 / G + 0.01, V1 - 0.1), "free fall", pos="right", size="footnotesize")
    for n, vt in zip(NS, VT):
        c.curve([f(0, vt), f(T1, vt)], color="muted", width=style.CONSTR, dash="dotted")
        c.curve(f.fn(lambda t, vt=vt: tanh_v(vt, t), 0, T1), color=DRAG, width=style.VECTOR)
        words = "1 filter" if n == 1 else f"{n} filters"
        c.text(f(T1 - 0.02, vt), words, pos="below left", size="footnotesize", color=DRAG)
        c.label(f(T1, vt), f"{vt:.2f}", pos="right", size="footnotesize", color=DRAG)
