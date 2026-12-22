"""F3, Chapter 9, fig:crv-inclination. The inclination of the field of the Earth (ex:crv-dip-45, ex:crv-field-hanoi).

From data/F3/wmm2025 at 2027.0, by the sums of _f3_09.wmm_field at the ground. (a) The inclination I against the
magnetic latitude: the curve tan I = 2 tan(lambda_m) of eq:crv-inclination (ink), and the inclination of the whole
model at eight cities (accent dots) at their magnetic latitudes from the dipole terms, eq:crv-magnetic-latitude.
Hanoi, London and Sydney are named. (b) The inclination at Hanoi (21.0285 N, 105.8542 E) when the sum of the model
stops at the degree N = 1 to 12 (accent dots joined), with the dipole estimate of ex:crv-field-hanoi on a sphere,
22.86 degrees (dotted), and the whole model, 31.93 degrees (dashed). Asserted: the pole 80.87 N, 72.83 W; lambda_m
= 11.90 at Hanoi; the sums 22.50 at N = 1, 30.83 at N = 3, 32.31 at N = 4, and within 0.02 degree of 31.93 from
N = 9 on.
"""

import math

from _f3_09 import inclination, magnetic_latitude, wmm, wmm_field, wmm_pole

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GC, HC = wmm(2027.0)
B0, PLAT, PLON = wmm_pole(GC, HC)
assert round(PLAT, 2) == 80.87 and round(PLON, 2) == -72.83 and round(B0, 1) == 29704.0
CITIES = {"Hanoi": (21.0285, 105.8542), "Ho Chi Minh City": (10.7769, 106.7009), "London": (51.5072, -0.1276),
          "Singapore": (1.3521, 103.8198), "Sydney": (-33.8688, 151.2093), "Reykjavik": (64.1466, -21.9426),
          "Quito": (-0.1807, -78.4678), "Hue": (16.4637, 107.5909)}
DOTS = {k: (magnetic_latitude(GC, HC, la, lo), inclination(*wmm_field(GC, HC, la, lo))) for k, (la, lo) in
        CITIES.items()}
LM = DOTS["Hanoi"][0]
I_DIP = math.degrees(math.atan(2 * math.tan(math.radians(LM))))
assert round(LM, 2) == 11.90 and round(I_DIP, 2) == 22.86
SUMS = [inclination(*wmm_field(GC, HC, *CITIES["Hanoi"], nmax=n)) for n in range(1, 13)]
I_ALL = SUMS[-1]
assert round(I_ALL, 2) == 31.93 and round(SUMS[0], 2) == 22.50 and round(SUMS[2], 2) == 30.83
assert round(SUMS[3], 2) == 32.31 and all(abs(s - I_ALL) < 0.02 for s in SUMS[8:])
assert round(DOTS["London"][1], 2) == 66.55 and round(DOTS["Sydney"][1], 2) == -64.39

ALT = ("(a) A graph of the inclination of the field, from -90 to 90 degrees, against the magnetic latitude, from -90 "
       "to 90 degrees. A curve rises steeply through zero at the magnetic equator and flattens toward plus and minus "
       "90 degrees at the poles: the dipole rule tan I = 2 tan of the magnetic latitude. Eight dots give the "
       "inclination of the whole World Magnetic Model at eight cities; London and Sydney lie near the curve, and "
       "Hanoi, at a magnetic latitude of 12 degrees, lies about 9 degrees above it. (b) The inclination at Hanoi "
       "against the degree N at which the sum of the model stops, from 1 to 12: it starts at 22.5 degrees, climbs "
       "to 30.8 at N = 3 and 32.3 at N = 4, and settles on the dashed level 31.93 from N = 9 on. A dotted level at "
       "22.86 marks the dipole estimate on a sphere.")


@figure("f3-09-inclination", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def inclination_fig(a, b):
    f = ph.Frame(a, (-90, 90), (-90, 90), box=(0, 0, 2.4, 1.7))
    f.axes("\\lambda_\\mathrm{m}", "I", "^\\circ", "^\\circ", xticks=[-90, -45, 0, 45, 90],
           yticks=[-90, -45, 0, 45, 90], grid=False, xat=-90, yat=-90)
    f.curve(lambda x: math.degrees(math.atan(2 * math.tan(math.radians(x)))), -89.5, 89.5, color="ink",
            width=style.CURVE, n=360)
    for x, y in DOTS.values():
        f.point(x, y, r=1.8, color="accent")
    a.text(f(*DOTS["Hanoi"]), "Hanoi", pos="above left", gap=2)
    a.text(f(*DOTS["London"]), "London", pos="below right", gap=2)
    a.text(f(*DOTS["Sydney"]), "Sydney", pos="below right", gap=2)
    a.caption = "the dipole rule and eight cities"

    f = ph.Frame(b, (0, 13), (20, 34), box=(0, 0, 2.4, 1.7))
    f.axes("N", "I", "", "^\\circ", xticks=[1, 4, 8, 12], yticks=[20, 24, 28, 32], grid=False)
    b.segment(f(0, I_DIP), f(13, I_DIP), color="muted", width=style.CONSTR, dash="dotted")
    b.segment(f(0, I_ALL), f(13, I_ALL), color="ink", width=style.CONSTR, dash="dashed")
    f.curve((list(range(1, 13)), SUMS), color="accent", width=style.CTRL)
    for n, s in enumerate(SUMS, 1):
        f.point(n, s, r=1.6, color="accent")
    b.label(f(13, I_DIP), "22.86", pos="right", gap=2)
    b.label(f(13, I_ALL), "31.93", pos="right", gap=2)
    b.caption = "Hanoi, the sum to the degree N"
