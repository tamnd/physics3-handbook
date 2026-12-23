"""Q1, Chapter 3, fig:bbr-kirchhoff. Kirchhoff's argument: a grey body inside a closed cavity whose walls are at
the temperature T. Radiation of the cavity falls on the body; the body reflects a part, absorbs the rest and emits
its own radiation. In equilibrium the light that leaves the body equals the light that falls on it.

The drawing is a scheme, not to scale. The program checks the balance of the labels: e + (1 - alpha) B = B when
e = alpha B, for a few values of alpha.
"""

from phb.figlib import WIDE, figure, style

for a in (0.1, 0.5, 0.9):
    assert abs(a * 1.0 + (1 - a) * 1.0 - 1.0) < 1e-12

ALT = ("A rectangle with thick walls labelled walls at T encloses a grey disc labelled body. Three arrows touch the "
       "disc: one comes in from the upper left, labelled B nu; one goes out to the upper right, labelled 1 minus "
       "alpha nu, times B nu; one goes out to the right, labelled e nu.")


@figure("q1-03-kirchhoff", size=(WIDE, 2.2), alt=ALT)
def kirchhoff(c):
    x0, y0, x1, y1 = 0.0, 0.0, 7.0, 3.6
    c.region([(x0 - 0.18, y0 - 0.18), (x1 + 0.18, y0 - 0.18), (x1 + 0.18, y1 + 0.18), (x0 - 0.18, y1 + 0.18)],
             color="muted", k=0.6)
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="white", k=0.0, edge="ink", width=style.CURVE)
    c.text((x1 / 2, y0 + 0.05), r"walls at $T$", pos="above", size="small")
    o = (2.6, 1.9)
    c.circle(o, 0.55, fill="muted", color="ink", width=style.VECTOR)
    c.text((o[0], o[1] - 0.6), "body", pos="below", size="small")
    tail, head = (0.6, 3.3), (o[0] - 0.42, o[1] + 0.38)
    c.arrow(tail, head, color="accent", width=style.VECTOR)
    c.label(((tail[0] + head[0]) / 2, (tail[1] + head[1]) / 2), r"B_\nu", pos="below left", size="small",
            color="accent")
    c.arrow((o[0] + 0.42, o[1] + 0.38), (4.4, 3.3), color="muted", width=style.VECTOR,
            label=r"(1 - \alpha_\nu)B_\nu", pos="right")
    c.arrow((o[0] + 0.56, o[1] - 0.05), (4.9, 1.6), color="ink", width=style.VECTOR, label=r"e_\nu",
            pos="right")
