"""M1, Chapter 10, fig:meter-stick-fingers. A metre stick on two fingers that move toward each other, with
mu_s = 0.50 and mu_k = 0.40. The fingers start at the 10 cm and 70 cm marks; the centre of gravity is at 50 cm. At each
step the finger farther from the centre of gravity slides until its distance is mu_k/mu_s = 0.8 times the distance
of the other: 10 -> 34, 70 -> 62.8, 34 -> 39.76, 62.8 -> 58.19 cm."""

from _m1_10 import BODY, cg_mark

from phb.figlib import FULL, figure, style

MU_S, MU_K, CG = 0.50, 0.40, 50.0
R = MU_K / MU_S


def steps(a, b, n=4):
    """The places of the two fingers after each change, from the start a < CG < b."""
    out = [(a, b, None)]
    for _ in range(n):
        da, db = CG - a, b - CG
        if da > db:
            a = CG - R * db
            out.append((a, b, 0))
        else:
            b = CG + R * da
            out.append((a, b, 1))
    return out


ROWS = steps(10.0, 70.0)
assert [round(x, 2) for r in ROWS[1:] for x in r[:2]] == [34.0, 70.0, 34.0, 62.8, 39.76, 62.8, 39.76, 58.19]
X = 0.05    # units of the drawing for each centimetre
DY = 0.55   # the distance between two rows

ALT = ("Five rows, one under the other, each with a metre stick drawn as a long bar and two fingers under it as small "
       "triangles. The centre of gravity is marked at the 50 cm mark of each stick, with a dotted vertical line "
       "through all the rows. In the first row the fingers are at 10 and 70 cm. In each next row one finger has slid "
       "toward the middle, shown by an arrow from its old place: the left finger to 34 cm, then the right finger to "
       "62.8 cm, then the left finger to 39.8 cm, then the right finger to 58.2 cm. The two fingers close in on the "
       "50 cm mark.")


def finger(c, x, y, col):
    c.polygon([(x, y), (x - 0.08, y - 0.16), (x + 0.08, y - 0.16)], fill=col, color="ink", width=style.CTRL)


@figure("m1-10-meter-stick-fingers", size=(FULL, 2.9), alt=ALT)
def fingers(c):
    y_top = 0.0
    c.segment((CG * X, y_top + 0.25), (CG * X, y_top - DY * (len(ROWS) - 1) - 0.25), color="muted",
              width=style.CONSTR, dash="dotted")
    prev = None
    for i, (a, b, moved) in enumerate(ROWS):
        y = y_top - i * DY
        c.polygon([(0, y), (100 * X, y), (100 * X, y + 0.07), (0, y + 0.07)], fill=BODY, color="ink",
                  width=style.CTRL)
        cg_mark(c, (CG * X, y + 0.035), r=0.05)
        for j, x in enumerate((a, b)):
            col = "accent" if moved == j else "white"
            finger(c, x * X, y, col)
        if moved is not None:
            old = prev[moved]
            new = (a, b)[moved]
            c.arrow((old * X, y - 0.24), (new * X, y - 0.24), color="accent", width=style.VECTOR)
            c.label((new * X, y + 0.07), f"{new:.1f}" if new % 1 else f"{new:.0f}", pos="above", color="accent",
                    size="footnotesize")
        else:
            for x in (a, b):
                c.label((x * X, y + 0.07), f"{x:.0f}", pos="above", size="footnotesize")
        prev = (a, b)
    c.label((CG * X, y_top + 0.25), "50\\ \\mathrm{cm}", pos="above", color="mutedtext")
    c.text((100 * X + 0.15, y_top), "start", pos="right", color="mutedtext")
