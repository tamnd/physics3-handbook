---
title: The field of the Earth
---

The opening of the chapter showed the field of a small magnet at the centre of the Earth. This section turns that picture into numbers for any place, first from the dipole term and then from the whole World Magnetic Model, the model of @sec:ith-no-monopoles [@chulliat2025]. Maps and compasses do not use the spherical parts. They give the field at a place by its part $X$ to the north, its part $Y$ to the east and its part $Z$ down. With $\hat{\mathbf{r}}$ up, $\hat{\boldsymbol{\theta}}$ south and $\hat{\boldsymbol{\varphi}}$ east (@sec:crv-scale-factors),
$$ X = -B_\theta , \qquad Y = B_\varphi , \qquad Z = -B_r . $$
The horizontal part is $H = \sqrt{X^2 + Y^2}$, the size of the field is $F = \sqrt{H^2 + Z^2}$, and the *inclination* $I$, the angle of the field below the horizontal, has $\tan I = Z/H$. A dip needle shows $I$; a compass shows the direction of $H$, the angle $D$ east of north with $\tan D = Y/X$.

## The dipole term

The model writes the potential of the field, with $\mathbf{B} = -\nabla V$, as a sum of terms of degree $n = 1$ to 12, each with the factor $(a/r)^{n+1}$, where $a = \qty{6371.2}{km}$ is the reference radius. Its first term is $V = g_1^0 a^3\cos\theta/r^2$. This is the potential $\mu_0\psi$ of @eq:crv-dipole-potential with $\mu_0 m/(4\pi) = g_1^0 a^3$, so @eq:crv-dipole-field gives at once
$$ B_r = 2g_1^0\left(\frac{a}{r}\right)^3\cos\theta , \qquad B_\theta = g_1^0\left(\frac{a}{r}\right)^3\sin\theta . $$ {#eq:crv-earth-dipole}
The coefficient $g_1^0$ is negative, \qty{-29351.8}{nT} at 2025.0, so the moment points to the south, and its size $4\pi a^3|g_1^0|/\mu_0$ is \qty{7.59e22}{A.m^2}. At the ground, $r = a$, put the latitude $\lambda = 90^\circ - \theta$ into @eq:crv-earth-dipole. Then $X = |g_1^0|\cos\lambda$ and $Z = 2|g_1^0|\sin\lambda$, so
$$ \tan I = 2\tan\lambda , \qquad F = |g_1^0|\sqrt{1 + 3\sin^2\lambda} . $$ {#eq:crv-inclination}
At the equator the field is level, points north and has the size $|g_1^0|$. Toward the poles it tilts down in the north and up in the south, and at the poles it is vertical and twice as strong. The factor 2 in $\tan I$ is the factor 2 of @eq:crv-dipole-field: on its axis a dipole field is twice as strong as on its equator.

## The tilted dipole

The two other terms of degree 1, with the coefficients $g_1^1$ and $h_1^1$, add $(g_1^1\cos\varphi + h_1^1\sin\varphi)\sin\theta$ to $\cos\theta$. Together the three terms are $(a^3/r^2)\,\mathbf{g}\cdot\hat{\mathbf{r}}$ with $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$ and $\hat{\mathbf{r}}$ of @eq:crv-spherical-unit: a small magnet at the centre whose axis is tilted from the axis of the Earth. The coefficients drift by up to tens of nanotesla a year, and the data set `wmm2025` gives each one with its rate. This section uses the start of 2027, where $g_1^0 = \qty{-29327.8}{nT}$, $g_1^1 = \qty{-1391.4}{nT}$ and $h_1^1 = \qty{4502.4}{nT}$. The size $B_0 = |\mathbf{g}| = \qty{29704.0}{nT}$ takes the place of $|g_1^0|$. The north end of the axis, along $-\mathbf{g}$, comes out of the ground at the pole $80.87^\circ$ N, $72.83^\circ$ W, $9.13^\circ$ from the North Pole. The rules of @eq:crv-inclination then hold with the *magnetic latitude* $\lambda_\mathrm{m}$, the angle from the equator of the tilted magnet. Its sine is the product of $\hat{\mathbf{r}}$ at the place, $(\lambda, \varphi)$, with $\hat{\mathbf{r}}$ at the pole, $(\lambda_\mathrm{p}, \varphi_\mathrm{p})$:
$$ \sin\lambda_\mathrm{m} = \sin\lambda\sin\lambda_\mathrm{p} + \cos\lambda\cos\lambda_\mathrm{p}\cos(\varphi - \varphi_\mathrm{p}) . $$ {#eq:crv-magnetic-latitude}

::: example ex:crv-dip-45 (The dip at a magnetic latitude of 45 degrees)
Find the inclination, the horizontal and the vertical parts and the size of the dipole field at the ground at the magnetic latitude $45^\circ$, with $B_0 = \qty{29704.0}{nT}$.

*Estimate.* Halfway to the pole the field should be between level and vertical. The vertical part grows twice as fast, so the tilt is more than $45^\circ$.

*Solution.* By @eq:crv-inclination, $\tan I = 2\tan 45^\circ = 2$, so $I = 63.43^\circ$. The parts are $H = B_0\cos 45^\circ = \qty{21.00}{\mu T}$ and $Z = 2B_0\sin 45^\circ = \qty{42.01}{\mu T}$, and $F = B_0\sqrt{1 + 3/2} = \qty{46.97}{\mu T}$.

*Check.* $\sqrt{21.004^2 + 42.008^2} = 46.966$, the same $F$, and $\arctan(42.008/21.004) = 63.43^\circ$. The field is $1.581$ times its value at the magnetic equator.
:::

::: figure fig:crv-inclination {fig=f3-09-inclination width=1 interactive=dipole-field}
The inclination of the field of the Earth at the start of 2027, from the World Magnetic Model (`wmm2025`). (a) The dipole rule $\tan I = 2\tan\lambda_\mathrm{m}$ of @eq:crv-inclination (curve) and the inclination of the whole model at eight cities (dots) at their magnetic latitudes from @eq:crv-magnetic-latitude. (b) The inclination at Hanoi when the sum of the model stops at the degree $N$, with the dipole estimate of @ex:crv-field-hanoi (dotted) and the whole model (dashed).
:::

::: example ex:crv-field-hanoi (The field at Hanoi)
Hanoi is at $21.0285^\circ$ N, $105.8542^\circ$ E. Find its magnetic latitude, and the inclination and the parts of the dipole field there at the start of 2027. Compare them with the whole model.

*Estimate.* The magnetic pole lies on the other side of the globe, $178.7^\circ$ of longitude away, and $9.13^\circ$ from the North Pole, so Hanoi is about $21^\circ - 9^\circ = 12^\circ$ from the magnetic equator.

*Magnetic latitude.* By @eq:crv-magnetic-latitude, $\sin\lambda_\mathrm{m} = \sin 21.0285^\circ\sin 80.87^\circ + \cos 21.0285^\circ\cos 80.87^\circ\cos 178.68^\circ = 0.35429 - 0.14804 = 0.20625$, so $\lambda_\mathrm{m} = 11.90^\circ$.

*Dipole.* By @eq:crv-inclination, $\tan I = 2 \times 0.21078 = 0.42157$ and $I = 22.86^\circ$, with $H = B_0\cos\lambda_\mathrm{m} = \qty{29.07}{\mu T}$ and $Z = 2B_0\sin\lambda_\mathrm{m} = \qty{12.25}{\mu T}$.

*The whole model.* The sum to degree 12, computed with the evaluator of the data set, gives $X = \qty{38.77}{\mu T}$, $Y = \qty{-1.18}{\mu T}$ and $Z = \qty{24.17}{\mu T}$: $H = \qty{38.79}{\mu T}$, $F = \qty{45.70}{\mu T}$, $I = 31.93^\circ$ and $D = -1.74^\circ$. The dipole misses $I$ by $9.1^\circ$ and $H$ by a quarter. Over East Asia the terms of higher degree are large.

*Check.* @fig:crv-inclination b shows the sum as it grows. The terms of degree 2 to 4 add $9.8^\circ$, and from $N = 9$ on the sum stays within $0.02^\circ$ of $31.93^\circ$. The dot at $N = 1$, $22.50^\circ$, lies $0.36^\circ$ below the dipole estimate, because the model uses the shape of the Earth, an ellipsoid. The latitude on a map, $21.03^\circ$, is the angle of the local vertical; the angle at the centre is $20.90^\circ$. The rule with $20.90^\circ$ gives $22.63^\circ$, and the level ground, tilted by $0.13^\circ$ against the sphere, takes off the rest.
:::

At the eight cities of @fig:crv-inclination a the dipole rule gets the sign and the rough size of the inclination, and misses it by up to $9.1^\circ$, at Hanoi: London has $66.55^\circ$ against $69.58^\circ$ from the rule, and Ho Chi Minh City $9.86^\circ$ against $3.29^\circ$. @fig:crv-dip-map draws the inclination of the whole model over the globe. The dip equator, where the field is level, is not the equator of the tilted dipole. It runs from $12.23^\circ$ N at $11^\circ$ W, over West Africa, to $11.36^\circ$ S at $81^\circ$ W, off Peru, and between the two lines the rule gets even the sign wrong. The difference is the terms of degree 2 to 12. In $\mathbf{B}$ the term of degree $n$ falls as $(a/r)^{n+2}$ with the distance $r$, faster than the dipole, so in space the field looks more like a dipole than at the ground, and at the core less.

::: figure fig:crv-dip-map {fig=f3-09-dip-map width=1}
Lines of equal inclination of the World Magnetic Model at the start of 2027, on a map with the longitude across and the latitude up. The thick line is the dip equator, $I = 0$; the dashed line is the equator of the tilted dipole, $\lambda_\mathrm{m} = 0$. The dot is Hanoi, near the line $I = 30^\circ$.
:::

::: check chk:crv-earth-field
1. Where on the Earth is the field of the dipole level, and where is it vertical?
2. How far below the horizontal does the dipole field point at the magnetic latitude $30^\circ$?
3. Ho Chi Minh City has the magnetic latitude $1.65^\circ$. What inclination does the dipole rule give, and why does a dip needle there show about $10^\circ$?
4. The term of degree $n$ in $\mathbf{B}$ falls as $(a/r)^{n+2}$. By what factor does a term of degree 4 shrink against the dipole from the ground to twice the radius of the Earth?
:::
