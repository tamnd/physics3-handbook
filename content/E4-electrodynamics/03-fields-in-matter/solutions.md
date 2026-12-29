---
title: Solutions
---

## Check yourself

::: answer chk:fim-ready
1. The field in the slab is $\sigma/(4\varepsilon_0)$, the polarization is $\varepsilon_0(\kappa - 1)E = \tfrac34\sigma$, and the bound charge is $\mp\tfrac34\sigma$, negative on the face next to the positive plate.
2. $\oint\mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int\nabla\cdot\mathbf{F}\,\mathrm{d}V$ for any closed surface and the volume inside it. Gauss's law then reads $\int(\varepsilon_0\nabla\cdot\mathbf{E} - \rho)\,\mathrm{d}V = 0$ for every volume, so $\varepsilon_0\nabla\cdot\mathbf{E} = \rho$ at each point.
3. $V = \mathbf{p}\cdot\mathbf{r}/(4\pi\varepsilon_0r^3)$.
4. $\mathbf{p} = 4\pi\varepsilon_0a^3\mathbf{E}_0$, and the field at the pole is $3E_0$, along the surface normal.
5. $p^2E/(3k_\mathrm{B}T)$, from the mean $\langle\cos\theta\rangle = pE/(3k_\mathrm{B}T)$.
:::

::: answer chk:fim-polarization
1. $\rho_\mathrm{b} = -\mathrm{d}P/\mathrm{d}x = -P_0/d$ through the slab. On the face at $x = d$ the normal is $+\hat{\mathbf{x}}$ and $\sigma_\mathrm{b} = P_0$; on the face at $x = 0$, $\mathbf{P} = 0$ and $\sigma_\mathrm{b} = 0$. Per area of the faces the total is $-(P_0/d)d + P_0 = 0$.
2. At the equator the surface charge $P\cos\theta$ is zero, so the normal part of the field does not jump, and the part along the surface never jumps. Directly, the field inside is $-\mathbf{P}/3\varepsilon_0$, and the dipole field just outside the equator is $-\mathbf{p}/(4\pi\varepsilon_0a^3) = -\mathbf{P}/3\varepsilon_0$, the same.
3. All of it is on the two end faces, $+P$ on one and $-P$ on the other, and none on the curved side. Near the middle the two ends are far away and act almost as two point charges. The field is small, about $(P/\varepsilon_0)(2R^2/L^2)$ for a cylinder of radius $R$ and length $L \gg R$, and $\mathbf{D}$ there is almost $\mathbf{P}$.
:::

::: answer chk:fim-displacement
1. In the glass the part along the surface is \qty{500}{V/m} and the normal part is \qty{866}{V/m}. In the air the part along the surface is the same, and the normal part is 6 times larger, \qty{5196}{V/m}. The field in the air is \qty{5220}{V/m} at $5.50°$ to the normal, as @eq:fim-refraction gives with $\tan\theta = \tan 30°/6$.
2. $D = \qty{2}{\micro C/m^2}$, the free charge per area. $E = D/(3\varepsilon_0) = \qty{7.53e4}{V/m}$, and $P = D - \varepsilon_0E = \tfrac23D = \qty{1.33}{\micro C/m^2}$.
3. No. $\mathbf{D}$ has no divergence, but it has a curl at the sides of the bar, where the part of $\mathbf{P}$ along the surface drops to zero. The lines of $\mathbf{D}$ have no ends: they run along the bar inside and close round through the air outside, as the lines of $\mathbf{B}$ do round a bar magnet. The lines of $\mathbf{E}$ start on the bound charge at one end and stop on the other end.
:::

::: answer chk:fim-linear
1. By @eq:fim-dielectric-sphere, $E = 3/(4.25) \times \qty{1000}{V/m} = \qty{706}{V/m}$, and $P = \varepsilon_0 \times 1.25 \times \qty{706}{V/m} = \qty{7.81e-9}{C/m^2}$.
2. The part along the surface stays $E_0/\sqrt2$, and the normal part falls to $E_0/(4\sqrt2)$. The field inside is $0.729E_0$, at $\arctan 4 = 76.0°$ to the normal.
3. At fixed charge, $C$ grows as the dielectric enters, so $V = Q/C$ falls. The work on the dielectric comes from the stored energy $Q^2/2C$, which falls by the same amount.
:::

::: answer chk:fim-microscopic
1. With $n = \qty{2.503e25}{m^{-3}}$ as in @ex:fim-noble, $\alpha/4\pi\varepsilon_0 = 3(\varepsilon_\mathrm{r} - 1)/[4\pi n(\varepsilon_\mathrm{r} + 2)] = \qty{1.742e-30}{m^3}$.
2. For the gas, $(\varepsilon_\mathrm{r} - 1)/(\varepsilon_\mathrm{r} + 2) = 1.724 \times 10^{-4}$. For the liquid this is 840 times larger, $x = 0.1448$, and $\varepsilon_\mathrm{r} = (1 + 2x)/(1 - x) = 1.508$. The rule without the local field would give $1 + 3x = 1.434$.
3. The turning part $p^2/(3k_\mathrm{B}T)$ falls as the thermal motion grows, while the stretching part $\alpha$ of the electrons does not depend on the temperature. A gas of non-polar molecules has only the second.
:::

::: answer chk:fim-magnetization
1. $\nabla\times(ks\,\hat{\boldsymbol{\phi}}) = (1/s)\,\mathrm{d}(s \cdot ks)/\mathrm{d}s\,\hat{\mathbf{z}} = 2k\,\hat{\mathbf{z}}$, so $\mathbf{J}_\mathrm{b} = 2k\,\hat{\mathbf{z}}$. On the surface $\mathbf{K}_\mathrm{b} = ka\,\hat{\boldsymbol{\phi}}\times\hat{\mathbf{s}} = -ka\,\hat{\mathbf{z}}$. The total along the cylinder is $2k\pi a^2 - ka \cdot 2\pi a = 0$.
2. $\tan\theta_\text{iron} = 2000\tan 30° = 1155$, so the field in the iron is at $89.95°$ to the normal, almost along the face.
3. On the two end faces, $+M$ on the north face and $-M$ on the south face, none on the sides. At the centre $\mathbf{H}$ points from the north face toward the south face, against $\mathbf{M}$.
:::

::: answer chk:fim-demagnetization
1. $B = \tfrac23\mu_0M = \qty{0.80}{T}$ and $\mu_0H = -\tfrac13\mu_0M = \qty{-0.40}{T}$ inside. Just outside the pole $B = \qty{0.80}{T}$, since $B_\perp$ does not jump.
2. $\tfrac13 + \tfrac13 + \tfrac13 = 1$. A long cylinder has $N_\mathrm{d} = 0$ along its axis, and the two axes across it are equal, so each has $\tfrac12$.
3. The magnet with $N_\mathrm{d} = 0.9$ has the reverse field $0.9M$ inside, nine times that of the other, and it works closer to the knee of its loop, so it is closer to losing its magnetization.
:::

::: answer chk:fim-oil-lab
1. The plates and the gap set $C_\mathrm{a}$, and both the slope and the intercept of the line are in proportion to $C_\mathrm{a}$, so it cancels in their ratio. $C_\mathrm{L}$ adds to the intercept but not to the slope, so it must be taken away from the intercept.
2. At $f = 0.600$ the line gives $\qty{220.5}{pF} + 0.600 \times \qty{405.9}{pF} = \qty{464}{pF}$.
3. Too small: $1 + 405.9/220.5 = 2.84$, lower by 0.13.
:::

## Exercises

::: answer exr:fim-radial
(a) $\rho_\mathrm{b} = -3P_0/a$ and $\sigma_\mathrm{b} = P_0$. (b) $\mathbf{E} = -\mathbf{P}/\varepsilon_0$ inside and zero outside. (c) $\mathbf{P}$ has no curl, and neither does $\mathbf{D}$.
:::

::: solution exr:fim-radial
(a) $\rho_\mathrm{b} = -\frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\bigl(r^2P_0r/a\bigr) = -3P_0/a$, uniform. On the surface $\sigma_\mathrm{b} = P_0$. The total is $-(3P_0/a)\tfrac43\pi a^3 + P_0 \cdot 4\pi a^2 = 0$.

(b) Inside, a sphere of radius $r$ encloses $-4\pi P_0r^3/a$, so $\mathbf{E} = -P_0r/(\varepsilon_0a)\,\hat{\mathbf{r}} = -\mathbf{P}/\varepsilon_0$. Outside the enclosed charge is zero and $\mathbf{E} = 0$.

(c) $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} = 0$ inside, and $\varepsilon_0\mathbf{E} = 0$ outside. Here $\mathbf{P}$ is radial, so it has no curl, and its part along the surface is zero, so it has no curl at the surface either. A field with no divergence and no curl that vanishes far away is zero. The uniform $\mathbf{P}$ of a sphere has a part along the surface that drops to zero there, a curl spread over the surface, and $\mathbf{D}$ follows it (@sec:fim-displacement).
:::

::: answer exr:fim-bar
(c) 0.950, 0.293 and 0.0194, against $\tfrac13$ for the sphere. (d) \qty{1.02e6}{V/m}, against $\mathbf{P}$, and $D = \qty{9.95e-7}{C/m^2}$, along it.
:::

::: solution exr:fim-bar
(a) On the two end faces only, $+P$ on the face that $\mathbf{P}$ points out of and $-P$ on the other.

(b) A disc of charge $\sigma$ and radius $R$ makes the field $(\sigma/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ on its axis, at the distance $z$, pointing away from it. At the centre, $z = L/2$ from each face. The positive face pushes the field away from itself, against $\mathbf{P}$, and the negative face pulls it toward itself, also against $\mathbf{P}$. The two add to $-(P/\varepsilon_0)\bigl(1 - L/\sqrt{L^2 + 4R^2}\bigr)$.

(c) 0.950 for $L = R/10$, 0.293 for $L = 2R$, and 0.0194 for $L = 10R$. A thin disc has almost the field $P/\varepsilon_0$ of a slab, and a long bar almost none. A cylinder as long as it is wide, with 0.293, is close to the sphere's $\tfrac13$.

(d) Here $L/2R = 0.1$, and the factor is $1 - 1/\sqrt{101} = 0.900$. The field at the centre is $0.900 \times \qty{10e-6}{C/m^2}/\varepsilon_0 = \qty{1.02e6}{V/m}$, against $\mathbf{P}$. $D = P - \varepsilon_0E = 0.0995P = \qty{9.95e-7}{C/m^2}$, along $\mathbf{P}$. Just outside the middle of a face the field is much smaller, since the normal part of $\mathbf{D}$ is continuous: $E = D/\varepsilon_0 = \qty{1.1e5}{V/m}$. It is larger only near the rim. The bound charge of the faces stays, and ions of the air are drawn to the charged faces and soon cover them.
:::

::: answer exr:fim-air-gap
(a) $D = \qty{2.41e-5}{C/m^2}$, \qty{0.455}{MV/m} in the glass and \qty{2.73}{MV/m} in the air. (b) \qty{2.41e-7}{C}, $\mp\qty{2.01e-5}{C/m^2}$ and \qty{241}{pF}. (c) \qty{531}{pF}; the air is near breakdown.
:::

::: solution exr:fim-air-gap
(a) With no free charge in the gap, $D$ is the same in the glass and in the air. The voltage is $D(\qty{0.20}{mm}/\varepsilon_0 + \qty{1.0}{mm}/6\varepsilon_0) = \qty{1000}{V}$, so $D = \qty{2.41e-5}{C/m^2}$. The field in the air is $D/\varepsilon_0 = \qty{2.73}{MV/m}$, and in the glass \qty{0.455}{MV/m}.

(b) The free charge is $DA = \qty{2.41e-7}{C}$. The glass has $P = D(1 - 1/6) = \qty{2.01e-5}{C/m^2}$, and its faces carry $\mp\qty{2.01e-5}{C/m^2}$, negative on the face toward the positive plate. The capacitance is \qty{241}{pF}.

(c) Filled with glass the capacitor has \qty{531}{pF} and the field in the glass is \qty{1.0}{MV/m}. The thin layer of air takes \qty{0.55}{kV} of the \qty{1}{kV}, and its field is near the breakdown of air, so it may spark while the glass is far from its limit. A layer in series with a small permittivity takes the field. In the oil capacitor the straws hold the gap, but any air left between the plates, a bubble or an unfilled corner, lowers $C$ and carries the largest field.
:::

::: answer exr:fim-cable
(b) $-\tfrac34\lambda/(2\pi a)$, $+\tfrac14\lambda/(2\pi c)$ and $+\tfrac12\lambda/(2\pi b)$. (c) \qty{3.96}{MV/m} in both layers, against \qty{6.21}{MV/m} for one layer. (d) \qty{88.1}{pF/m}.
:::

::: solution exr:fim-cable
(a) Gauss's law for $\mathbf{D}$ on a cylinder of radius $r$ gives $D = \lambda/(2\pi r)$ in both layers, radial. Then $E = \lambda/(2\pi\varepsilon_0\cdot4r)$ in the inner layer and $\lambda/(2\pi\varepsilon_0\cdot2r)$ in the outer one.

(b) The inner layer has $P = \tfrac34D$ and the outer $P = \tfrac12D$. At the wire's surface $\sigma_\mathrm{b} = -\tfrac34\lambda/(2\pi a)$. At $r = c$ the inner layer gives $+\tfrac34D$ and the outer $-\tfrac12D$, so $\sigma_\mathrm{b} = +\tfrac14\lambda/(2\pi c)$. At $r = b$, $\sigma_\mathrm{b} = +\tfrac12\lambda/(2\pi b)$. Per length the three add to $(-\tfrac34 + \tfrac14 + \tfrac12)\lambda = 0$.

(c) The voltage is $(\lambda/2\pi\varepsilon_0)[\ln(c/a)/4 + \ln(b/c)/2] = 0.6314\,\lambda/(2\pi\varepsilon_0)$. The field peaks at $r = a$ in the inner layer and at $r = c$ in the outer one, and since $4a = 2c$ the two peaks are equal: \qty{3.96}{MV/m} at \qty{10}{kV}. A cable of one layer, of any permittivity, has $V/(a\ln(b/a)) = \qty{6.21}{MV/m}$ at the wire.

(d) $C/\ell = 2\pi\varepsilon_0/0.6314 = \qty{88.1}{pF/m}$, between the \qty{69.1}{pF/m} of a single layer with $\varepsilon_\mathrm{r} = 2$ and the \qty{138}{pF/m} of one with $\varepsilon_\mathrm{r} = 4$. The field of a single layer is largest at the wire, where the insulation fails first. A larger permittivity near the wire lowers the field where it would be largest, and here lets the cable carry 1.57 times the voltage at the same peak field.
:::

::: answer exr:fim-cavity
(b) $\sigma_\mathrm{b} = -3\varepsilon_0(\varepsilon_\mathrm{r} - 1)E_0\cos\theta/(2\varepsilon_\mathrm{r} + 1)$. (c) $\tfrac37E_0$ at the poles and $\tfrac97E_0$ on the equator, the largest.
:::

::: solution exr:fim-cavity
(a) Take $V_\text{in} = -Ar\cos\theta$ and $V_\text{out} = -E_0r\cos\theta + B\cos\theta/r^2$. Now the material is outside, so the conditions at $r = a$ are $Aa = E_0a - B/a^2$ and $A = \varepsilon_\mathrm{r}(E_0 + 2B/a^3)$. The first gives $B/a^3 = E_0 - A$, and the second then gives $A(2\varepsilon_\mathrm{r} + 1) = 3\varepsilon_\mathrm{r}E_0$, which is @eq:fim-cavity.

(b) The normal of the material at the wall points into the hole, $-\hat{\mathbf{r}}$. The radial field in the material at $r = a$ is $A\cos\theta/\varepsilon_\mathrm{r} = 3E_0\cos\theta/(2\varepsilon_\mathrm{r} + 1)$, so $\sigma_\mathrm{b} = -\varepsilon_0(\varepsilon_\mathrm{r} - 1)E_r = -3\varepsilon_0(\varepsilon_\mathrm{r} - 1)E_0\cos\theta/(2\varepsilon_\mathrm{r} + 1)$, negative on the upper wall.

(c) With $\varepsilon_\mathrm{r} = 3$ the field in the hole is $\tfrac97E_0$. At the poles the field in the material is normal to the wall, and $D_\perp$ is continuous, so it is $\tfrac97E_0/3 = \tfrac37E_0$. On the equator it lies along the wall, and $E_\parallel$ is continuous, so it is $\tfrac97E_0 = 1.29E_0$, the largest field in the material. A bubble in the oil of a transformer is a weak point for this reason: the field in the bubble is raised, and air breaks down at a lower field than oil.

(d) Divide the second condition by $\varepsilon_\mathrm{r}$. The conditions are then those of a sphere of relative permittivity $1/\varepsilon_\mathrm{r}$ in vacuum, since only the ratio of the two permittivities enters. $3/(1/\varepsilon_\mathrm{r} + 2) = 3\varepsilon_\mathrm{r}/(2\varepsilon_\mathrm{r} + 1)$.
:::

::: answer exr:fim-half-filled
(b) $Q/(8\pi a^2)$ next to the air and $3Q/(8\pi a^2)$ next to the oil. (c) \qty{4.45}{pF}, twice the \qty{2.23}{pF} in air. (d) No.
:::

::: solution exr:fim-half-filled
(a) Let $\mathbf{E} = (k/r^2)\hat{\mathbf{r}}$ in both halves. It has no divergence and no curl away from the centre, so $V = k/r$ obeys Laplace's equation in each half. The flat surface of the oil passes through the centre, so the radial field lies along it, the same on both sides, and the normal part of $\mathbf{D}$ is zero on both sides. The two spheres are surfaces of constant $V$, as conductors must be. All the conditions hold, and by the uniqueness theorem (@sec:bnd-uniqueness) the guess is the answer.

(b) $D = \varepsilon_0k/a^2$ at the inner sphere in the air and $3\varepsilon_0k/a^2$ in the oil, and these are the free charges per area. The total is $2\pi a^2(\varepsilon_0 + 3\varepsilon_0)k/a^2 = 8\pi\varepsilon_0k = Q$. So $\sigma_\mathrm{f} = Q/(8\pi a^2)$ on the upper half and $3Q/(8\pi a^2)$ on the lower half.

(c) $V = k(1/a - 1/b)$ gives $C = 8\pi\varepsilon_0/(1/a - 1/b) = \tfrac12(1 + \varepsilon_\mathrm{r})\,C_0$, with $C_0 = 4\pi\varepsilon_0ab/(b - a) = \qty{2.23}{pF}$ in air. With oil, $C = \qty{4.45}{pF}$. The two halves are capacitors side by side.

(d) No. The free charge itself is not spread evenly; it takes three times the density next to the oil. Here $\mathbf{E}$ has the full symmetry and $\mathbf{D}$ does not, and only the conditions at the surfaces of the oil fix how $\mathbf{D}$ divides.
:::

::: answer exr:fim-cubic
(c) $1.49\,p/(4\pi\varepsilon_0a^3)$ from the six nearest neighbours, against 4.65 for $P/3\varepsilon_0$. (d) Larger: the full sum adds a third to the term of Lorentz, $\mathbf{E}_\text{loc} = \mathbf{E} + 1.33\,\mathbf{P}/3\varepsilon_0$.
:::

::: hint exr:fim-cubic
A dipole $p\hat{\mathbf{z}}$ at $\mathbf{r}$ makes at the origin the part $p(3z^2 - r^2)/(4\pi\varepsilon_0r^5)$ along $z$, and the sign of $\mathbf{r}$ does not change it. In a cubic lattice, the sums of $x^2/r^5$, $y^2/r^5$ and $z^2/r^5$ are equal, since the three axes can trade places.
:::

::: answer exr:fim-optical
(a) \qty{26.44}{cm^3/mol}. (b) \qty{1.70}{cm^3/mol} less than the static value; $n^2 = 2.132$ against 2.238. (c) The motion of the atoms.
:::

::: solution exr:fim-optical
(a) $n^2 = 2.132$, and $(n^2 - 1)/(n^2 + 2) \times \qty{96.50}{cm^3/mol} = \qty{26.44}{cm^3/mol}$.

(b) The static value is larger by \qty{1.70}{cm^3/mol}, or 6 %, and the static $\varepsilon_\mathrm{r}$, 2.238, is above $n^2 = 2.132$.

(c) The electrons follow a field at \qty{5e14}{Hz}, but the atoms do not. The bonds between carbon and chlorine carry a little charge, and a static field stretches and bends them. The atoms are heavy, and their own vibrations are near \qty{1e13}{Hz}, so at the frequency of light they cannot follow, and this part of the polarization is lost. It is 6 % here, and 94 % of the static polarization comes from the electrons.
:::

::: answer exr:fim-water-fit
(a) $a = -31.6$, $b = \qty{32700}{K}$, misfit up to 0.47. (b) $b = \qty{22100}{K}$, misfit up to 5.3. (c) By 14.1 %; $g$ falls by about a tenth.
:::

::: solution exr:fim-water-fit
(a) $a = -31.6$, $b = \qty{32700}{K}$, and the largest misfit is 0.47, as in @fig:fim-water.

(b) With $a = 1.78$, $b = \qty{22100}{K}$, and the largest misfit is 5.3. The data lie 4.9 above the curve at \qty{0.1}{°C} and 5.3 below it at \qty{99}{°C}: the permittivity falls faster than $1/T$.

(c) $(\varepsilon_\mathrm{r} - 1.78)T$ falls from \qty{23480}{K} to \qty{20170}{K}, by 14.1 %. With the density down to 0.959 of its value, $g$ falls to $0.859/0.959 = 0.896$ of its value at the freezing point, by about a tenth.

(d) Between \qty{0}{°C} and \qty{100}{°C}, $1/T$ changes only by a factor of 1.37, and over so short a range nearly any smooth curve is close to a straight line in $1/T$. The fit of (a) is good because $a$ is left free to take a value with no meaning. A good fit is evidence for a model only when its constants make sense, here a part that does not turn of about 1.8.
:::

::: answer exr:fim-copper-wire
(a) $H = Is/2\pi a^2$ and $B = \mu_0\mu_rH$ inside; $B = \qty{2.00}{mT}$ at the surface. (b) $\chi_mI = \qty{-9.7e-5}{A}$ in the volume, against the current, and $\qty{+9.7e-5}{A}$ on the surface. (c) \qty{19}{nT} less just inside, no change outside.
:::

::: solution exr:fim-copper-wire
(a) By symmetry $\mathbf{H}$ circles the axis, and @eq:mmt-ampere-h round a circle of radius $s$ inside the wire gives $H = Is/2\pi a^2$. Then $B = \mu_0(1 + \chi_m)Is/2\pi a^2$, and at the surface $B = \mu_0I/2\pi a = \qty{2.00}{mT}$. The factor $1 + \chi_m$ changes it only in the sixth figure.

(b) In the volume $\mathbf{J}_\mathrm{b} = \chi_m\mathbf{J}_\mathrm{f}$, a total of $\chi_mI = \qty{-9.7e-5}{A}$, flowing against the current since $\chi_m < 0$. On the surface $\mathbf{M} = \chi_mH(a)\,\hat{\boldsymbol{\phi}}$ and $\hat{\mathbf{n}} = \hat{\mathbf{s}}$, so $\mathbf{K}_\mathrm{b} = -\chi_mH(a)\,\hat{\mathbf{z}}$. Round the circumference $2\pi a$ this is $-\chi_mI = \qty{+9.7e-5}{A}$, along the current. The two add to zero.

(c) Outside the wire the enclosed current is $I$, free and bound together, so $B$ is unchanged. Just inside the surface the bound current of the volume is enclosed but not that of the surface, and $B$ is lower by $|\chi_m| \times \qty{2.00}{mT} = \qty{19}{nT}$. That is less than a thousandth of the field of the Earth, and no meter beside a wire could pick it out.
:::

::: answer exr:fim-iron-ball
(a) $M = \qty{2380}{A/m}$, $B = \qty{2.99}{mT}$. (b) \qty{2.99}{mT} at the poles, \qty{3.0}{\micro T} at the equator. (c) $M = \qty{3.74e4}{A/m}$, $B = \qty{47.0}{mT}$. (d) For a long body with $N_\mathrm{d}\chi_m \ll 1$, or a closed ring.
:::

::: solution exr:fim-iron-ball
(a) The field far away is $H_0 = B_0/\mu_0 = \qty{796}{A/m}$. Inside, $\mathbf{H} = \mathbf{H}_0 - \mathbf{M}/3$ and $\mathbf{M} = \chi_m\mathbf{H}$, so $M = \chi_mH_0/(1 + \chi_m/3) = 2.991H_0 = \qty{2380}{A/m}$. Then $B = \mu_0(H + M) = \mu_0(H_0 + \tfrac23M) = \qty{2.99}{mT}$.

(b) At the poles $B_\perp$ does not jump, so the field just outside is \qty{2.99}{mT}. At the equator the part along the surface is $H_\parallel$, which does not jump. Inside, $H = H_0 - M/3 = 0.0030H_0$, so outside $B = \mu_0H = \qty{3.0}{\micro T}$. The ball draws the lines of the field into itself through its poles, and almost none are left to pass beside its equator.

(c) With $N_\mathrm{d} = 0.0203$ from @eq:fim-prolate, $M = \chi_mH_0/(1 + N_\mathrm{d}\chi_m) = 47.0H_0 = \qty{3.74e4}{A/m}$. Inside, $B = \mu_0(H_0 - N_\mathrm{d}M + M) = 47.0B_0 = \qty{47.0}{mT}$.

(d) The factor $\mu_r$ holds when $N_\mathrm{d}\chi_m \ll 1$, here when $N_\mathrm{d}$ is well below $10^{-3}$. That needs a body hundreds of times longer than it is wide, or a closed ring of iron with no ends at all, as in a transformer core.
:::

::: answer exr:fim-earth
(a) $M = \qty{71.0}{A/m}$. (b) \qty{59.5}{\micro T}. (c) No.
:::

::: solution exr:fim-earth
(a) On the equator of a uniformly magnetized sphere the field outside is $\tfrac13\mu_0M$, so $M = 3B_0/\mu_0 = 3 \times \qty{29733e-9}{T}/\mu_0 = \qty{71.0}{A/m}$.

(b) At the poles the dipole field is twice the field on the equator, \qty{59.5}{\micro T}, equal to $\tfrac23\mu_0M$.

(c) The value of $M$ is small, about $4 \times 10^{-5}$ of the saturation of iron. But the core is far above the Curie temperature of iron, so its iron cannot hold any lasting magnetization at all. The field must come from currents that flow in the liquid outer core, kept going by its motion.
:::

::: answer exr:fim-magnet-gap
(a) $B_\mathrm{m} = -\mu_0(L_\mathrm{m}/g)H_\mathrm{m}$. (b) \qty{0.915}{T} and \qty{0.634}{T}. (c) \qty{0.707}{T} in the magnet and \qty{1.41}{T} in the gap.
:::

::: solution exr:fim-magnet-gap
(a) With $\mathbf{H} = 0$ in the iron and no free current, the loop gives $H_\mathrm{m}L_\mathrm{m} + H_\mathrm{g}g = 0$. The same flux crosses the magnet and the gap, so with equal areas $B_\mathrm{g} = B_\mathrm{m}$, and in the gap $H_\mathrm{g} = B_\mathrm{m}/\mu_0$. Then $B_\mathrm{m} = -\mu_0(L_\mathrm{m}/g)H_\mathrm{m}$, a load line with the slope $-\mu_0L_\mathrm{m}/g$.

(b) With @eq:fim-recoil the crossing is at $B = B_\mathrm{r}/(1 + \mu_\text{rec}g/L_\mathrm{m})$. For $g = \qty{2.0}{mm}$ this is \qty{0.915}{T}, and for $g = \qty{5.0}{mm}$ it is \qty{0.634}{T}. A wider gap pulls the magnet down its line.

(c) The flux gives $B_\mathrm{g} = 2B_\mathrm{m}$, and the loop gives $H_\mathrm{m} = -2B_\mathrm{m}g/\mu_0L_\mathrm{m}$. With @eq:fim-recoil, $B_\mathrm{m} = B_\mathrm{r}/(1 + 2\mu_\text{rec}g/L_\mathrm{m}) = \qty{0.707}{T}$, and $B_\mathrm{g} = \qty{1.41}{T}$. The field in the gap is larger than the remanence of the magnet, at the price of a smaller gap.
:::

::: answer exr:fim-shield-pipe
(a) $S = 10.7$, against 11.0 from the thin-wall form. (b) The sphere has $S = 13.8$; its wall carries half the flux per area. (c) $B_0$, no shielding.
:::

::: solution exr:fim-shield-pipe
(a) With $a/b = 50/51$, $S = [1001^2 - 0.9612 \times 999^2]/4000 = 10.7$. The thin-wall form gives $1 + 1000 \times 1/(2 \times 50) = 11.0$, close.

(b) The sphere gives 13.8, larger by the ratio of the thin-wall forms, $\tfrac23/\tfrac12 = \tfrac43$, nearly. A pipe collects the flux $2aB_0$ per length and carries it round through two walls of thickness $t$. A sphere collects $\pi a^2B_0$ and carries it through a ring of wall of area $2\pi at$, half the flux per area of wall. The less the wall must carry, the smaller the $H$ in it, and the less of the field reaches the hollow.

(c) Along the axis the walls are parallel to the field, and $H_\parallel$ is continuous across both of them. So $H$ in the hollow is $H_0$ and $B = B_0$: the pipe does not shield a field along its axis at all, far from its ends. A shield must close round the space it protects, or be long and capped.
:::

::: answer exr:fim-spinning
(a) $\mathbf{K} = (Q\omega/4\pi R)\sin\theta\,\hat{\boldsymbol{\phi}}$. (b) $M = Q\omega/4\pi R$. (c) $\mathbf{B} = \mu_0Q\boldsymbol{\omega}/6\pi R$, $\mathbf{m} = QR^2\boldsymbol{\omega}/3$. (d) \qty{8.4e-10}{T}, about 1/60 000 of the field of the Earth, \qty{50}{\micro T}.
:::

::: hint exr:fim-spinning
The charge per area is $\sigma = Q/4\pi R^2$, and a point at the polar angle $\theta$ moves at the speed $\omega R\sin\theta$, so $K = \sigma\omega R\sin\theta$. The bound current of a uniformly magnetized sphere is $M\sin\theta$ in the same direction, so the two are the same current when $M = \sigma\omega R$. Then the field inside is $\tfrac23\mu_0M$ and the moment is $\tfrac43\pi R^3M$, as for the sphere. In (d), $\omega = 2\pi \times \qty{100}{s^{-1}}$.
:::
