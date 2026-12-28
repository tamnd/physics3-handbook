"""Q1, Chapter 12, fig:wpk-lab-fits. The fits of the simulated records of lab:wpk-tone-bursts, from a model, not from
a real kit (tbl:wpk-lab-bursts and tbl:wpk-lab-slits). (a) The width Delta f = HIGH - LOW against 1/T, with the
least-squares line through zero, slope 0.887. (b) The distance D3 = RIGHT - LEFT between the third dark places
against 1/a, with the line through zero, slope 7.64 mm^2. The program computes both slopes from the readings.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: the width delta f in hertz, from 0 to 200, against 1 over T in 1 over seconds, from 0 to "
       "220. Six dots lie close to a straight line through the origin, the highest at 200 and 177 hertz. Graph b: the "
       "distance D3 in millimetres, from 0 to 90, against 1 over a in 1 over millimetres, from 0 to 11. Four dots lie "
       "close to a straight line through the origin, the highest at 10 and 75.")

BURSTS = ((5, 912, 1089), (10, 955, 1044), (20, 978, 1023), (50, 991, 1009), (100, 995, 1005), (200, 998, 1002))
SLITS = ((0.10, 113, 188), (0.20, 132, 171), (0.30, 137, 165), (0.40, 141, 161))

XS = [1000 / t for t, _, _ in BURSTS]
YS = [hi - lo for _, lo, hi in BURSTS]
UA = [1 / a for a, _, _ in SLITS]
DS = [r - l for _, l, r in SLITS]


def slope(xs, ys):
    return sum(x * y for x, y in zip(xs, ys, strict=True)) / sum(x * x for x in xs)


S1, S2 = slope(XS, YS), slope(UA, DS)
assert round(S1, 3) == 0.887 and round(S2, 2) == 7.64
assert YS == [177, 89, 45, 18, 10, 4] and DS == [75, 39, 28, 20]

BOX = (0, 0, 2.2, 1.8)


@figure("q1-12-lab-fits", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def lab_fits(a, b):
    g = ph.Frame(a, (0, 220), (0, 200), box=BOX)
    g.axes("1/T", r"\Delta f", r"s^{-1}", "Hz", xticks=(0, 50, 100, 150, 200), yticks=(0, 50, 100, 150, 200),
           grid=False)
    g.curve(lambda x: S1 * x, 0, 220, color="accent", width=style.VECTOR, n=2)
    for x, y in zip(XS, YS, strict=True):
        g.point(x, y, color="ink", r=2.0)
    a.text(g(10, 160), "slope 0.887", pos="right", size="footnotesize", gap=0)
    a.caption = "the tone bursts"
    h = ph.Frame(b, (0, 11), (0, 90), box=BOX)
    h.axes("1/a", "D_3", r"mm^{-1}", "mm", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 30, 60, 90), grid=False)
    h.curve(lambda x: S2 * x, 0, 11, color="accent", width=style.VECTOR, n=2)
    for x, y in zip(UA, DS, strict=True):
        h.point(x, y, color="ink", r=2.0)
    b.text(h(0.4, 75), r"slope $7.64\ \mathrm{mm^2}$", pos="right", size="footnotesize", gap=0)
    b.caption = "the slits"
