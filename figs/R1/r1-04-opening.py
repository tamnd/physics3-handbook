"""R1, Chapter 4, fig:lrt-opening. The question of the chapter: a probe fired forward at 0.6c from a rocket that
passes the Earth at 0.6c. The Galilean rule adds the speeds and gives 1.2c; the chapter finds 0.88c (_r1_04).
Not to scale.
"""

from _r1_04 import probe, rocket

from phb.figlib import FULL, figure, style

ALT = ("The Earth on the left. A rocket to its right moves away to the right at 0.6 c. Ahead of the rocket a small "
       "probe, fired forward from it, moves at 0.6 c relative to the rocket. Above them the Galilean rule adds the "
       "two speeds: 0.6 c plus 0.6 c equals 1.2 c, with a question mark.")


@figure("r1-04-opening", size=(FULL, 1.7), alt=ALT)
def opening(c):
    c.view(-0.2, 6.2, -0.75, 1.15)
    c.circle((0.35, 0.0), 0.42, color="ink", width=style.VECTOR)
    c.text((0.35, -0.42), "Earth", pos="below", gap=4)
    rocket(c, 2.9, 0.0, length=0.9, h=0.28)
    c.text((2.45, -0.2), "rocket", pos="below", gap=6)
    c.arrow((3.05, 0.0), (3.85, 0.0), color="ink", width=style.VECTOR, label=r"0.6c", pos="above")
    probe(c, 5.1, 0.0, length=0.4, h=0.12)
    c.text((4.85, 0.06), "probe", pos="above", gap=5)
    c.arrow((5.2, 0.0), (6.0, 0.0), color="accent", width=style.VECTOR, label=r"0.6c", pos="above")
    c.text((5.6, -0.02), "relative to the rocket", pos="below", gap=6)
    c.label((3.2, 0.85), r"0.6c + 0.6c = 1.2c\ ?", pos="center")
    c.text((1.75, 0.85), "Galilean rule:", pos="center")
