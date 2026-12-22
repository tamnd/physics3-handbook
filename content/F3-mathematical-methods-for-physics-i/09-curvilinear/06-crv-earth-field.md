---
title: The field of the Earth
---

At the start of this chapter a dip needle showed $10^\circ$ in Ho Chi Minh City and $67^\circ$ in London. You can now work out such numbers yourself, for any place on the Earth. We begin with a small magnet at the centre, the dipole. Then we use the whole World Magnetic Model of @sec:ith-no-monopoles [@chulliat2025], and see how much the simple picture misses. One translation comes first, because maps and compasses do not use the spherical parts. They split the field into a part $X$ to the north, a part $Y$ to the east and a part $Z$ down. With $\hat{\mathbf{r}}$ up, $\hat{\boldsymbol{\theta}}$ south and $\hat{\boldsymbol{\varphi}}$ east (@sec:crv-scale-factors),
$$ X = -B_\theta , \qquad Y = B_\varphi , \qquad Z = -B_r . $$
The horizontal part is $H = \sqrt{X^2 + Y^2}$, and the size of the field is $F = \sqrt{H^2 + Z^2}$. The angle of the field below the horizontal is the *inclination* $I$, with $\tan I = Z/H$, and a dip needle shows it. A compass shows the direction of $H$, the angle $D$ east of north with $\tan D = Y/X$.

## The dipole term

The model gives the potential $V$ of the field, with $\mathbf{B} = -\nabla V$. It is a sum of terms of degree $n = 1$ to 12, each with the factor $(a/r)^{n+1}$, where $a = \qty{6371.2}{km}$ is the reference radius. Look at the first term, $V = g_1^0 a^3\cos\theta/r^2$. We know it: it is the potential $\mu_0\psi$ of the small magnet in @eq:crv-dipole-potential, with $\mu_0 m/(4\pi) = g_1^0 a^3$. So @eq:crv-dipole-field gives at once
$$ B_r = 2g_1^0\left(\frac{a}{r}\right)^3\cos\theta , \qquad B_\theta = g_1^0\left(\frac{a}{r}\right)^3\sin\theta . $$ {#eq:crv-earth-dipole}
The coefficient $g_1^0$ is negative, \qty{-29351.8}{nT} at 2025.0, so the moment points to the south. Its size $4\pi a^3|g_1^0|/\mu_0$ is \qty{7.59e22}{A.m^2}. At the ground, $r = a$, put the latitude $\lambda = 90^\circ - \theta$ into @eq:crv-earth-dipole. Then $X = |g_1^0|\cos\lambda$ and $Z = 2|g_1^0|\sin\lambda$, so
$$ \tan I = 2\tan\lambda , \qquad F = |g_1^0|\sqrt{1 + 3\sin^2\lambda} . $$ {#eq:crv-inclination}
At the equator the field is level, points north and has the size $|g_1^0|$. Go north and it tilts down, go south and it tilts up. At the poles it is vertical and twice as strong. The 2 in $\tan I$ is the 2 of @eq:crv-dipole-field: at one distance, a dipole field on the axis is twice that on the equator.

## The tilted dipole

The magnetic pole is not at the North Pole, and the model knows this. Its two other terms of degree 1, with the coefficients $g_1^1$ and $h_1^1$, add $(g_1^1\cos\varphi + h_1^1\sin\varphi)\sin\theta$ to $\cos\theta$. Together the three terms are $(a^3/r^2)\,\mathbf{g}\cdot\hat{\mathbf{r}}$ with $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$ and $\hat{\mathbf{r}}$ of @eq:crv-spherical-unit. This is again a small magnet at the centre, but with an axis tilted from the axis of the Earth.

The coefficients drift by up to tens of nanotesla a year, and the data set `wmm2025` gives each one with its rate. We use the start of 2027, where $g_1^0 = \qty{-29327.8}{nT}$, $g_1^1 = \qty{-1391.4}{nT}$ and $h_1^1 = \qty{4502.4}{nT}$. The size $B_0 = |\mathbf{g}| = \qty{29704.0}{nT}$ takes the place of $|g_1^0|$. The north end of the axis, along $-\mathbf{g}$, comes out of the ground at $80.87^\circ$ N, $72.83^\circ$ W, $9.13^\circ$ from the North Pole. The rules of @eq:crv-inclination still hold, if you count the latitude from the equator of the tilted magnet. This angle is the *magnetic latitude* $\lambda_\mathrm{m}$. Its sine is the dot product of $\hat{\mathbf{r}}$ at the place, $(\lambda, \varphi)$, with $\hat{\mathbf{r}}$ at the pole of the magnet, $(\lambda_\mathrm{p}, \varphi_\mathrm{p})$:
$$ \sin\lambda_\mathrm{m} = \sin\lambda\sin\lambda_\mathrm{p} + \cos\lambda\cos\lambda_\mathrm{p}\cos(\varphi - \varphi_\mathrm{p}) . $$ {#eq:crv-magnetic-latitude}

::: example ex:crv-dip-45 (The dip at a magnetic latitude of 45 degrees)
Find the inclination, the horizontal and the vertical parts and the size of the dipole field at the ground at the magnetic latitude $45^\circ$, with $B_0 = \qty{29704.0}{nT}$.

*Estimate.* Halfway to the pole the field should be between level and vertical. The vertical part has the factor 2, so the tilt is more than $45^\circ$.

*Solution.* By @eq:crv-inclination, $\tan I = 2\tan 45^\circ = 2$, so $I = 63.43^\circ$. The parts are $H = B_0\cos 45^\circ = \qty{21.00}{\mu T}$ and $Z = 2B_0\sin 45^\circ = \qty{42.01}{\mu T}$, and $F = B_0\sqrt{1 + 3/2} = \qty{46.97}{\mu T}$.

*Check.* $\sqrt{21.004^2 + 42.008^2} = 46.966$, the same $F$, and $\arctan(42.008/21.004) = 63.43^\circ$. The field is $1.581$ times its value at the magnetic equator.
:::

::: figure fig:crv-inclination {fig=f3-09-inclination width=1 interactive=dipole-field}
The inclination of the field of the Earth at the start of 2027, from the World Magnetic Model (`wmm2025`). (a) The dipole rule $\tan I = 2\tan\lambda_\mathrm{m}$ of @eq:crv-inclination (curve) and the inclination of the whole model at eight cities (dots) at their magnetic latitudes from @eq:crv-magnetic-latitude. (b) The inclination at Hanoi when the sum of the model stops at the degree $N$, with the dipole estimate of @ex:crv-field-hanoi (dotted) and the whole model (dashed).
:::

::: example ex:crv-field-hanoi (The field at Hanoi)
Hanoi is at $21.0285^\circ$ N, $105.8542^\circ$ E. Find its magnetic latitude, and the inclination and the parts of the dipole field there at the start of 2027. Then compare with the whole model.

*Estimate.* The magnetic pole lies on the other side of the globe, $178.7^\circ$ of longitude away. It is $9.13^\circ$ from the North Pole, so Hanoi is that much farther from it. Its magnetic latitude is about $21^\circ - 9^\circ = 12^\circ$.

*Magnetic latitude.* By @eq:crv-magnetic-latitude, $\sin\lambda_\mathrm{m} = \sin 21.0285^\circ\sin 80.87^\circ + \cos 21.0285^\circ\cos 80.87^\circ\cos 178.68^\circ = 0.35429 - 0.14804 = 0.20625$, so $\lambda_\mathrm{m} = 11.90^\circ$.

*Dipole.* By @eq:crv-inclination, $\tan I = 2 \times 0.21078 = 0.42157$ and $I = 22.86^\circ$, with $H = B_0\cos\lambda_\mathrm{m} = \qty{29.07}{\mu T}$ and $Z = 2B_0\sin\lambda_\mathrm{m} = \qty{12.25}{\mu T}$.

*The whole model.* The sum to degree 12, computed with the evaluator of the data set, gives $X = \qty{38.77}{\mu T}$, $Y = \qty{-1.18}{\mu T}$ and $Z = \qty{24.17}{\mu T}$: $H = \qty{38.79}{\mu T}$, $F = \qty{45.70}{\mu T}$, $I = 31.93^\circ$ and $D = -1.74^\circ$. The dipole misses $I$ by $9.1^\circ$ and $H$ by a quarter, because the terms of higher degree are large over East Asia.

*Check.* @fig:crv-inclination b shows the sum as it grows. The terms of degree 2 to 4 add $9.8^\circ$, and from $N = 9$ on the sum stays within $0.02^\circ$ of $31.93^\circ$. One detail needs a word: the dot at $N = 1$, $22.50^\circ$, lies $0.36^\circ$ below our dipole value. The model uses the true shape of the Earth, an ellipsoid. The latitude on a map, $21.03^\circ$, is the angle of the local vertical, but the angle at the centre is $20.90^\circ$. With $20.90^\circ$ the rule gives $22.63^\circ$. The level ground is tilted by $0.13^\circ$ against the sphere, and that takes off the rest.
:::

How good is the dipole rule? At the eight cities of @fig:crv-inclination a it gets the sign and the rough size of the inclination. London has $66.55^\circ$ against $69.58^\circ$ from the rule, and Ho Chi Minh City $9.86^\circ$ against $3.29^\circ$. The largest miss, $9.1^\circ$, is at Hanoi. @fig:crv-dip-map draws the inclination of the whole model over the globe. The field is level on the dip equator, which is not the equator of the tilted dipole. It runs from $12.23^\circ$ N at $11^\circ$ W, over West Africa, to $11.36^\circ$ S at $81^\circ$ W, off Peru. Between the two lines the rule gets even the sign wrong.

The difference is made by the terms of degree 2 to 12. In $\mathbf{B}$ the term of degree $n$ falls as $(a/r)^{n+2}$ with the distance $r$, faster than the dipole. So far out in space the field looks more like a dipole than at the ground, and at the core it looks less like one.

::: figure fig:crv-dip-map {fig=f3-09-dip-map width=1}
Lines of equal inclination of the World Magnetic Model at the start of 2027, on a map with the longitude across and the latitude up. The thick line is the dip equator, $I = 0$. The dashed line is the equator of the tilted dipole, $\lambda_\mathrm{m} = 0$. The dot is Hanoi, near the line $I = 30^\circ$.
:::

::: check chk:crv-earth-field
1. Where on the Earth is the field of the dipole level, and where is it vertical?
2. How far below the horizontal does the dipole field point at the magnetic latitude $30^\circ$?
3. Ho Chi Minh City has the magnetic latitude $1.65^\circ$. What inclination does the dipole rule give, and why does a dip needle there show about $10^\circ$?
4. The term of degree $n$ in $\mathbf{B}$ falls as $(a/r)^{n+2}$. By what factor does a term of degree 4 shrink against the dipole from the ground to twice the radius of the Earth?
:::
