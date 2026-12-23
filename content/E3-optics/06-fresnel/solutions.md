---
title: Solutions
---

## Check yourself

::: answer chk:frs-ready
1. $\sin\theta_2 = \sin 50^\circ/1.52 = 0.504$, so $\theta_2 = 30.3^\circ$.
2. $\sin\theta_\mathrm{c} = 1/1.52$, so $\theta_\mathrm{c} = 41.1^\circ$.
3. $I = \tfrac12 c\varepsilon_0E_0^2 = \qty{13.3}{W/m^2}$.
4. The wave moves at $v = c/n$, so $B_0 = E_0/v = nE_0/c = \qty{5.0e-7}{T}$, or \qty{0.50}{\micro T}.
5. $\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$ and $\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$.
:::

::: answer chk:frs-boundary
1. The plane of incidence is horizontal and $\mathbf{E}$ is at a right angle to it, so the light is s polarized.
2. The parts of $\mathbf{E}$ and of $\mathbf{H}$ along the surface.
3. $H_0 = nE_0/(\mu_0c) = 1.333 \times 50/376.73 = \qty{0.177}{A/m}$.
4. The fields on the two sides must match at every instant. Waves of different frequencies drift out of step, so they could match at one instant but not at the next.
:::

::: answer chk:frs-coefficients
1. $r = -1.417/3.417 = -0.415$ and $t = 2/3.417 = 0.585$.
2. At no angle. The numerator of $r_\mathrm{s}$ is zero only if $n_1\cos\theta_1 = n_2\cos\theta_2$, and with Snell's law this needs $n_1 = n_2$.
3. $r_\mathrm{s} = -\sin 10.753^\circ/\sin 49.247^\circ = -0.246$ and $r_\mathrm{p} = -\tan 10.753^\circ/\tan 49.247^\circ = -0.164$.
4. No. From glass into air $n_1 > n_2$, so $r > 0$ and the reflected field keeps its sign.
:::

::: answer chk:frs-energy
1. $R = (0.184/2.850)^2 = 0.0042$, ten times less than for glass in air.
2. $R = (0.0960 + 0.0092)/2 = 0.0526$.
3. $T$ contains the factor $n_2\cos\theta_2/(n_1\cos\theta_1)$. A larger field in a material of smaller index, or in a narrower beam, can carry less power.
4. Four surfaces reflect about 4 percent each, so roughly 15 percent. The image of the room is as strong by day, but at night the light from the dark street no longer hides it.
:::

::: answer chk:frs-brewster
1. $\tan\theta_\mathrm{B} = 1.517/1.333 = 1.138$, so $\theta_\mathrm{B} = 48.7^\circ$.
2. $\tan\theta'_\mathrm{B} = 1/1.5168$, so $\theta'_\mathrm{B} = 33.4^\circ$. This is less than the critical angle, $41.2^\circ$, so the light at this angle still leaves the glass.
3. The angle is close to Brewster's angle, $56.6^\circ$, so the reflected light is almost all s light. Its field is at a right angle to the plane of incidence, so it lies along the glass.
4. The p light crosses the windows without loss, while the s light loses about 13 percent at each surface. The gas gives only a few percent on each pass, so only the p light grows.
:::

::: answer chk:frs-tir
1. $b = \sqrt{1.31359^2 - 1} = 0.85177$ and $a = 0.75840$, so $\delta_\mathrm{s} = 2\arctan 1.12311 = 96.6^\circ$. Also $\delta_\mathrm{p} = 2\arctan(1.5168 \times 0.85177/0.5) = 137.7^\circ$.
2. At $47.9^\circ$ and $55.2^\circ$. One reflection gives at most $46.4^\circ$, and circular light needs $90^\circ$.
3. $1/\kappa = \qty{532}{nm}/(2\pi\sqrt{1.15476^2 - 1}) = \qty{532}{nm}/(2\pi \times 0.57747) = \qty{147}{nm}$.
4. The extra \qty{400}{nm} multiplies $T$ by the same factor again, about $0.077/1.62 = 0.047$. So the gap passes about 0.4 percent.
:::

## Fields at a boundary

::: answer exr:frs-sp-sort
(a) s. (b) s. (c) p. (d) At normal incidence the plane of incidence is not defined, and s and p behave alike.
:::

::: solution exr:frs-sp-sort
(a) The normal of the lake is vertical, and the ray comes down to it, so the plane of incidence is vertical. A horizontal field is at a right angle to this plane, so the light is s polarized.

(b) The normal of the window is horizontal, and so is the beam, so the plane of incidence is horizontal. A vertical field is at a right angle to it, so the light is s polarized.

(c) A horizontal field at a right angle to the beam lies in the horizontal plane of incidence, so the light is p polarized.

(d) Along the normal every plane that holds the normal holds the ray too, so the plane of incidence is not defined. Then s and p are names without a meaning, and @eq:frs-normal shows that both give the same coefficients.
:::

::: answer exr:frs-trace
(a) $\Lambda = \qty{1064}{nm}$. (b) $\theta_2 = 22.023^\circ$ and $\lambda_2 = \qty{398.98}{nm}$. (c) $\lambda_2/\sin\theta_2 = \qty{1064.0}{nm}$. (d) $\Lambda = \lambda_1/\sin\theta_1 \ge \lambda_1$.
:::

::: solution exr:frs-trace
(a) $\Lambda = \lambda_1/\sin\theta_1 = 532/0.5 = \qty{1064}{nm}$.

(b) $\sin\theta_2 = 0.5/1.3334 = 0.37498$, so $\theta_2 = 22.023^\circ$. The wavelength in the water is $532/1.3334 = \qty{398.98}{nm}$.

(c) $\lambda_2/\sin\theta_2 = 398.98/0.37498 = \qty{1064.0}{nm}$, the trace of (a). This is Snell's law again, since $\lambda_2 = \lambda_1 n_1/n_2$.

(d) $\sin\theta_1 \le 1$, so $\Lambda \ge \lambda_1$. The trace equals the wavelength only at grazing incidence, and it grows without limit as the light comes near the normal.
:::

::: answer exr:frs-h-field
(a) \qty{2.68}{A/m}. (b) $E_\mathrm{R} = \qty{-207}{V/m}$ and $E_\mathrm{T} = \qty{803}{V/m}$. (c) $E = \qty{803}{V/m}$ and $H = \qty{3.23}{A/m}$ on both sides.
:::

::: solution exr:frs-h-field
(a) $H_0 = E_0/(\mu_0c) = 1010/376.73 = \qty{2.68}{A/m}$.

(b) With $r = -0.20534$ and $t = 0.79466$, $E_\mathrm{R} = \qty{-207}{V/m}$ and $E_\mathrm{T} = \qty{803}{V/m}$.

(c) On the air side, $E = 1010 - 207 = \qty{803}{V/m}$, which equals $E_\mathrm{T}$. The reflected wave moves the other way, so its $\mathbf{H}$ has the sign of $-E_\mathrm{R}$ relative to its $\mathbf{E}$. So on the air side $H = (1010 + 207)/376.73 = \qty{3.23}{A/m}$. In the glass, $H = 1.5168 \times 803/376.73 = \qty{3.23}{A/m}$. Both fields agree across the surface.
:::

## The coefficients

::: answer exr:frs-diamond
(a) $r = -0.415$ and $R = 0.172$, about four times the 0.042 of glass. (b) The critical angle of diamond is $24.4^\circ$, against $41.2^\circ$ for glass.
:::

::: solution exr:frs-diamond
(a) $r = (1 - 2.417)/(1 + 2.417) = -0.415$ and $R = r^2 = 0.172$. Glass gives $R = 0.042$, so diamond reflects 4.1 times as much from its front face.

(b) Light inside a diamond has the critical angle $\arcsin(1/2.417) = 24.4^\circ$, against $41.2^\circ$ in glass. So much more of the light inside a cut stone meets its back faces beyond the critical angle and comes back to the front. The strong reflection at the front face adds bright glints, and together they make the stone sparkle.
:::

::: answer exr:frs-stokes
(a) $r' = (n_2 - n_1)/(n_1 + n_2) = -r$ and $tt' + r^2 = 1$. For glass, $0.79466 \times 1.20534 + 0.20534^2 = 1.0000$. (c) For glass at $30^\circ$, $r_\mathrm{s} = -0.24629$ and $r'_\mathrm{s} = +0.24629$, and $t_\mathrm{s}t'_\mathrm{s} + r_\mathrm{s}^2 = 1$.
:::

::: solution exr:frs-stokes
(a) $r' = (n_2 - n_1)/(n_1 + n_2) = -r$. Also $tt' = 4n_1n_2/(n_1 + n_2)^2$, and adding $r^2 = (n_1 - n_2)^2/(n_1 + n_2)^2$ gives $(n_1 + n_2)^2/(n_1 + n_2)^2 = 1$. With the numbers of @ex:frs-normal, $0.79466 \times 1.20534 + 0.20534^2 = 0.95784 + 0.04216 = 1.0000$.

(b) The laws of the fields do not change if time runs backward, in a material that does not absorb. So the reversed waves must form a solution too. The reversed wave $r$ comes from material 1, and splits into $r \cdot r$ back into material 1 and $r \cdot t$ into material 2. The reversed wave $t$ comes from material 2, and splits into $t \cdot r'$ back into material 2 and $t \cdot t'$ into material 1. The result must be the reversed incident wave and nothing else. So the waves into material 1 add to 1, $r^2 + tt' = 1$. The waves into material 2 cancel, $rt + tr' = 0$, which gives $r' = -r$.

(c) For s light at $30^\circ$, $\theta_2 = 19.247^\circ$. @eq:frs-s gives $r_\mathrm{s} = -0.24629$, and with the angles swapped, $r'_\mathrm{s} = +0.24629$. Also $t_\mathrm{s}t'_\mathrm{s} + r_\mathrm{s}^2 = 1$ to five places. The p coefficients pass the same test.
:::

::: hint exr:frs-stokes
In (b), collect the two waves that leave into material 1 along the reversed incident direction, and the two waves that leave into material 2. The first pair must add to 1, and the second pair to 0.
:::

::: answer exr:frs-45
(b) $r_\mathrm{s} = -0.30980$ and $r_\mathrm{p} = -0.09598 = -r_\mathrm{s}^2$, so $R_\mathrm{s} = 0.09598$ and $R_\mathrm{p} = 0.00921$. (c) $R_\mathrm{p} = R_\mathrm{s}^2$ holds for every $n$ at $45^\circ$.
:::

::: solution exr:frs-45
(a) The tangent law is the sine law times one more factor:
$$ r_\mathrm{p} = -\frac{\sin(\theta_1 - \theta_2)}{\sin(\theta_1 + \theta_2)}\cdot\frac{\cos(\theta_1 + \theta_2)}{\cos(\theta_1 - \theta_2)} = r_\mathrm{s}\,\frac{\cos(\theta_1 + \theta_2)}{\cos(\theta_1 - \theta_2)} . $$
At $\theta_1 = 45^\circ$, $\cos(45^\circ + \theta_2) = \sin(45^\circ - \theta_2)$ and $\cos(45^\circ - \theta_2) = \sin(45^\circ + \theta_2)$. So the extra factor is $\sin(\theta_1 - \theta_2)/\sin(\theta_1 + \theta_2) = -r_\mathrm{s}$, and $r_\mathrm{p} = -r_\mathrm{s}^2$. Squaring gives $R_\mathrm{p} = R_\mathrm{s}^2$.

(b) @eq:frs-s and @eq:frs-p give $r_\mathrm{s} = -0.30980$ and $r_\mathrm{p} = -0.09598$, and $0.30980^2 = 0.09598$. So $R_\mathrm{s} = 0.09598$ and $R_\mathrm{p} = 0.00921 = R_\mathrm{s}^2$.

(c) The relation holds for every pair of materials, so it says nothing about $n$. If her two readings fail to obey $R_\mathrm{p} = R_\mathrm{s}^2$, the fault lies in the detector or in the angle, whatever the glass.
:::

::: hint exr:frs-45
Use @eq:frs-sine-forms and write the tangent law as the sine law times $\cos(\theta_1 + \theta_2)/\cos(\theta_1 - \theta_2)$. At $45^\circ$, $\cos(45^\circ + \theta_2) = \sin(45^\circ - \theta_2)$.
:::

## Reflectance and transmittance

::: answer exr:frs-energy-p
$R_\mathrm{p} = 0.00157$ and $T_\mathrm{p} = 0.99843$, which add to 1.
:::

::: solution exr:frs-energy-p
Write $a = n_1\cos\theta_2$ and $b = n_2\cos\theta_1$. Then $r_\mathrm{p} = (a - b)/(a + b)$ and $t_\mathrm{p} = 2n_1\cos\theta_1/(a + b)$. The factor in @eq:frs-rt is $n_2\cos\theta_2/(n_1\cos\theta_1)$, so
$$ T_\mathrm{p} = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\cdot\frac{4n_1^2\cos^2\theta_1}{(a + b)^2} = \frac{4(n_1\cos\theta_2)(n_2\cos\theta_1)}{(a + b)^2} = \frac{4ab}{(a + b)^2} . $$
Then $R_\mathrm{p} + T_\mathrm{p} = \left[(a - b)^2 + 4ab\right]/(a + b)^2 = 1$.

For glass at $60^\circ$, $R_\mathrm{p} = 0.03962^2 = 0.00157$. The factor is $1.5168\cos 34.817^\circ/\cos 60^\circ = 2.49053$, so $T_\mathrm{p} = 2.49053 \times 0.63316^2 = 0.99843$.
:::

::: answer exr:frs-t-large
(a) $t' = 1.20534$. (b) $T' = 0.95784 = T$. (c) $T'_\mathrm{p} = 0.8489$.
:::

::: solution exr:frs-t-large
(a) $t' = 2 \times 1.5168/2.5168 = 1.20534$. The first boundary condition at normal incidence gives $t' = 1 + r'$, and $r' = +0.20534$ adds to the incident field. A larger field is allowed because the air has a smaller index, so the same field carries less power there.

(b) $T' = (1/1.5168) \times 1.20534^2 = 0.95784$. From air into glass, $T = 1.5168 \times 0.79466^2 = 0.95784$. The two agree, as @eq:frs-normal-rt shows.

(c) The factor is $n_2\cos\theta_2/(n_1\cos\theta_1) = \cos 77.156^\circ/(1.5168\cos 40^\circ) = 0.19131$. So $T'_\mathrm{p} = 0.19131 \times 2.10645^2 = 0.8489$. The field in the air is twice the incident field, but the narrow beam close to the surface carries only 85 percent of the power.
:::

::: answer exr:frs-window
(a) 0.842. (b) $T_2 = 0.850$, and the window reflects 0.150. (c) The image of the room is about 26 times brighter than the street.
:::

::: solution exr:frs-window
(a) Each surface reflects $R = 0.04216$. Four surfaces pass $(1 - R)^4 = 0.842$.

(b) $T_2 = 0.95784/(1 + 3 \times 0.04216) = 0.850$. The glass absorbs nothing, so the window reflects $1 - 0.850 = 0.150$, almost twice the 0.081 of one sheet. The bounces return some of the light that (a) left out.

(c) Assume that the room and the street reflect light alike, so that their brightness goes as their illuminance. The image of the room has $0.150 \times 300 = 45$ in these units, and the street seen through the glass has $0.850 \times 2 = 1.7$. The image is about 26 times brighter, so the window looks like a mirror.
:::

::: answer exr:frs-sunset
(a) $R_\mathrm{s} = 0.0310$, $R_\mathrm{p} = 0.0120$ and $R = 0.0215$. (b) $R_\mathrm{s} = 0.674$, $R_\mathrm{p} = 0.493$ and $R = 0.584$. (c) 27 times; $P = 0.44$ at $30^\circ$ and $P = 0.15$ at $85^\circ$.
:::

::: solution exr:frs-sunset
(a) @eq:frs-s and @eq:frs-p give $r_\mathrm{s} = -0.17605$ and $r_\mathrm{p} = -0.10939$. So $R_\mathrm{s} = 0.0310$, $R_\mathrm{p} = 0.0120$, and the mean is $R = 0.0215$.

(b) $r_\mathrm{s} = -0.82094$ and $r_\mathrm{p} = 0.70237$, so $R_\mathrm{s} = 0.674$, $R_\mathrm{p} = 0.493$ and $R = 0.584$.

(c) $0.584/0.0215 = 27$. The degree of polarization is $(R_\mathrm{s} - R_\mathrm{p})/(R_\mathrm{s} + R_\mathrm{p})$, which gives 0.44 at $30^\circ$ and only 0.15 at $85^\circ$. The bright glare of sunset is weakly polarized, so sunglasses help less then than at mid-afternoon (@ex:frs-water60).
:::

::: answer exr:frs-plates
(b) 0.919, 0.850, 0.740 and 0.587, against 0.917, 0.842, 0.708 and 0.502. (c) 12 plates with the bounces and 9 without.
:::

::: solution exr:frs-plates
(a) The light passes the two faces at once with the fraction $(1 - R)^2$. Each round trip inside adds two reflections, so the passing parts are $(1 - R)^2(1 + R^2 + R^4 + \dots) = (1 - R)^2/(1 - R^2) = (1 - R)/(1 + R)$.

(b) With $R = 0.04216$, $T_N = 0.919$, 0.850, 0.740 and 0.587 for $N = 1$, 2, 4 and 8. Without the bounces, $(1 - R)^{2N} = 0.917$, 0.842, 0.708 and 0.502. The bounces matter more as the stack grows.

(c) $T_N = \tfrac12$ needs $1 + (2N - 1)R = 2(1 - R)$, so $2N - 1 = 21.7$ and $N = 11.4$. Eleven plates pass 0.508 and twelve pass 0.486, so twelve plates are needed. Without the bounces $(1 - R)^{2N} = \tfrac12$ gives $2N = 16.1$, so nine plates.
:::

## Brewster's angle

::: answer exr:frs-brewster-pairs
(a) $48.69^\circ$ from the water and $41.31^\circ$ from the glass, which add to $90.00^\circ$. (b) $67.52^\circ$. (c) $r_\mathrm{s} = 0$ needs $n_1 = n_2$.
:::

::: solution exr:frs-brewster-pairs
(a) From the water, $\tan\theta_\mathrm{B} = 1.517/1.333 = 1.13803$, so $\theta_\mathrm{B} = 48.69^\circ$. From the glass, $\tan\theta'_\mathrm{B} = 1.333/1.517 = 0.87871$, so $\theta'_\mathrm{B} = 41.31^\circ$. The two tangents are reciprocals, so the angles add to $90^\circ$.

(b) $\theta_\mathrm{B} = \arctan 2.417 = 67.52^\circ$.

(c) The numerator of $r_\mathrm{s}$ is zero only if $n_1\cos\theta_1 = n_2\cos\theta_2$. Square it and use Snell's law: $n_1^2 - n_1^2\sin^2\theta_1 = n_2^2 - n_1^2\sin^2\theta_1$, so $n_1^2 = n_2^2$. Two different materials never meet this condition.
:::

::: answer exr:frs-brewster-proof
(a) The numerator of $r_\mathrm{p}$ becomes $\cos\theta_1\,(n_1\tan\theta_1 - n_2) = 0$. (b) $t_\mathrm{p} = n_1/n_2$, which is 0.659 for light from air on glass with $n = 1.5168$. (c) $T_\mathrm{p} = (n_1/n_2)\tan\theta_\mathrm{B} = 1$.
:::

::: solution exr:frs-brewster-proof
(a) From $\tan\theta_1 = n_2/n_1$, $n_1\sin\theta_1 = n_2\cos\theta_1$. Snell's law gives $\sin\theta_2 = (n_1/n_2)\sin\theta_1 = \cos\theta_1$, so $\theta_2 = 90^\circ - \theta_1$ and $\cos\theta_2 = \sin\theta_1$. The numerator of $r_\mathrm{p}$ in @eq:frs-p is
$$ n_1\cos\theta_2 - n_2\cos\theta_1 = n_1\sin\theta_1 - n_2\cos\theta_1 = \cos\theta_1\,(n_1\tan\theta_1 - n_2) = 0 . $$

(b) The denominator of $t_\mathrm{p}$ is $n_1\cos\theta_2 + n_2\cos\theta_1 = 2n_2\cos\theta_1$, by (a). So $t_\mathrm{p} = 2n_1\cos\theta_1/(2n_2\cos\theta_1) = n_1/n_2$.

(c) @eq:frs-rt gives
$$ T_\mathrm{p} = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\cdot\frac{n_1^2}{n_2^2} = \frac{n_1\sin\theta_1}{n_2\cos\theta_1} = \frac{n_1}{n_2}\tan\theta_\mathrm{B} = 1 . $$
All of the p light passes, since none of it reflects.
:::

::: answer exr:frs-sunglasses
(a) $R_\mathrm{s} = 0.2199$, $R_\mathrm{p} = 0.0473$ and $P = 0.646$. (b) 82 percent. (c) At Brewster's angle they remove all of it. They work best with the Sun about $37^\circ$ above the horizon.
:::

::: solution exr:frs-sunglasses
(a) @eq:frs-s and @eq:frs-p give $r_\mathrm{s} = -0.46892$ and $r_\mathrm{p} = 0.21743$. So $R_\mathrm{s} = 0.21989$ and $R_\mathrm{p} = 0.04728$, and unpolarized light has $R = 0.1336$. The degree of polarization is $P = (0.21989 - 0.04728)/(0.21989 + 0.04728) = 0.646$.

(b) The glasses stop the horizontal s part and pass the vertical p part. They remove the fraction $R_\mathrm{s}/(R_\mathrm{s} + R_\mathrm{p}) = 0.823$ of the glare.

(c) At Brewster's angle, $53.1^\circ$ from the normal, the glare is all s light, and the glasses remove all of it. The Sun then stands $90^\circ - 53.1^\circ = 36.9^\circ$ above the horizon. At $30^\circ$ above the horizon they remove 96 percent (@ex:frs-water60), and at $20^\circ$ only 82 percent. The glare at $20^\circ$ is also 3.4 times stronger than at Brewster's angle, $0.1336/0.0392$.
:::

::: answer exr:frs-brewster-window
(a) $\theta_\mathrm{B} = 56.57^\circ$ and $\theta_2 = 33.43^\circ$. (b) $R_\mathrm{s} = 0.1545$, and $(1 - 0.1545)^8 = 0.261$ of the s light survives. (c) \qty{1.41}{mm}.
:::

::: solution exr:frs-brewster-window
(a) $\theta_\mathrm{B} = \arctan 1.51509 = 56.574^\circ$, and inside the plate $\theta_2 = 90^\circ - \theta_\mathrm{B} = 33.426^\circ$.

(b) At Brewster's angle $r_\mathrm{s} = \cos 2\theta_\mathrm{B} = \cos 113.148^\circ = -0.39311$, so $R_\mathrm{s} = 0.15454$. A round trip crosses two windows twice, which is eight surfaces. So $(1 - 0.15454)^8 = 0.84546^8 = 0.261$ of the s light survives, while all of the p light does.

(c) $\sin(\theta_1 - \theta_2) = \sin 23.148^\circ = 0.39311$ and $\cos\theta_2 = 0.83459$. @eq:rfr-plate gives $s = \qty{3.0}{mm} \times 0.39311/0.83459 = \qty{1.41}{mm}$. The mirror at that end of the tube must sit on the shifted beam.
:::

::: answer exr:frs-pile-derive
(a) $T_1T_2(1 + R_1R_2 + R_1^2R_2^2 + \dots) = T_1T_2/(1 - R_1R_2)$. (b) Each new surface turns $(1 - R)/(1 + (m - 1)R)$ into $(1 - R)/(1 + mR)$. (c) 49 plates.
:::

::: solution exr:frs-pile-derive
(a) The light passes the first layer with $T_1$ and the second with $T_2$, so $T_1T_2$ goes straight through. A part reflects at the second layer, again at the first, and then passes the second. It adds $T_1R_2R_1T_2$. Each further round trip multiplies by $R_1R_2$, so the sum is a geometric series:
$$ T = T_1T_2\,(1 + R_1R_2 + R_1^2R_2^2 + \dots) = \frac{T_1T_2}{1 - R_1R_2} . $$

(b) For $m = 1$ the formula gives $1 - R$, which is right. Suppose that $m$ surfaces pass $T_1 = (1 - R)/(1 + (m - 1)R)$, so they reflect $R_1 = mR/(1 + (m - 1)R)$. Add one more surface with $T_2 = 1 - R$ and $R_2 = R$. Then
$$ 1 - R_1R_2 = \frac{1 + (m - 1)R - mR^2}{1 + (m - 1)R} = \frac{(1 - R)(1 + mR)}{1 + (m - 1)R} , $$
and (a) gives
$$ T = \frac{(1 - R)^2}{1 + (m - 1)R}\cdot\frac{1 + (m - 1)R}{(1 - R)(1 + mR)} = \frac{1 - R}{1 + mR} , $$
the formula for $m + 1$ surfaces.

(c) $P = 0.9$ needs $T_{\mathrm{s},N} = (1 - P)/(1 + P) = 0.0526$. @eq:frs-pile then gives $1 + (2N - 1) \times 0.1553 = 0.8447/0.0526 = 16.05$, so $2N - 1 = 96.9$ and $N = 49$. A pile is a poor polarizer by transmission.
:::

::: hint exr:frs-pile-derive
In (b), treat the first $m$ surfaces as one layer and the new surface as the second, and use (a). The numerator $1 + (m - 1)R - mR^2$ factors as $(1 - R)(1 + mR)$.
:::

## Inside total reflection

::: answer exr:frs-tir-water
(a) The critical angle is $48.59^\circ$, less than $60^\circ$. (b) $\delta_\mathrm{s} = 81.8^\circ$, $\delta_\mathrm{p} = 114.0^\circ$ and $\Delta = 32.2^\circ$. (c) $\tan(\Delta/2) = 0.28871$ gives $32.2^\circ$ again.
:::

::: solution exr:frs-tir-water
(a) $\sin\theta_\mathrm{c} = 1/1.3334$, so $\theta_\mathrm{c} = 48.59^\circ$. The light meets the surface beyond it and reflects totally.

(b) $n_1\sin\theta_1 = 1.3334 \times 0.86603 = 1.15476$, so $b = \sqrt{1.15476^2 - 1} = 0.57747$. With $a = 1.3334 \times 0.5 = 0.66670$, $\tan(\delta_\mathrm{s}/2) = 0.86616$, so $\delta_\mathrm{s} = 81.8^\circ$. Next, $\tan(\delta_\mathrm{p}/2) = 1.3334 \times 0.57747/0.5 = 1.54000$, so $\delta_\mathrm{p} = 114.0^\circ$. The difference is $\Delta = 32.2^\circ$.

(c) With $n = 1/1.3334 = 0.74996$, $n^2 = 0.56245$, and @eq:frs-tir-delta gives $\tan(\Delta/2) = 0.5 \times \sqrt{0.75 - 0.56245}/0.75 = 0.28871$. So $\Delta/2 = 16.10^\circ$ and $\Delta = 32.2^\circ$.
:::

::: answer exr:frs-rhomb-silica
(a) $\Delta_\text{max} = 42.1^\circ$ at $53.2^\circ$. (b) Two reflections give at most $84.3^\circ$. (c) At $45.5^\circ$ and at $68.3^\circ$. The angle $45.5^\circ$ gives the shorter prism.
:::

::: solution exr:frs-rhomb-silica
(a) With $n = 1/1.4570 = 0.68634$, $\tan(\Delta_\text{max}/2) = (1 - n^2)/(2n) = 0.52894/1.37268 = 0.38533$. So $\Delta_\text{max}/2 = 21.07^\circ$ and $\Delta_\text{max} = 42.1^\circ$. Setting the derivative of @eq:frs-tir-delta to zero puts the largest value at $\sin^2\theta_1 = 2n^2/(1 + n^2) = 0.64044$, so $\theta_1 = 53.2^\circ$.

(b) Two reflections give at most $2 \times 42.1^\circ = 84.3^\circ$, short of $90^\circ$.

(c) Solve @eq:frs-tir-delta for $\Delta = 30^\circ$ on each side of the largest value. The angles are $45.5^\circ$ and $68.3^\circ$. At $45.5^\circ$ the beam moves less far along the prism between reflections, so the prism is shorter. But near the critical angle, $43.3^\circ$, $\Delta$ changes fast with the angle. At $68.3^\circ$ a small error of alignment matters much less.
:::

::: answer exr:frs-tirf
(a) $61.42^\circ$. (b) \qty{114}{nm}. (c) 0.42 at \qty{100}{nm} and $1.6 \times 10^{-4}$ at \qty{1}{\micro m}.
:::

::: solution exr:frs-tirf
(a) $\sin\theta_\mathrm{c} = 1.333/1.518 = 0.87813$, so $\theta_\mathrm{c} = 61.42^\circ$.

(b) $n_1\sin\theta_1 = 1.518 \times 0.90631 = 1.37578$, and $\sqrt{1.37578^2 - 1.333^2} = 0.34041$. So $\kappa = (2\pi/\qty{488}{nm}) \times 0.34041 = \qty{4.383e-3}{nm^{-1}}$. The irradiance falls by $e$ in $1/(2\kappa) = \qty{114}{nm}$.

(c) At \qty{100}{nm}, $e^{-100/114.1} = 0.42$. At \qty{1000}{nm}, $e^{-8.77} = 1.6 \times 10^{-4}$. A cell is several micrometres thick, but only the layer within about \qty{0.2}{\micro m} of the glass is lit. Only the dye molecules in the base of the cell glow. The inside stays dark, so the image of the base is sharp and free of haze.
:::

::: answer exr:frs-fingerprint
(a) $41.14^\circ$ against air and $67.08^\circ$ against skin. The light reflects totally under the valleys only. (b) \qty{222}{nm}. (c) $e^{-450}$, far less than any sensor can see.
:::

::: solution exr:frs-fingerprint
(a) $\sin\theta_\mathrm{c} = 1/1.52$ gives $41.14^\circ$, and $\sin\theta_\mathrm{c} = 1.40/1.52$ gives $67.08^\circ$. At $45^\circ$ the light is beyond the first angle and short of the second. So it reflects totally where air lies on the glass, and it enters the skin where a ridge touches.

(b) $n_1\sin\theta_1 = 1.52 \times 0.70711 = 1.07480$, so $\kappa = (2\pi/\qty{550}{nm}) \times \sqrt{1.07480^2 - 1} = (2\pi/\qty{550}{nm}) \times 0.39396$. Then $1/\kappa = \qty{222}{nm}$.

(c) $2\kappa d = 2 \times \qty{50000}{nm}/\qty{222}{nm} = 450$, so $T \approx e^{-450}$. Even a gap of \qty{0.5}{\micro m} passes only a few percent, since $e^{-4.5} = 0.011$ and $T_0$ is between 1 and 4. The valleys reflect totally and look bright. The ridges take the light into the skin, where it scatters and is absorbed, so they look dark.
:::

## Lab: Brewster's angle from a screen

::: answer exr:frs-lab-height
(a) $n = 1.515$ and $\theta_\mathrm{B} = 56.6^\circ$. (b) 22 readings. (c) To cancel the bias of the direction from which the eye arrives.
:::

::: solution exr:frs-lab-height
(a) @eq:frs-lab-model gives $n = 50.0/33.0 = 1.515$, and $\theta_\mathrm{B} = \arctan 1.515 = 56.6^\circ$.

(b) The relative error of $n$ is that of the mean height, $(\qty{2.0}{cm}/\sqrt{N})/\qty{33.0}{cm}$. An error of 0.02 in $n$ is 1.32 percent, so $2.0/\sqrt{N} = 0.436$ and $\sqrt{N} = 4.59$. That needs $N = 21.1$, so 22 readings, if the distance $x$ is known well.

(c) The dark angle is broad, and the eye tends to stop as soon as it enters the dark region. Readings from above then fall high and readings from below fall low. Taken in turn, the two errors cancel in the mean.
:::
