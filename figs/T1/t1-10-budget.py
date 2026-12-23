"""T1, Chapter 10, fig:fre-budget. The heat and the most electrical work of three reactions, for one mole at 298.15 K.

Zinc and manganese dioxide: 269.5 and 272.4 kJ (Robie and Hemingway 1995). Zinc and copper ions: 218.3 and 212.2 kJ.
Hydrogen and oxygen to liquid water: 285.8 and 237.1 kJ (CODATA). The differences are 2.9, 6.1 and 48.7 kJ.
"""

from _t1_10 import SOFT, rect
from _t1_10_cell import HYDROGEN, ZINC_CU, ZINC_MN, gibbs

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Three pairs of bars, from 0 to 300 kilojoules. For zinc and manganese dioxide the heat is 269.5 and the work "
       "272.4, and 2.9 come from the room. For zinc and copper ions the heat is 218.3 and the work 212.2, and 6.1 go "
       "to the room. For hydrogen and oxygen the heat is 285.8 and the work only 237.1, and 48.7 go to the room.")


@figure("t1-10-budget", size=(FULL, 2.9), alt=ALT)
def budget(c):
    f = ph.Frame(c, (0, 3), (0, 350), box=(0, 0, 4.6, 2.2))
    f.axes("", "", "", "", xticks=[], yticks=[0, 100, 200, 300], grid=False, over=0.05)
    c.text(f(0, 350) + (0, 0.05), "energy (kJ)", pos="right", gap=4)
    for k, (name, (h, s), print_h, print_g, print_q) in enumerate((
            ("zinc, manganese dioxide", ZINC_MN, "269.5", "272.4", "+2.9"),
            ("zinc, copper ions", ZINC_CU, "218.3", "212.2", "-6.1"),
            ("hydrogen, oxygen", HYDROGEN, "285.8", "237.1", "-48.7"))):
        g = gibbs(h, s)
        assert [f"{-h:.1f}", f"{-g:.1f}", f"{298.15 * s / 1000:+.1f}"] == [print_h, print_g, print_q]
        for x, e, fill, words in ((k + 0.16, -h, tint("muted", 0.7), print_h), (k + 0.52, -g, SOFT, print_g)):
            (x0, y0), (x1, y1) = f(x, 0), f(x + 0.32, e)
            rect(c, x0, y0, x1, y1, fill, width=style.CTRL)
            c.label(((x0 + x1) / 2, y1), words, pos="above", gap=2, size="footnotesize")
        c.text(f(k + 0.32, 40), "heat", pos="center", size="footnotesize")
        c.text(f(k + 0.68, 40), "work", pos="center", size="footnotesize")
        c.label(f(k + 0.5, 334), print_q, pos="center", size="footnotesize", color="accent")
        c.text(f(k + 0.5, 0), name, pos="below", gap=5, size="footnotesize")
