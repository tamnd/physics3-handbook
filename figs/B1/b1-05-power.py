"""B1, Chapter 5, fig:bik-power, Section 5 (power and braking). The power to ride at a steady speed on a flat road in
still air, P = (C_rr m g + C_D A rho v^2 / 2) v from eq:bik-power, against the speed in km/h, for m = 80 kg,
C_rr = 0.005, C_D A = 0.40 m^2 and rho = 1.2 kg/m^3 (model values). The dashed curves are the rolling part and the
drag part. The dotted lines mark 100 W and the speed 24.3 km/h where the total meets it. The asserts check the
values of the text: 63.0 W at 20 km/h, 171.6 W at 30 km/h, 107.6 W at 25 km/h, 24.3 km/h for 100 W."""

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, CRR, CDA, RHO = 9.81, 80.0, 0.005, 0.40, 1.2


def parts(kmh: float) -> tuple[float, float]:
    v = kmh / 3.6
    return CRR * M * G * v, 0.5 * CDA * RHO * v ** 3


def power(kmh: float) -> float:
    return sum(parts(kmh))


def speed_for(p: float) -> float:
    a, b = 0.0, 60.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if power(m) < p else (a, m)
    return (a + b) / 2


V100 = speed_for(100.0)
assert [round(power(k), 1) for k in (20, 30, 25)] == [63.0, 171.6, 107.6]
assert round(V100, 1) == 24.3 and round(speed_for(200.0), 1) == 31.8

ALT = ("A graph of the power in watts, from 0 to 400, against the speed in kilometres per hour, from 0 to 40. The "
       "solid curve of the total power starts at 0, rises slowly and then faster, and reaches about 370 watts at 40. "
       "A dashed straight line, the rolling part, rises from 0 to about 44 watts at 40. A dashed curve, the drag "
       "part, starts flat and rises to about 330 watts at 40; it crosses the rolling line near 15 kilometres per "
       "hour. A dotted horizontal line at 100 watts meets the total curve at a dot, and a dotted vertical line drops "
       "from the dot to 24.3 kilometres per hour.")


@figure("b1-05-power", size=(3.8, 2.5), aspect="auto", alt=ALT)
def power_plot(c):
    ph.plot_frame(c, 0, 40, 0, 400, x="v", xunit="km/h", y="P", yunit="W",
                  xticks=[0, 10, 20, 30, 40], yticks=[0, 100, 200, 300, 400])
    ks = [k / 10 for k in range(0, 401)]
    c.curve([(k, power(k)) for k in ks], color="series1")
    c.curve([(k, parts(k)[0]) for k in ks], color="series2", dash="dashed")
    c.curve([(k, parts(k)[1]) for k in ks], color="series3", dash="dashed")
    c.path([(0, 100), (V100, 100), (V100, 0)], color="ink", width=0.6, dash="dotted")
    c.point((V100, 100))
    c.label((V100, 48), r"24.3", pos="right")
    c.label((36, power(36)), "total", math=False, pos="left", color="series1")
    c.label((40, parts(40)[0]), "rolling", math=False, pos="above left", color="series2")
    c.label((33, parts(33)[1]), "drag", math=False, pos="below right", color="series3")
