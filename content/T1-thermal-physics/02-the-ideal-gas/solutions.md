---
title: Solutions
---

## Check yourself

::: answer chk:gas-ready
1. The momentum goes from $0.06 \times 20 = \qty{1.2}{kg m/s}$ towards the wall to \qty{1.2}{kg m/s} away from it. The change is \qty{2.4}{kg m/s}, away from the wall.
2. \qty{268.15}{K} and \qty{303.15}{K}.
3. The mean is 2. The mean of the squares is $(1 + 4 + 9)/3 = 4.67$. The square of the mean is 4, so the two are not the same.
4. $200/0.01 = \qty{20000}{Pa}$, which is \qty{20}{kPa}.
5. $\tfrac12 \times 2 \times 3^2 = \qty{9}{J}$.
:::

::: answer chk:gas-laws
1. $150 + 100 = \qty{250}{kPa}$.
2. By Boyle's law $p = 100 \times 60/20 = \qty{300}{kPa}$.
3. By Charles's law $V = 2.0 \times 250.15/300.15 = \qty{1.67}{L}$.
4. Yes. The product is $20 \times 70.69 = 1414$, which is 0.4 % above the mean product 1408.
:::

::: answer chk:gas-ideal-law
1. $2.0 \times 6.022 \times 10^{23} = 1.20 \times 10^{24}$ molecules, with a mass of $2.0 \times 4.00 = \qty{8.0}{g}$.
2. $V = RT/p = 8.314 \times 293.15/101300 = \qty{0.0241}{m^3}$, or \qty{24.1}{L}.
3. By Avogadro's law both hold the same number of molecules. The carbon dioxide has 22 times the mass, the ratio of the molar masses 44.0 and 2.02.
4. $\rho = pM/(RT) = 101300 \times 0.00400/(8.314 \times 293.15) = \qty{0.166}{kg/m^3}$. The air that the balloon pushes aside weighs seven times as much as the helium. So if the skin is light, the push of the air from below is larger than the weight of the balloon.
:::

::: answer chk:gas-kinetic-pressure
1. $2 \times \qty{5.3e-26}{kg} \times \qty{400}{m/s} = \qty{4.2e-23}{kg m/s}$.
2. It halves. The momentum of each hit is the same, but the hits come half as often, since the path between them is twice as long.
3. The mean of $v_x$ is $(300 - 300 + 600)/3 = \qty{200}{m/s}$. The mean of $v_x^2$ is $(9 + 9 + 36) \times 10^4/3 = \qty{1.8e5}{m^2/s^2}$.
4. By $p = \tfrac13 \rho \overline{v^2}$ it doubles.
:::

::: answer chk:gas-kinetic-temperature
1. $\tfrac32 \times \qty{1.381e-23}{J/K} \times \qty{600}{K} = \qty{1.24e-20}{J}$. It is the same for every gas.
2. The temperature grows by the factor 4, so $v_\mathrm{rms}$ grows by the factor 2.
3. $\sqrt{3 \times 8.314 \times 300/0.00400} = \qty{1368}{m/s}$.
4. The lighter molecules are faster by the factor $\sqrt{4} = 2$.
:::

::: answer chk:gas-mixtures
1. The mole fractions are 0.8 and 0.2, so nitrogen has \qty{400}{kPa} and oxygen \qty{100}{kPa}.
2. $0.0093 \times \qty{33.7}{kPa} = \qty{0.31}{kPa}$.
3. Less: $V = Z nRT/p$ is 5 % below the ideal volume.
4. $1.17/2.34 = 0.50$, or 50 %.
:::

## Exercises

::: answer exr:gas-predict-check
(a) and (b) Your own values. (c) \qty{-178}{°C}.
:::

::: solution exr:gas-predict-check
(a) and (b) depend on your answers. Suppose the reading fell along a straight line from \qty{220}{kPa} at \qty{30}{°C} to zero at \qty{0}{°C}. Then it would be \qty{-37}{kPa} at \qty{-5}{°C}, which is impossible for a tyre that stays round. (c) The gauge reads zero when the pressure in the tyre is that of the air, \qty{101.3}{kPa}. At fixed volume $T = \qty{303.15}{K} \times 101.3/321.3 = \qty{95.6}{K}$, which is \qty{-178}{°C}. Air condenses near \qty{80}{K}, so it would still be a gas there.
:::

::: answer exr:gas-warm-syringe
(a) \qty{36.1}{mL}. (b) The volume grows by 20 %, the Celsius temperature by 300 %.
:::

::: solution exr:gas-warm-syringe
(a) At a fixed pressure $V/T$ is fixed, so $V = \qty{30.0}{mL} \times 353.15/293.15 = \qty{36.1}{mL}$. (b) The volume grows by $353.15/293.15 - 1 = 0.20$, or 20 %. But the Celsius temperature grows from 20 to 80, by 300 %. The law follows the kelvin temperature, not the Celsius one.
:::

::: answer exr:gas-syringe-data
(a) $pV$ falls from 6072 to \qty{5704}{kPa mL}, by 6 %. (b) $V_0 = \qty{2.0}{mL}$. (c) $n = \qty{2.56e-3}{mol}$.
:::

::: hint exr:gas-syringe-data
Write Boyle's law for the whole air, $p\,(V + V_0) = C$, and solve it for $1/p$.
:::

::: solution exr:gas-syringe-data
(a) The products are 6072, 6045, 5980, 5886 and \qty{5704}{kPa mL}. They fall as the volume shrinks, by 6 % in all. That is more than the scatter of the sensor, so something is missing.

(b) The whole air has the volume $V + V_0$, so Boyle's law reads $p\,(V + V_0) = C$, and
$$ \frac{1}{p} = \frac{V}{C} + \frac{V_0}{C} . $$
Against $V$ this is a straight line with the slope $1/C$, which meets $1/p = 0$ at $V = -V_0$. A fit of a straight line to the five points of $1/p$ gives $C = \qty{6280}{kPa mL}$ and $V_0 = \qty{2.0}{mL}$. With this $V_0$ the products $p\,(V + V_0)$ are all within 0.2 % of 6280.

(c) $C = pV$ for the whole air is $\qty{6280}{kPa mL} = \qty{6.28}{J}$, so $n = C/(RT) = 6.28/(8.314 \times 295.15) = \qty{2.56e-3}{mol}$.
:::

::: answer exr:gas-cycle
(a) \qty{150}{K} at B and \qty{300}{K} at C. (b) $pV$ is \qty{200}{J} at both ends. (c) \qty{0.080}{mol}.
:::

::: solution exr:gas-cycle
(a) From A to B the pressure is fixed, so $T_B = \qty{300}{K} \times 1.0/2.0 = \qty{150}{K}$. From B to C the volume is fixed, so $T_C = \qty{150}{K} \times 200/100 = \qty{300}{K}$. (b) C and A have the same temperature, \qty{300}{K}, so they lie on one isotherm, the curve $pV = \qty{200}{kPa} \times \qty{1.0}{L} = \qty{200}{J}$. A path along this curve keeps the temperature at \qty{300}{K}. (c) $n = pV/(RT) = 200/(8.314 \times 300) = \qty{0.080}{mol}$.
:::

::: answer exr:gas-room
(a) \qty{60}{kg}. (b) $1.25 \times 10^{27}$.
:::

::: solution exr:gas-room
(a) The volume is \qty{50}{m^3}. By @eq:gas-density the density is \qty{1.204}{kg/m^3}, so the mass is \qty{60}{kg}, about that of a person. (b) $N = pV/(k_\mathrm{B}T) = 101300 \times 50/(1.381 \times 10^{-23} \times 293.15) = 1.25 \times 10^{27}$.
:::

::: answer exr:gas-cylinder
(a) \qty{61.5}{mol}, \qty{1.97}{kg}. (b) \qty{1480}{L}. (c) The oxygen in the cylinder is far from a gas at low pressure.
:::

::: solution exr:gas-cylinder
(a) $n = pV/(RT) = 15 \times 10^{6} \times 0.010/(8.314 \times 293.15) = \qty{61.5}{mol}$, and the mass is $61.5 \times \qty{32.0}{g} = \qty{1.97}{kg}$. (b) At the same temperature $pV$ is the same, so $V = \qty{10}{L} \times 15000/101.3 = \qty{1480}{L}$. (c) At \qty{15}{MPa} the pressure is 150 times that of the air. The molecules fill about 10 % of the volume and pull on one another, so the ideal-gas law is off by some per cent. The answers of @exr:gas-room are for air at the pressure of a room, where the law holds within 0.1 %.
:::

::: answer exr:gas-molar-mass
(a) \qty{4.00}{g/mol}. (b) Helium. (c) The gas is not ideal there.
:::

::: solution exr:gas-molar-mass
(a) $n = pV/(RT) = 101300 \times 5.00 \times 10^{-4}/(8.314 \times 293.15) = \qty{0.0208}{mol}$, so $M = \qty{0.0831}{g}/\qty{0.0208}{mol} = \qty{4.00}{g/mol}$. (b) Helium, with \qty{4.003}{g/mol}. (c) Near the point where a gas condenses, its molecules pull on one another, so the gas is denser than the ideal-gas law gives. The method then gives a molar mass that is too large.
:::

::: answer exr:gas-units
(a) $\mathrm{Pa \cdot m^3} = \mathrm{N \cdot m} = \mathrm{J}$. (b) \qty{2494}{J}. (c) 0.08206.
:::

::: solution exr:gas-units
(a) A pascal is a newton on a square metre, so a pascal times a cubic metre is a newton times a metre, a joule. (b) $pV = RT = 8.314 \times 300 = \qty{2494}{J}$. (c) One litre times one atmosphere is $10^{-3} \times 101325 = \qty{101.325}{J}$, so $R = 8.3145/101.325 = 0.08206$ litres times atmospheres for each mole and each kelvin.
:::

::: answer exr:gas-mean-squares
(a) \qty{480}{m/s}. (b) \qty{522}{m/s}. (c) The second; yes, unless all the speeds are equal.
:::

::: solution exr:gas-mean-squares
(a) $(200 + 400 + 400 + 600 + 800)/5 = \qty{480}{m/s}$. (b) The mean of the squares is $(4 + 16 + 16 + 36 + 64) \times 10^{4}/5 = \qty{2.72e5}{m^2/s^2}$, and its square root is \qty{522}{m/s}. (c) Why is the second larger? The mean of the squares less the square of the mean is the mean of $(v - \bar v)^2$. This is never negative, and it is zero only when all the speeds are equal. So the second is always at least the first.
:::

::: answer exr:gas-hit-count
About $3.6 \times 10^{23}$, 25 % above the exact value.
:::

::: solution exr:gas-hit-count
The component across the wall is $502/\sqrt{3} = \qty{290}{m/s}$. In one second, a molecule that moves towards the wall reaches it if it starts within \qty{290}{m} of it. So the hits on a square metre are $\tfrac12 \times 2.5 \times 10^{25} \times 290 = 3.6 \times 10^{27}$, or $3.6 \times 10^{23}$ on a square centimetre. That is 25 % above $2.9 \times 10^{23}$. Why too high? The estimate gives every molecule the same component across the wall. In a real gas the components spread. The mean of their sizes is then smaller than the square root of the mean of their squares, as in @exr:gas-mean-squares.
:::

::: answer exr:gas-flat-gas
(a) $m v_x^2/L$. (b) $N m \overline{v^2}/(2L^2)$.
:::

::: hint exr:gas-flat-gas
Repeat the steps of @sec:gas-kinetic-pressure with two components of the velocity instead of three.
:::

::: solution exr:gas-flat-gas
(a) At each hit, the atom gives the edge at $x = L$ the momentum $2 m |v_x|$. It comes back once in each time $2L/|v_x|$, so the mean force is $m v_x^2/L$, as in three dimensions. (b) The $N$ atoms give the force $N m \overline{v_x^2}/L$, and on each unit length of the edge $N m \overline{v_x^2}/L^2$. In two dimensions $\overline{v^2} = \overline{v_x^2} + \overline{v_y^2} = 2\,\overline{v_x^2}$, so the pressure in two dimensions is $N m \overline{v^2}/(2L^2)$. The area $L^2$ takes the place of the volume, and the factor $\tfrac12$ takes the place of $\tfrac13$.
:::

::: answer exr:gas-rms-match
About \qty{4760}{K}.
:::

::: solution exr:gas-rms-match
By @eq:gas-rms-speed the speeds are equal when $T/M$ is the same, so $T = \qty{300}{K} \times 32.00/2.016 = \qty{4760}{K}$. Oxygen must be almost 16 times as hot, on the kelvin scale.
:::

::: answer exr:gas-room-energy
(a) \qty{7.6}{MJ}. (b) No.
:::

::: solution exr:gas-room-energy
(a) The energy is $\tfrac32 N k_\mathrm{B} T = \tfrac32 pV = 1.5 \times 101300 \times 50 = \qty{7.6e6}{J}$, about 20 times the kinetic energy of a car of one tonne at \qty{100}{km/h}. (b) The energy is $\tfrac32 pV$, and neither $p$ nor $V$ changes. The warmer air has more energy in each molecule, but fewer molecules, since some left through the gaps. So where did the heat go? It warmed the walls and the furniture, and the air that went out.
:::

::: answer exr:gas-helium-escape
(a) \qty{2.50}{km/s}. (b) 0.22 of the escape speed of the Earth; 1.04 times that of the Moon. (c) The fast atoms leak away.
:::

::: solution exr:gas-helium-escape
(a) $v_\mathrm{rms} = \sqrt{3 \times 8.314 \times 1000/0.004003} = \qty{2496}{m/s}$. (b) $2.50/11.2 = 0.22$ and $2.50/2.4 = 1.04$. At \qty{1000}{K}, about four atoms in ten would be fast enough to leave the Moon at once. (c) The speeds are spread out. A small fraction of the atoms of helium at the top of the atmosphere move faster than \qty{11.2}{km/s}, at 4.5 times $v_\mathrm{rms}$. These escape. Their loss balances the helium that the rocks give off when the air holds a few parts in a million. Hydrogen, at twice the speed, leaks faster still (@sec:gas-kinetic-temperature).
:::

::: answer exr:gas-nitrox
(a) \qty{33}{m}. (b) \qty{56}{m}. (c) Less nitrogen dissolves in the blood.
:::

::: solution exr:gas-nitrox
(a) The oxygen reaches \qty{140}{kPa} when $p = 140/0.32 = \qty{437.5}{kPa}$, at the depth $(437.5 - 101.3)/10.1 = \qty{33}{m}$. (b) For air $p = 140/0.2095 = \qty{668}{kPa}$, at $(668 - 101.3)/10.1 = \qty{56}{m}$. (c) At each depth the partial pressure of nitrogen is lower, by a factor $0.68/0.78$, so less of it dissolves in the blood. The diver can then stay longer at depth before the nitrogen must come out slowly on the way up.
:::

::: answer exr:gas-dew-point
(a) \qty{1.90}{kPa}. (b) About \qty{16.7}{°C}. (c) Yes.
:::

::: solution exr:gas-dew-point
(a) $0.60 \times \qty{3.17}{kPa} = \qty{1.90}{kPa}$. (b) The dew point is where the saturated vapour pressure is \qty{1.90}{kPa}, between 16 and \qty{17}{°C}. A straight line between them gives $16 + (1.90 - 1.82)/(1.94 - 1.82) = \qty{16.7}{°C}$. (c) The air next to the glass cools to near \qty{10}{°C}, below the dew point, so water condenses on the glass.
:::

::: answer exr:gas-co2-volume
(a) \qty{4.542}{L} and \qty{4.393}{L}. (b) 0.967. (c) 3.4 % more.
:::

::: solution exr:gas-co2-volume
(a) $RT/p = 8.314 \times 273.15/(500 \times 10^{3}) = \qty{4.542e-3}{m^3}$, or \qty{4.542}{L}. With $B = \qty{-0.149}{L/mol}$ the volume is \qty{4.393}{L}. (b) $Z = 4.393/4.542 = 0.967$, the same as $1 + Bp/(RT)$. (c) At a fixed volume the amount is $pV/(ZRT)$, so the tank holds $1/0.967 = 1.034$ times the ideal amount, 3.4 % more. The pull between the molecules lets more of them into the same volume.
:::

::: answer exr:gas-lab-two-readings
$V_\mathrm{d} = \qty{31.2}{mL}$, \qty{0.3}{mL} below the fit.
:::

::: solution exr:gas-lab-two-readings
Boyle's law for the trapped air gives $100.80\,(10 + V_\mathrm{d}) = 45.53\,(60 + V_\mathrm{d})$, so
$$ V_\mathrm{d} = \frac{60 \times 45.53 - 10 \times 100.80}{100.80 - 45.53} = \frac{1724}{55.27} = \qty{31.2}{mL} . $$
The fit gave \qty{31.5(2)}{mL}. Two readings carry the errors of two readings of the scale, \qty{0.15}{mL} each, but the fit averages the errors of six.
:::

::: answer exr:gas-lab-bottle
(a) \qty{500}{mL}. (b) About \qty{1.3}{mL}. (c) No.
:::

::: solution exr:gas-lab-bottle
(a) With $V$ the volume of the jar and the tube, $100.80\,(10 + V) = 91.80\,(60 + V)$, so $V = (60 \times 91.80 - 10 \times 100.80)/(100.80 - 91.80) = 4500/9.00 = \qty{500}{mL}$. (b) The difference of the two pressures, \qty{9.00}{kPa}, carries an error of about $\sqrt{2} \times 0.02 = \qty{0.03}{kPa}$, 0.3 %, and so does $V$: about \qty{1.3}{mL}. (c) A syringe of \qty{10}{mL} would change the volume by a sixth as much, so the pressure would fall by only about \qty{1.6}{kPa}. The same error of \qty{0.03}{kPa} would then be 2 % of the difference, and the volume would be known only to about \qty{10}{mL}.
:::

::: answer exr:gas-lab-hand
(a) \qty{0.31}{kPa}. (b) \qty{0.62}{mL}, four times the random error.
:::

::: hint exr:gas-lab-hand
(a) At a fixed volume the pressure is proportional to the kelvin temperature. (b) Use @eq:gas-lab-line to find how fast the pressure changes with $V_\mathrm{s}$ near \qty{60}{mL}.
:::

::: solution exr:gas-lab-hand
(a) At a fixed volume the pressure grows with the kelvin temperature: $\Delta p = 45.53 \times 2/294.15 = \qty{0.31}{kPa}$. (b) Near \qty{60}{mL} the pressure falls by $p/(V_\mathrm{s} + V_\mathrm{d}) = 45.53/91.5 = \qty{0.50}{kPa}$ for each millilitre, so \qty{0.31}{kPa} is the change for \qty{0.62}{mL}. That is four times the random error of a reading, enough to bend the line of @fig:gas-lab-fit visibly. So hold the syringe by the barrel at its ends, and let the air come back to the temperature of the room.
:::
