"""S14, Chapter 5, fig:tdm-head-to-tail (moving figure tdm-add-vectors). Adding two vectors head to tail on squared
paper (HT of _s14_05a): A = 3 squares across and 1 up, B = 1 across and 2 up, the sum 4 across and 3 up, 5 squares
long. (a) B drawn from the head of A, and the sum. (b) Both orders, A then B and B then A: a parallelogram with the
sum as its diagonal. Scale: 0.42 in per square.
"""

from _s14_05a import HT_A, HT_B, HT_SUM, disp_arrow, squared_paper

from phb.figlib import figure

S = 0.42
O = (0.0, 0.0)

ALT = ("Two panels on squared paper. (a) An arrow A goes 3 squares to the right and 1 up. From its head an arrow B "
       "goes 1 square to the right and 2 up. A coloured arrow marked A + B goes from the tail of A to the head of B, "
       "4 squares to the right and 3 up. (b) The same A and B drawn from one point, and again each from the head of "
       "the other, so that the four arrows make a parallelogram. The coloured arrow A + B = B + A is its diagonal.")


def p(x, y):
    return (S * x, S * y)


@figure("s14-05-head-to-tail", size=(5.2, 2.3), panels=2, alt=ALT)
def head_to_tail(a, b):
    for c in (a, b):
        squared_paper(c, -0.5 * S, 4.5 * S, -0.5 * S, 3.5 * S, S)
    disp_arrow(a, O, p(*HT_A), label=r"\mathbf{A}", pos="below", mid=True)
    disp_arrow(a, p(*HT_A), p(*HT_SUM), label=r"\mathbf{B}", pos="right", mid=True)
    disp_arrow(a, O, p(*HT_SUM), color="accent")
    a.label(p(1.6, 1.2), r"\mathbf{A} + \mathbf{B}", pos="above left", color="accent", gap=3)
    disp_arrow(b, O, p(*HT_A), label=r"\mathbf{A}", pos="below", mid=True)
    disp_arrow(b, p(*HT_A), p(*HT_SUM), label=r"\mathbf{B}", pos="right", mid=True)
    disp_arrow(b, O, p(*HT_B), label=r"\mathbf{B}", pos="left", mid=True)
    disp_arrow(b, p(*HT_B), p(*HT_SUM), label=r"\mathbf{A}", pos="above", mid=True)
    disp_arrow(b, O, p(*HT_SUM), color="accent")
    b.label(p(*HT_SUM), r"\mathbf{A} + \mathbf{B} = \mathbf{B} + \mathbf{A}", pos="right", color="accent", gap=5)
