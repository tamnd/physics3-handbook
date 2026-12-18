"""M1, Chapter 6, fig:crash-v-and-x. The speed and the distance of the cabin in NHTSA test 10146, from the trapezoid
integrals of the mean acceleration of fig:crash-pulse with v0 = 57.09 km/h = 15.86 m/s at t = 0 (the contact) and
x = 0 there. The band is the range of the curves from the four signals one by one. (a) v(t): zero at 74 ms, then
about -2.4 m/s (the car moves back). (b) x(t): largest, 0.74 m, when v = 0."""

from _m1_06 import CRASH_V0, Frame, crash, integrate

from phb.figlib import FULL, figure, style

T, A = crash()
N = len(T)
I0 = min(range(N), key=lambda i: abs(T[i]))
T1 = T[I0:]


def vx(a):
    v = integrate(T1, a[I0:], CRASH_V0)
    return v, integrate(T1, v, 0.0)


MEAN = [sum(a[i] for a in A) / 4 for i in range(N)]
VM, XM = vx(MEAN)
ONE = [vx(a) for a in A]
IZ = next(i for i in range(len(VM)) if VM[i] <= 0)
XMAX = max(XM)
assert abs(T1[IZ] - 0.074) < 0.0015 and abs(XMAX - 0.74) < 0.005
assert 0.73 < min(max(x) for _, x in ONE) and max(max(x) for _, x in ONE) < 0.755
assert abs(VM[-1] + 2.4) < 0.1

ALT = ("Two graphs against time in milliseconds from 0 to 200. (a) The speed starts at 15.86 m/s, falls along a "
       "smooth S-shaped curve to zero at 74 ms, dips below zero to about -2.7 m/s and settles near -2.4 m/s. "
       "(b) The distance rises from zero, levels off at its peak of 0.74 m at 74 ms, and then falls slowly as the "
       "car moves back. Thin bands around both curves show the spread of the four accelerometers.")


@figure("m1-06-crash-v-and-x", size=(FULL, 2.4), alt=ALT)
def vxplot(c):
    ms = [1000 * t for t in T1]
    a = Frame(c, (0, 200), (-4, 17), (0, 0, 3.6, 3.4))
    a.axes(xlabel=r"t\ (\mathrm{ms})", ylabel=r"v\ (\mathrm{m/s})", xticks=(50, 100, 150, 200), yticks=(5, 10, 15),
           xat=0, yat=0, over=0.35)
    lo = [min(o[0][i] for o in ONE) for i in range(len(T1))]
    hi = [max(o[0][i] for o in ONE) for i in range(len(T1))]
    c.region(a.pts(ms, hi) + a.pts(ms, lo)[::-1], color="accent", k=0.7)
    c.curve(a.pts(ms, VM), color="accent", width=style.VECTOR)
    c.point(a(ms[IZ], 0), color="accent")
    c.label(a(ms[IZ], 0), r"74\ \mathrm{ms}", pos="above right", size="footnotesize")
    c.text((-0.4, 3.9), "(a)", pos="right")
    b = Frame(c, (0, 200), (0, 0.85), (5.7, 0, 9.3, 3.4))
    b.axes(xlabel=r"t\ (\mathrm{ms})", ylabel=r"x\ (\mathrm{m})", xticks=(50, 100, 150, 200),
           yticks=(0.2, 0.4, 0.6, 0.8), xat=0, yat=0, over=0.35)
    lo = [min(o[1][i] for o in ONE) for i in range(len(T1))]
    hi = [max(o[1][i] for o in ONE) for i in range(len(T1))]
    c.region(b.pts(ms, hi) + b.pts(ms, lo)[::-1], color="accent", k=0.7)
    c.curve(b.pts(ms, XM), color="accent", width=style.VECTOR)
    im = max(range(len(XM)), key=lambda i: XM[i])
    c.point(b(ms[im], XM[im]), color="accent")
    c.label(b(ms[im], XM[im]), r"0.74\ \mathrm{m}", pos="above", size="footnotesize")
    c.text((5.1, 3.9), "(b)", pos="right")
