"""B1, Chapter 4, fig:bdy-oxygen, Section 5 (heart and breath). The metabolic power against the oxygen use,
P_m = e_O2 Vdot_O2 (eq:bdy-oxygen-power), with e_O2 = 20.3 kJ/L (RQ 0.82, a model value for a mixed diet). The band
runs from 19.73 kJ/L (RQ 0.70) to 21.12 kJ/L (RQ 1.00), computed from Weir (1949) without the protein term:
4.184 x (3.941 + 1.106 RQ) kJ/L. Dots: 70 kg at rest, 3.5 mL/(kg min) x 70 kg = 245 mL/min (Herrmann et al. 2024),
82.9 W; at 10.8 MET (Compendium code 01236), 2.646 L/min, 895 W."""

from phb.figlib import figure
from phb.figlib import physics as ph


def e(rq):
    return 4.184 * (3.941 + 1.106 * rq)


assert [round(e(r), 2) for r in (0.70, 0.82, 1.00)] == [19.73, 20.28, 21.12]
E = 20.3e3 / 60          # W for each L/min
REST, HARD = 0.245, 10.8 * 0.245
assert round(E * REST, 1) == 82.9 and round(E * HARD) == 895 and round(HARD, 3) == 2.646

ALT = ("A graph of the metabolic power in watts, from 0 to 1100, against the oxygen use in litres per minute, from "
       "0 to 3. A straight line rises from the origin with a narrow shaded band around it, labelled 20.3 kJ/L. A dot "
       "near the bottom marks rest, 0.245 litres per minute and 82.9 watts; a dot high up marks 10.8 MET, 2.646 "
       "litres per minute and 895 watts.")


@figure("b1-04-oxygen", size=(4.2, 2.5), aspect="auto", alt=ALT)
def oxygen(c):
    ph.plot_frame(c, 0, 3.1, 0, 1150, x=r"\dot V_{\mathrm{O_2}}", xunit="L/min", y=r"P_\mathrm{m}", yunit="W",
                  xticks=[0, 1, 2, 3], yticks=[0, 250, 500, 750, 1000])
    lo, hi = e(0.70) * 1e3 / 60, e(1.00) * 1e3 / 60
    c.region([(0, 0), (3.1, 3.1 * lo), (3.1, 3.1 * hi)], color="accent", k=0.8)
    c.curve([(0, 0), (3.1, 3.1 * E)], color="accent")
    c.label((1.6, 1.6 * E), r"20.3\ \mathrm{kJ/L}", pos="above left", color="accent")
    c.point((REST, E * REST), r"\text{rest, } 82.9\ \mathrm{W}", pos="right", color="accent", r=2.2)
    c.point((HARD, E * HARD), r"\text{10.8 MET, } 895\ \mathrm{W}", pos="below right", color="accent", r=2.2)
