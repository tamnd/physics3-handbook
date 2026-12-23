---
title: Solutions
---

## Check yourself

::: answer chk:phe-ready
1. $\rho g h = 1000 \times 9.8 \times 10\ \unit{Pa} = \qty{9.8e4}{Pa}$, nearly one atmosphere.
2. The film pulls along $2 \times \qty{0.05}{m}$, so $\gamma = \qty{3e-3}{N}/\qty{0.1}{m} = \qty{0.03}{N/m}$.
3. $p \approx \qty{1.05e-34}{J.s}/\qty{1e-10}{m} = \qty{1e-24}{kg.m/s}$.
:::

::: answer chk:phe-capillary
1. For the raindrop, $\mathrm{Bo} = 998 \times 9.8 \times (10^{-3})^{2}/0.0728 = 0.13$. For the puddle, with $L = \qty{0.1}{m}$, $\mathrm{Bo} = 1300$; with the half width, 340. Either way the puddle is far past 1.
2. $\ell_\mathrm{c}$ goes as $g^{-1/2}$, so it grows by $\sqrt{6} = 2.45$, to 6.7 mm.
3. The mass is in proportion to $r$, so it is halved.
:::

::: answer chk:phe-mountains
1. $h_\mathrm{max} = \qty{3e8}{Pa}/(2700 \times 5\ \unit{N/m^3}) = \qty{22}{km}$.
2. $R_\mathrm{round}$ goes as $\sqrt{\sigma_\mathrm{y}}/\rho$. The factor is $\sqrt{1/100}/(1/3) = 0.3$, so $R_\mathrm{round}$ is about 115 km.
3. The bound says how high a mountain can be, not how high it is. Something must build a mountain. The Moon has no moving plates and no young volcanoes, and its high places are the rims of old impact basins.
:::

::: answer chk:phe-atoms
1. $\rho \approx 63.5 \times \qty{106}{kg/m^3} = \qty{6700}{kg/m^3}$. The measured value is $\qty{8960}{kg/m^3}$.
2. $c = \sqrt{B/\rho} \approx \sqrt{(E_\mathrm{b}/d^{3})/(A m_\mathrm{u}/d^{3})} = \sqrt{E_\mathrm{b}/(A m_\mathrm{u})}$. The spacing cancels. From $A = 9$ to $A = 225$, $c$ falls by $\sqrt{25} = 5$.
3. $B \approx \qty{1.6e-19}{J}/(\qty{3e-10}{m})^{3} = \qty{5.9e9}{Pa}$.
:::

::: answer chk:phe-energy
1. $\qty{1.7e7}{J/kg}/\qty{9.6e6}{J/kg} = 1.8$, so each group of 10 u gives about 1.8 eV.
2. $v = \qty{13.9}{m/s}$, so $\frac{1}{2}mv^{2} = \qty{96}{kJ}$. That is the energy of $\qty{96e3}{J}/\qty{3.0e7}{J/kg} = \qty{3.2}{g}$ of butter.
3. $mgh/t = 70 \times 9.8 \times 1000\ \unit{J}/\qty{7200}{s} = \qty{95}{W}$, about the power of the food of a day.
:::

::: answer chk:phe-drops-lab
1. $\qty{2.45}{g}/100 = \qty{24.5}{mg}$.
2. $\gamma = \qty{0.0728}{N/m} \times 23.0/37.6 = \qty{0.0445}{N/m}$.
3. The part of the drop that stays on the tip is nearly the same for both liquids, so it cancels in the ratio. Each mass by itself is low by this unknown part.
:::

## Exercises

::: answer exr:phe-bond-numbers
(a) 1.69 mm, about 0.6 of water. (b) $1.3 \times 10^{-3}$, 0.54 and 1.41. (c) The drop of dew and the raindrop are round; the drop of ethanol is flattened.
:::

::: solution exr:phe-bond-numbers
(a) By @eq:phe-capillary-length, $\ell_\mathrm{c} = \sqrt{0.022/(789 \times 9.81)}\ \unit{m} = \qty{1.69}{mm}$. Water has 2.73 mm, so ethanol has 0.62 of it. Its surface tension is less than a third of that of water, and its density is 0.79 of it.

(b) By @eq:phe-bond, the drop of dew has $\mathrm{Bo} = 998 \times 9.81 \times (10^{-4})^{2}/0.0728 = 1.3 \times 10^{-3}$. The raindrop has $\mathrm{Bo} = 0.54$. The drop of ethanol has $\mathrm{Bo} = 789 \times 9.81 \times (2 \times 10^{-3})^{2}/0.022 = 1.41$.

(c) Below 1 the surface wins, so the first two drops are round. The raindrop is a little flattened, since 0.54 is not far below 1. The drop of ethanol is above 1, and its weight flattens it.
:::

::: answer exr:phe-moon-drops
(a) About 11 mm. (b) $\ell_\mathrm{c}$ is infinite; the blob is a ball.
:::

::: solution exr:phe-moon-drops
(a) On the Moon, $\ell_\mathrm{c} = \sqrt{0.0728/(998 \times 1.62)}\ \unit{m} = \qty{6.7}{mm}$. The puddle is $2\ell_\mathrm{c}\sin(\theta/2) = 2 \times 6.7 \times \sin 52.5^{\circ}\ \unit{mm} = \qty{10.6}{mm}$ thick. This is $\sqrt{9.81/1.62} = 2.46$ times the thickness on the Earth.

(b) With $g = 0$, @eq:phe-capillary-length gives an infinite length. Each blob has a Bond number of 0, however large it is, so only the surface sets its shape. The smallest surface around a given volume is a sphere, so the blob is a ball. It wobbles if you push it.
:::

::: answer exr:phe-puddle
(a) About 3.35 mm. (b) About 2.37 mm. (c) About $\qty{0.069}{N/m}$. (d) Too large: wide drops are a little higher than the puddle.
:::

::: solution exr:phe-puddle
(a) The three widest drops have 3.35 mm, 3.4 mm and 3.3 mm. Take 3.35 mm.

(b) A wide puddle has the thickness $2\ell_\mathrm{c}\sin(\theta/2)$. With $\theta = 90^{\circ}$, this is $\sqrt{2}\,\ell_\mathrm{c}$. So $\ell_\mathrm{c} = 3.35/\sqrt{2}\ \unit{mm} = \qty{2.37}{mm}$.

(c) By @eq:phe-capillary-length, $\gamma = \rho g \ell_\mathrm{c}^{2} = 1260 \times 9.81 \times (2.37 \times 10^{-3})^{2}\ \unit{N/m} = \qty{0.069}{N/m}$.

(d) The value in tables is $\qty{0.063}{N/m}$, so the estimate is about 10 % too large. @fig:phe-height shows that a drop 1 cm to 3 cm wide is a little higher than the flat puddle. The edge curves round the vertical axis as well, and this pulls the liquid in. The widest drop, 3.3 mm, gives $\qty{0.067}{N/m}$, nearer to the value of the table.
:::

::: answer exr:phe-tate-fit
(a) About $\qty{0.029}{kg/m}$ for one drop. (b) About $\qty{0.045}{N/m}$. (c) About 0.62 of the true value; only about 0.6 of the hanging drop falls.
:::

::: solution exr:phe-tate-fit
(a) Divide each mass by 20: 0.0145 g, 0.0285 g, 0.044 g, 0.0575 g and 0.0725 g. The least squares slope through the origin is $k = \sum m r/\sum r^{2} = \qty{0.0289}{kg/m}$. A line by eye through $(\qty{2.5}{mm}, \qty{0.0725}{g})$ gives nearly the same.

(b) @eq:phe-tate gives $m = (2\pi\gamma/g)\, r$, so $\gamma = k g/(2\pi) = 0.0289 \times 9.81/(2\pi)\ \unit{N/m} = \qty{0.045}{N/m}$.

(c) The ratio is $0.045/0.0728 = 0.62$. Tate's law gives the weight that the surface can hold. When the drop breaks away, a neck forms, and a part of the liquid stays on the tip. So a little more than half of the drop of Tate's law falls. A careful measurement corrects for this by a factor that depends on $r/\ell_\mathrm{c}$.
:::

::: answer exr:phe-skater-size
(a) $\ell = \sqrt{200}\,\ell_\mathrm{c} = \qty{3.9}{cm}$. (b) $14\,\ell_\mathrm{c}$. (c) Yes, to the order of magnitude.
:::

::: solution exr:phe-skater-size
(a) The surface can carry $2\gamma \times 2\ell = 4\gamma\ell$. The weight is $\rho g \ell^{3}/50$. They are equal when $\ell^{2} = 200\gamma/(\rho g)$, so $\ell = \sqrt{200 \times 0.0728/(1000 \times 9.81)}\ \unit{m} = \qty{3.9}{cm}$.

(b) $\gamma/(\rho g) = \ell_\mathrm{c}^{2}$, so $\ell = \sqrt{200}\,\ell_\mathrm{c} = 14\,\ell_\mathrm{c}$. The largest animal that walks on water is set by the capillary length, times a number that depends on its shape.

(c) A body of a few centimetres agrees. A pond skater spreads its long legs over the water. So its length of contact is larger than $2\ell$, and it can be a little larger.
:::

::: answer exr:phe-drip-time
(a) 0.14 g. (b) 12 kg in a day, 4.4 t in a year. (c) 7.3 kg and 2.6 t.
:::

::: solution exr:phe-drip-time
(a) $m = 2\pi r\gamma/g = 2\pi \times 0.003 \times 0.0728/9.81\ \unit{kg} = \qty{1.4e-4}{kg}$.

(b) A day has 86400 s, so the tap loses $86400 \times \qty{1.4e-4}{kg} = \qty{12}{kg}$, about 12 litres. A year has 365 such days, which gives 4400 kg, or $\qty{4.4}{m^3}$.

(c) With the factor 0.6, the tap loses 7.3 kg in a day and 2600 kg in a year.
:::

::: answer exr:phe-planet-x
(a) 2. (b) 5.7 km. (c) 113 km, about a sixth of its radius.
:::

::: solution exr:phe-planet-x
(a) $g = GM/R^{2} = \frac{4}{3}\pi G\rho R$, so at the same density $g$ goes as $R$. Twice the radius gives twice the gravity.

(b) By @eq:phe-hmax, $h_\mathrm{max}$ goes as $1/g$, so it is half of 11.3 km, about 5.7 km.

(c) The moon has $g/10$, so $h_\mathrm{max} = \qty{113}{km}$. Its radius is 637 km, so the mountain would be 0.18 of the radius. A body of this size is near the limit of @sec:phe-mountains, where mountains begin to change its shape.
:::

::: answer exr:phe-peaks-fit
(a) $n = 0.79$. (b) $n = -0.21$. (c) The Earth and Mars agree with $n = 1$; the Moon's mountains are below the bound.
:::

::: solution exr:phe-peaks-fit
(a) $n = \ln(21.9/10.2)/\ln(9.80/3.72) = 0.764/0.969 = 0.79$.

(b) $n = \ln(7/10.2)/\ln(9.80/1.61) = -0.376/1.806 = -0.21$. The weaker gravity gives the lower mountain.

(c) @eq:phe-hmax gives $n = 1$. The pair of the Earth and Mars comes near it, since both have mountains close to the bound. The Moon has no large volcanoes and no moving plates, so nothing built its mountains up to the bound. A bound can only be tested by the bodies that reach it.
:::

::: answer exr:phe-cone
(a) See the solution. (b) 34 km. (c) The pressure under the peak.
:::

::: solution exr:phe-cone
(a) The cone has the volume $\pi a^{2} h/3$ and the weight $\rho g \pi a^{2} h/3$. Its base has the area $\pi a^{2}$, so the mean pressure is $\rho g h/3$.

(b) $\rho g h/3 = \sigma_\mathrm{y}$ gives $h_\mathrm{max} = 3\sigma_\mathrm{y}/(\rho g) = 3 \times \qty{11.3}{km} = \qty{34}{km}$.

(c) The tallest mountain of the Earth is 10.2 km, close to 11.3 km and far from 34 km. The rock under the peak carries nearly the whole column, as @fig:phe-exr-cone shows, and it gives way first. The rock spreads a part of the load to the sides, so the true bound lies a little above $\sigma_\mathrm{y}/(\rho g)$.
:::

::: answer exr:phe-ice-round
(a) About 190 km. (b) Yes: Mimas is above it and round, and Hyperion is below it and not round.
:::

::: solution exr:phe-ice-round
(a) $R_\mathrm{round} = \sqrt{3\sigma_\mathrm{y}/(4\pi G\rho^{2})} = \sqrt{3 \times 10^{7}/(4\pi \times 6.67 \times 10^{-11} \times 10^{6})}\ \unit{m} = \qty{189}{km}$.

(b) Mimas, at about 200 km, lies a little above the limit, and Hyperion, at about 135 km, lies below it. This agrees with (a). The limit is not sharp, since the yield stress of ice depends on its temperature, and a warm body becomes round at a smaller radius.
:::

::: answer exr:phe-round-program
(a) See the solution. (b) $h = HR/(R - H)$. (c) For $H \ll R$, $h = H(1 + H/R)$, near $H$. For $H \geq R$, $h$ has no bound. (d) $R_\mathrm{round}$ is the radius at which $H = R$. Vesta has $H = \qty{440}{km}$ and $R = \qty{261}{km}$, so its gravity cannot make it round.
:::

::: hint exr:phe-round-program
The pressure at the base is the integral of $\rho g(r)$ from $R$ to $R + h$. For (c), look at the sign of $R - H$.
:::

::: solution exr:phe-round-program
(a) The pressure at the base is
$$ p = \int_{R}^{R + h} \rho \frac{GM}{r^{2}}\, \mathrm{d}r = \rho G M \left(\frac{1}{R} - \frac{1}{R + h}\right) = \rho \frac{GM}{R^{2}} \frac{R h}{R + h} . $$
With $g = GM/R^{2}$, this is $\rho g h R/(R + h)$.

(b) $\rho g h R/(R + h) = \sigma_\mathrm{y}$ gives $h R = H (R + h)$, so $h (R - H) = H R$ and $h = HR/(R - H)$.

(c) For $H \ll R$, $h = H/(1 - H/R) = H(1 + H/R)$, plus terms of higher order. On the Earth, $H/R = 11.3/6371 = 0.002$, so the correction is small. As $H$ comes near $R$, $h$ grows without limit. For $H \geq R$, the pressure stays below $\sigma_\mathrm{y}$ for every $h$, since the pressure of an infinite column is $\rho g R$.

(d) At $R_\mathrm{round}$, $H = R$. A body smaller than this can carry a column of rock of any height, so its gravity cannot pull it into a sphere. This is the meaning of @eq:phe-round. Vesta has $g = \qty{0.25}{m/s^2}$, so $H = 3 \times 10^{8}/(2700 \times 0.25)\ \unit{m} = \qty{440}{km}$, more than its radius of 261 km. It keeps the shape that the impacts gave it.
:::

::: answer exr:phe-densities
(a) 744, 2870, 6750 and 22000 kg/m³, which are 1.39, 1.06, 0.75 and 1.94 of the measured values. (b) The atoms have nearly the same size, a few tenths of a nanometre.
:::

::: solution exr:phe-densities
(a) $m_\mathrm{u}/d^{3} = \qty{1.66e-27}{kg}/(\qty{2.5e-10}{m})^{3} = \qty{106}{kg/m^3}$. Multiply by $A$: 744, 2870, 6750 and 22000 kg/m³. Divide by the measured values: 1.39, 1.06, 0.75 and 1.94.

(b) If the size of an atom grew with $A$, the error would grow with $A$ too. It does not, so the size of an atom changes little from lithium to lead. The electrons that are added go into shells that the larger charge of the nucleus pulls in. So the outer size stays near a few times $a_0$.
:::

::: answer exr:phe-pair-curve
(a) $E_\mathrm{b} = \qty{2}{eV}$, $d = \qty{0.25}{nm}$. (b) $\qty{2.0e10}{Pa}$. (c) $k \approx \qty{260}{eV/nm^2}$, $B \approx \qty{1.6e11}{Pa}$. (d) (c) is about 8 times (b); the curvature gives the stiffness.
:::

::: solution exr:phe-pair-curve
(a) The bottom of the curve is at $-2$ eV and 0.25 nm.

(b) $B \approx E_\mathrm{b}/d^{3} = 2 \times \qty{1.6e-19}{J}/(\qty{2.5e-10}{m})^{3} = \qty{2.0e10}{Pa}$.

(c) The parabola is at $-1.68$ eV at $r = \qty{0.3}{nm}$, so $\frac{1}{2}k\,(\qty{0.05}{nm})^{2} = \qty{0.32}{eV}$ and $k = \qty{256}{eV/nm^2}$. Then $k/d = \qty{1020}{eV/nm^3}$, which is $\qty{1.6e11}{Pa}$.

(d) The ratio is 8. The stiffness is the force for a small change of the distance, and the curvature at the bottom gives it. The depth gives it only if the width of the well is about $d$. This well is narrow: its width is half of $d$, so the curvature is larger than $E_\mathrm{b}/d^{2}$.
:::

::: answer exr:phe-chocolate
(a) About 800 m. (b) Five bars, for 3450 m.
:::

::: solution exr:phe-chocolate
(a) The work is a quarter of the energy, $0.25 \times \qty{2.2e6}{J} = \qty{5.5e5}{J}$. The height is $\qty{5.5e5}{J}/(70 \times 9.81\ \unit{N}) = \qty{801}{m}$.

(b) From 5400 m to the top at 8849 m is 3450 m. That is 4.3 times 801 m, so the climber needs five bars. Cold and the thin air make the real need much larger.
:::

::: answer exr:phe-phone
(a) $\qty{5.4e4}{J}$ and $\qty{1.2e6}{J/kg}$. (b) 2.2 times the AA cell, 36 times less than petrol. (c) About 0.12 eV.
:::

::: solution exr:phe-phone
(a) $\qty{15}{W.h} = 15 \times \qty{3600}{J} = \qty{5.4e4}{J}$. For each kilogram it is $\qty{5.4e4}{J}/\qty{0.045}{kg} = \qty{1.2e6}{J/kg}$.

(b) The AA cell has $\qty{5.4e5}{J/kg}$, so the battery of the phone has 2.2 times more. Petrol has $\qty{4.3e7}{J/kg}$, 36 times more than the battery.

(c) By @eq:phe-chem-rule, $\qty{1.2e6}{J/kg}/\qty{9.6e6}{J/kg} = 0.12$ eV for each group of 10 u. A battery also carries a case, a liquid and the metals that hold the charge, so it is far below the energy of its bonds.
:::

::: answer exr:phe-stairs
(a) About 330 W. (b) The model gives about 1200 W at 6 s. (c) About 1.3 kW.
:::

::: solution exr:phe-stairs
(a) The height is $20 \times \qty{0.17}{m} = \qty{3.4}{m}$. The work is $60 \times 9.81 \times 3.4\ \unit{J} = \qty{2000}{J}$, and the power is $\qty{2000}{J}/\qty{6}{s} = \qty{333}{W}$.

(b) @fig:phe-power gives $250 + 20000/(6 + 15)\ \unit{W} = \qty{1200}{W}$ at 6 s. The person may not run at full effort. The legs also lift and swing in each step, and the body moves forward, so the muscles do more work than $mgh$. The model is also for a bicycle, not for a stair.

(c) With a quarter of the energy of food as work, the food gives $\qty{333}{W}/0.25 = \qty{1.3}{kW}$.
:::

::: answer exr:phe-brakes
(a) About 54 K. (b) The discs get too hot unless they cool between the stops.
:::

::: solution exr:phe-brakes
(a) The kinetic energy is $\qty{5.8e5}{J}$, from @sec:phe-energy. The four discs have $4 \times 6 \times 450\ \unit{J/K} = \qty{10800}{J/K}$. The rise is $\qty{5.8e5}{J}/\qty{10800}{J/K} = \qty{54}{K}$.

(b) Ten stops without cooling give about 540 K. The discs would glow, and the brakes lose their grip when they are too hot. On a long hill a driver uses a low gear, so that the engine takes a part of the energy.
:::

::: answer exr:phe-sun-mass
(a) $\qty{4.26e9}{kg}$ each second. (b) $\qty{1.3e27}{kg}$, or $6.8 \times 10^{-4}$ of its mass. (c) Yes, within the round values: 0.71 % of a tenth of the mass is $\qty{1.4e27}{kg}$.
:::

::: solution exr:phe-sun-mass
(a) Each second the Sun gives $\qty{3.83e26}{J}$. By $E = mc^{2}$ this is the mass $\qty{3.83e26}{J}/(\qty{3.00e8}{m/s})^{2} = \qty{4.26e9}{kg}$.

(b) 10 billion years are $\qty{3.16e17}{s}$. The mass is $\qty{4.26e9}{kg/s} \times \qty{3.16e17}{s} = \qty{1.3e27}{kg}$. As a part of $\qty{1.99e30}{kg}$ it is $6.8 \times 10^{-4}$.

(c) The Sun burns a tenth of its mass, $\qty{2.0e29}{kg}$, and 0.71 % of it becomes energy, $\qty{1.4e27}{kg}$. This is the mass of (b), since the light carries away the mass that the reactions lose. The two differ only because 10.5 billion years are not 10.
:::

::: answer exr:phe-kelvin
(a) $\frac{3}{5}GM_\odot^{2}/R_\odot = \qty{2.3e41}{J}$. (b) About $\qty{5.9e14}{s}$, or 19 million years. (c) The geologists. The Sun burns hydrogen by nuclear reactions, and nobody knew of these in Kelvin's time.
:::

::: hint exr:phe-kelvin
The shell has the mass $4\pi\rho r^{2}\,\mathrm{d}r$. It falls onto the ball inside it and frees $G(\frac{4}{3}\pi\rho r^{3})(4\pi\rho r^{2}\,\mathrm{d}r)/r$. Integrate from 0 to $R$, and write the result with $M$.
:::

::: solution exr:phe-kelvin
(a) The shell falls onto the ball of mass $\frac{4}{3}\pi\rho r^{3}$ and frees
$$ \mathrm{d}E = \frac{G \cdot \frac{4}{3}\pi\rho r^{3} \cdot 4\pi\rho r^{2}\,\mathrm{d}r}{r} = \frac{16}{3}\pi^{2}G\rho^{2} r^{4}\,\mathrm{d}r . $$
From 0 to $R$ the integral is $\frac{16}{15}\pi^{2}G\rho^{2}R^{5}$. With $M = \frac{4}{3}\pi\rho R^{3}$, $M^{2} = \frac{16}{9}\pi^{2}\rho^{2}R^{6}$, so the energy is $\frac{9}{15}GM^{2}/R = \frac{3}{5}GM^{2}/R$. For the Sun it is $0.6 \times \const{G} \times (\qty{1.99e30}{kg})^{2}/\qty{6.96e8}{m} = \qty{2.3e41}{J}$.

(b) $\qty{2.3e41}{J}/\qty{3.83e26}{W} = \qty{5.9e14}{s}$, or 19 million years. The Sun is denser in its centre than a uniform ball, so the real energy of gravity is a little larger, but not by a factor of 100.

(c) The geologists were right: rocks on the Earth are about 4 billion years old. The Sun burns hydrogen by nuclear reactions, and nobody knew of these in Kelvin's time. His estimate was right for the fuel that he knew of. It shows that an estimate can be correct and still miss a source of energy.
:::

::: answer exr:phe-eye-drops
(a) About 270 drops. (b) About 530 drops. (c) Small drops give a small dose, and the eye holds little liquid.
:::

::: solution exr:phe-eye-drops
(a) 10 mL of a liquid like water has a mass of 10 g. With 37.6 mg for one drop, the bottle gives $\qty{10}{g}/\qty{37.6}{mg} = 266$ drops.

(b) By Tate's law the mass is in proportion to $r$, so the drops have half the mass, and the bottle gives about 530 drops.

(c) The eye holds only some tens of milligrams of liquid. A larger drop runs out onto the face, and a smaller drop gives a smaller dose for each drop.
:::

::: answer exr:phe-alcohol
(a) $\qty{12.0}{mg}$, with a standard error of 0.09 mg. (b) $\qty{0.0233}{N/m}$, within $\qty{0.0003}{N/m}$. (c) Yes. (d) The mass of the drop in Tate's law has no density in it.
:::

::: solution exr:phe-alcohol
(a) The three runs give 11.9 mg, 12.2 mg and 12.0 mg for one drop. The mean is 12.03 mg, the standard deviation 0.15 mg, and the standard error $0.15/\sqrt{3} = \qty{0.09}{mg}$.

(b) From one tip the masses are in the ratio of the surface tensions, so $\gamma = \qty{0.0728}{N/m} \times 12.03/37.6 = \qty{0.0233}{N/m}$. The two masses have parts of their errors of 0.7 % and 0.9 %. Together they give 1.1 %, or $\qty{0.0003}{N/m}$.

(c) $\qty{0.023}{N/m}$ is within about one standard error of $\qty{0.0233}{N/m}$, so the two agree.

(d) Tate's law sets the weight equal to the pull of the surface, $mg = 2\pi r \gamma$. The density does not come in, since the law gives a mass and not a volume. The density changes the volume of the drop, and so a little the part that stays on the tip.
:::
