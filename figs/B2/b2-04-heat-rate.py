"""B2, Chapter 4, fig:pwp-heat-rate, Section 5. The heat rate HR = 3600 kJ/(kW h) / eta (eq:pwp-heat-rate) against
the efficiency, with four plants: the subcritical coal unit of NETL, 0.386 against the higher heating value
(refs/netl2019), the OGT5-4000F by itself, 8780 kJ/(kW h), and in a combined cycle, 5900 kJ/(kW h)
(refs/omterra2026ogt5), and Keadby 2 at 64.18 percent (refs/omterra2024keadby)."""

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

MARKS = [(0.386, "coal plant", "left"), (3600 / 8780, "OGT5-4000F", "above right"),
         (3600 / 5900, "combined cycle", "below left"), (0.6418, "Keadby 2", "above right")]
assert round(3600 / 0.386) == 9326 and round(MARKS[1][0], 3) == 0.410 and round(MARKS[2][0], 3) == 0.610
assert round(3600 / 0.6418) == 5609

ALT = ("A falling curve: the heat rate in kilojoules per kilowatt hour, from 4000 to 16000, against the efficiency, "
       "from 0.2 to 0.7. At 0.25 the heat rate is 14400, at 0.4 it is 9000 and at 0.7 about 5100. Four dots lie on "
       "the curve: the coal plant at 0.386 and about 9300, the OGT5-4000F at 0.410 and 8780, a combined cycle at "
       "0.610 and 5900, and Keadby 2 at 0.642 and 5610.")


@figure("b2-04-heat-rate", size=(4.5, 2.6), aspect="auto", alt=ALT)
def heat_rate(c):
    ph.plot_frame(c, 0.2, 0.7, 4000, 16000, x=r"\eta", y=r"\mathrm{HR}", yunit=r"kJ/(kW\,h)",
                  xticks=[0.2, 0.3, 0.4, 0.5, 0.6, 0.7], yticks=[4000, 8000, 12000, 16000], grid=True)
    n = 120
    c.curve([(0.225 + 0.475 * k / n, 3600 / (0.225 + 0.475 * k / n)) for k in range(n + 1)], color="series1",
            width=style.CURVE)
    for eta, name, pos in MARKS:
        c.point((eta, 3600 / eta), r=1.8)
        c.text((eta, 3600 / eta), name, pos=pos)
