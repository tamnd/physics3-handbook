"""A1, Chapter 5, fig:spc-fraunhofer-solar. The spectrum of the Sun seen as a star from 380 nm to 700 nm, from the
Kitt Peak flux atlas of Kurucz (2005), data/A1/solar-spectrum: the residual flux (1 at the continuum) against the
wavelength in air, averaged over boxes 0.05 nm wide, in two rows. The letters are those of Fraunhofer and their later
names, at the lines of data/A1/nist-lines (K, H, b2, E2, D2) and of data/Q1/nist-h-lines (h, F, C). The band B near
687 nm comes from the oxygen of the Earth's air: the atlas does not remove it.

The program checks that each letter falls in a line of the atlas deeper than 0.5 in the boxes of 0.05 nm.
"""

from _a1_05 import atlas, h_lines, letters

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = letters()
HL = {int(r["n_upper"]): r["obs_wl_nm"] for r in h_lines("Balmer")}
MARKS = [("K", L["K"]), ("H", L["H"]), ("h", HL[6]), ("F", HL[4]), ("b", L["b2"]), ("E", L["E2"]),
         ("D", L["D2"]), ("C", HL[3]), ("B (air)", 686.9)]
SIDE = {"K": "above", "H": "above right"}  # the two letters 3.5 nm apart
ROWS = [(380.0, 540.0), (540.0, 700.0)]
DATA = [atlas(lo, hi, 0.05) for lo, hi in ROWS]


def depth(w: float) -> float:
    xs, ys = DATA[0] if w < 540 else DATA[1]
    return min(y for x, y in zip(xs, ys, strict=True) if abs(x - w) < 0.15)


assert all(depth(w) < 0.5 for _, w in MARKS), [(m, depth(w)) for m, w in MARKS]

ALT = ("The spectrum of the Sun in two rows, 380 to 540 nm above and 540 to 700 nm below, as the flux divided by the "
       "continuum, from 0 to 1. The flux stays near 1 with thousands of narrow dips, crowded in the blue and sparser "
       "in the red. Letters mark the deepest dips: K and H at 393 and 397 nm, h at 410 nm, F at 486 nm, b near "
       "517 nm, E at 527 nm, D at 589 nm, C at 656 nm and B near 687 nm, a band of the Earth's air.")


@figure("a1-05-fraunhofer-solar", size=(FULL, 3.4), aspect="auto", alt=ALT)
def fraunhofer_solar(c):
    for k, ((lo, hi), (xs, ys)) in enumerate(zip(ROWS, DATA, strict=True)):
        y0 = 3.0 - 2.85 * k
        g = ph.Frame(c, (lo, hi), (0, 1.0), box=(0, y0, 9.4, y0 + 1.75))
        g.axes(r"\lambda" if k == 1 else "", r"F/F_\mathrm{c}" if k == 0 else "", "nm" if k == 1 else "", "",
               xticks=list(range(int(lo), int(hi) + 1, 20)), yticks=[0, 0.5, 1], over=(0.25, 0.15))
        g.curve((xs, ys), color="ink", width=0.35)
        for name, w in MARKS:
            if lo <= w <= hi:
                b0 = 1.12 if k == 0 else 1.04  # above the label of the axis in the top row
                c.segment(g(w, b0), g(w, b0 + 0.08), color="accent", width=style.CTRL)
                c.text(g(w, b0 + 0.08), name, pos=SIDE.get(name, "above"), gap=1, color="accent")
