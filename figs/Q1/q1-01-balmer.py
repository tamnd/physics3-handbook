"""Q1, Chapter 1, fig:cri-balmer. The Balmer lines of hydrogen in air (data/Q1/nist-h-lines) for n = 3 to 20, and
Balmer's formula lambda = B n^2 / (n^2 - 4) with B from the line n = 3.

The program checks B = 364.599 nm, that the formula passes within 0.1 nm of every dot, and the n = 6 value of the
worked example, 410.174 nm.
"""

from _q1_01 import rows

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PTS = [(int(r["n_upper"]), float(r["obs_wl_nm"])) for r in rows("nist-h-lines", "h-lines")
       if r["series"] == "Balmer" and 3 <= int(r["n_upper"]) <= 20]
B = PTS[0][1] * (9 - 4) / 9
assert f"{B:.3f}" == "364.599"


def balmer(n: float) -> float:
    return B * n * n / (n * n - 4)


assert all(abs(balmer(n) - w) < 0.1 for n, w in PTS)
assert f"{balmer(6):.3f}" == "410.174"

ALT = ("A plot of the wavelength of the lines of hydrogen in air against the whole number n from 3 to 20. Dots "
       "from NIST fall from 656 nm at n equals 3 towards 365 nm. A curve, Balmer's formula with B from the line "
       "n equals 3, passes through every dot. A dashed horizontal line at 364.6 nm marks the limit of the "
       "series.")


@figure("q1-01-balmer", size=(WIDE, 2.4), alt=ALT)
def balmer_plot(c):
    g = ph.Frame(c, (2, 21), (340, 680), box=(0, 0, 5.4, 3.0))
    g.axes("n", r"\lambda", "", "nm", xticks=[3, 5, 10, 15, 20], yticks=[350, 400, 500, 600], xat=340)
    g.curve(balmer, 3, 20.5, color="accent")
    c.label(g(6, 520), r"\lambda = Bn^2/(n^2 - 4)", pos="right", color="accent")
    c.segment(g(2, B), g(21, B), color="muted", width=style.CTRL, dash="dashed")
    c.label(g(21, B), r"B", pos="right", size="footnotesize")
    for n, w in PTS:
        g.point(n, w, color="ink", r=2.0)
