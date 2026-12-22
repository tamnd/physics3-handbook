"""S14, Chapter 4, fig:ffa-exr-two-balls (exr:ffa-steel-paper). A strobe of a steel ball and a paper ball of the same
size, dropped together from rest, an image each 0.05 s for 0.30 s (made-up readings, _s14_04b.py). The steel ball is
in free fall at g = 9.81 m/s^2; the paper ball has a drag that grows as v^2 and a terminal speed of 2.0 m/s,
y = (vt^2/g) ln cosh(g t / vt). A scale in the middle reads the distance fallen, every 0.05 m.
"""

from _s14_04b import STROBE_PAPER, STROBE_STEEL

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.011
XS, XP = -0.08, 0.08
assert [f"{y:.3f}" for y in STROBE_STEEL] == ["0.000", "0.012", "0.049", "0.110", "0.196", "0.307", "0.441"]
assert [f"{y:.3f}" for y in STROBE_PAPER] == ["0.000", "0.012", "0.047", "0.102", "0.171", "0.251", "0.338"]

ALT = ("A strobe of two balls side by side, a steel ball on the left and a paper ball on the right, with a scale "
       "between them from 0 to 0.45 m, marked every 0.05 m. Each ball has seven images. The images of the steel ball "
       "get farther apart all the way down to 0.441 m. The images of the paper ball get farther apart at first, "
       "then by gaps that grow less and less, down to 0.338 m.")


@figure("s14-04-exr-two-balls", size=(4.6, 2.8), alt=ALT)
def two_balls(c):
    for k in range(0, 10):
        d = 0.05 * k
        c.path([(-0.02, -d), (0.02, -d)], color="ink", width=style.CTRL)
        c.label((0.0, -d), "0" if k == 0 else f"{d:.2f}", pos="center", gap=0, tick=True, halo=True)
    c.path([(0.0, 0.0), (0.0, -0.45)], color="muted", width=style.AXIS)
    c.label((0.0, 0.0), r"\mathrm{m}", pos="above", gap=6, tick=True)
    for y in STROBE_STEEL:
        ph.ball(c, (XS, -y - R), r=R, fill="ink", k=0.55)
    for y in STROBE_PAPER:
        ph.ball(c, (XP, -y - R), r=R, fill="muted", k=0.35)
    c.text((XS, 0.02), "steel", pos="above", gap=2)
    c.text((XP, 0.02), "paper", pos="above", gap=2)
