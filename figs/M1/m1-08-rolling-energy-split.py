"""M1, Chapter 8, fig:rolling-energy-split. The kinetic energy of each racer at the end of the board, split into the
energy of the motion of the centre, 1/(1 + beta), and the energy of the turn, beta/(1 + beta), with beta = I_cm/MR^2
(eq:rolling-energy). The total is M g h for every racer."""

from _m1_08 import BETA, RACERS

from phb.figlib import WIDE, figure, style, tint

SHARE = {k: BETA[k] / (1 + BETA[k]) for k in RACERS}
PCT = {k: round(100 * SHARE[k]) for k in RACERS}
assert [PCT[k] for k in RACERS] == [9, 29, 47, 50]

ALT = ("Four horizontal bars of the same length, one for each racer: the full can, the solid ball, the empty can and "
       "the ring. Each bar is the whole kinetic energy at the end of the board and is split in two parts: a dark part "
       "for the motion of the centre and a light part for the turn. The light part is 9 percent of the bar for the "
       "full can, 29 percent for the ball, 47 percent for the empty can and 50 percent for the ring.")


@figure("m1-08-rolling-energy-split", size=(WIDE, 1.7), alt=ALT)
def split(c):
    w, h, gap = 5.0, 0.42, 0.25
    for i, k in enumerate(RACERS):
        y = -i * (h + gap)
        xm = w * (1 - SHARE[k])
        c.polygon([(0, y), (xm, y), (xm, y + h), (0, y + h)], fill=tint("accent", 0.35), color="ink",
                  width=style.CTRL)
        c.polygon([(xm, y), (w, y), (w, y + h), (xm, y + h)], fill=tint("accent", 0.85), color="ink",
                  width=style.CTRL)
        c.text((-0.1, y + h / 2), k, pos="left")
        c.label((w + 0.1, y + h / 2), rf"{PCT[k]}\,\%", pos="right")
    top = h + 0.15
    c.text((w * 0.3, top), "motion of the centre", pos="above")
    c.text((w * 0.88, top), "turn", pos="above")
