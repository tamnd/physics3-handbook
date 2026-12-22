"""B1, Chapter 2, fig:jmp-predict. The question of the opening: two people jump straight up. A stays in the air for
0.30 s and B for 0.60 s, twice as long. How many times higher does the centre of mass of B rise? The figures are
drawn, not to scale, and the heights are left as a question; the answer, a factor of 4, is in Section 1."""

from phb.figlib import figure

TA, TB = 0.30, 0.60
G = 9.81
assert abs((G * TB ** 2 / 8) / (G * TA ** 2 / 8) - 4.0) < 1e-12


def person(c, x, y, h=1.2):
    """A stick person in the air, on the toes, with the arms up."""
    s = lambda p: (x + h * p[0], y + h * p[1])  # noqa: E731
    c.path([s((0.05, 0)), s((0, 0.07)), s((0.01, 0.30)), s((0, 0.55)), s((0, 0.83))], color="ink", width=1.1)
    c.path([s((0, 0.81)), s((0.14, 0.95)), s((0.21, 1.07))], color="ink", width=1.1)
    c.circle(s((0, 0.98)), 0.07 * h, color="ink", width=1.0, fill="white")


ALT = ("Two stick figures in the air above a floor, side by side, labelled A and B. Under A the flight time is 0.30 "
       "seconds and under B it is 0.60 seconds. Above each figure an arrow points up to a question mark: the rise "
       "of each jump is not drawn.")


@figure("b1-02-predict", size=(3.0, 2.0), alt=ALT)
def predict(c):
    c.segment((-0.4, 0), (4.4, 0), color="muted", width=0.6)
    for x, name, t in ((0.8, "A", TA), (3.0, "B", TB)):
        person(c, x - 0.05, 0.35)
        c.arrow((x + 0.55, 0.35), (x + 0.55, 1.65), color="accent", label="?", pos="right")
        c.label((x, 0), name, pos="below")
        c.label((x, -0.45), rf"t_\mathrm{{f}} = {t:.2f}\ \mathrm{{s}}", pos="below")
