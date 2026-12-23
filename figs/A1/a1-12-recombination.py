"""A1, Chapter 12, fig:bbg-recombination. The share of the hydrogen that is ionized against the temperature, from
the Saha equation for a gas in equilibrium (saha in _a1_12.py), with the baryon to photon ratio eta = 6.1e-10 of
Planck 2018 (planck2020: Omega_b h^2 = 0.0224) and all the baryons counted as hydrogen. The temperature falls to the
right, as time goes on, from 6000 to 2400 K; the top axis gives the redshift z = T / T0 - 1 (T0 = 2.7255 K,
fixsen2009). The dashed line marks 3000 K, z near 1100, where the light of the cosmic microwave background was last
scattered (z = 1090 in planck2020).

Saha alone. Saha says how the gas would be ionized if it kept up with the falling temperature. The real gas does not:
the recombination of hydrogen is held back by the photons of the Lyman lines, and the free electrons drop more slowly
(Peebles 1968; the codes RECFAST and HyRec). The full calculation leaves of order a tenth of the electrons free at
z = 1090, where Saha has almost none; that curve is not drawn, because it needs the rate equation of the
three-level atom, not an equilibrium. The text says the share drops near 3000 K: Saha puts the drop a little
earlier, near 3760 K.

Numbers checked below: x = 1/2 at 3760 K (with eta = 6.1e-10; with only the 76 percent of the baryons that are
hydrogen it would be 3740 K); x = 0.004 at 3000 K.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

T_HALF = s.saha_half()
assert abs(T_HALF - 3762) < 5, T_HALF
assert abs(s.saha_half(0.76 * s.ETA) - 3736) < 5
X3000 = float(s.saha(3000.0))
assert abs(X3000 - 0.0041) < 0.0002, X3000
assert float(s.saha(6000.0)) > 0.999 and float(s.saha(2400.0)) < 1e-4
Z3000 = 3000 / s.T0 - 1
assert 1095 < Z3000 < 1105, Z3000

XR, YR = (6000.0, 2400.0), (0.0, 1.0)
ZT = [2000, 1500, 1200, 1000]

ALT = ("A graph of the share of hydrogen atoms that are ionized, from 0 to 1, against the temperature, which falls "
       "from 6000 K at the left to 2400 K at the right; a scale along the top gives the redshift, from 2000 to 1000. "
       "The curve, from the Saha equation, stays near 1 down to about 4500 K, then drops steeply and is near 0 by "
       "3300 K. A dot marks the half-way point at 3760 K. A dashed line at 3000 K, a redshift of about 1100, marks "
       "the time when the light of the cosmic microwave background was set free; there the curve is almost at 0.")


@figure("a1-12-recombination", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def recombination(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 7.0, 3.6))
    f.axes("T", "x", "K", "", xticks=[6000, 5000, 4000, 3000], yticks=[0, 0.5, 1],
           yticklabels=["0", "0.5", "1"])
    for z in ZT:
        t = s.T0 * (1 + z)
        c.tick(f(t, YR[1]), (0, 1))
        c.label(f(t, YR[1]), str(z), pos="above", size="footnotesize", gap=2.6, tick=True)
    c.path([f(XR[0], YR[1]), f(XR[1], YR[1])], color="ink", width=style.AXIS)
    c.label(f(XR[1], YR[1]) + (0.15, 0), "z", pos="right")
    f.curve(lambda t: float(s.saha(t)), XR[0], XR[1], color="series1", n=400)
    c.path([f(3000, YR[0]), f(3000, YR[1])], color="muted", width=style.CTRL, dash="dashed")
    f.point(T_HALF, 0.5, color="series1")
    c.label(f(T_HALF, 0.5) + (0.12, 0.02), r"3760\ \mathrm{K}", pos="right", size="footnotesize")
    c.text(f(5200, 0.86), "Saha equilibrium", pos="below", color="series1", size="footnotesize")
    c.text(f(3000, 0.62) + (0.08, 0), "light set free", pos="right", size="footnotesize")
    c.label(f(3000, 0.48) + (0.08, 0), r"3000\ \mathrm{K}", pos="right", size="footnotesize")
