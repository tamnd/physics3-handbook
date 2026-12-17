"""M1, Chapter 5, fig:force-time-crash. The force of a seat belt on a person in a crash at 50 km/h, against time."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import CRASH_J, CRASH_T, Frame, half_sine

ALT = ("A force-time graph of a crash. The force of the seat belt rises from zero to about 16 kN and falls back "
       "to zero in 0.10 s. The shaded area under the curve is the impulse, 1040 N s. A dashed rectangle of height "
       "10.4 kN, the average force, over the same 0.10 s has the same area.")


@figure("m1-05-force-time-crash", size=(WIDE, 2.4), alt=ALT)
def crash(c):
    F = half_sine(CRASH_J, CRASH_T)
    favg = CRASH_J / CRASH_T / 1000
    assert abs(favg - 10.417) < 0.001 and abs(F(CRASH_T / 2) / 1000 - 16.36) < 0.01
    f = Frame(c, (0, 0.13), (0, 18), (0.6, 0.3, 8.4, 4.5))
    f.axes(ylabel="F\\,(\\mathrm{kN})", xticks=[0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12],
           yticks=[0, 5, 10, 15], grid=True)
    pts = f.fn(lambda t: F(t) / 1000, 0, CRASH_T)
    c.path(pts + [f(CRASH_T, 0), f(0, 0)], color=None, closed=True, fill=tint("accent", 0.8))
    c.curve(pts, color="accent")
    c.path([f(0, 0), f(0, favg), f(CRASH_T, favg), f(CRASH_T, 0)], color="ink", dash="dashed")
    c.label(f(0.05, 5), "J = \\int F\\,\\mathrm{d}t", pos="center")
    c.label(f(CRASH_T, favg), "F_\\mathrm{avg}", pos="right")
