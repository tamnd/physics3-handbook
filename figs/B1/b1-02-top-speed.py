"""B1, Chapter 2, fig:jmp-top-speed. The top speed of the model runner of the text against the mean vertical force
over the contact per weight, v = L_c (2 F/W - 1)/t_sw, for a swing time t_sw = 0.34 s (from the means of Weyand and
others, J Appl Physiol 108 (2010) 950) and contact lengths L_c = 1.0 m and 1.2 m (model values). The two ink dots are
measurements of Weyand and others, J Appl Physiol 89 (2000) 1991: five runners at top speed on a treadmill tilted down
by 6 degrees (9.96 m/s at 2.30 W) and up by 9 degrees (7.10 m/s at 1.76 W). The dot labelled Bolt is the model value at
12.35 m/s with L_c = 1.2 m (example ex:jmp-bolt-force). The dashed lines mark 6.2 and 11.1 m/s, the range of top
speeds of the 33 runners of the 2000 paper. The asserts check the numbers of the text."""

from phb.figlib import figure
from phb.figlib import physics as ph

TSW = 0.34


def speed(f, lc):
    return lc * (2 * f - 1) / TSW


def force(v, lc):
    return (TSW * v / lc + 1) / 2


SLOPES = [(9.96, 2.30), (7.10, 1.76)]
assert abs(speed(2.30, 1.0) - 10.59) < 0.01 and abs(speed(1.76, 1.0) - 7.41) < 0.01
assert abs(speed(2.30, 1.0) / speed(1.76, 1.0) - 1.43) < 0.005 and abs(9.96 / 7.10 - 1.40) < 0.005
BOLT = force(12.35, 1.2)
assert abs(BOLT - 2.25) < 0.005 and abs(force(12.35, 1.0) - 2.60) < 0.005

ALT = ("A graph of the top speed in metres per second, from 4 to 14, against the mean force over the contact divided "
       "by the weight, from 1.4 to 2.8. Two straight rising lines: the lower for a contact length of 1.0 metre, the "
       "upper, steeper, for 1.2 metres. Two dashed level lines mark 6.2 and 11.1 metres per second. Two black dots "
       "lie near the lower line, at 1.76 and 7.1, labelled uphill, and at 2.30 and 10.0, labelled downhill. A dot "
       "on the upper line at 2.25 and 12.35 is labelled Bolt.")


@figure("b1-02-top-speed", size=(4.4, 2.5), aspect="auto", alt=ALT)
def top_speed(c):
    ph.plot_frame(c, 1.4, 2.8, 4, 14, x="\\bar F_\\mathrm{c}/W", y="v", yunit="m/s",
                  xticks=[1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8], yticks=[4, 6, 8, 10, 12, 14])
    for v in (6.2, 11.1):
        c.segment((1.4, v), (2.8, v), color="muted", dash="dashed")
    for lc, col, at in ((1.0, "series1", 2.7), (1.2, "series2", 2.45)):
        x1 = min(2.8, force(14, lc))
        c.curve([(1.4, speed(1.4, lc)), (x1, speed(x1, lc))], color=col)
        c.label((at, speed(at, lc)), rf"L_\mathrm{{c}} = {lc}\ \mathrm{{m}}", pos="below right", color=col)
    for v, f in SLOPES:
        c.point((f, v), color="ink", r=2.4)
    c.text((1.76, 7.10), "uphill", pos="above left")
    c.text((2.30, 9.96), "downhill", pos="below right")
    c.point((BOLT, 12.35), color="series2", r=2.6)
    c.text((BOLT, 12.35), "Bolt", pos="above left")
