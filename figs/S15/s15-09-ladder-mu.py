"""S15, Chapter 9, fig:trq-ladder-mu (eq:trq-ladder, ex:trq-ladder). The least coefficient of static friction
1/(2 tan theta) of a uniform ladder against a smooth wall, against its angle theta to the floor, from 40 to 85
degrees (_s15_09d.MU). A dot marks the ladder of ex:trq-ladder (70 degrees, 0.18), and a dashed upright line marks
the 75 degree rule (75.5 degrees, a foot a quarter of the length out), with a dot where it meets the curve (0.13).
Above the curve the floor holds the ladder; below it the ladder slips.
"""

from _s15_09d import MU, MU_RANGE, RULE_OSHA

from phb.figlib import figure, style
from phb.figlib import physics as ph

Y1 = 0.7
EX = 70.0
assert f"{MU(EX):.2f}" == "0.18" and f"{MU(RULE_OSHA):.2f}" == "0.13" and MU(MU_RANGE[0]) < Y1

ALT = ("A graph of the least coefficient of static friction mu s, from 0 to 0.7, against the angle theta of the "
       "ladder to the floor, from 40 to 85 degrees. The curve starts near 0.6 at 40 degrees and falls ever more "
       "slowly, to 0.29 at 60 degrees and near 0.04 at 85 degrees. It is marked mu s equals 1 over 2 tan theta. A "
       "dot on the curve at 70 degrees is marked 70 degrees, 0.18. A dashed upright line at 75.5 degrees is marked "
       "75 degree rule, with a dot where it meets the curve, at 0.13. The word stays sits above the curve and the "
       "word slips below it.")


@figure("s15-09-ladder-mu", size=(4.0, 2.2), alt=ALT)
def ladder_mu(c):
    f = ph.Frame(c, MU_RANGE, (0.0, Y1), box=(0, 0, 3.4, 1.7))
    f.axes(r"\theta\;(^\circ)", r"\mu_s", xticks=[40, 50, 60, 70, 80], yticks=[0, 0.2, 0.4, 0.6],
           over=(0.15, 0.15))
    f.curve(MU, label=r"\mu_s = 1/(2\tan\theta)", at=0.1, pos="above right")
    c.path([f(RULE_OSHA, 0.0), f(RULE_OSHA, Y1)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(RULE_OSHA, Y1), r"75^\circ\ \text{rule}", pos="above", gap=3)
    f.point(RULE_OSHA, MU(RULE_OSHA), color="ink", r=1.8)
    c.label(f(RULE_OSHA, MU(RULE_OSHA)), "0.13", pos="above right", gap=3)
    f.point(EX, MU(EX), color="ink", r=1.8)
    c.label(f(EX, MU(EX)), r"70^\circ,\ 0.18", pos="below left", gap=3)
    c.text(f(81.0, 0.45), "stays", color="mutedtext")
    c.text(f(48.0, 0.14), "slips", color="mutedtext")
