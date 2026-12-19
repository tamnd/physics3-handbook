"""E1, Chapter 5, fig:cap-dep-lines. The slab of fig:cap-slab-field (kappa = 3, the lower two thirds of the gap) in
three copies. (a) Six lines of D from the upper plate to the lower plate, evenly spaced, the same in the air and in
the slab. (b) Six lines of E leave the upper plate; four of them end on the - signs of the top face of the slab, and
two (one in three) go on through the slab to the lower plate. (c) Four lines of P (two for each three of D), only
in the slab, from its top face (-sigma_b) to its bottom face (+sigma_b). All the lines point down."""

from phb.figlib import FULL, figure, tint

ALT = ("Three copies of the plates with the slab in the lower two thirds of the gap. First, D: six evenly spaced "
       "lines run from the upper plate to the lower plate, through the air and the slab alike. Second, E: six lines "
       "leave the upper plate; four end on the minus signs on the top of the slab and two go on through the slab. "
       "Third, P: four lines only inside the slab, from its top face to its bottom face. All lines point down.")

W, H, S = 2.2, 2.4, 1.6
XS = [W * (i + 0.5) / 6 for i in range(6)]


def _panel(c, x0, tag, name):
    c.polygon([(x0, 0), (x0 + W, 0), (x0 + W, S), (x0, S)], fill=tint("accent", 0.85), color="muted", width=0.5)
    c.segment((x0, H), (x0 + W, H), color="accent", width=2.4)
    c.segment((x0, 0), (x0 + W, 0), color="ink", width=2.4)
    c.text((x0, H + 0.45), tag, pos="right")
    c.label((x0 + 0.45, H + 0.45), name, pos="right")


def _line(c, x, y0, y1, color="ink"):
    ym = (y0 + y1) / 2
    c.arrow((x, y0), (x, ym), color=color, width=0.8)
    c.segment((x, ym), (x, y1), color=color, width=0.8)


def _face_signs(c, x0, n=4):
    for i in range(n):
        x = x0 + W * (i + 0.5) / n
        c.label((x, S), "-", pos="below", size="footnotesize", tick=True, gap=1.0)
        c.label((x, 0.02), "+", pos="above", color="accent", size="footnotesize", tick=True, gap=1.0)


@figure("e1-05-dep-lines", size=(FULL, 2.0), alt=ALT)
def dep_lines(c):
    c.view(-0.3, 9.2, -0.3, 3.1)
    # (a) D
    x0 = 0.0
    _panel(c, x0, "(a)", r"\mathbf{D}")
    for x in XS:
        _line(c, x0 + x, H, 0)
    # (b) E
    x0 = 3.3
    _panel(c, x0, "(b)", r"\mathbf{E}")
    _face_signs(c, x0, n=4)
    for i, x in enumerate(XS):
        if i in (1, 4):
            _line(c, x0 + x, H, 0)
        else:
            c.arrow((x0 + x, H), (x0 + x, S + 0.02), width=0.8)
    # (c) P
    x0 = 6.6
    _panel(c, x0, "(c)", r"\mathbf{P}")
    _face_signs(c, x0, n=4)
    for j in range(4):
        _line(c, x0 + W * (j + 0.5) / 4 + 0.14, S, 0.02, color="accent")
