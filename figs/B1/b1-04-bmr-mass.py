"""B1, Chapter 4, fig:bdy-bmr-mass, Section 2 (metabolic rate). The basal metabolic rate by the formula of Mifflin and
others (eq:bdy-mifflin) against the body mass, for women of 1.65 m and men of 1.80 m, at 20 and at 60 years of age,
converted from kcal/day to watts (1 kcal = 4.184 kJ, 1 day = 86400 s). The dot marks the woman of ex:bdy-bmr:
20 years, 60 kg, 165 cm, 1370 kcal/day = 66.3 W."""

from phb.figlib import figure
from phb.figlib import physics as ph

KCAL_DAY = 4184 / 86400      # watts per kcal/day


def mifflin(m, h_cm, age, s):
    return (10 * m + 6.25 * h_cm - 5 * age + s) * KCAL_DAY


LINES = [  # (height cm, age, s, colour, dash, words)
    (180, 20, 5, "series1", None, "men, 20 y"),
    (180, 60, 5, "series1", "dashed", "men, 60 y"),
    (165, 20, -161, "series2", None, "women, 20 y"),
    (165, 60, -161, "series2", "dashed", "women, 60 y"),
]
assert round(mifflin(60, 165, 20, -161), 1) == 66.4      # 1370.25 kcal/day; the text rounds to 1370 first
assert round(1370 * KCAL_DAY, 1) == 66.3

ALT = ("A graph of the basal metabolic rate in watts, from 40 to 120, against the body mass in kilograms, from 40 to "
       "120. Four straight lines rise with the mass. Two solid lines are for an age of 20 years: men of 1.80 metres "
       "on top and women of 1.65 metres below. Two dashed lines lie below each of them and are for an age of 60 "
       "years. A dot on the line of the women of 20 years marks 66.3 watts at 60 kilograms.")


@figure("b1-04-bmr-mass", size=(4.4, 2.7), aspect="auto", alt=ALT)
def bmr_mass(c):
    ph.plot_frame(c, 40, 120, 40, 120, x="m", xunit="kg", y=r"P_\mathrm{B}", yunit="W",
                  xticks=[40, 60, 80, 100, 120], yticks=[40, 60, 80, 100, 120])
    for h, a, s, col, dash, words in LINES:
        pts = [(m, mifflin(m, h, a, s)) for m in (40, 120)]
        if dash:
            c.curve(pts, color=col, dash=dash)
        else:
            c.curve(pts, color=col)
    c.text((122, mifflin(120, 180, 20, 5)), "men, 20 y", pos="right", color="series1")
    c.text((122, mifflin(120, 180, 60, 5) + 1), "men, 60 y", pos="right", color="series1")
    c.text((122, mifflin(120, 165, 20, -161) - 2), "women, 20 y", pos="right", color="series2")
    c.text((122, mifflin(120, 165, 60, -161)), "women, 60 y", pos="right", color="series2")
    c.point((60, 1370 * KCAL_DAY), r"66.3\ \mathrm{W}", pos="above left", color="series2", r=2.2)
