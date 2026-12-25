"""F5, Chapter 2, fig:flt-kahan. One step of the compensated sum of Kahan.

Each bar is a float64 drawn as its 53 binary digits, placed by the power of 2 of its digits: s is the sum so far,
y the next term (here 2^-20 times smaller). The sum t = s + y keeps 53 digits, so the low 20 digits of y are lost.
(t - s) - y gives back exactly those digits with the sign changed, and the next step subtracts c from its term. The
proportions are those of a term 2^20 times smaller than the sum; the digits themselves are not drawn.
"""

from phb.figlib import FULL, figure, style

ALT = ("Four horizontal bars on a scale of binary digits, high digits to the left. The top bar, s, spans 53 digits. "
       "The bar y below it is shifted 20 digits to the right; its last 20 digits stick out past the end of s and are "
       "shaded and labelled lost, 20 digits. The bar t equals s plus y and spans the same 53 digits as s. The bottom bar, c, "
       "spans only the 20 shaded digits, under the lost part of y, and is labelled minus the lost part.")

SH = 20
X0, SC = 0.25, 0.058


def bar(c, a, b, y, name, shade=None):
    """A bar from digit a to digit b at height y, with its name on the left; shade is a digit range to tint."""
    x1, x2 = X0 + a * SC, X0 + b * SC
    if shade:
        s1, s2 = X0 + shade[0] * SC, X0 + shade[1] * SC
        c.region([(s1, y), (s2, y), (s2, y + 0.2), (s1, y + 0.2)], color="accent", k=0.7)
    c.path([(x1, y), (x2, y), (x2, y + 0.2), (x1, y + 0.2)], color="ink", width=style.VECTOR, closed=True)
    c.label((x1, y + 0.1), name, pos="left")


@figure("f5-02-kahan", size=(FULL, 1.8), aspect="auto", alt=ALT)
def kahan(c):
    bar(c, 0, 53, 1.35, "s")
    bar(c, SH, 53 + SH, 1.0, "y", shade=(53, 53 + SH))
    bar(c, 0, 53, 0.55, "t = s + y")
    bar(c, 53, 53 + SH, 0.2, "c", shade=(53, 53 + SH))
    xe = X0 + 53 * SC
    c.segment((xe, 0.05), (xe, 1.7), color="ink", width=style.CONSTR, dash="dashed")
    c.text((xe, 1.7), "last digit of s", pos="above")
    c.text((X0 + (53 + SH / 2) * SC, 1.2), "lost, 20 digits", pos="above", color="accent")
    c.text((X0 + (53 + SH) * SC, 0.3), "minus the lost part", pos="right")
