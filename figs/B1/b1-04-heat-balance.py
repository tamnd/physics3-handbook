"""B1, Chapter 4, fig:bdy-heat-balance, Section 4 (keeping warm). The four heat flows of eq:bdy-heat-balance for a
model person at rest: naked, standing in still air, A = 1.85 m^2 (Du Bois, 70 kg, 175 cm), skin at 33 °C, walls at
the temperature of the air, P_m = 81.3 W (1 MET, eq:bdy-met), h_c = 3.4 W/(m^2 K) (still air, standing, de Dear
1997), h_r = 4.5 W/(m^2 K) (de Dear 1997), insensible evaporation 0.24 P_m (Gagge 1941). Four weathers: (a) 20 °C,
(b) 29 °C, (c) dry 37 °C (evaporation takes all), (d) humid 37 °C (no evaporation, the body stores the heat).
Losses are above zero, gains below. A model; interactive=bdy-heat-balance lets the reader move the air temperature
and the humidity."""

from phb.figlib import figure
from phb.figlib import physics as ph

A, PM, HC, HR, TS = 1.85, 81.3, 3.4, 4.5, 33.0
EV = 0.24 * PM


def flows(ta, humid=False):
    conv, rad = HC * A * (TS - ta), HR * A * (TS - ta)
    if ta < 30:
        evap = EV
    else:
        evap = 0.0 if humid else PM - conv - rad
    return [conv, rad, evap, PM - conv - rad - evap]


CASES = [(r"\text{(a) 20 °C}", flows(20)), (r"\text{(b) 29 °C}", flows(29)),
         (r"\text{(c) 37 °C, dry}", flows(37)), (r"\text{(d) 37 °C, humid}", flows(37, True))]
R = [[round(v, 1) + 0.0 for v in f] for _, f in CASES]
assert R[0] == [81.8, 108.2, 19.5, -128.2]
assert R[1] == [25.2, 33.3, 19.5, 3.3]
assert R[2] == [-25.2, -33.3, 139.8, 0.0]
assert R[3] == [-25.2, -33.3, 0.0, 139.8]
NAMES = [r"P_\mathrm{conv}", r"P_\mathrm{rad}", r"P_\mathrm{evap}", r"P_\mathrm{store}"]
COL = ["series1", "series2", "series3", "series4"]

ALT = ("A bar chart of heat flows in watts, from minus 150 to 150, for four kinds of weather, with four bars each: "
       "convection, radiation, evaporation and storage. (a) Air at 20 °C: 81.8, 108.2, 19.5 and minus 128.2 watts. "
       "(b) Air at 29 °C: 25.2, 33.3, 19.5 and 3.3 watts. (c) Dry air at 37 °C: minus 25.2, minus 33.3, 139.8 and 0 "
       "watts. (d) Humid air at 37 °C: minus 25.2, minus 33.3, 0 and 139.8 watts. A legend names the four colours.")


@figure("b1-04-heat-balance", size=(5.2, 2.7), aspect="auto", alt=ALT)
def heat_balance(c):
    ph.plot_frame(c, 0, 4, -150, 160, x="", y="P", yunit="W", xticks=[0.5, 1.5, 2.5, 3.5],
                  xticklabels=[n for n, _ in CASES], yticks=[-150, -100, -50, 0, 50, 100, 150])
    c.segment((0, 0), (4, 0), color="ink", width=0.6)
    w = 0.17
    for k, (_, f) in enumerate(CASES):
        for j, v in enumerate(f):
            x = k + 0.5 + (j - 1.5) * 0.19
            if abs(v) > 0.05:
                c.region([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, v), (x - w / 2, v)], color=COL[j], k=0.35,
                         edge=COL[j], width=0.5)
    for j, (name, col) in enumerate(zip(NAMES, COL)):
        y = 145 - 24 * j
        c.region([(1.12, y - 7), (1.22, y - 7), (1.22, y + 7), (1.12, y + 7)], color=col, k=0.35, edge=col,
                 width=0.5)
        c.label((1.24, y), name, pos="right")
