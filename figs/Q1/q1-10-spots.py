"""Q1, Chapter 10, fig:stg-spots. The beams expected on the plate of a Stern-Gerlach magnet, as spots on a vertical
line, with the deflection drawn in proportion to mu_z (1 mu_B = 0.6 units). An orbital moment gives mu_z = -m_l mu_B
(eq:stg-muz-orbit), so l = 0, 1 and 2 give 1, 3 and 5 equally spaced spots. The spin of silver gives mu_z = -+g mu_B/2
with g = 2.00231930436 (eq:stg-spin-moment), two spots at +-1.00116 mu_B. The grey dashed lines mark +-1 and +-2
mu_B. The program checks the number of spots in each column and the place of the spin spots.
"""

from phb.figlib import FULL, figure, style

ALT = ("Four columns of spots on a vertical line, each with a label at the bottom. l = 0: one spot. l = 1: three "
       "equally spaced spots. l = 2: five equally spaced spots. Silver, s = one half: two spots, at the same distance "
       "from the centre as the outer spots of l = 1. Faint grey dashed horizontal lines mark the deflections of plus "
       "and minus one and two Bohr magnetons.")

U = 0.6
G_E = 2.00231930436
COLS = [(r"l = 0", [-m for m in range(0, 1)]), (r"l = 1", [-m for m in range(-1, 2)]),
        (r"l = 2", [-m for m in range(-2, 3)]), (r"s = \tfrac12", [G_E / 2, -G_E / 2])]
assert [len(v) for _, v in COLS] == [1, 3, 5, 2]
assert round(G_E / 2, 5) == 1.00116
DX = 1.5


@figure("q1-10-spots", size=(FULL * 0.8, 2.4), alt=ALT)
def spots(c):
    x_end = DX * (len(COLS) - 1) + 0.6
    for k in (-2, -1, 0, 1, 2):
        c.segment((-0.6, U * k), (x_end, U * k), color="muted", width=style.CONSTR, dash="dashed" if k else "solid")
        c.label((-0.6, U * k), {0: "0", 1: r"\mu_\mathrm{B}", -1: r"-\mu_\mathrm{B}"}.get(k, rf"{k}\mu_\mathrm{{B}}"),
                pos="left", size="footnotesize", gap=3)
    c.label((-0.6, U * 2.55), r"\mu_z", pos="left", size="footnotesize", gap=3)
    for i, (name, mus) in enumerate(COLS):
        x = DX * i
        c.segment((x, -U * 2.4), (x, U * 2.4), color="light", width=style.CTRL)
        for mu in mus:
            c.point((x, U * mu), color="accent" if i == 3 else "ink", r=3.0)
        c.label((x, -U * 2.5), name, pos="below", size="footnotesize", gap=2)
    c.text((DX * 3, -U * 2.5 - 0.42), "silver", pos="below", size="footnotesize", gap=2)
