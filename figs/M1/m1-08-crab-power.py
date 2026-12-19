"""M1, Chapter 8, fig:crab-power. Three powers on a scale of powers of ten: the light of the Sun (3.8e26 W), the light
of the Crab Nebula (1.3e31 W, refs/hester2008.yaml) and the loss of rotational kinetic energy of the Crab pulsar,
-dK/dt = -4 pi^2 I f fdot = 4.3e31 W for I = 1e38 kg m^2 and the last entry of the ephemeris."""

import math

from _m1_08 import CRAB_I, crab

from phb.figlib import WIDE, figure, style, tint

_, F, FD = crab()
P_PULSAR = -4 * math.pi ** 2 * CRAB_I * F[-1] * FD[-1]
P_NEBULA = 1.3e31
P_SUN = 3.828e26
assert abs(P_PULSAR - 4.264e31) < 1e28 and abs(P_NEBULA / P_PULSAR - 0.30) < 0.01
assert 1.0e5 < P_PULSAR / P_SUN < 1.2e5

ALT = ("Three horizontal bars on a scale of powers of ten of the power in watts, from ten to the 26 to ten to the 32. "
       "The light of the Sun ends at 3.8 times ten to the 26 watts. The light of the Crab Nebula ends at 1.3 times "
       "ten to the 31. The loss of the energy of the turn of the Crab pulsar ends at 4.3 times ten to the 31, a "
       "little further: the nebula shines with about 30 percent of it. The pulsar loses about a hundred thousand "
       "times the power of the Sun.")

ROWS = [("Sun", P_SUN, r"3.8\times10^{26}"), ("Crab Nebula", P_NEBULA, r"1.3\times10^{31}"),
        ("Crab pulsar", P_PULSAR, r"4.3\times10^{31}")]


@figure("m1-08-crab-power", size=(WIDE, 1.6), alt=ALT)
def power(c):
    x0, k = 0.0, 0.85                     # the position of 10^26 W and the length of one power of ten
    h, gap = 0.4, 0.25
    for i, (name, p, txt) in enumerate(ROWS):
        y = -i * (h + gap)
        x1 = x0 + k * (math.log10(p) - 26)
        c.polygon([(x0, y), (max(x1, x0 + 0.06), y), (max(x1, x0 + 0.06), y + h), (x0, y + h)],
                  fill=tint("accent", 0.35 if i == 2 else 0.75), color="ink", width=style.CTRL)
        c.text((x0 - 0.1, y + h / 2), name, pos="left")
        c.label((max(x1, x0 + 0.06) + 0.05, y + h / 2), txt + r"\ \mathrm{W}", pos="right", size="footnotesize")
    yb = -3 * (h + gap) + h + 0.05
    c.segment((x0, yb), (x0 + 6 * k, yb), color="ink", width=style.AXIS)
    for n in range(7):
        c.tick((x0 + n * k, yb), (0, 1))
        c.label((x0 + n * k, yb), rf"10^{{{26 + n}}}", pos="below", size="footnotesize", tick=True)
    c.text((x0 + 6 * k + 0.15, yb), "W", pos="right", size="footnotesize")
