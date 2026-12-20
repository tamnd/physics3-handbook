"""M2, Chapter 10, fig:dsp-stiff-partials. (a) f_n/(n f_1) = sqrt((1 + B n^2)/(1 + B)) of a stiff string against n, for
B = 0 (the ideal string), 2e-4, 7.2e-4 (the A4 string of Example ex:dsp-piano-inharmonicity) and 2.2e-3 (A5).
(b) The partials n = 1 to 12 on a frequency axis in units of f_1, for B = 0 and for B = 2.2e-3."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import B_A4, B_STULOV, ratio

B_A5 = B_STULOV["A5"]
assert f"{B_A5:.1e}" == "2.2e-03" and f"{B_A4:.1e}" == "7.2e-04"

ALT = ("Left: the frequency of each partial divided by n times the fundamental, against the partial number n from 1 "
       "to 16. For an ideal string all points lie on the flat line at 1. For stiff strings the curves rise: slowly "
       "for B equal to 0.0002, faster for 0.00072 and fastest for 0.0022, where the 16th partial is about 25 percent "
       "sharp. Right: the first twelve partials as lines on a frequency axis. The lines of the ideal string are "
       "evenly spaced at whole multiples of the fundamental. The lines of the stiff string with B equal to 0.0022 "
       "move more and more to the right.")

CASES = ((2e-4, "2\\times 10^{-4}", "mutedtext", "dotted"), (B_A4, "7.2\\times 10^{-4}", "ink", "dashed"),
         (B_A5, "2.2\\times 10^{-3}", "accent", "solid"))


@figure("m2-10-stiff-partials", size=(FULL, 3.0), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def partials(a, b):
    f = ph.Frame(a, (0, 16), (0.96, 1.30), box=(0, 0, 3.8, 3.3))
    f.axes("n", "f_n/(n f_1)", xticks=(1, 4, 8, 12, 16), yticks=(1.0, 1.1, 1.2, 1.3), over=0.25)
    f.curve(lambda n: 1.0, 1, 16, color="ink", width=style.VECTOR)
    a.label(f(16, 1.0), "B = 0", pos="below left", gap=3)
    for B, lab, col, dash in CASES:
        f.curve(lambda n, B=B: ratio(n, B), 1, 16, color=col, width=style.CURVE if col == "accent" else style.VECTOR,
                dash=dash)
        for n in range(1, 17):
            if col == "accent":
                f.point(n, ratio(n, B), color=col, r=1.3)
    a.label(f(16, ratio(16, B_A5)), CASES[2][1], pos="left", color="accent", gap=5)
    a.label(f(16, ratio(16, B_A4)), CASES[1][1], pos="above left", gap=3)
    a.label(f(16, ratio(16, 2e-4)), CASES[0][1], pos="above left", color="mutedtext", gap=2)
    a.caption = "each partial over the ideal partial"
    assert abs(ratio(16, B_A5) - 1.25) < 0.01
    g = ph.Frame(b, (0, 13.5), (0, 2.0), box=(0, 0, 3.6, 2.2))
    g.axes("f/f_1", "", xticks=(1, 4, 8, 12), yticks=(), over=0.25)
    for n in range(1, 13):
        b.path([g(n, 1.15), g(n, 1.85)], color="ink", width=style.VECTOR)
        b.path([g(n * ratio(n, B_A5), 0.15), g(n * ratio(n, B_A5), 0.85)], color="accent", width=style.CURVE)
    b.label(g(0.2, 1.5), "B = 0", pos="left", gap=2)
    b.label(g(0.2, 0.5), "B = 2.2\\times 10^{-3}", pos="left", color="accent", gap=2)
    b.caption = "partials on a frequency axis"
