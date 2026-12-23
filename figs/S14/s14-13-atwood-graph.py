"""S14, Chapter 13, fig:nla-atwood-graph (03-nla-atwood). The results of der:nla-atwood against m2/m1 from 1 to 10.
(a) a = (m2 - m1) g / (m1 + m2) = g (r - 1)/(r + 1), with the dashed line a = g. (b) F_T = 2 m1 m2 g / (m1 + m2)
for m1 = 0.50 kg, from m1 g = 4.905 N toward the dashed line 2 m1 g = 9.81 N, with the dashed line m1 g. The dot in
each panel is the pair of ex:nla-atwood-bottles, m2/m1 = 1.2: a = 0.892 m/s^2 and F_T = 5.351 N.
"""

from _s14_13a import AT_A, AT_T, G, M1, M2, atwood

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two graphs side by side, each against the ratio m 2 over m 1, from 1 to 10. (a) The acceleration in metres "
       "per second squared, from 0 to 10. A curve starts at zero at the ratio 1, rises steeply, then bends over and "
       "comes closer to a dashed level line marked g, near 9.8. A dot sits on the curve near the start. (b) The "
       "tension in newtons, from 0 to 10. A curve starts at a dashed level line marked m 1 g, near 4.9, rises, then "
       "bends over toward a second dashed line marked 2 m 1 g, near 9.8. A dot sits on the curve near the start.")

R = M2 / M1
XT = [1, 2, 4, 6, 8, 10]
BOX = (0, 0, 1.55, 1.55)


def frame(c, y, unit):
    f = ph.Frame(c, (1, 10), (0, 11), box=BOX)
    f.axes("m_2/m_1", y, "", unit, xticks=XT, yticks=[0, 2, 4, 6, 8, 10], grid=False, over=(0.12, 0.1))
    return f


def level(c, f, y, lab):
    c.path([f(1, y), f(10, y)], color="ink", dash="dashed")
    c.label(f(10, y), lab, pos="right", gap=4)


@figure("s14-13-atwood-graph", size=(5.25, 2.3), panels=2, aspect="auto", alt=ALT)
def graph(a, b):
    f = frame(a, "a", "m/s^2")
    level(a, f, G, "g")
    f.curve(lambda r: atwood(M1, r * M1)[0], color="accent")
    f.point(R, AT_A)

    f = frame(b, "F_T", "N")
    level(b, f, M1 * G, "m_1 g")
    level(b, f, 2 * M1 * G, "2 m_1 g")
    f.curve(lambda r: atwood(M1, r * M1)[1], color="accent")
    f.point(R, AT_T)
