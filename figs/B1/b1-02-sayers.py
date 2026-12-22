"""B1, Chapter 2, fig:jmp-sayers. The peak power of a squat jump from the equation of Sayers and others (1999),
P = 60.7 h + 45.3 m - 2055 (P in watts, h the jump-and-reach height in centimetres, m the body mass in kilograms),
against the body mass for three heights. The equation is a fit to 108 young adults, men and women, college
athletes and students; the shaded band is the body mass of the sample, from the mean of the women less two standard
deviations to the mean of the men plus two standard deviations (64.7 - 2 x 9.8 = 45.1 kg to 78.3 + 2 x 15.4 = 109.1
kg). Outside the band the line is an extrapolation. The point is the example of Section 2: 70 kg and 45 cm."""

from phb.figlib import figure
from phb.figlib import physics as ph

HS = (30, 45, 60)
COLORS = ("series1", "series2", "series3")
BAND = (64.7 - 2 * 9.8, 78.3 + 2 * 15.4)


def sayers(h_cm, m_kg):
    return 60.7 * h_cm + 45.3 * m_kg - 2055


P_EX = sayers(45, 70)
assert abs(P_EX - 3847.5) < 1e-9 and abs(P_EX / 70 - 55.0) < 0.05
assert abs(BAND[0] - 45.1) < 1e-9 and abs(BAND[1] - 109.1) < 1e-9
assert abs(sayers(10, 20) + 542) < 1e-9

ALT = ("A graph of the peak power in kilowatts, from 0 to 8, against the body mass in kilograms, from 20 to 120. "
       "A shaded band covers the masses from 45 to 109 kilograms. Three parallel straight lines rise to the right; "
       "the lowest is labelled 30 centimetres, the middle one 45 centimetres and the top one 60 centimetres. A "
       "point on the middle line at 70 kilograms and 3.85 kilowatts is marked; dotted lines join it to the axes.")


@figure("b1-02-sayers", size=(4.1, 2.3), aspect="auto", alt=ALT)
def sayers_fig(c):
    ph.plot_frame(c, 20, 120, 0, 8, x="m", xunit="kg", y=r"P_\mathrm{peak}", yunit="kW",
                  xticks=[20, 40, 60, 80, 100, 120], yticks=[0, 2, 4, 6, 8])
    c.region([(BAND[0], 0), (BAND[1], 0), (BAND[1], 8), (BAND[0], 8)], color="muted", k=0.85)
    c.text(((BAND[0] + BAND[1]) / 2, 8), "sample", pos="below")
    for h, col in zip(HS, COLORS):
        c.curve([(20, sayers(h, 20) / 1000), (120, sayers(h, 120) / 1000)], color=col)
        c.label((120, sayers(h, 120) / 1000), rf"{h}\ \mathrm{{cm}}", pos="right", color=col)
    ph.particle(c, (70, P_EX / 1000))
    c.segment((70, 0), (70, P_EX / 1000), color="muted", width=0.6, dash="dotted")
    c.segment((20, P_EX / 1000), (70, P_EX / 1000), color="muted", width=0.6, dash="dotted")
