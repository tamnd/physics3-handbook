"""M1, Chapter 7, fig:exr-three-ball-cradle. The set-up of exr:three-ball-cradle: balls A and B of 0.10 kg and C of
0.20 kg on strings from a beam, with small gaps; A moves toward B at 2.0 m/s."""

from _m1_07 import ball

from phb.figlib import FULL, figure, style, tint

ALT = ("A beam at the top with three strings. Three balls hang in a row with small gaps: A and B of 0.10 kilograms "
       "and a larger ball C of 0.20 kilograms on the right. Ball A moves right toward B at 2.0 metres per second.")

R = 0.3
RC = R * 2 ** (1 / 3)


@figure("m1-07-exr-three-ball-cradle", size=(FULL, 1.9), alt=ALT)
def cradle(c):
    top = 2.4
    c.polygon([(-0.4, top), (4.0, top), (4.0, top + 0.15), (-0.4, top + 0.15)], fill=tint("muted", 0.7), color="ink",
              width=style.CTRL)
    y = 0.4
    xs = (0.4, 0.4 + 2 * R + 0.15, 0.4 + 3 * R + 0.3 + RC)
    for x, r, lab, fill in zip(xs, (R, R, RC), ("A", "B", "C"), (tint("accent", 0.8), None, None)):
        c.segment((x, top), (x, y + R + r), color="ink", width=style.CTRL)
        ball(c, (x, y + R), r, label=lab, fill=fill)
    c.arrow((xs[0] - 1.2, y + R), (xs[0] - R - 0.05, y + R), color="accent", width=style.CURVE)
    c.label((xs[0] - 1.2, y + R), r"2.0\ \mathrm{m/s}", pos="left")
    for x, r, m in zip(xs, (R, R, RC), ("0.10", "0.10", "0.20")):
        c.label((x, y + R - r), rf"{m}\ \mathrm{{kg}}", pos="below", gap=3)
