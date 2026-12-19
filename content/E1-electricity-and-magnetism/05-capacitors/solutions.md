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
1. In parallel \qty{9.0}{µF}; in series $1/(1/3.0 + 1/6.0)\ \mathrm{µF} = \qty{2.0}{µF}$.
2. $C/3$.
3. $C_\text{eq} = \qty{0.67}{µF}$ and $Q = C_\text{eq}V = \qty{6.0}{µC}$. The smaller capacitor has the larger voltage: $V_1 = Q/C_1 = \qty{6.0}{V}$, and \qty{3.0}{V} on the other one.
4. The plate of one capacitor and the plate of the other that the wire between them joins make one isolated conductor. It starts with no charge, and no charge can reach it. So when one of its plates has $-Q$, the other has $+Q$.
:::

## Problems

::: answer exr:cap-van-de-graaff
$V = \qty{4.5e5}{V}$ and $Q = \qty{7.5}{µC}$.
:::

::: solution exr:cap-van-de-graaff
At the surface of a sphere $E = V/R$ (@eq:cap-two-spheres). Set $E$ equal to the breakdown field: $V = ER = \qty{3.0e6}{V/m} \times \qty{0.15}{m} = \qty{4.5e5}{V}$. Then $Q = RV/k = \qty{0.15}{m} \times \qty{4.5e5}{V}/\qty{8.99e9}{N m^2/C^2} = \qty{7.5e-6}{C}$. A larger dome holds a higher potential: this is why the domes of large machines are large and smooth.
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
Water has the density \qty{1000}{kg/m^3}, so the volume is \qty{0.070}{m^3} and $R = (3V/4\pi)^{1/3} = \qty{0.26}{m}$. Then $C = R/k = \qty{2.8e-11}{F} = \qty{28}{pF}$, and at \qty{5}{kV}, $Q = CV = \qty{1.4e-7}{C}$. A body on a floor has more capacitance, because the floor is close to the feet: tests of electronic parts use a model body of \qty{100}{pF}.
:::

::: answer exr:cap-network2
(a) $C_\text{eq} = \qty{1.6}{µF}$. (b) $Q_4 = \qty{16}{µC}$, $V_4 = \qty{4.1}{V}$; $Q_3 = \qty{12}{µC}$, $V_3 = \qty{5.9}{V}$; $Q_1 = Q_2 = \qty{4.4}{µC}$, $V_1 = \qty{4.4}{V}$, $V_2 = \qty{1.5}{V}$.
:::

::: solution exr:cap-network2
(a) $C_1$ and $C_2$ in series give $1/(1/1.0 + 1/3.0)\ \mathrm{µF} = \qty{0.75}{µF}$. With $C_3$ in parallel the group has \qty{2.75}{µF}. In series with $C_4$: $C_\text{eq} = 1/(1/2.75 + 1/4.0)\ \mathrm{µF} = \qty{1.63}{µF}$.

(b) The battery moves $Q = C_\text{eq}V = \qty{16.3}{µC}$. This charge is on $C_4$ and on the group, so $V_4 = Q/C_4 = \qty{4.07}{V}$ and the group has $\qty{10}{V} - \qty{4.07}{V} = \qty{5.93}{V}$. Then $Q_3 = C_3 \times \qty{5.93}{V} = \qty{11.9}{µC}$, and the branch of $C_1$ and $C_2$ carries $\qty{0.75}{µF} \times \qty{5.93}{V} = \qty{4.44}{µC}$. So $V_1 = \qty{4.44}{V}$ and $V_2 = \qty{1.48}{V}$. Check: $Q_3 + Q_1 = \qty{16.3}{µC} = Q_4$, and $V_1 + V_2 = V_3$.
:::

::: answer exr:cap-series-rating
\qty{62.5}{V}.
:::

::: solution exr:cap-series-rating
In series the two capacitors carry the same charge, so the voltages go as $1/C$: the \qty{1.0}{µF} capacitor takes four times the voltage of the \qty{4.0}{µF} one, that is $4/5$ of the total. It reaches its rating first, at a total of $\qty{50}{V} \times 5/4 = \qty{62.5}{V}$, when the other one has only \qty{12.5}{V}. The sum of the ratings, \qty{100}{V}, is safe only for two equal capacitors. Makers of high-voltage banks put a large resistor across each capacitor to share the voltage evenly.
:::
