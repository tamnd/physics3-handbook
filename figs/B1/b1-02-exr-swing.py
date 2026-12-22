"""B1, Chapter 2, fig:jmp-exr-swing, for exr:jmp-swing-shorter. The top speed of the model runner of mod:jmp-runner,
v = (L_c/t_sw)(2 F_c/W - 1), against the mean force per weight, with L_c = 1.0 m, for the swing times 0.34 s and
0.32 s. The dots are the runner of the exercise at F_c/W = 2.3. The asserts check the two speeds and the force that
the solution prints."""

from phb.figlib import figure
from phb.figlib import physics as ph

LC, FW = 1.0, 2.3


def speed(f, tsw):
    return LC / tsw * (2 * f - 1)


V34, V32 = speed(FW, 0.34), speed(FW, 0.32)
F_NEED = (V32 * 0.34 / LC + 1) / 2
assert abs(V34 - 10.59) < 5e-3 and abs(V32 - 11.25) < 5e-3 and abs(F_NEED - 2.41) < 5e-3

ALT = ("A graph of the top speed v in metres per second, from 6 to 13, against the mean force per weight, from 1.8 "
       "to 2.6. Two straight lines rise to the right; the line for a swing time of 0.32 seconds lies above the line "
       "for 0.34 seconds. A dot on each line marks a force per weight of 2.3: near 10.6 metres per second on the "
       "lower line and 11.25 on the upper one.")


@figure("b1-02-exr-swing", size=(3.8, 2.2), aspect="auto", alt=ALT)
def swing(c):
    ph.plot_frame(c, 1.8, 2.6, 6, 13, x="\\bar F_\\mathrm{c}/W", y="v", yunit="m/s",
                  xticks=[1.8, 2.0, 2.2, 2.4, 2.6], yticks=[6, 8, 10, 12])
    for tsw, col, v0, pos in ((0.34, "series1", V34, "below right"), (0.32, "series2", V32, "above left")):
        x1 = min(2.6, (13 * tsw / LC + 1) / 2)
        c.curve([(1.8, speed(1.8, tsw)), (x1, speed(x1, tsw))], color=col)
        c.point((FW, v0), color=col, r=2.4)
        c.label((2.0, speed(2.0, tsw)), rf"t_\mathrm{{sw}} = {tsw:.2f}\ \mathrm{{s}}", pos=pos, color=col)
