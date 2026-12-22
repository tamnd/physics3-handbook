"""F2, Chapter 8, fig:cmb-bars. Overlapping bars do not decide compatibility (_f2_08, sec:cmb-misconceptions).

Two pairs of results x_1 and x_2, each a dot with a bar of +-u, in a unit of your choice. (a) BA_X with BA_U,
independent: the bars touch at 10.3 (a dotted line) and zeta = BA_Z, compatible. (b) BO_X with BO_U and r = BO_R: the
bars overlap, but u(d) = BO_UD and zeta = BO_Z, not compatible; as independent the pair would give BO_Z_IND. The notes
under each panel give these numbers. The asserts check them against the caption.
"""

from _f2_08 import BA_U, BA_X, BA_Z, BO_R, BO_U, BO_UD, BO_X, BO_Z, BO_Z_IND

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert (BA_X, BA_U, BO_X, BO_U, BO_R) == ([10.0, 10.7], [0.3, 0.4], [10.0, 10.4], [0.3, 0.4], 0.9)
TOUCH = BA_X[0] + BA_U[0]
assert abs(TOUCH - (BA_X[1] - BA_U[1])) < 1e-12 and f"{TOUCH:.1f}" == "10.3"
assert (f"{BA_Z:.1f}", f"{BO_UD:.3f}", f"{BO_Z:.2f}", f"{BO_Z_IND:.1f}") == ("1.4", "0.184", "2.17", "0.8")
assert BA_Z < 2 < BO_Z and BO_X[0] + BO_U[0] > BO_X[1] - BO_U[1]

ALT = ("Two panels, each with a vertical axis from 9.5 to 11.0 and two dots with vertical error bars, at x_1 and x_2. "
       "(a) x_1 at 10.0 with a bar from 9.7 to 10.3 and x_2 at 10.7 with a bar from 10.3 to 11.1; a dotted level "
       "line at 10.3, labelled, joins the top of the first bar to the bottom of the second. Below: independent; zeta "
       "= 1.4, compatible. (b) x_1 at 10.0 with a bar from 9.7 to 10.3 and x_2 at 10.4 with a bar from 10.0 to 10.8; "
       "the bars overlap. Below: r = 0.9, u(d) = 0.184; zeta = 2.17, not compatible; as independent: zeta = 0.8.")


def pair(c, xs, us, notes):
    f = ph.Frame(c, (0, 3), (9.4, 11.3), box=(0, 0, 1.6, 2.2))
    f.axes("", "x", "", "", xticks=(1, 2), xticklabels=["x_1", "x_2"], yticks=(9.5, 10.0, 10.5, 11.0), grid=False,
           over=(0.0, 0.12))
    f.errorbars([1, 2], xs, yerr=us, color="accent", r=1.9, cap=4.0)
    for k, note in enumerate(notes):
        c.label(f(1.5, 9.4), note, pos="below", gap=16 + 12 * k)
    return f


@figure("f2-08-bars", size=(WIDE, 2.7), panels=2, share=False, ratios=(1, 1), alt=ALT)
def bars(a, b):
    f = pair(a, BA_X, BA_U, [r"\text{independent}", rf"\zeta = {BA_Z:.1f},\ \text{{compatible}}"])
    a.segment(f(0.6, TOUCH), f(2.6, TOUCH), color="muted", width=style.CTRL, dash="dotted")
    a.label(f(2.6, TOUCH), f"{TOUCH:.1f}", pos="right", gap=2, size="footnotesize")
    pair(b, BO_X, BO_U, [rf"r = {BO_R:.1f},\ u(d) = {BO_UD:.3f}", rf"\zeta = {BO_Z:.2f},\ \text{{not compatible}}",
                         rf"\text{{as independent: }}\zeta = {BO_Z_IND:.1f}"])
