"""M1, Chapter 4, fig:opening-book-on-slope. A book on a board that tilts slowly, and the angle that a phone records.

Left: the board, hinged at its left end, with the book and the phone on it, at the angle of 22 degrees where the book
starts to slide. Right: the angle of the board against time, a simulated run (not a measurement): the board rises at
1.5 degrees per second with small noise of 0.1 degree, and the book starts to slide at 22 degrees, after 14.7 s.
"""

from _m1_04 import BODY2, Frame, Noise, add, block_on, ground, mul, polar

from phb.figlib import FULL, figure, style, tint

THETA_SLIP = 22.0
RATE = 1.5
T_SLIP = THETA_SLIP / RATE
assert abs(T_SLIP - 14.667) < 1e-3

ALT = ("Left: a board hinged at its left end on a table, raised at 22 degrees, with a book on its upper part and a "
       "phone lying near the hinge. A small arrow shows that the book is about to slide down. Right: a graph of the "
       "angle of the board against time; the angle rises in a straight line from 0 at 1.5 degrees per second, and a "
       "marker at 14.7 seconds and 22 degrees shows the moment the book starts to slide.")


@figure("m1-04-opening-book-on-slope", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def opening(a, b):
    o = (0, 0)
    L = 6.0
    ground(a, -0.6, 6.4, 0)
    u = polar(1, THETA_SLIP)
    top = add(o, mul(L, u))
    a.polygon([add(o, mul(-0.1, (-u[1], u[0]))), top, add(top, mul(0.18, (u[1], -u[0]))),
               add(o, mul(0.18, (u[1], -u[0])))], fill=tint("series2", 0.8), color="ink", width=style.VECTOR)
    # a prop under the far end
    foot = (top[0] - 0.1, 0)
    a.segment(foot, add(top, mul(0.18, (u[1], -u[0]))), color="ink", width=style.VECTOR)
    a.circle(o, 0.09, color="ink", fill="white", width=style.VECTOR)
    # the book and the phone, on the top face of the board
    face = lambda s: add(o, mul(s, u), mul(0.0, (-u[1], u[0])))
    block_on(a, face(4.2), 1.5, 0.55, THETA_SLIP, fill=tint("series1", 0.7))
    block_on(a, face(1.6), 1.1, 0.14, THETA_SLIP, fill=BODY2)
    a.text(add(face(1.6), mul(0.25, (-u[1], u[0]))), "phone", pos="above left", size="footnotesize")
    a.text(add(face(4.2), mul(0.65, (-u[1], u[0]))), "book", pos="above", size="footnotesize")
    a.arc(o, 1.5, 0, THETA_SLIP, color="ink", width=style.CTRL)
    a.label(polar(1.5, THETA_SLIP / 2), "22^\\circ", pos="right", size="footnotesize")
    p = add(face(4.2), mul(1.1, (-u[1], u[0])), mul(-0.9, u))
    a.arrow(p, add(p, mul(-0.9, u)), color="series5", width=style.VECTOR)

    f = Frame(b, (0, 20), (0, 30), (0, 0, 8.0, 5.0))
    f.axes(xlabel="t\\,(\\mathrm{s})", ylabel="\\theta\\,(^\\circ)", xticks=[0, 5, 10, 15, 20],
           yticks=[0, 10, 20, 30])
    rng = Noise(4)
    ts = [0.25 * i for i in range(int(T_SLIP / 0.25) + 1)]
    pts = [f(t, RATE * t + rng.normal(0.1)) for t in ts]
    b.curve(pts, color="series1", width=style.VECTOR)
    b.helper(f(0, THETA_SLIP), f(T_SLIP, THETA_SLIP))
    b.helper(f(T_SLIP, 0), f(T_SLIP, THETA_SLIP))
    b.point(f(T_SLIP, THETA_SLIP), color="series5", r=2.4)
    b.text(f(T_SLIP, THETA_SLIP), "the book slides", pos="above left", size="footnotesize")
    b.text(f(19.5, 3), "simulated run", pos="left", size="scriptsize", color="muted")
