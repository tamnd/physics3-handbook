"""F2, Chapter 10, fig:gof-squares. The six squared normalized residuals of the pendulum (sec:gof-chi-square).

The bars are PE_SQ, the squares of the normalized residuals of the fit of Chapter 9, against PE_L; a dashed line at 1
marks the expected size of one term, and the sum PE_CHI2 is written at the top. The asserts check the numbers of the
caption.
"""

from _f2_10 import PE_CHI2, PE_L, PE_NRES, PE_SQ

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

assert [f"{x:.3f}" for x in (PE_L[0], PE_L[-1])] == ["0.300", "1.500"] and len(PE_L) == len(PE_SQ) == 6
assert all(abs(s - z * z) < 1e-12 for s, z in zip(PE_SQ, PE_NRES))
assert [f"{s:.2f}" for s in PE_SQ] == ["0.41", "0.92", "0.06", "0.03", "0.03", "0.13"]
assert abs(sum(PE_SQ) - PE_CHI2) < 1e-12 and f"{PE_CHI2:.2f}" == "1.58"
assert max(PE_SQ) < 1 < 1.25

ALT = ("A bar chart of z squared, from 0 to 1.25, against the length L in m, from 0 to 1.6. Six bars at L = 0.30, "
       "0.54, 0.78, 1.02, 1.26 and 1.50 m, each with its height written above it: 0.41, 0.92, 0.06, 0.03, 0.03 and "
       "0.13. A dashed line runs across at 1, with a gap for the label 0.92. At the top right: chi-square = 1.58.")

W = 0.07        # half the width of a bar, in m


@figure("f2-10-squares", size=(4.4, 2.3), panels=1, alt=ALT)
def squares(c):
    f = ph.Frame(c, (0, 1.6), (0, 1.25), box=(0, 0, 3.4, 1.8))
    f.axes("L", "z^2", "m", "", xticks=(0, 0.3, 0.6, 0.9, 1.2, 1.5), yticks=(0, 0.5, 1), grid=False, over=0.12)
    for x, s in zip(PE_L, PE_SQ):
        c.polygon([f(x - W, 0), f(x + W, 0), f(x + W, s), f(x - W, s)], color="accent", width=style.CTRL,
                  fill=tint("accent", 0.6))
        c.label(f(x, s), f"{s:.2f}", pos="above", gap=2)
    gaps = [x for x, s in zip(PE_L, PE_SQ) if 0.8 < s < 1]      # labels that would sit on the dashed line
    ends = [0] + [e for x in gaps for e in (x - 2 * W, x + 2 * W)] + [1.6]
    for a, b in zip(ends[::2], ends[1::2]):
        c.segment(f(a, 1), f(b, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(1.6, 1.25), rf"\chi^2 = {PE_CHI2:.2f}", pos="below left", gap=1)
