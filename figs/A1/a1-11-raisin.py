"""A1, Chapter 11, fig:hub-raisin. Raisin bread as a model of the Hubble law: a loaf that rises so that every length
in it grows by half in one hour. (a) Five raisins A to E, 1 cm apart, now. (b) One hour later, seen from A: each
raisin has moved away from A by half its distance, so its speed is v = H d with H = 0.5 per hour. (c) The same loaf
seen from C: the raisins move away from C by the same law. The arrows are the mean speeds of the hour, drawn from
each raisin with a length in step with the speed; the numbers are the speeds in cm/h. A sketch, not to scale.

The program checks the speeds of the text: from A, 0.5, 1, 1.5 and 2 cm/h at 1 to 4 cm; from C, 0.5 and 1 cm/h
at 1 and 2 cm on each side.
"""

from phb.figlib import BACK, figure, style

NAMES = "ABCDE"
X0 = [0.0, 1.0, 2.0, 3.0, 4.0]          # cm, the places now
GROW = 1.5                               # every length after one hour
H = GROW - 1.0                           # per hour
SCALE, LEFT = 0.5, 0.3                   # inches per cm, and the place of A
ARROW = 0.22                             # inches per cm/h


def velocities(home: int) -> list[float]:
    """The mean velocity (cm/h, + to the right) of each raisin in the hour, seen from the raisin `home`."""
    return [(x - X0[home]) * GROW - (x - X0[home]) for x in X0]


assert [abs(v) for v in velocities(0)] == [0.0, 0.5, 1.0, 1.5, 2.0]
assert [abs(v) for v in velocities(2)] == [1.0, 0.5, 0.0, 0.5, 1.0]
assert all(abs(v - H * (x - X0[k])) < 1e-12 for k in (0, 2) for v, x in zip(velocities(k), X0))

ALT = ("Three rows, each a long loaf of bread with five raisins in a line, named A to E. (a) Now: the raisins are "
       "1 centimetre apart. (b) One hour later, seen from raisin A at the left end: the raisins are 1.5 centimetres "
       "apart, and arrows show their speeds away from A: B 0.5, C 1, D 1.5 and E 2 centimetres per hour, so the "
       "speed grows in step with the distance from A. (c) The same loaf one hour later, seen from the middle raisin "
       "C: B and D move away from C at 0.5 and A and E at 1 centimetre per hour, the same law seen from C.")


@figure("a1-11-raisin", size=(4.25, 2.4), aspect="equal", alt=ALT)
def bread(c):
    rows = [("(a) now", 2.0, None), ("(b) one hour later, seen from A", 1.0, 0),
            ("(c) one hour later, seen from C", 0.0, 2)]
    for title, y, home in rows:
        grow = 1.0 if home is None else GROW
        xs = [LEFT + SCALE * grow * x for x in X0]
        m = 0.2 * grow
        c.rounded_rect(LEFT - m, y - 1.2 * m, LEFT + SCALE * grow * X0[-1] + m, y + m, 0.15, color="muted",
                       width=style.CTRL, fill="light", layer=BACK)
        c.text((LEFT - 0.3, y + m + 0.1), title, pos="right", gap=0, size="footnotesize")
        if home is not None:
            for x, v in zip(xs, velocities(home)):
                if v != 0:
                    tip = x + ARROW * v
                    c.arrow((x, y), (tip, y), color="accent", width=style.CTRL)
                    c.text(((x + tip) / 2, y + 0.04), f"{abs(v):g}", pos="above", gap=1, size="footnotesize")
        for k, x in enumerate(xs):
            c.point((x, y), color="ink", r=2.2)
            c.text((x, y - 0.06), NAMES[k], pos="below", gap=1, size="footnotesize")
