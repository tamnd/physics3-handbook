"""M1, Chapter 4, fig:spring-scale. A spring scale with a load, and the free-body diagram of the load.

Left: a spring scale with k = 100 N/m hangs from a hook and holds a load of 0.50 kg. The drawing is to scale in
centimetres: the marks of the ruler are 1 cm apart, one for each newton, and the pointer stands 4.9 cm below the zero
mark, at 4.9 N. Right: the free-body diagram of the load: the weight F_g = 4.9 N down and the pull of the spring,
4.9 N up, drawn with equal lengths.
"""

from _m1_04 import BODY, TENSION, WEIGHT, G, block, body_dot, ceiling, force, spring

from phb.figlib import figure, style, tint

K, M = 100.0, 0.50
F = M * G
X = F / K * 100          # the stretch in cm
assert abs(F - 4.905) < 1e-9 and abs(X - 4.905) < 1e-9

TOP = -0.5               # the top of the case
ZERO = -3.0              # the pointer with no load
PTR = ZERO - X
BOT = -11.0              # the bottom of the case

ALT = ("Left: a spring scale hanging from a hook in the ceiling. Inside its case a spring holds a pointer that moves "
       "along a ruler marked from 0 to 7 newtons, one mark for each centimetre. A load of 0.50 kilograms hangs from "
       "the hook at the bottom, and the pointer stands just below the mark of 5 newtons, at 4.9. Right: the free-body "
       "diagram of the load: an arrow up for the pull of the spring and an arrow down of the same length for the "
       "weight.")


@figure("m1-04-spring-scale", size=(3.2, 3.2), panels=2, ratios=(1.5, 0.8), alt=ALT)
def spring_scale(a, b):
    ceiling(a, -1.4, 1.4, 0.6)
    a.segment((0, 0.6), (0, TOP), color="ink", width=style.VECTOR)
    a.rounded_rect(-1.0, BOT, 1.0, TOP, 0.25, fill=tint("ink", 0.95), color="ink", width=style.VECTOR)
    # the ruler: one mark for each newton, 1 cm apart
    for n in range(8):
        y = ZERO - n
        a.segment((0.55, y), (1.0, y), color="ink", width=style.CTRL)
        a.label((1.0, y), f"{n}", pos="right", size="scriptsize")
    a.label((1.0, ZERO + 1.0), "\\mathrm{N}", pos="right", size="scriptsize")
    spring(a, (0, TOP), (0, PTR), coils=9, width=0.6, lead=0.4)
    a.path([(0, PTR), (0.5, PTR)], color=TENSION, width=style.CURVE)
    a.polygon([(0.5, PTR + 0.18), (0.75, PTR), (0.5, PTR - 0.18)], fill=TENSION, color=TENSION,
              width=style.CTRL)
    a.segment((0, PTR), (0, BOT - 1.0), color="ink", width=style.VECTOR)
    a.arc((0, BOT - 1.3), 0.3, 90, 360, color="ink", width=style.VECTOR)
    a.segment((0, BOT - 1.6), (0, BOT - 2.2), color="ink", width=style.VECTOR)
    block(a, (0, BOT - 2.9), 2.4, 1.4, fill=BODY, label="0.50\\,\\mathrm{kg}")

    o = (0, -6.0)
    body_dot(b, o, r=0.15)
    force(b, o, (0, 0.8 * X), "\\mathbf{F}_\\text{spring}", color=TENSION, pos="right")
    force(b, o, (0, -0.8 * X), "\\mathbf{F}_g", color=WEIGHT, pos="right")
