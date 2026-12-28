---
title: Many beams
---

A plate of bare glass reflects about 4 percent of the light at each face. Light that enters the plate bounces back and forth inside it, but each round trip keeps only 4 percent of 4 percent. In the light that passes, the second beam is more than 600 times weaker than the first. Two beams carry almost all the light, and Chapter 7 added them. Now coat both faces so that each reflects 90 percent. Then the light bounces many times before it fades, and every bounce adds a beam. This section adds all of these beams at once, with the sum of a geometric series.

## Beams between two mirrors

Take two flat mirrors, parallel to each other and the distance $d$ apart, with a medium of index $n$ between them. Each mirror reflects the part $R$ of the irradiance and passes the part $T$. Light of wavelength $\lambda$ meets the first mirror. Inside the gap it runs at the angle $\theta$ to the normal, and it splits again at each mirror. One part leaves through the second mirror, and the rest goes back for another round trip (@fig:fpi-beams).

::: figure fig:fpi-beams {fig=e3-09-beams width=1}
The many beams between two parallel mirrors, drawn at a slant to keep them apart. A beam of field $E_0$ enters from the left. At each mirror part of the light reflects and part passes. The beams that leave on the right have the fields $TE_0$, $TRE_0$, $TR^2E_0$ and so on. Each is a round trip behind the one before it. The beams that leave on the left are drawn faint.
:::

The first beam that leaves on the right has passed both mirrors, once each. At normal incidence its field is $TE_0$. The reason is that the factors of the field in and out of a surface multiply to $T$. For a face between the indices $n_1$ and $n_2$ they are $2n_1/(n_1 + n_2)$ and $2n_2/(n_1 + n_2)$. Their product is the $T$ of @eq:frs-normal-rt. A mirror with coatings follows the same rule.

Each later beam has made one more round trip in the gap. On the way it reflects twice, once from each mirror, and the two reflections multiply its field by $r^2 = R$. The round trip also adds the optical path $2nd\cos\theta$ of a film (@eq:ifr-film-path), which gives the phase
$$ \delta = \frac{4\pi nd\cos\theta}{\lambda} . $$ {#eq:fpi-delta}
Any phase that the two reflections add is counted in $\delta$ too. So the fields that leave on the right are $TE_0$, $TE_0Re^{i\delta}$, $TE_0R^2e^{2i\delta}$, and so on. Each is the one before it, multiplied by the same complex number $Re^{i\delta}$.

::: derivation der:fpi-airy (The Airy transmission)
The fields form a geometric series with the ratio $x = Re^{i\delta}$. Its modulus $R$ is less than 1, so the series has a sum, $1 + x + x^2 + \ldots = 1/(1 - x)$ (math3:N1). The total field that leaves is
$$ E_\mathrm{t} = TE_0\left(1 + Re^{i\delta} + R^2e^{2i\delta} + \ldots\right) = \frac{TE_0}{1 - Re^{i\delta}} . $$ {#eq:fpi-sum}
The irradiance is proportional to the squared modulus of the field. The squared modulus of $1 - Re^{i\delta}$ is the product with its conjugate:
$$ \left(1 - Re^{i\delta}\right)\left(1 - Re^{-i\delta}\right) = 1 - 2R\cos\delta + R^2 . $$
Use $\cos\delta = 1 - 2\sin^2(\delta/2)$. Then $1 - 2R + R^2 + 4R\sin^2(\delta/2) = (1 - R)^2 + 4R\sin^2(\delta/2)$. Divide the top and the bottom by $(1 - R)^2$:
$$ \frac{I_\mathrm{t}}{I_0} = \left(\frac{T}{1 - R}\right)^2\frac{1}{1 + F\sin^2(\delta/2)} , \qquad F = \frac{4R}{(1 - R)^2} . $$ {#eq:fpi-airy}
:::

Mirrors that absorb nothing have $R + T = 1$, so the first factor is 1. The part of the light that gets through is then
$$ \frac{I_\mathrm{t}}{I_0} = \frac{1}{1 + F\sin^2(\delta/2)} . $$ {#eq:fpi-airy-lossless}
This is the **Airy transmission function**, named after George Airy. The number $F$ is the **coefficient of finesse**, and it depends only on the reflectance of the mirrors. With no absorption, the light that does not pass is reflected, so $I_\mathrm{r}/I_0 = F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$.

## The phasor spiral

Why should many beams be so much sharper than two? Draw each beam that leaves as a phasor, as in Chapter 7 (@fig:ifr-phasors). Each phasor is shorter than the one before it by the factor $R$, and it is turned by the angle $\delta$. Put them tip to tail, and the irradiance is the squared length of the chain from its start to its end (@fig:fpi-phasors).

::: figure fig:fpi-phasors {fig=e3-09-phasors width=1}
The phasors of the beams that leave a pair of mirrors with $R = 0.80$, tip to tail, in units of $E_0$. The first phasor has the length $T = 0.20$. (a) At $\delta = 0$ they lie in a line, and their sum has the length 1. (b) At $\delta = 20^\circ$ the chain curls into a spiral, and the sum has the length 0.54, so 29 percent of the light gets through. (c) At $\delta = 180^\circ$ they point in turn forwards and back, and the sum has the length 0.11.
:::

At $\delta = 0$, or at any whole number of turns, all the phasors point the same way. Their lengths add to $T/(1 - R)$, which is 1 for mirrors that absorb nothing. Away from this, the chain curls into a spiral. The beams that count are the first $1/(1 - R)$ or so, since $R^k$ is small after that. With $R = 0.80$ about five beams count. A turn of $20^\circ$ between beams turns the chain through about $100^\circ$ over these five, and the sum falls to half. With $R = 0.99$ about a hundred beams count, so a turn of a few degrees between beams is enough to close the spiral. The more beams count, the smaller the change of $\delta$ that spoils their agreement.

## Sharp peaks

@fig:fpi-airy draws @eq:fpi-airy-lossless for three reflectances. Where $\delta$ is a whole number of turns, $\sin(\delta/2) = 0$ and all the light gets through, whatever $R$ is. Halfway between, at $\delta = \pi$, the transmission falls to its least value $1/(1 + F) = (1 - R)^2/(1 + R)^2$.

::: figure fig:fpi-airy {fig=e3-09-airy width=1 interactive=fpi-airy}
The Airy transmission $I_\mathrm{t}/I_0$ of two mirrors that absorb nothing, against the phase $\delta$ of one round trip, for $R = 0.04$, 0.50 and 0.90. The coefficients of finesse are $F = 0.17$, 8.0 and 360. Bare glass gives a gentle ripple, and good mirrors give narrow peaks with almost no light between them. In the moving figure, set the reflectance and the phase, and watch the peaks sharpen and the phasor spiral close.
:::

How wide is a peak? Near the peak at $\delta = 2\pi m$, put $\delta = 2\pi m + x$ with a small $x$. Then $\sin^2(\delta/2) = \sin^2(x/2)$, which is close to $x^2/4$. The transmission is half its peak where $Fx^2/4 = 1$, at $x = \pm 2/\sqrt{F}$. So the full width of a peak at half its height is
$$ \varepsilon = \frac{4}{\sqrt{F}} = \frac{2(1 - R)}{\sqrt{R}} . $$ {#eq:fpi-width}
The step $\sin(x/2) \approx x/2$ needs a small $x$, so this holds well for $F$ above about 10, which is $R$ above about 0.5. For $R = 0.90$ it gives $\varepsilon = \qty{0.21}{rad}$, a thirtieth of the distance $2\pi$ from one peak to the next.

Bare glass behaves in another way. With $R = 0.04$ the coefficient is $F = 0.17$, and the transmission swings only from 1 to 0.85. These are the weak fringes of two beams that Chapter 7 found in a glass plate. Many beams matter only when the mirrors reflect well.

::: example ex:fpi-two-mirrors (Two mirrors of 99 percent)
Two mirrors that absorb nothing each reflect 99 percent of red light of \qty{633}{nm}. They face each other in air, along the beam. Find the transmission at a peak and halfway between two peaks. Find also the change of the gap that brings a peak down to half.

*Estimate.* One mirror passes 1 percent. So the light that leaks through both should be about 1 percent of 1 percent, $10^{-4}$, unless the beams add in step.

*Solution.* $F = 4 \times 0.99/0.01^2 = 39\,600$. At a peak @eq:fpi-airy-lossless gives $I_\mathrm{t}/I_0 = 1$, all of the light. Halfway between peaks it gives $1/39\,601 = 2.5 \times 10^{-5}$. The width of a peak is $\varepsilon = 4/\sqrt{39\,600} = \qty{0.0201}{rad}$. With $\theta = 0$, @eq:fpi-delta gives $\delta = 4\pi d/\lambda$, so a change $\Delta d$ of the gap changes $\delta$ by $4\pi\,\Delta d/\lambda$. Half the width is reached when this equals $\varepsilon/2$:
$$ \Delta d = \frac{\lambda\varepsilon}{8\pi} = \frac{\qty{633}{nm} \times 0.0201}{8\pi} = \qty{0.51}{nm} . $$

*Check.* The estimate of $10^{-4}$ lies between the two answers, $2.5 \times 10^{-5}$ and 1. Beams in step make the transmission ten thousand times larger than the estimate. Beams out of step make it four times smaller.
:::

This answers the question of @fig:fpi-predict. The meter reads anything from 0.0025 percent to 100 percent of the beam. A change of the gap by half a nanometre moves it from the top of a peak to half. At a peak the reflected beams cancel, so no light comes back. The light also piles up between the mirrors. Take an air gap between thin mirrors. The field that enters the gap is $\sqrt{T}E_0$, and the wave that runs forwards in the gap has the field $\sqrt{T}E_0/(1 - Re^{i\delta})$. At a peak its irradiance is $T/(1 - R)^2 = 1/(1 - R)$ times that of the beam. For $R = 0.99$ the light in the gap is 100 times brighter than the beam that feeds it.

## Mirrors that absorb

A thin film of silver reflects well, but it also absorbs some of the light. Let each mirror absorb the part $A$, so that $R + T + A = 1$. At a peak the first factor of @eq:fpi-airy is $[T/(1 - R)]^2 = [T/(T + A)]^2$, less than 1. A film of silver with $R = 0.90$, $T = 0.05$ and $A = 0.05$ gives a peak of only $(0.05/0.10)^2 = 0.25$. The light that piles up in the gap is absorbed a little at each bounce. So a thicker film of silver gives a narrower peak, but less light at its top. @sec:fpi-filters-mirrors builds mirrors that absorb almost nothing.

::: check chk:fpi-many-beams
1. Two mirrors that absorb nothing reflect 70 percent each. Find $F$ and the least transmission.
2. Why does all the light get through at a peak, however well the mirrors reflect?
3. Find the full width $\varepsilon$ of a peak for $R = 0.90$, in degrees.
4. Each mirror has $R = 0.80$ and $T = 0.15$. Find the transmission at a peak.
:::
