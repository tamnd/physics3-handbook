---
title: Solutions
---

## Check yourself

::: answer chk:cap-ready
1. $E = \sigma/\varepsilon_0 = \qty{2.0e-6}{C/m^2}/\const[3]{epsilon_0} = \qty{2.3e5}{V/m}$, from the positive plate toward the negative one.
2. $\Delta V = Ed = \qty{5.0e3}{V/m} \times \qty{2.0e-3}{m} = \qty{10}{V}$.
3. $\int_0^Q (q/C)\,\mathrm{d}q = Q^2/(2C)$.
4. The torque is largest when the dipole is at right angles to the field: $\tau = pE = \qty{6.2e-30}{C m} \times \qty{2.0e5}{N/C} = \qty{1.2e-24}{N m}$.
:::

::: answer chk:cap-conductors
1. $\sigma = Q/(4\pi R^2) = \qty{10e-9}{C}/(4\pi \times \qty{0.050}{m}^2) = \qty{3.2e-7}{C/m^2}$, and $E = \sigma/\varepsilon_0 = \qty{3.6e4}{V/m}$, out from the surface.
2. A part of the field along the surface would push the free charges along the surface. In equilibrium they do not move, so that part is zero.
3. $E_1/E_2 = R_2/R_1 = 3$. The field at the small sphere is three times larger.
4. At a corner, where the surface is sharpest. The density is smallest at the middle of a face.
:::

::: answer chk:cap-images
1. $F = kq^2/(2a)^2 = \qty{8.99e9}{N m^2/C^2} \times (\qty{5.0e-9}{C})^2/(\qty{0.040}{m})^2 = \qty{1.4e-4}{N}$, toward the plane.
2. $\sigma = -q/(2\pi a^2) = -\qty{5.0e-9}{C}/(2\pi \times (\qty{0.020}{m})^2) = \qty{-2.0e-6}{C/m^2}$.
3. Within $r = a$ the part is $1 - 1/\sqrt2 = 0.29$, from @eq:cap-induced.
4. $+q$.
:::

::: answer chk:cap-capacitance
1. $C = Q/V = \qty{6.0}{µC}/\qty{12}{V} = \qty{0.50}{µF}$.
2. $C = \varepsilon_0 A/d = \const[3]{epsilon_0} \times \qty{0.20}{m^2}/\qty{0.50e-3}{m} = \qty{3.5}{nF}$.
3. $C$ grows by a factor of 4.
4. $R = kC = \qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-12}{F} = \qty{9.0}{mm}$.
:::

::: answer chk:cap-combinations
1. In parallel \qty{9.0}{µF}; in series $1/(1/3.0 + 1/6.0)\ \mu\mathrm{F} = \qty{2.0}{µF}$.
2. $C/3$.
3. $C_\text{eq} = \qty{0.67}{µF}$ and $Q = C_\text{eq}V = \qty{6.0}{µC}$. The smaller capacitor has the larger voltage: $V_1 = Q/C_1 = \qty{6.0}{V}$, and \qty{3.0}{V} on the other one.
4. The plate of one capacitor and the plate of the other that the wire between them joins make one isolated conductor. It starts with no charge, and no charge can reach it. So when one of its plates has $-Q$, the other has $+Q$.
:::

::: answer chk:cap-energy
1. $U = \tfrac12 CV^2 = \tfrac12 \times \qty{10e-6}{F} \times (\qty{12}{V})^2 = \qty{0.72}{mJ}$. The battery gave $QV = \qty{1.44}{mJ}$, twice as much.
2. By a factor of 4.
3. $Q$ stays the same, $C$ halves, so $V$ doubles. $E = Q/(\varepsilon_0 A)$ stays the same. $U = Q^2/(2C)$ doubles.
4. $E = \qty{100}{V}/\qty{1.0e-3}{m} = \qty{100}{kV/m}$, so $u_E = \tfrac12 \times \const[3]{epsilon_0} \times (\qty{100}{kV/m})^2 = \qty{0.044}{J/m^3}$.
:::

::: answer chk:cap-dielectrics
1. $C = \kappa C_0 = 20.7 \times \qty{100}{pF} = \qty{2.07}{nF}$.
2. $P = \varepsilon_0\chi_e E = \const[3]{epsilon_0} \times 4.0 \times \qty{2.0e4}{V/m} = \qty{7.1e-7}{C/m^2}$, and $D = \kappa\varepsilon_0 E = 5.0 \times \const[3]{epsilon_0} \times \qty{2.0e4}{V/m} = \qty{8.9e-7}{C/m^2}$.
3. Water molecules are polar. A field turns them against the thermal motion, which grows with the temperature, so fewer line up. Benzene molecules are non-polar: the field only stretches them, and the stretch does not depend on the temperature.
4. By @eq:cap-layers, $C = \varepsilon_0 A/(d/2 + d/8) = 1.6\,C_0$.
:::

::: answer chk:cap-epsilon0-lab
1. The meter, the leads and the edges are in parallel with the plates, and their capacitance hardly changes with the gap. So they add the same amount to each reading.
2. $d = \qty{2.5}{mm}$ and $A/d = \qty{16.0}{m}$, so $C = \qty{8.88}{pF/m} \times \qty{16.0}{m} + \qty{20}{pF} = \qty{162}{pF}$.
3. Her $t$ is 4 % smaller, so each $A/d$ is 4 % larger and her slope 4 % smaller: $\varepsilon_0 = \qty{8.52e-12}{F/m}$. Her $\kappa$ does not change, because $t$ cancels in it.
:::

## Problems

::: answer exr:cap-van-de-graaff
$V = \qty{4.5e5}{V}$ and $Q = \qty{7.5}{µC}$.
:::

::: solution exr:cap-van-de-graaff
At the surface of a sphere $E = V/R$ (@eq:cap-two-spheres). Set $E$ equal to the breakdown field: $V = ER = \qty{3.0e6}{V/m} \times \qty{0.15}{m} = \qty{4.5e5}{V}$. Then $Q = RV/k = \qty{0.15}{m} \times \qty{4.5e5}{V}/\qty{8.99e9}{N m^2/C^2} = \qty{7.5e-6}{C}$. The largest charge on each square metre, $Q/(4\pi R^2) = \varepsilon_0 E$, does not depend on $R$. So the largest potential is in proportion to $R$, and the largest charge to $R^2$.
:::

::: answer exr:cap-two-spheres
(a) $Q_1 = \qty{10}{nC}$, $Q_2 = \qty{40}{nC}$, $V = \qty{9.0}{kV}$. (b) $E_1 = \qty{9.0e5}{V/m}$, $E_2 = \qty{2.2e5}{V/m}$. Neither is above the breakdown field.
:::

::: solution exr:cap-two-spheres
(a) The wire makes the potentials equal: $kQ_1/R_1 = kQ_2/R_2$, so $Q_2/Q_1 = R_2/R_1 = 4$. With $Q_1 + Q_2 = \qty{50}{nC}$, $Q_1 = \qty{10}{nC}$ and $Q_2 = \qty{40}{nC}$. Then $V = kQ_1/R_1 = \qty{8.99e9}{N m^2/C^2} \times \qty{10e-9}{C}/\qty{0.010}{m} = \qty{9.0e3}{V}$.

(b) $E_i = V/R_i$ (@eq:cap-two-spheres): $E_1 = \qty{9.0e3}{V}/\qty{0.010}{m} = \qty{9.0e5}{V/m}$ and $E_2 = \qty{2.2e5}{V/m}$. The small sphere has a quarter of the charge but four times the field. Both fields are below \qty{3.0e6}{V/m}, so the air does not break down.
:::

::: answer exr:cap-image-ball
(a) $a = \qty{1.4}{cm}$. (b) No, the equilibrium is not stable.
:::

::: solution exr:cap-image-ball
(a) The plate pulls on the ball as the image $-q$ at the distance $2a$ does (@eq:cap-image-force): $kq^2/(4a^2) = mg$. So
$$ a = q\sqrt{\frac{k}{4mg}} = \qty{20e-9}{C} \times \sqrt{\frac{\qty{8.99e9}{N m^2/C^2}}{4 \times \qty{5.0e-4}{kg} \times \const{g}}} = \qty{1.4e-2}{m} . $$
(b) If the ball moves up a little, $a$ gets smaller and the pull gets larger than the weight, so the ball moves up more. If it moves down, the weight is larger than the pull, and the ball falls. So the equilibrium is not stable.
:::

::: answer exr:cap-corner
(b) $F = (2\sqrt2 - 1)\,kq^2/(8a^2) = 0.23\,kq^2/a^2$, toward the corner.
:::

::: hint exr:cap-corner
Put the corner at the origin, with the plates on the positive $x$ and $y$ axes and $q$ at $(a, a)$. (a) On the plate $x = 0$, the point $(0, y)$ is at the same distance from $q$ at $(a, a)$ as from $-q$ at $(-a, a)$. It is also at the same distance from $-q$ at $(a, -a)$ as from $+q$ at $(-a, -a)$. So the four potentials cancel in pairs. Do the same for the plate $y = 0$. (b) The two images $-q$ are at the distance $2a$. Each pulls with $kq^2/(4a^2)$, one along $-x$ and one along $-y$. The image $+q$ is at $2\sqrt2\,a$. It pushes with $kq^2/(8a^2)$ along $(1, 1)/\sqrt2$. Add the parts along $x$; the parts along $y$ are the same.
:::

::: answer exr:cap-concentric
(a) $E = kQ/r^2$ between the spheres. (d) \qty{122}{pF} exact, \qty{111}{pF} from part (b), 9 % less.
:::

::: solution exr:cap-concentric
(a) A sphere of radius $r$ between the two encloses $Q$, so $E = kQ/r^2$ there. The potential difference is
$$ V = \int_a^b \frac{kQ}{r^2}\,\mathrm{d}r = kQ\left(\frac1a - \frac1b\right) = \frac{kQ\,(b - a)}{ab} , $$
so $C = Q/V = ab/(k(b - a)) = 4\pi\varepsilon_0 ab/(b - a)$.

(b) With $b = a + d$, $ab/(b - a) = a(a + d)/d$, which goes to $a^2/d$ for $d \ll a$. Then $C \to 4\pi\varepsilon_0 a^2/d = \varepsilon_0 A/d$.

(c) $ab/(b - a) = a/(1 - a/b)$, which goes to $a$ as $b$ goes to infinity. Then $C \to 4\pi\varepsilon_0 a$, @eq:cap-sphere.

(d) $C = 0.100 \times 0.110/(\qty{8.99e9}{N m^2/C^2} \times 0.010)\ \mathrm{F} = \qty{122}{pF}$, and part (b) gives $0.100^2/(8.99 \times 10^9 \times 0.010)\ \mathrm{F} = \qty{111}{pF}$. The gap is a tenth of the radius, so the plate formula is 9 % low. With the area $4\pi ab$ in place of $4\pi a^2$ it is exact.
:::

::: answer exr:cap-cable-length
\qty{1.9}{m}.
:::

::: solution exr:cap-cable-length
The sphere has $C = R/k = \qty{0.80}{m}/\qty{8.99e9}{N m^2/C^2} = \qty{89}{pF}$. The cable has \qty{47}{pF/m}, so the length is $89/47\ \mathrm{m} = \qty{1.9}{m}$. Two conductors close together hold much more charge for each volt than a lone conductor of the same size.
:::

::: answer exr:cap-body
$C \approx \qty{28}{pF}$ and $Q \approx \qty{0.14}{µC}$.
:::

::: solution exr:cap-body
Water has the density \qty{1000}{kg/m^3}, so the volume is \qty{0.070}{m^3} and $R = (3 \times \qty{0.070}{m^3}/(4\pi))^{1/3} = \qty{0.256}{m}$. Then $C = R/k = \qty{2.8e-11}{F} = \qty{28}{pF}$, and at \qty{5}{kV}, $Q = CV = \qty{1.4e-7}{C}$. A body on a floor has more capacitance, because the floor is close to the feet: tests of electronic parts use a model body of \qty{100}{pF}.
:::

::: answer exr:cap-network2
(a) $C_\text{eq} = \qty{1.6}{µF}$. (b) $Q_4 = \qty{16}{µC}$, $V_4 = \qty{4.1}{V}$; $Q_3 = \qty{12}{µC}$, $V_3 = \qty{5.9}{V}$; $Q_1 = Q_2 = \qty{4.4}{µC}$, $V_1 = \qty{4.4}{V}$, $V_2 = \qty{1.5}{V}$.
:::

::: solution exr:cap-network2
(a) $C_1$ and $C_2$ in series give $1/(1/1.0 + 1/3.0)\ \mu\mathrm{F} = \qty{0.75}{µF}$. With $C_3$ in parallel the group has \qty{2.75}{µF}. In series with $C_4$: $C_\text{eq} = 1/(1/2.75 + 1/4.0)\ \mu\mathrm{F} = \qty{1.63}{µF}$.

(b) The battery moves $Q = C_\text{eq}V = \qty{16.3}{µC}$. This charge is on $C_4$ and on the group, so the group has $V_3 = Q/\qty{2.75}{µF} = \qty{5.93}{V}$ and $V_4 = \qty{10}{V} - \qty{5.93}{V} = \qty{4.07}{V}$. Then $Q_3 = C_3V_3 = \qty{11.9}{µC}$, and the branch of $C_1$ and $C_2$ carries the rest, $Q_1 = Q_2 = \qty{16.3}{µC} - \qty{11.9}{µC} = \qty{4.4}{µC}$. So $V_1 = Q_1/C_1 = \qty{4.4}{V}$ and $V_2 = Q_2/C_2 = \qty{1.5}{V}$. Check: $C_4V_4 = \qty{16.3}{µC} = Q$, and $V_1 + V_2 = \qty{5.9}{V} = V_3$.
:::

::: answer exr:cap-series-rating
\qty{62.5}{V}.
:::

::: solution exr:cap-series-rating
In series the two capacitors carry the same charge, if they start with no charge. So the voltages go as $1/C$: the \qty{1.0}{µF} capacitor takes four times the voltage of the \qty{4.0}{µF} one, that is $4/5$ of the total. It reaches its rating first, at a total of $\qty{50}{V} \times 5/4 = \qty{62.5}{V}$, when the other one has only \qty{12.5}{V}. The sum of the ratings, \qty{100}{V}, is safe only for two equal capacitors. Makers of high-voltage banks put a large resistor across each capacitor to share the voltage evenly.
:::

::: answer exr:cap-supercap
(a) $Q = \qty{27}{C}$, $U = \qty{36}{J}$. (b) \qty{3.7}{m}. (c) About 5.6.
:::

::: solution exr:cap-supercap
(a) $Q = CV = \qty{10}{F} \times \qty{2.7}{V} = \qty{27}{C}$, and $U = \tfrac12 CV^2 = \tfrac12 \times \qty{10}{F} \times (\qty{2.7}{V})^2 = \qty{36.5}{J}$.

(b) $h = U/(mg) = \qty{36.5}{J}/(\qty{1.0}{kg} \times \const{g}) = \qty{3.7}{m}$.

(c) $\qty{36.5}{J}/\qty{6.5}{J} = 5.6$. The supercapacitor holds 680 times the charge of the flash capacitor, but at a voltage 120 times lower. The energy goes as $QV$, so it holds only a few times more.
:::

::: answer exr:cap-constant-v
(a) $-\tfrac14 C_0V^2$. (b) $\tfrac12 C_0V$ flows back, and the battery takes back $\tfrac12 C_0V^2$. (c) $+\tfrac14 C_0V^2$.
:::

::: solution exr:cap-constant-v
(a) At the gap $2d$ the capacitance is $C_0/2$. The energy goes from $\tfrac12 C_0V^2$ to $\tfrac14 C_0V^2$, a change of $-\tfrac14 C_0V^2$.

(b) The charge goes from $C_0V$ to $\tfrac12 C_0V$. The charge $\tfrac12 C_0V$ flows back into the battery against its voltage $V$, and charges it with the energy $\tfrac12 C_0V^2$.

(c) Energy is conserved: your work equals the change of the energy of the capacitor plus the energy that the battery takes, $-\tfrac14 C_0V^2 + \tfrac12 C_0V^2 = \tfrac14 C_0V^2$. From the force,
$$ W = \int_d^{2d} \frac{\varepsilon_0 A V^2}{2x^2}\,\mathrm{d}x = \frac{\varepsilon_0 A V^2}{2}\left(\frac1d - \frac1{2d}\right) = \frac{\varepsilon_0 A V^2}{4d} = \frac14 C_0V^2 . $$

(d) The plates attract, so you pull against the force and do positive work. Your work and the energy that the capacitor loses both go into the battery.
:::

::: answer exr:cap-cable-plastic
\qty{108}{pF/m}.
:::

::: solution exr:cap-cable-plastic
The plastic fills the space between the conductors, so $C = \kappa C_0$: $2.3 \times 2\pi \times \const[3]{epsilon_0}/1.18 = \qty{108}{pF/m}$. Real thin cables are near \qty{100}{pF/m}, about twice the value with air, as @ex:cap-coax said.
:::

::: answer exr:cap-side-slab
(a) $C = 2.0\,C_0$. (b) The same field; three times the free charge per area over the slab. (c) That slab gives $1.5\,C_0$.
:::

::: solution exr:cap-side-slab
(a) Each plate is one conductor, so both halves have the same voltage $V$ across them: they are in parallel. Each half has half the area, so $C = \kappa C_0/2 + C_0/2 = (\kappa + 1)C_0/2 = 2.0\,C_0$.

(b) In both halves $E = V/d$. Over the slab the free charge per area is $D = \kappa\varepsilon_0 E$, three times the $\varepsilon_0 E$ over the air. The free charge gathers where the slab is, because the bound charge of the slab cancels part of its field.

(c) A slab of $\kappa = 3.0$ in half the gap gives, by @eq:cap-layers, $C = \varepsilon_0 A/(d/2 + d/6) = 1.5\,C_0$. The same amount of material gives more capacitance side by side than in a layer.
:::

::: answer exr:cap-slab-pull
(b) $F = \tfrac12 V^2 (\kappa - 1)\varepsilon_0 w/d$, pulling the slab in. (c) \qty{8.9e-4}{N}.
:::

::: hint exr:cap-slab-pull
(a) The part with the slab and the part with air are in parallel: $C = \kappa\varepsilon_0 wx/d + \varepsilon_0 w(L - x)/d = \varepsilon_0 w\,(L + (\kappa - 1)x)/d$.

(b) With $Q$ fixed, $U = Q^2/(2C)$. The force along $x$ is
$$ F = -\frac{\mathrm{d}U}{\mathrm{d}x} = \frac{Q^2}{2C^2}\,\frac{\mathrm{d}C}{\mathrm{d}x} = \frac12 V^2\,\frac{(\kappa - 1)\varepsilon_0 w}{d} . $$
It is positive, so it pulls the slab in, for each $\kappa > 1$. The force comes from the field at the edge of the plates, which @eq:cap-plates neglects; the energy finds it without a model of that field.

(c) $F = \tfrac12 \times (\qty{1.0e3}{V})^2 \times 2.0 \times \const[3]{epsilon_0} \times \qty{0.10}{m}/\qty{1.0e-3}{m} = \qty{8.9e-4}{N}$, the weight of about \qty{0.09}{g}.
:::

::: answer exr:cap-lab-unweighted
(a) Slope $\qty{8.66(13)}{pF/m}$, intercept $\qty{23(3)}{pF}$.
:::

::: solution exr:cap-lab-unweighted
(a) The least-squares line without weights has the slope \qty{8.66}{pF/m} and the intercept \qty{23.5}{pF}. The scatter of the points about it gives the errors \qty{0.13}{pF/m} and \qty{3.1}{pF}.

(b) Without weights, the reading at the gap of \qty{1.0}{mm} counts as much as the others, although its error of \qty{17.6}{pF} is twelve times the error at \qty{4.0}{mm}. The error from the scatter only says how far these five points happen to lie from their line. Here the five points happen to lie within \qty{3.4}{pF} of their line. That is far less than the error of \qty{17.6}{pF} of the point at \qty{1.0}{mm}, so the error from the scatter is too small. The weighted fit uses the errors that we know from the gaps, and its $\chi^2$ of 3.3 for 3 degrees of freedom shows that they are about right. Trust the weighted fit: its slope of \qty{8.88(30)}{pF/m} agrees with the CODATA value, while the unweighted slope is 1.5 of its own errors away.
:::

