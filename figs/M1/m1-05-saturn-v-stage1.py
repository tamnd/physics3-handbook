"""M1, Chapter 5, fig:saturn-v-stage1. The first stage of AS-506: mass and speed against time, the record against
the rocket equation."""

from phb.figlib import FULL, figure

from _m1_05 import AS_EVENTS, AS_V0, G, Frame, as_ideal, as_mass

ALT = ("Left: the mass of the Saturn V of Apollo 11 against time in the first 162 s, falling from 2.9 to 0.83 "
       "million kg along two straight lines. Right: its speed against time. The upper curve is the rocket "
       "equation, the lower curve subtracts g t, and the two measured points at the engine cutoffs lie between "
       "the curves.")

T1 = AS_EVENTS[-1][1]


@figure("m1-05-saturn-v-stage1", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def stage1(a, b):
    f = Frame(a, (0, 180), (0, 3.2), (0, 0, 4.4, 3.4))
    f.axes(ylabel="m\\,(10^6\\,\\mathrm{kg})", xticks=[40, 80, 120, 160], yticks=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    a.curve(f.fn(lambda t: as_mass(t) / 1e6, AS_EVENTS[0][1], T1), color="accent")
    for _, t, m, _, _ in AS_EVENTS:
        f.errbar(t, m / 1e6, 0.005 * m / 1e6)
        a.point(f(t, m / 1e6), r=2.0)
    a.caption = "mass"
    g = Frame(b, (0, 180), (0, 4.0), (0, 0, 4.4, 3.4))
    g.axes(ylabel="v\\,(\\mathrm{km/s})", xticks=[40, 80, 120, 160], yticks=[1, 2, 3, 4])
    t0 = AS_EVENTS[0][1]
    b.curve(g.fn(lambda t: as_ideal(t) / 1e3, t0, T1), color="accent")
    b.curve(g.fn(lambda t: (as_ideal(t) - G * (t - t0)) / 1e3, t0, T1), color="muted", dash="dashed")
    b.label(g(T1, as_ideal(T1) / 1e3), "\\text{ideal}", pos="left", color="accent")
    b.label(g(100, (as_ideal(100) - G * (100 - t0)) / 1e3), "\\text{ideal} - g t", pos="below right", color="muted")
    b.point(g(t0, AS_V0 / 1e3), hollow=True, r=2.0)
    for _, t, _, v, vp in AS_EVENTS[1:]:
        g.errbar(t, v / 1e3, abs(v - vp) / 1e3)
        b.point(g(t, v / 1e3), r=2.0)
    b.caption = "speed"
