"""M1, Chapter 4, fig:exr-rope-over-bar. A rope over a fixed round bar that does not turn holds a bucket of sand of
20 kg; a hand pulls down on the free end. The rope touches the bar over half a turn (from the left side over the top to
the right side), with mu_s = mu_k = 0.25.
"""

from _m1_04 import BODY, PUSH, TENSION, force

from phb.figlib import HALF, figure, style, tint

R = 0.35
CX, CY = 0.0, 2.6

ALT = ("A fixed round bar that does not turn, seen end on. A rope goes over the top of the bar and touches it "
       "over half a turn. From the left side of the bar the rope hangs down to a bucket of 20 kilograms. From the right "
       "side the rope hangs down to its free end, where an arrow F pulls down. A note gives mu equal to 0.25.")


@figure("m1-04-exr-rope-over-bar", size=(HALF, 2.6), alt=ALT)
def rope_bar(c):
    c.circle((CX, CY), R, fill=tint("ink", 0.75), color="ink", width=style.VECTOR)
    # hatch strokes across the end of the bar: it is fixed and does not turn
    r2 = 0.5 ** 0.5
    for k in (-0.2, 0.0, 0.2):
        h = 0.85 * (R * R - k * k) ** 0.5
        m = (CX - k * r2, CY + k * r2)
        c.segment((m[0] - h * r2, m[1] - h * r2), (m[0] + h * r2, m[1] + h * r2), color="muted", width=style.CONSTR)
    c.text((CX + R + 0.15, CY + 0.25), "fixed bar", pos="right", size="footnotesize")
    c.arc((CX, CY), R + 0.03, 0, 180, color=TENSION, width=style.VECTOR)
    c.segment((CX - R - 0.03, CY), (CX - R - 0.03, 1.15), color=TENSION, width=style.VECTOR)
    c.segment((CX + R + 0.03, CY), (CX + R + 0.03, 1.4), color=TENSION, width=style.VECTOR)
    force(c, (CX + R + 0.03, 1.4), (0, -0.8), "\\mathbf{F}", color=PUSH, pos="right")
    # the bucket: a trapezoid with a handle
    xb = CX - R - 0.03
    c.arc((xb, 0.85), 0.3, 0, 180, color="ink", width=style.CTRL)
    c.polygon([(xb - 0.38, 0.85), (xb + 0.38, 0.85), (xb + 0.3, 0.2), (xb - 0.3, 0.2)], fill=BODY, color="ink",
              width=style.VECTOR)
    c.label((xb, 0.5), "20\\,\\mathrm{kg}", pos="center", size="footnotesize")
    c.label((CX, CY + R + 0.1), "\\mu = 0.25", pos="above", size="footnotesize")
