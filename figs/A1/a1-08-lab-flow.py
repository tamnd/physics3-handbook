"""A1, Chapter 8, fig:hrd-lab-flow. The steps of the lab lab:hrd-gaia, from the Gaia catalogue to the diagram, with
the number of sources after each step.

In the archive (the query SAMPLE of data/A1/gaia-dr3-100pc/fetch.py): Gaia DR3 has 1 811 709 771 sources, 574 531 of
them with a parallax above 10 mas, and 12 665 of these have random_index < 40 000 000, a random 2.21 percent. On the
computer (the simulation sims/A1/hrdiagram): 11 011 of the 12 665 have G and BP-RP (1654 have no colour, 27 of them
no G either), and 7765 of these have parallax_error < 0.1 parallax. M_G and its error follow for each of them; the
borders of a1-08-opening.py sort them into 6523 stars of the main sequence, 1218 white dwarfs and 24 giants.
"""

from phb.figlib import WIDE, figure, tint

import _a1_08_gaia as g

TOTAL, NEAR, SAMPLE = 1811709771, 574531, 12665
ST = g.stars()
g.check(ST)
CUT = g.summary(ST, 0.1)
assert len(ST) == 11011 and (CUT["n"], CUT["ms"], CUT["wd"], CUT["giants"]) == (7765, 6523, 1218, 24)
assert 0.0220 < SAMPLE / NEAR < 0.0221 and 0.02207 < 40000000 / TOTAL < 0.02208


def num(n: int) -> str:
    """A count with thin spaces between groups of three digits."""
    s = str(n)
    if len(s) <= 4:
        return s
    out = []
    while s:
        out.insert(0, s[-3:])
        s = s[:-3]
    return r"\,".join(out)


STEPS = [
    rf"Gaia DR3: ${num(TOTAL)}$ sources",
    rf"$\varpi > 10$ mas: ${num(NEAR)}$ sources within 100 pc",
    rf"random\_index $< 4 \times 10^7$: ${num(SAMPLE)}$ sources (2.21\,\%)",
    rf"$G$ and $G_\mathrm{{BP}} - G_\mathrm{{RP}}$ known: ${num(len(ST))}$ stars",
    rf"$\sigma_\varpi / \varpi < 0.1$: ${num(CUT['n'])}$ stars",
    rf"$M_G$ and $\sigma_{{M_G}}$: {CUT['ms']} MS, {CUT['wd']} WD, {CUT['giants']} giants",
]
DROPS = {3: f"{SAMPLE - len(ST)} have no colour", 4: f"{len(ST) - CUT['n']} have a poor parallax"}

ALT = ("A flow diagram: a column of six boxes joined by downward arrows. The top three boxes, marked in the Gaia "
       "archive, read: Gaia DR3, 1 811 709 771 sources; parallax above 10 milliarcseconds, 574 531 sources within "
       "100 parsecs; random index below 40 million, 12 665 sources, 2.21 percent. The bottom three, marked on your "
       "computer, read: G and BP minus RP known, 11 011 stars; relative parallax error below 0.1, 7765 stars; "
       "absolute magnitude and its error, 6523 main-sequence stars, 1218 white dwarfs and 24 giants. Beside the "
       "arrows into the fourth and fifth boxes, on the left: 1654 have no colour, and 3246 have a poor parallax.")

W, H = 3.4, 0.4
DY = 0.68


@figure("a1-08-lab-flow", size=(WIDE, 2.9), alt=ALT)
def lab_flow(c):
    ys = [-DY * k for k in range(len(STEPS))]
    for y, words in zip(ys, STEPS):
        c.rounded_rect(-W / 2, y - H / 2, W / 2, y + H / 2, 0.08, color="ink", width=0.6, fill=tint("muted", 0.85))
        c.text((0, y), words, size="footnotesize")
    for k in range(len(STEPS) - 1):
        c.arrow((0, ys[k] - H / 2 - 0.02), (0, ys[k + 1] + H / 2 + 0.02), width=0.6)
        if k + 1 in DROPS:
            c.text((-0.08, (ys[k] + ys[k + 1]) / 2), DROPS[k + 1], pos="left", size="footnotesize", color="muted")
    xb = W / 2 + 0.1
    c.brace((xb, ys[0] + H / 2), (xb, ys[2] - H / 2), "in the Gaia archive", math=False, size="footnotesize")
    c.brace((xb, ys[3] + H / 2), (xb, ys[5] - H / 2), "on your computer", math=False, size="footnotesize")
