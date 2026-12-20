"""M1, Chapter 10, fig:beam-two-supports. A plank (4.0 m, 30 kg) on supports A at 0.50 m and B at 3.00 m from its left
end, and a person of 60 kg at the position x from the left end. (a) The plank, with the person at x = 1.0 m, 3.0 m and
3.5 m. (b) The forces of the supports against x, from the torques about each support:
F_A = [M g (3.00 - 2.00) + m g (3.00 - x)] / 2.50 and F_B = (M + m) g - F_A. F_A reaches zero at x = 3.50 m, where the
plank starts to tip; past that point the model would need F_A < 0, which a support cannot give. The moving version
on the site lets the reader drag the person."""

from _m1_04 import Frame
from _m1_10 import BODY, G, beam, person, pin

from phb.figlib import FULL, figure, style

LP, MP, M = 4.0, 30.0, 60.0
XA, XB = 0.50, 3.00


def fa(x):
    return (MP * G * (XB - LP / 2) + M * G * (XB - x)) / (XB - XA)


def fb(x):
    return (MP + M) * G - fa(x)


X_TIP = XB + MP / M * (XB - LP / 2)   # F_A = 0
assert abs(X_TIP - 3.50) < 1e-12 and abs(fa(X_TIP)) < 1e-9
assert abs(fa(XB) - 117.72) < 0.01 and abs(fb(XB) - 765.18) < 0.01 and abs(fa(0) + fb(0) - 882.9) < 1e-9
S = 0.75     # units of the drawing for each metre

ALT = ("(a) A plank on two supports, A near its left end and B one metre from its right end. A person stands on it "
       "at three places: near A, over B, and half a metre past B, where the plank starts to tip. (b) A graph of the "
       "forces of the supports against the position x of the person, from 0 to 4 metres. F_A falls along a straight "
       "line from about 820 newtons to zero at x = 3.5 metres. F_B rises along a straight line from about 60 newtons "
       "to 883 newtons. The sum of the two is a level dashed line at 883 newtons.")


@figure("m1-10-beam-two-supports", size=(FULL, 2.3), alt=ALT)
def two_supports(c):
    x1 = LP * S
    beam(c, 0.0, x1, 0.0, h=0.07, fill=BODY)
    pin(c, (XA * S, -0.07), size=0.13)
    pin(c, (XB * S, -0.07), size=0.13)
    c.label((XA * S - 0.12, -0.13), "A", pos="left")
    c.label((XB * S + 0.12, -0.13), "B", pos="right")
    for x, col in ((1.0, "muted"), (3.0, "muted"), (X_TIP, "ink")):
        person(c, (x * S, 0.0), h=0.6, color=col)
    c.label((X_TIP * S, 0.66), "x = 3.50\\,\\mathrm{m}", pos="above", size="footnotesize")
    c.segment((0.0, -0.45), (0.0, -0.07), color="muted", width=style.CONSTR, dash="dotted")
    c.arrow((0.0, -0.4), (1.0 * S, -0.4), color="mutedtext", width=style.CTRL)
    c.label((0.5 * S, -0.4), "x", pos="below", color="mutedtext")
    c.text((x1 / 2, -0.95), "(a)", pos="center")
    # (b) the graph
    f = Frame(c, (0, 4.0), (0, 1000), (x1 + 0.9, -0.55, x1 + 3.9, 1.25))
    f.axes(xlabel="x\\,(\\mathrm{m})", ylabel="F\\,(\\mathrm{N})", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 200, 400, 600, 800, 1000], yticklabels=["0", "", "400", "", "800", ""])
    c.curve([f(0, 882.9), f(4.0, 882.9)], color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(0.15, 882.9), "F_A + F_B", pos="above right", size="footnotesize", color="mutedtext")
    c.curve(f.fn(fa, 0, X_TIP, 2), color="series1")
    c.curve(f.fn(fb, 0, X_TIP, 2), color="series2")
    c.label(f(1.0, fa(1.0)), "F_A", pos="above right", color="series1")
    c.label(f(1.4, fb(1.4)), "F_B", pos="below right", color="series2")
    f.point(X_TIP, 0, color="series1", r=2.0)
    c.curve([f(X_TIP, 0), f(X_TIP, 1000)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(X_TIP, 1000), "tips", pos="above", color="mutedtext")
    c.text((x1 + 2.4, -0.95), "(b)", pos="center")
