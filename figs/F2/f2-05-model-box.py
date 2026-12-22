"""F2, Chapter 5, fig:bdg-model-box. A measurement model drawn as a box.

(a) The general form: the input quantities X_1, X_2, ..., X_N, each arrow labelled with its estimate x_i and its
standard uncertainty u(x_i), enter a box labelled f, and the output quantity Y leaves it. (b) The model of the phone
pendulum, eq:bdg-pendulum-model: six inputs, ell, d, T, theta_0, r_g^2 and C_b, enter the box, and g leaves.
"""

from _f2_05 import LABELS, NAMES

from phb.figlib import figure, style, tint

assert len(NAMES) == 6

ALT = ("Two panels. (a) Arrows labelled X 1 with x 1 and u of x 1, X 2 with x 2 and u of x 2, dots, and X N with "
       "x N and u of x N point into a box labelled f; one arrow labelled Y leaves the box on the right. (b) Six "
       "arrows labelled ell, d, T, theta 0, r g squared and C b point into a box labelled f, and one arrow "
       "labelled g leaves it.")


def box(c, ins, out, h):
    c.rounded_rect(0, 0, 0.7, h, 0.08, color="ink", width=style.CURVE, fill=tint("accent", 0.85))
    c.label((0.35, h / 2), "f", pos="center")
    n = len(ins)
    for j, lab in enumerate(ins):
        y = h * (n - j - 0.5) / n
        if lab is None:
            c.label((-0.45, y), r"\vdots", pos="center")
            continue
        c.arrow((-0.9, y), (0, y), color="ink", width=style.VECTOR)
        c.label((-0.9, y), lab, pos="left", gap=3)
    c.arrow((0.7, h / 2), (1.4, h / 2), color="accent", width=style.CURVE)
    c.label((1.4, h / 2), out, pos="right", gap=3)


@figure("f2-05-model-box", size=(4.7, 2.0), panels=2, share=True, alt=ALT)
def model_box(a, b):
    box(a, [r"X_1:\ x_1,\, u(x_1)", r"X_2:\ x_2,\, u(x_2)", None, r"X_N:\ x_N,\, u(x_N)"], "Y", 1.8)
    a.caption = "the general form"
    box(b, [LABELS[k] for k in NAMES], "g", 1.8)
    b.caption = "the phone pendulum"
