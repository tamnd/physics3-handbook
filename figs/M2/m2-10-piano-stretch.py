"""M2, Chapter 10, fig:dsp-piano-stretch. The octave C4 to C5. The partials 2, 4, 6, 8 of C4 (B = 3.5e-4) and the
partials 1, 2, 3, 4 of C5 (B = 9.8e-4, Young's rule), in cents above the pure frequencies 2 m f_1 of C4. (a) C5 tuned to
the pure ratio 2: its first partial is 0.9 cent below the second partial of C4, and the two beat. (b) C5 raised by
0.9 cent: the first pair agrees and the octave sounds clean."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import B_C4, B_young, cents, ratio

B5 = B_young(12)
LOW = [cents(ratio(2 * m, B_C4)) for m in range(1, 5)]
HIGH = [cents(ratio(m, B5)) for m in range(1, 5)]
SHIFT = LOW[0]
assert f"{SHIFT:.1f}" == "0.9" and f"{B5:.1e}" == "9.8e-04"
assert [round(x, 1) for x in LOW] == [0.9, 4.5, 10.4, 18.7] and [round(x, 1) for x in HIGH] == [0.0, 2.5, 6.8, 12.6]

ALT = ("Two small plots of the partials of the notes C4 and C5, in cents above the exact multiples of the fundamental "
       "of C4. The partials 2, 4, 6 and 8 of C4 are 0.9, 4.5, 10.4 and 18.7 cents sharp. Left: C5 tuned to exactly "
       "twice the frequency of C4; its first partial is 0.9 cents below the second partial of C4. Right: C5 raised by "
       "0.9 cents; its first partial now meets the second partial of C4.")


def panel(c, shift, cap):
    f = ph.Frame(c, (0.5, 4.5), (-1, 20), box=(0, 0, 3.4, 2.6))
    f.axes("m", "\\text{cents}", xticks=(1, 2, 3, 4), yticks=(0, 5, 10, 15, 20), over=0.25)
    for m in range(1, 5):
        f.point(m, LOW[m - 1], color="accent", r=2.2)
        f.point(m, HIGH[m - 1] + shift, color="ink", hollow=True, r=2.2)
    c.label(f(3.0, LOW[2]), "\\text{C4, partial } 2m", pos="left", color="accent", gap=6)
    c.label(f(3.0, HIGH[2] + shift), "\\text{C5, partial } m", pos="below right", gap=5)
    c.caption = cap


@figure("m2-10-piano-stretch", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def stretch(a, b):
    panel(a, 0.0, "C5 tuned to exactly twice C4")
    panel(b, SHIFT, "C5 raised by 0.9 cent")
