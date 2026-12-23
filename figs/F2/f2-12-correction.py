"""F2, Chapter 12, fig:sys-correction. A correction and its uncertainty on a number line (ex:sys-tape).

The mean of the readings TP_X with +-1 standard uncertainty of the mean, an arrow of the correction TP_C, and the
corrected length TP_L with +-u_c(L). The asserts check the numbers of the caption.
"""

from _f2_12 import TP_C, TP_L, TP_U, TP_UM, TP_X, hbar, numline

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert (f"{TP_X:.4f}", f"{TP_L:.4f}", f"{TP_C * 1e3:.2f}") == ("28.4500", "28.4549", "4.91")
assert (f"{TP_UM * 1e3:.2f}", f"{TP_U * 1e3:.2f}") == ("0.47", "0.72")

ALT = ("A number line in m from 28.448 to 28.458. A dot at 28.4500 with a short bar labelled mean of the readings. An "
       "arrow labelled c = 4.91 mm runs right from it to a second dot at 28.4549 with a longer bar, labelled corrected "
       "length.")


@figure("f2-12-correction", size=(FULL, 1.3), aspect="auto", alt=ALT)
def correction(c):
    f = ph.Frame(c, (28.448, 28.458), (0, 1), box=(0, 0, 4.2, 0.9))
    numline(c, f, [28.448 + 0.002 * k for k in range(6)], r"L\;(\mathrm{m})", fmt=lambda t: f"{t:.3f}")
    hbar(c, f, TP_X - TP_UM, TP_X + TP_UM, 0.35)
    f.point(TP_X, 0.35, r=2.0)
    c.label(f(TP_X - TP_UM, 0.35), r"\text{mean of the readings}", pos="left")
    hbar(c, f, TP_L - TP_U, TP_L + TP_U, 0.35, color="accent")
    f.point(TP_L, 0.35, r=2.0, color="accent")
    c.label(f(TP_L + TP_U, 0.35), r"\text{corrected length}", pos="right", color="accent")
    c.arrow(f(TP_X, 0.75), f(TP_L, 0.75), label=r"c = 4.91\;\mathrm{mm}", pos="above")
