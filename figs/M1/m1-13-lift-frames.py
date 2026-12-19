"""M1, Chapter 13, fig:lift-frames. A person on a scale in a lift: the forces, and the reading of the scale during a
ride up. The ride speeds up at 1.2 m/s^2 for 2 s, runs at 2.4 m/s for 6 s and slows down at 1.2 m/s^2 for 2 s. A
scale in kilograms shows F_N / g; for a person of 70 kg it shows 70 kg (1 + a / g)."""

from phb.figlib import FULL, figure, style, tint

from _m1_13 import G, LIFT_M, Frame, box, person, ride_a

ALT = ("Left: a person stands on a scale in a lift that speeds up upward. The free-body diagram beside the person "
       "shows the push of the scale, up, longer than the weight, down. Right: the reading of the scale in kilograms "
       "during a ride up. It starts at 70, rises to about 78.6 while the lift speeds up, comes back to 70 while it "
       "moves at a steady speed, and drops to about 61.4 while it slows down before it stops.")


@figure("m1-13-lift-frames", size=(FULL, 2.5), panels=2, ratios=(1, 1.7), share=False, alt=ALT)
def lift(a, b):
    box(a, 0.0, 0.0, 2.2, 3.0, color="ink", fill=tint("muted", 0.92))
    a.segment((1.1, 3.0), (1.1, 3.6), color="ink", width=style.VECTOR)
    a.rounded_rect(0.45, 0.0, 1.25, 0.14, 0.03, color="ink", width=style.CTRL, fill=tint("ink", 0.7))
    person(a, 0.85, 0.14, h=2.2)
    a.arrow((2.6, 2.4), (2.6, 3.2), color="accent", label="\\mathbf{A}", pos="right")
    p = (3.6, 1.3)
    k = 0.11
    a.point(p, color="ink")
    a.arrow(p, (p[0], p[1] + k * (G + 1.2)), color="ink", label="\\mathbf{F}_N", pos="right")
    a.arrow(p, (p[0], p[1] - k * G), color="ink", label="m\\mathbf{g}", pos="right")
    a.caption = "a lift that speeds up"
    f = Frame(b, (0, 13), (55, 85), (0.0, 0.0, 7.0, 3.3))
    f.axes(ylabel="F_N/g\\ (\\mathrm{kg})", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[60, 65, 70, 75, 80],
           xat=55)
    b.path([f(0, LIFT_M), f(13, LIFT_M)], color="ink", dash="dashed", width=style.CTRL)
    b.curve(f.fn(lambda t: LIFT_M * (1 + ride_a(t) / G), 0, 13, n=520), color="accent")
    b.text(f(2.0, 82.0), "speeds up", pos="center", color="mutedtext")
    b.text(f(6.0, 72.5), "steady", pos="center", color="mutedtext")
    b.text(f(10.0, 58.0), "slows down", pos="center", color="mutedtext")
    b.caption = "the reading during a ride up"
