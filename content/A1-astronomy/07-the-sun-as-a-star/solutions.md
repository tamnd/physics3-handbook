---
title: Solutions
---

## Check yourself

::: answer chk:str-ready
1. $F = \qty{100}{W} / (4\pi \times (\qty{2.0}{m})^2) = \qty{1.99}{W/m^2}$.
2. One astronomical unit is exactly $\qty{149597870700}{m}$, and light crosses it in $\const[4]{au} / \const[4]{c} = \qty{499.0}{s}$, a little over 8 minutes.
3. $M = 4\pi^2 a^3 / (G T^2)$.
4. The power goes as $T^4$, so doubling $T$ gives $2^4 = 16$ times as much, $\qty{7340}{W/m^2}$.
5. $U = -GMm/r$. It is zero far away, and work must be done to pull the mass away from the ball to that distance, so at $r$ the energy is below zero.
6. $E = \qty{1e-3}{kg} \times (\const{c})^2 = \qty{9.0e13}{J}$.
:::

::: answer chk:str-solar-constant
1. The air takes away all the ultraviolet below about $\qty{300}{nm}$ and whole bands of the infrared, so no measurement on the ground can see them. Its water vapour also changes during the day, so the line back to zero air mass is not exact.
2. $F = \qty{68.0e-3}{W} / \qty{0.500e-4}{m^2} = \qty{1360}{W/m^2}$.
3. $L_\odot = \qty{2.8123e23}{m^2} \times \qty{1365.4}{W/m^2} = \qty{3.840e26}{W}$, 0.34 percent above the value of the TIM.
4. More. The flux goes as $1/r^2$, so it is larger by $(1.0167/0.9833)^2 = 1.069$, or 6.9 percent, in early January than in early July.
5. The same luminosity. On Mars the flux is smaller by $1.524^2$, $\qty{586}{W/m^2}$, but the sphere of radius 1.524 au through Mars is larger by the same factor. The product does not depend on the distance.
:::

::: answer chk:str-size-mass-temp
1. For the same small angle the radius grows with the distance, so the radius of the Sun is 389 times that of the Moon. Indeed $389 \times \qty{1737}{km} = \qty{676000}{km}$, close to $R_\odot$; the two angles are only nearly equal.
2. Smaller. The angle goes as $1/d$, so it is smaller by the factor $1/1.017$, by 1.7 percent.
3. The orbits give the product $GM_\odot$ to ten figures, but $G$ is known only to 22 parts in a million. Dividing by $G$ gives $M_\odot$ the larger error of $G$.
4. $L \propto T_\mathrm{eff}^4$ for the same radius, so it is $2^4 = 16$ times as luminous.
5. $L = 4\pi R^2 \sigma T_\mathrm{eff}^4$ stays the same while $R^2$ grows by 4, so $T_\mathrm{eff}^4$ falls by 4 and $T_\mathrm{eff}$ by $\sqrt{2}$: $\qty{5772}{K}/\sqrt{2} = \qty{4081}{K}$.
:::

::: answer chk:str-energy-source
1. For small $t$, $e^{\lambda t} - 1 \approx \lambda t$, so the slope tends to $\lambda_5/(k\lambda_8) = 9.8485/(137.88 \times 1.55125) = 0.0460$. A young body lies on a nearly flat line.
2. An iron meteorite holds almost no uranium, so $\mu$ is nearly zero and its lead has hardly grown since it formed. Its ratios are those of the start, $x_0$ and $y_0$.
3. A carbon atom has the mass $12 \times \qty{1.6605e-27}{kg} = \qty{1.993e-26}{kg}$, so it gives $\qty{3e7}{J/kg} \times \qty{1.993e-26}{kg} = \qty{6.0e-19}{J}$, or $\qty{3.7}{eV}$.
4. $t_\mathrm{KH} = GM^2/(RL)$ is inversely proportional to $L$, so it is ten times shorter.
5. In a year the angular radius would shrink by $\qty{74}{m}/\qty{1}{au}$, $5 \times 10^{-10}$ radian or $\qty{1e-4}{″}$. A century gives $\qty{0.01}{″}$, far below what a telescope of the time could measure on the edge of the Sun.
6. $\Delta m = L_\odot / c^2 = \qty{3.828e26}{W} / (\const{c})^2 = \qty{4.26e9}{kg}$ each second, over four million tonnes.
:::

::: answer chk:str-fusion
1. The barrier goes as the product of the two charges. Carbon has six protons, so at the same distance the energy of the repulsion is six times that between two protons.
2. The first step, in which two protons make a deuteron. One proton must turn into a neutron, and only the weak force can do that.
3. Four protons, and two neutrinos come out.
4. $(4.0291 - 4.0015)/4.0291 = 0.0069$, or 0.7 percent.
5. The lifetime goes as $M/L$: $2/16 \times \qty{1.05e10}{yr} = \qty{1.3e9}{yr}$.
:::

::: answer chk:str-interior
1. Each layer must carry the weight of all the layers above it. The deeper the layer, the more gas lies above, so the pressure grows inward (@eq:str-hydrostatic).
2. $P_\mathrm{c} \approx GM^2/R^4$, so half the radius gives $2^4 = 16$ times the pressure.
3. The time goes as $R^2/(\ell c)$, so half the step doubles it.
4. The neutrinos of the first step have at most $\qty{0.42}{MeV}$, below the $\qty{0.814}{MeV}$ that chlorine needs.
5. The reaction that sees only electron neutrinos found a third of the predicted flux of boron-8. The reaction that sees all three kinds found the whole flux. So the Sun makes all the neutrinos of the model, and two thirds change kind on the way.
:::

## Problems

::: answer exr:str-langley
(a) $\tau = 0.190$ for each air mass and $F_0 = \qty{1340}{W/m^2}$. (b) 0.83. (c) The ultraviolet and parts of the infrared never reach the ground, and the air changes during the morning.
:::

::: solution exr:str-langley
(a) $\ln F$ falls by $\ln(1067/758) = 0.342$ from $X = 1.20$ to $X = 3.00$, so $\tau = 0.342/1.80 = 0.190$. A fit to all four points gives the same. Back at $X = 0$, $F_0 = \qty{1067}{W/m^2} \times e^{0.190 \times 1.20} = \qty{1340}{W/m^2}$. (b) With the Sun overhead $X = 1$, and $e^{-0.190} = 0.83$ of the light reaches the ground. (c) The method follows back only the light that partly gets through. The ultraviolet below about $\qty{300}{nm}$ and the strongest bands of water vapour in the infrared are taken out completely at every air mass, so they are missing from $F_0$. And if the water vapour or the haze changes while the Sun rises, $\tau$ is not the same for all the readings, and the line is not straight.
:::

::: answer exr:str-pouillet
(a) $\qty{890}{W/m^2}$. (b) Too low. (c) 9.6 percent.
:::

::: solution exr:str-pouillet
(a) The water takes in $\qty{500}{J/K} \times \qty{4.2}{K} = \qty{2100}{J}$ in $\qty{300}{s}$, or $\qty{7.0}{W}$. The face has the area $\qty{7.85e-3}{m^2}$, so the flux is $\qty{7.0}{W} / \qty{7.85e-3}{m^2} = \qty{890}{W/m^2}$. (b) Part of the power of the sunlight leaves the box as heat to the air and does not warm the water. The water warms more slowly than the sunlight by itself would make it, and the flux comes out too low. Pouillet corrected for this by watching the box cool in the shade, but not perfectly. (c) $(1361 - 1230)/1361 = 0.096$, 9.6 percent.
:::

::: answer exr:str-aperture
(a) $\qty{7.98}{mm}$ and $\qty{68.0}{mW}$. (b) 15 parts in a million, $\qty{0.12}{\micro m}$. (c) 15 parts in a million.
:::

::: solution exr:str-aperture
(a) $A = \pi D^2/4$ gives $D = \sqrt{4 \times \qty{0.500e-4}{m^2}/\pi} = \qty{7.98e-3}{m}$. The power is $\qty{1361}{W/m^2} \times \qty{0.500e-4}{m^2} = \qty{68.0}{mW}$. (b) The area goes as $D^2$, so its relative error is twice that of $D$. For 30 parts in a million in $A$, $D$ must be known to 15 parts in a million, $15 \times 10^{-6} \times \qty{7.98}{mm} = \qty{0.12}{\micro m}$, a few hundred atoms. (c) $\qty{1e-6}{W} / \qty{68.0e-3}{W} = 1.5 \times 10^{-5}$. The electrical side is as good as the area must be, and neither may be worse.
:::

::: answer exr:str-year
(a) About $\qty{1408}{W/m^2}$ in early January and $\qty{1317}{W/m^2}$ in early July. (b) $e = 0.0167$. (c) $\qty{0.19}{W/m^2}$ more, less than the uncertainty of the TIM.
:::

::: solution exr:str-year
(a) The curve peaks near 3 January at about $\qty{1408}{W/m^2}$ and is lowest near 4 July at about $\qty{1317}{W/m^2}$. (b) The ratio of the two is $(1 + e)^2/(1 - e)^2$, so $(1 + e)/(1 - e) = \sqrt{1408/1317} = 1.0340$. Then $e = 0.0340/2.0340 = 0.0167$. (c) The mean flux is $\qty{1361}{W/m^2}/\sqrt{1 - 0.0167^2} = \qty{1361}{W/m^2} \times 1.00014$, larger by $\qty{0.19}{W/m^2}$. That is less than the $\qty{0.5}{W/m^2}$ of the TIM, but large enough that the solar constant must say that it is the flux at $\qty{1}{au}$ and not the mean over a year.
:::

::: answer exr:str-earth-share
(a) About $\qty{3.4e3}{s}$, an hour. (b) For example: the Earth reflects about 30 percent of the sunlight, and the air takes in a part. Most of the rest falls on the oceans, and no panel turns it all into useful energy.
:::

::: solution exr:str-earth-share
(a) $t = \qty{6e20}{J} / \qty{1.74e17}{W} = \qty{3.4e3}{s}$, about one hour. One hour of the sunlight that the Earth intercepts matches a year of the energy that people use. (b) About 30 percent of the sunlight is reflected back to space by clouds, ice and the ground, and the air absorbs another part. Most of the rest falls on the oceans. And a solar panel turns only about a fifth of the light that falls on it into electricity.
:::

::: answer exr:str-angle-year
(a) $\qty{6.958e8}{m}$ and $\qty{6.957e8}{m}$; yes. (b) $e = 0.0167$.
:::

::: solution exr:str-angle-year
(a) At perihelion $s_\odot = \qty{16.26}{′} = \qty{4.730e-3}{rad}$, and $R_\odot = \qty{4.730e-3}{rad} \times 0.9833 \times \const{au} = \qty{6.958e8}{m}$. At aphelion $s_\odot = \qty{15.725}{′} = \qty{4.574e-3}{rad}$, and $R_\odot = \qty{4.574e-3}{rad} \times 1.0167 \times \const{au} = \qty{6.957e8}{m}$. They agree to within the rounding of the angles. (b) The angle goes as $1/d$, so the ratio of the angles is $(1 + e)/(1 - e) = 32.52/31.45$. Then $e = (32.52 - 31.45)/(32.52 + 31.45) = 1.07/63.97 = 0.0167$.
:::

::: answer exr:str-surface-gravity
(a) $\qty{274}{m/s^2}$, 28 times. (b) $\qty{618}{km/s}$. (c) $\qty{1.92e4}{N}$.
:::

::: solution exr:str-surface-gravity
(a) $g = GM_\odot/R_\odot^2 = \qty{1.3271e20}{m^3/s^2} / (\qty{6.957e8}{m})^2 = \qty{274}{m/s^2}$, and $274/9.81 = 27.9$. (b) $\sqrt{2 \times \qty{1.3271e20}{m^3/s^2} / \qty{6.957e8}{m}} = \qty{6.18e5}{m/s} = \qty{618}{km/s}$. (c) $\qty{70}{kg} \times \qty{274}{m/s^2} = \qty{1.92e4}{N}$, the weight of nearly two tonnes on the Earth.
:::

::: answer exr:str-hot-star
(a) $\qty{9900}{K}$. (b) $\qty{293}{nm}$, in the ultraviolet.
:::

::: solution exr:str-hot-star
(a) By @eq:str-teff, $T_\mathrm{eff} \propto L^{1/4} R^{-1/2}$, so $T_\mathrm{eff} = \qty{5772}{K} \times 25^{1/4} / 1.7^{1/2} = \qty{5772}{K} \times 2.236/1.304 = \qty{9900}{K}$. (b) $\lambda = \qty{2.898e-3}{m K} / \qty{9900}{K} = \qty{293}{nm}$, in the ultraviolet. The visible part of its light falls more steeply from blue to red than for the Sun, and the star looks blue-white.
:::

::: answer exr:str-black-earth
(a) $\qty{278}{K}$. (b) $\qty{278}{K}$ again. (c) $\qty{255}{K}$, $\qty{-18}{°C}$. The air keeps the ground warmer: gases such as water vapour and carbon dioxide absorb the infrared that the ground sends out.
:::

::: solution exr:str-black-earth
(a) The sphere of radius $r$ takes in $\pi r^2 F$ and sends out $4\pi r^2 \sigma T^4$. In balance the two are equal, so $T^4 = F/(4\sigma)$. At $\qty{1}{au}$, $T = (\qty{1361}{W/m^2} / (4 \times \const{sigma}))^{1/4} = \qty{278}{K}$. (b) The flux at $d$ is $F = L_\odot/(4\pi d^2) = R_\odot^2 \sigma T_\mathrm{eff}^4/d^2$ by @eq:str-luminosity-radius. Then $T^4 = T_\mathrm{eff}^4 R_\odot^2/(4 d^2)$, and $T = T_\mathrm{eff}\sqrt{R_\odot/(2d)}$. With the numbers, $\qty{5772}{K} \times \sqrt{\qty{6.957e8}{m}/(2 \times \const{au})} = \qty{5772}{K} \times 0.04822 = \qty{278}{K}$. (c) It takes in 0.70 of the light, so $T = \qty{278.3}{K} \times 0.70^{1/4} = \qty{254.6}{K}$, about $\qty{255}{K}$. The ground is some $\qty{33}{K}$ warmer: the air lets the sunlight through but absorbs much of the infrared from the ground and sends part of it back, the greenhouse effect.
:::

::: answer exr:str-isochron-fit
(a) 0.603. (b) 0.5571, 0.5967 and 0.6393; the age is $\qty{4.51e9}{yr}$. (c) About $\qty{1.4e7}{yr}$.
:::

::: solution exr:str-isochron-fit
(a) The means are $\bar x = 21.61$ and $\bar y = 17.46$. The slope $\sum (x - \bar x)(y - \bar y) / \sum (x - \bar x)^2$ is 0.6026. Nuevo Laredo, far from the others, sets most of it: the line through it and the mean of the two iron meteorites has the slope 0.601. (b) For $t = \qty{4.5e9}{yr}$, $\lambda_5 t = 4.432$ and $\lambda_8 t = 0.6981$, so the right side is $(e^{4.432} - 1)/(137.88 \times (e^{0.6981} - 1)) = 83.09/139.25 = 0.5967$. In the same way it is 0.5571 for 4.4 and 0.6393 for 4.6 billion years. The slope 0.6026 lies $0.0059/0.0426 = 0.14$ of the way from 4.5 to 4.6, so $t = \qty{4.51e9}{yr}$. (c) The slope grows by 0.0426 for each 100 million years, so 1 percent of it, 0.0060, is 14 million years, 0.3 percent of the age. The age is much less sensitive than the slope, because $e^{\lambda_5 t}$ grows fast.
:::

::: answer exr:str-meteors
(a) $\qty{1.91e11}{J/kg}$, 6400 times coal. (b) $\qty{2.0e15}{kg}$ each second, $\qty{6.3e22}{kg}$ each year, 0.86 masses of the Moon. (c) 146 masses of the Sun.
:::

::: solution exr:str-meteors
(a) A mass falling from far away to the surface gains the kinetic energy $GM_\odot/R_\odot = \qty{1.3271e20}{m^3/s^2} / \qty{6.957e8}{m} = \qty{1.91e11}{J}$ per kilogram, $1.91 \times 10^{11}/(3 \times 10^7) = 6400$ times coal. (b) $\qty{3.828e26}{W} / \qty{1.91e11}{J/kg} = \qty{2.0e15}{kg/s}$, and over a year $\qty{6.3e22}{kg}$, 0.86 of the mass of the Moon each year. (c) $\qty{6.3e22}{kg} \times 4.57 \times 10^9 = \qty{2.9e32}{kg}$, 146 masses of the Sun. The Sun would have grown far beyond its mass, and the pull on the planets would have changed their years. No such rain of matter is seen.
:::

::: answer exr:str-kh-stars
(a) About $\qty{1.3e5}{yr}$. (b) About $\qty{1.3e9}{yr}$. (c) The small star. The massive stars need a lasting fuel the most.
:::

::: solution exr:str-kh-stars
(a) $t_\mathrm{KH} \propto M^2/(RL)$, so the factor is $10^2/(5 \times 5000) = 0.004$, and $t_\mathrm{KH} = 0.004 \times \qty{3.14e7}{yr} = \qty{1.3e5}{yr}$. (b) $0.2^2/(0.2 \times 0.005) = 40$, and $t_\mathrm{KH} = \qty{1.3e9}{yr}$. (c) The small star could shine on gravity by itself for over a billion years, still short of the age of the Solar System. A massive star would use up its gravitational energy in a hundred thousand years, so it needs a fuel that lasts most of all.
:::

::: answer exr:str-condensed
(a) $m(r) = 4\pi\rho_\mathrm{c}(r^3/3 - r^4/(4R))$. (b) $U = -\frac{26}{35} GM^2/R$. (c) 0.743 against 0.600, 24 percent more; about $\qty{1.2e7}{yr}$.
:::

::: hint exr:str-condensed
Write $x = r/R$, so that $m = 12M(x^3/3 - x^4/4)$ and $\mathrm{d}m = 12M x^2(1 - x)\, \mathrm{d}x$. The shell at $r$ adds $-G m\, \mathrm{d}m/r$. Multiply out the powers of $x$ before you integrate from 0 to 1.
:::

::: solution exr:str-condensed
(a) $m(r) = \int_0^r 4\pi r'^2 \rho_\mathrm{c}(1 - r'/R)\, \mathrm{d}r' = 4\pi\rho_\mathrm{c}(r^3/3 - r^4/(4R))$. At $r = R$ this is $4\pi\rho_\mathrm{c} R^3 (1/3 - 1/4) = \pi\rho_\mathrm{c} R^3/3$. (b) Put $x = r/R$. Then $m = 12M(x^3/3 - x^4/4)$ and $\mathrm{d}m = 12M x^2(1 - x)\, \mathrm{d}x$. The shells add up to
$$ U = -\int \frac{G m\, \mathrm{d}m}{r} = -\frac{144\, G M^2}{R} \int_0^1 \left( \frac{x^4}{3} - \frac{x^5}{4} \right)(1 - x)\, \mathrm{d}x . $$
The integral is $\frac{1}{15} - \frac{1}{18} - \frac{1}{24} + \frac{1}{28} = \frac{13}{2520}$, and $144 \times 13/2520 = 26/35$. (c) $26/35 = 0.743$, 24 percent more than $3/5$: the mass near the centre is closer together and more bound. Half of $|U|$ is $\frac{13}{35} GM^2/R$, so the Sun could shine for $0.371\, t_\mathrm{KH} = \qty{1.2e7}{yr}$. The real Sun is even more condensed, and its factor is larger still.
:::

::: answer exr:str-barrier-heat
(a) $\qty{8.3e9}{K}$. (b) About 530 times. (c) Tunnelling through the wall.
:::

::: solution exr:str-barrier-heat
(a) $T = U/k_\mathrm{B} = \qty{1.15e-13}{J} / \const{k_B} = \qty{8.3e9}{K}$. (b) $8.3 \times 10^9 / 1.56 \times 10^7 = 530$. (c) Quantum physics lets a proton pass through the wall with less energy than its top. The chance is small, but the Sun has so many protons that enough of them fuse.
:::

::: answer exr:str-pp-energy
(a) $\qty{26.73}{MeV}$. (b) 0.712 percent. (c) $\qty{6.40e14}{J/kg}$, 21 million times coal.
:::

::: solution exr:str-pp-energy
(a) $\Delta m = 4 \times \qty{1.00782503}{u} - \qty{4.00260325}{u} = \qty{0.02869687}{u}$, and $0.02869687 \times \qty{931.494}{MeV} = \qty{26.73}{MeV}$. (b) $0.02869687/4.03130012 = 0.00712$. (c) A kilogram of hydrogen gives $0.00712 \times \qty{1}{kg} \times (\const{c})^2 = \qty{6.40e14}{J}$. Coal gives $\qty{3e7}{J/kg}$, so fusion gives about 21 million times as much.
:::

::: answer exr:str-ms-lifetimes
(b) $\qty{5.9e10}{yr}$, $\qty{1.9e9}{yr}$ and $\qty{3.3e7}{yr}$. (c) Only the star of 0.5 solar masses.
:::

::: solution exr:str-ms-lifetimes
(a) The fuel goes as $M$ and the rate of burning as $L \propto M^{3.5}$, so $t \propto M/M^{3.5} = M^{-2.5}$. (b) $t = \qty{1.05e10}{yr} \times (M/M_\odot)^{-2.5}$: $0.5^{-2.5} = 5.66$ gives $\qty{5.9e10}{yr}$, $2^{-2.5} = 0.177$ gives $\qty{1.9e9}{yr}$, and $10^{-2.5} = 0.00316$ gives $\qty{3.3e7}{yr}$. (c) Only the small star lasts longer than 13 billion years. Stars of the Sun's mass that formed then have already left the main sequence.
:::

::: answer exr:str-model-balance
(a) $\qty{-7.30e5}{Pa/m}$. (b) $\qty{7.30e5}{Pa/m}$. (c) Yes, to better than 0.1 percent.
:::

::: solution exr:str-model-balance
(a) $\mathrm{d}r = 0.010 \times \qty{6.9598e8}{m} = \qty{6.96e6}{m}$, and $\mathrm{d}P/\mathrm{d}r = (\qty{3.926e13}{Pa} - \qty{4.434e13}{Pa}) / \qty{6.96e6}{m} = \qty{-7.30e5}{Pa/m}$. (b) $m = 0.9175 \times \qty{1.989e30}{kg} = \qty{1.825e30}{kg}$ and $r = 0.545 \times \qty{6.9598e8}{m} = \qty{3.793e8}{m}$, so $G m \rho / r^2 = \const{G} \times \qty{1.825e30}{kg} \times \qty{862}{kg/m^3} / (\qty{3.793e8}{m})^2 = \qty{7.30e5}{Pa/m}$. (c) The two sides agree to within the rounding of the table, better than 0.1 percent. The model was built to obey @eq:str-hydrostatic, and the check shows that the table was read correctly.
:::

::: answer exr:str-photon-walk
(a) $4.8 \times 10^{21}$ steps, about 5100 years. (b) $4.8 \times 10^{25}$ steps, about 510 000 years. (c) About $\qty{0.3}{mm}$.
:::

::: solution exr:str-photon-walk
(a) $N = (R_\odot/\ell)^2 = (\qty{6.957e8}{m}/\qty{0.01}{m})^2 = 4.8 \times 10^{21}$, and $t = R_\odot^2/(\ell c) = (\qty{6.957e8}{m})^2 / (\qty{0.01}{m} \times \const{c}) = \qty{1.6e11}{s}$, about 5100 years. (b) A step 100 times shorter needs $100^2$ times as many steps, $4.8 \times 10^{25}$, and takes 100 times as long, about 510 000 years. (c) The time goes as $1/\ell$, so 170 000 years needs $\ell = \qty{1}{mm} \times 51\,000/170\,000 = \qty{0.3}{mm}$.
:::

::: answer exr:str-homestake
(a) $2.16 \times 10^{30}$. (b) About 0.48 atoms each day. (c) The argon decays; after a few half-lives as much decays as is made.
:::

::: hint exr:str-homestake
Find the moles of $\mathrm{C_2Cl_4}$ first; each molecule holds four chlorine atoms. One SNU on $N$ atoms gives $10^{-36} N$ captures each second, and a day has $\qty{86400}{s}$.
:::

::: solution exr:str-homestake
(a) $\qty{615e6}{g} / \qty{165.8}{g/mol} = \qty{3.71e6}{mol}$ of molecules, with four chlorine atoms each, so $\qty{1.484e7}{mol}$ of chlorine. Of it $0.242 \times 1.484 \times 10^7 \times 6.022 \times 10^{23} = 2.16 \times 10^{30}$ atoms are chlorine-37. (b) $2.56 \times 10^{-36} \times 2.16 \times 10^{30} = 5.53 \times 10^{-6}$ each second, or 0.48 each day. (c) The argon decays while it gathers. After a few half-lives as many atoms decay each day as are made, so the count settles at about $0.48 \times 35/\ln 2 = 24$ atoms, and waiting longer adds nothing. Davis swept the tank every two months or so.
:::

::: answer exr:str-sno
(a) 0.35. (b) $\qty{3.33e6}{cm^-2 s^-1}$. (c) Yes: 5.09 against 5.46, within the errors.
:::

::: solution exr:str-sno
(a) $1.76/5.09 = 0.35$, about a third. (b) $\qty{5.09e6}{cm^-2 s^-1} - \qty{1.76e6}{cm^-2 s^-1} = \qty{3.33e6}{cm^-2 s^-1}$. (c) $5.09/5.46 = 0.93$. The prediction has an error of 12 percent, $\qty{0.66e6}{cm^-2 s^-1}$, and the measurement about 12 percent too, so the difference of 7 percent is well within them. The Sun makes as many neutrinos as the model says.
:::
