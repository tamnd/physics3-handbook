"""Q2, Chapter 10, fig:idp-filling. The order of filling along n + l.
"""

from phb.figlib import FULL, figure, style

TOP = {1: 1, 2: 2, 3: 3, 4: 4, 5: 4, 6: 3, 7: 2}
CELLS = sorted(((n, l) for n in TOP for l in range(TOP[n])), key=lambda q: (sum(q), q[0]))
ORDER = "1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p".split()
assert [f"{n}{'spdf'[l]}" for n, l in CELLS] == ORDER and sum(4 * l + 2 for _, l in CELLS) == 118
DX, DY = 1.9, 0.78
ALT = ("A chart with seven rows for n equal to 1 to 7 and four columns for s, p, d and f. Each cell has the name of a level and "
       "the number of its places, 2, 6, 10 or 14. Eight slanted arrows run from the upper right to the lower left through "
       "1s; 2s; 2p and 3s; 3p and 4s; 3d, 4p and 5s; 4d, 5p and 6s; 4f, 5d, 6p and 7s; 5f, 6d and 7p.")


@figure("q2-10-filling", size=(0.8 * FULL, 3.4), alt=ALT)
def filling(c):
    at = {q: (q[1] * DX, -q[0] * DY) for q in CELLS}
    for k in range(1, 9):
        line = [at[q] for q in CELLS if sum(q) == k]
        (x0, y0), (x1, y1) = line[0], line[-1]
        c.arrow((x0 + 0.52 * DX, y0 + 0.52 * DY), (x1 - 0.55 * DX, y1 - 0.55 * DY), color="accent", width=style.VECTOR, layer=0)
    for (n, l), (x, y) in at.items():
        box = [(x - 0.58, y - 0.25), (x + 0.58, y - 0.25), (x + 0.58, y + 0.25), (x - 0.58, y + 0.25)]
        c.region(box, color="ink", k=0.93)
        c.path(box, color="ink", width=style.CTRL, closed=True)
        c.text((x - 0.26, y), f"{n}{'spdf'[l]}")
        c.text((x + 0.3, y), str(4 * l + 2), color="muted")
