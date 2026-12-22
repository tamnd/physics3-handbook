"""B1, Chapter 1, fig:kck-exr-simpson, for exr:kck-rk4-simpson. A drawn slope f(t) over one step, from t_0 to
t_0 + h, with its values at the start, the middle and the end, and the parabola through these three points. The
area under the parabola is Simpson's rule. The curve is f(u) = 2 + 2u - 5u^2 + 4u^4 with u = (t - t_0)/h, chosen for
the drawing; the parabola through its three points is p(u) = 2 - u + 2u^2. The asserts check that the parabola
passes through the three points and that the two areas differ, as they must for a curve of degree 4."""

from phb.figlib import figure
from phb.figlib import physics as ph


def f(u):
    return 2 + 2 * u - 5 * u * u + 4 * u ** 4


def p(u):
    return 2 - u + 2 * u * u


for u in (0, 0.5, 1):
    assert abs(f(u) - p(u)) < 1e-12
AREA_F = 2 + 1 - 5 / 3 + 4 / 5
AREA_P = (f(0) + 4 * f(0.5) + f(1)) / 6
assert abs(AREA_P - (2 - 0.5 + 2 / 3)) < 1e-12 and abs(AREA_F - AREA_P) > 0.01

ALT = ("A graph of a slope f against the time t over one step, with the ticks t0, t0 plus h over 2, and t0 plus h. "
       "A solid curve starts at a middle height, rises a little, falls a little after the middle, and ends higher "
       "than it started. Three dots mark its values at the start, the middle and the end. A dashed parabola passes "
       "through the three dots; it lies below the curve in the first half of the step and above it in the second "
       "half.")


@figure("b1-01-exr-simpson", size=(3.4, 2.2), aspect="auto", alt=ALT)
def simpson(c):
    ph.plot_frame(c, 0, 1.08, 1, 3.3, x="t", y="f", xticks=[0, 0.5, 1],
                  xticklabels=["t_0", "t_0 + h/2", "t_0 + h"], yticks=[], grid=False)
    us = [k / 100 for k in range(101)]
    c.curve([(u, f(u)) for u in us], color="ink")
    c.curve([(u, p(u)) for u in us], color="muted", dash="dashed")
    for u in (0, 0.5, 1):
        c.point((u, f(u)), color="accent", r=2.4)
