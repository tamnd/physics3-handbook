"""E4, Chapter 2, fig:mpl-water. A point-charge model of the water molecule.

Lengths in pm, to scale. O at the origin with -2 delta, H at b (+-sin 52.25 deg, cos 52.25 deg) with +delta each,
b = 95.8 pm and the angle HOH 104.5 deg [hoy1979]. Each bond carries the dipole delta b from O toward its H (ink
arrows along the bonds); their sum, by the parallelogram (dashed), is p = 2 delta b cos(52.25 deg) along the line that
halves the angle, from O toward the middle of the two H (accent), drawn 2 b cos(52.25 deg) = 117.3 pm long. With
the measured p = 1.855 D = 6.19e-30 C m this needs delta = 0.329 e (ex:mpl-water). Asserted: both numbers.
"""

import math

from phb.figlib import WIDE, figure, style, tint

E = 1.602176634e-19
DEBYE = 3.33564e-30
B = 95.8
HALF = math.radians(104.5 / 2)
H1 = (B * math.sin(HALF), B * math.cos(HALF))
H2 = (-H1[0], H1[1])
PTIP = (0.0, 2 * B * math.cos(HALF))
p_meas = 1.855 * DEBYE
delta = p_meas / (2 * B * 1e-12 * math.cos(HALF)) / E
assert abs(p_meas - 6.19e-30) < 0.005e-30 and abs(delta - 0.329) < 0.0005
assert abs(PTIP[1] - 117.3) < 0.05

ALT = ("A water molecule drawn to scale: a large oxygen atom marked minus 2 delta at the bottom and two small "
       "hydrogen atoms marked plus delta above it to the left and right, with bonds of 95.8 picometres at an angle "
       "of 104.5 degrees. An ink arrow runs along each bond from the oxygen to the hydrogen; dashed lines complete "
       "the parallelogram, and an accent arrow p runs straight up from the oxygen along the line that halves the "
       "angle, past the middle of the two hydrogen atoms.")


@figure("e4-02-water", size=(WIDE, 2.2), alt=ALT)
def water(c):
    c.view(-140, 140, -70, 140)
    for h in (H1, H2):
        c.segment((0, 0), h, color="light", width=6.0)
    c.circle((0, 0), 30, color="ink", width=style.VECTOR, fill=tint("ink", 0.75))
    for h in (H1, H2):
        c.circle(h, 17, color="ink", width=style.VECTOR, fill=tint("ink", 0.92))
    for h in (H1, H2):
        c.arrow((0, 0), h, color="ink", width=style.VECTOR)
        c.segment(h, PTIP, color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, 0), PTIP, color="accent", width=style.CURVE)
    c.label(PTIP, "\\mathbf{p}", pos="above", color="accent")
    c.label((0, -30), "-2\\delta", pos="below")
    c.label((H1[0] + 17, H1[1]), "+\\delta", pos="right")
    c.label((H2[0] - 17, H2[1]), "+\\delta", pos="left")
    c.label((H1[0] * 0.55, H1[1] * 0.55), "\\delta\\mathbf{b}", pos="below right", size="footnotesize")
    c.text((H2[0] * 0.55, H2[1] * 0.55), "95.8 pm", pos="below left", size="footnotesize")
    c.angle((0, 0), H1, H2, r=34)
    c.label((3, 50), "104.5°", pos="above right", size="footnotesize", halo=True)
