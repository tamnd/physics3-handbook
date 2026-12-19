"""E1, Chapter 3, exr:gau-two-sheets. Two large parallel sheets seen edge on, with sigma1 = +3.0 nC/m^2 on the left
and sigma2 = -1.0 nC/m^2 on the right. The signs drawn on each sheet are in proportion to |sigma| (assert: three
plus signs for each minus sign). The three regions are I (left), II (between) and III (right)."""

from phb.figlib import figure, style

S1, S2 = 3.0, -1.0  # nC/m^2
H = 1.0  # half height of the drawn sheets
N2 = 3
N1 = round(N2 * abs(S1 / S2))
assert N1 == 9 and N1 / N2 == abs(S1 / S2)

ALT = ("Two parallel sheets seen edge on, the left one with many plus signs and the right one with a third as many "
       "minus signs. The space is divided into region I on the left, region II between the sheets and region III "
       "on the right.")


def signs(c, x, n, sign):
    for i in range(n):
        y = -H + (i + 0.5) * 2 * H / n
        c.label((x, y), "+" if sign > 0 else "-", pos="left" if sign > 0 else "right", gap=3,
                color="accent" if sign > 0 else "ink")


@figure("e1-03-exr-two-sheets", size=(3.2, 2.0), alt=ALT)
def sheets(c):
    c.path([(0, -H), (0, H)], color="accent", width=style.CURVE * 1.6)
    c.path([(1, -H), (1, H)], color="ink", width=style.CURVE * 1.6)
    signs(c, 0, N1, +1)
    signs(c, 1, N2, -1)
    c.label((0, H), r"\sigma_1 = +3.0\ \mathrm{nC/m^2}", pos="above", color="accent")
    c.label((1, -H), r"\sigma_2 = -1.0\ \mathrm{nC/m^2}", pos="below")
    for name, x in (("I", -0.55), ("II", 0.5), ("III", 1.55)):
        c.text((x, 0), name, pos="center", color="mutedtext")
