"""M1, Chapter 8, fig:exr-three-masses-rod. Three small masses, 1.0, 2.0 and 3.0 kg, on a light rod 1.0 m long, at
0, 0.50 and 1.00 m from its left end. Axis A is at the left end and axis B is at the middle, both at right angles to
the rod."""

from phb.figlib import WIDE, figure, style, tint

ALT = ("A light horizontal rod 1.0 m long with three small balls on it: 1.0 kg at the left end, 2.0 kg at the middle "
       "and 3.0 kg at the right end. A dashed vertical axis A passes through the left end, and a dashed vertical axis "
       "B passes through the middle.")


@figure("m1-08-exr-three-masses-rod", size=(WIDE, 1.5), alt=ALT)
def rod(c):
    s = 4.0
    c.segment((0, 0), (s, 0), color="ink", width=style.VECTOR)
    for x, m, r in ((0.0, "1.0", 0.14), (0.5, "2.0", 0.18), (1.0, "3.0", 0.21)):
        c.circle((s * x, 0), r, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
        c.label((s * x + r, -r), m + r"\ \mathrm{kg}", pos="below right", size="footnotesize")
    for x, name in ((0.0, "A"), (0.5, "B")):
        c.segment((s * x, -0.75), (s * x, 0.75), color="accent", width=style.VECTOR, dash="dashed")
        c.label((s * x, 0.75), name, pos="above", color="accent")
    c.brace((0, 0.3), (s / 2, 0.3), r"0.50\ \mathrm{m}")
    c.brace((s / 2, 0.3), (s, 0.3), r"0.50\ \mathrm{m}")
