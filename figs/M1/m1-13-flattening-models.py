"""M1, Chapter 13, fig:flattening-models. The difference between the equatorial and the polar radius of the Earth:
Huygens's model with all the mass at the centre gives Omega^2 R^2 / 2g = 11.0 km (1/578), Newton's liquid Earth of
one density gives 5/4 of the ratio q = Omega^2 R / g times R, 27.6 km (1/231), and the measured value of GRS 80 and
WGS 84 is 21.4 km (1/298) (moritz2000)."""

from phb.figlib import figure, style, tint

from _m1_13 import A_MINUS_B, F_NEWTON, Frame, H_FLAT, R_E

ALT = ("A bar chart of the difference between the equatorial and the polar radius of the Earth, in kilometres. "
       "Huygens's model, with all the mass at the centre: 11.0. The measured value: 21.4. Newton's model, a liquid "
       "of one density: 27.6. The measured bar lies between the two models.")

ROWS = [("Huygens: mass at the centre", H_FLAT / 1e3, "muted"), ("measured", A_MINUS_B / 1e3, "accent"),
        ("Newton: one density", F_NEWTON * R_E / 1e3, "muted")]
assert [round(v, 1) for _, v, _ in ROWS] == [11.0, 21.4, 27.6]


@figure("m1-13-flattening-models", size=(3.2, 1.5), alt=ALT)
def flattening(c):
    f = Frame(c, (0, 35), (0, 3), (0.0, 0.0, 4.6, 1.6))
    f.axes(xlabel="\\mathrm{km}", xticks=[0, 10, 20, 30], grid=False)
    for i, (name, v, col) in enumerate(ROWS):
        y = 2.5 - i
        a, b = f(0, y - 0.28), f(v, y + 0.28)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], color=col, width=style.VECTOR, closed=True,
               fill=tint(col, 0.6 if col == "accent" else 0.8))
        c.label(f(v, y), f"{v:.1f}", pos="right", gap=3)
        c.text(f(0, y), name, pos="left", gap=4)
