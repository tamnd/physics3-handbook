---
title: Solutions
---

## Check yourself

::: answer chk:dop-ready
1. At $\beta = 0.6$, $\kappa = \sqrt{1.6/0.4} = 2$. At $\beta = 0.8$, $\kappa = \sqrt{1.8/0.2} = 3$.
2. A photon has $E = pc$, so $pc = \qty{2}{eV}$. Its frequency is $f = E/h = 2/(4.1357 \times 10^{-15}) = \qty{4.836e14}{Hz}$.
3. $\gamma = 1.25$, so $E' = 1.25\,(10 - 0.6 \times 6) = \qty{8}{GeV}$ and $p'_x c = 1.25\,(6 - 0.6 \times 10) = 0$, while $p'_y c = \qty{8}{GeV}$ does not change. Here $E^2 - (pc)^2 = 100 - 36 - 64 = 0$: the particle is a photon, and in $S'$ it moves along $y'$.
4. The source moves through the air toward you, so the frequency is $440 \times 343/(343 - 30) = \qty{482.2}{Hz}$.
:::

::: answer chk:dop-doppler
1. $D = \sqrt{0.2/1.8} = 1/3$, so the wavelength is $3 \times 500 = \qty{1500}{nm}$, in the infrared.
2. The wavelength is longer, so the star recedes. By @eq:dop-wavelength, $\lambda/\lambda_0 = 1.002$, so $D = 1/1.002$. Solve $D^2 = (1 + \beta)/(1 - \beta)$ for $\beta$: $\beta = (D^2 - 1)/(D^2 + 1) = -0.001998$. The star recedes at $0.001998c$, or \qty{599}{km/s}.
3. For light there is no air that could tell the two cases apart. By the first postulate only the speed at which the two approach can enter, and both cases have $D = \sqrt{1.5/0.5} = 1.732$.
:::

::: answer chk:dop-any-angle
1. At $0.8c$, $\gamma = 5/3$. At $90°$ in the frame of the receiver, $f/f_0 = 1/\gamma = 0.6$. At $90°$ in the frame of the source, $f/f_0 = \gamma = 1.667$.
2. $\cos\theta_0 = (1 - 0.6)/0.8 = 0.5$, so $\theta_0 = 60°$.
3. $\beta = 1.0007 \times 10^{-4}$, and $1 - 1/\gamma \approx \beta^2/2 = 5.0 \times 10^{-9}$, five parts in a thousand million.
:::

::: answer chk:dop-aberration
1. By @eq:dop-aberration, $\cos\theta = (0.5 + 0.6)/(1 + 0.6 \times 0.5) = 1.1/1.3 = 0.8462$, so $\theta = 32.2°$.
2. $\sin\theta_\mathrm{h} = 0.01$, so $\theta_\mathrm{h} = 0.01$ rad, or $0.573°$.
3. The tilt follows from the Lorentz transformation of the direction of the light, @eq:dop-starlight. It depends on the velocity of the telescope relative to the frame in which the light falls straight down, and it needs no ether. The yearly ellipse comes from the change of the velocity of the Earth over the year.
:::

::: answer chk:dop-ives-stilwell
1. By @eq:dop-mean-shift the mean moves by $\beta^2/2 = 4.5 \times 10^{-6}$ of $\lambda_0$, toward the red.
2. The mean of the two lines is $\gamma\lambda_0$ for every angle $\theta$, as long as the two lines come from opposite directions. The mirror sends the light back along its own path, so the angles stay opposite when the spectrograph is tilted.
3. The factors for receding and for approaching at one speed multiply to 1, so $\beta$ drops out of @eq:dop-ring-product. The four frequencies test the rule. Without time dilation the product would carry the factor $1 - \beta^2$.
:::

::: answer chk:dop-astronomy
1. $1 + z = 721.9/656.3 = 1.1000$, so $z = 0.100$. Then $(1 + z)^2 = 1.21$ and $\beta = 0.21/2.21 = 0.0950$, or \qty{28500}{km/s}.
2. Any two of: motion across the line of sight (the transverse effect), light that climbs out of a field of gravity, and the expansion of the universe.
3. No. At $0.6c$, $\gamma\beta = 1.25 \times 0.6 = 0.75$, so by @eq:dop-apparent-max the largest apparent speed is $0.75c$, at $\cos\theta = 0.6$, or $53.1°$.
:::

::: answer chk:dop-gnss-lab
1. A negative rate means that the distance shrinks, so the satellite comes closer. Its shift is $+500 \times 1.57542 \times 10^9/2.998 \times 10^8 = +\qty{2628}{Hz}$.
2. The drift adds the same amount to every rate, \qty{300}{m/s} for one part in a million. Left in, it would raise or lower the largest rate by as much as the effect of the turning of the Earth, or more.
3. Overhead, the velocity of the satellite is at right angles to the line of sight. It comes no closer, so the term $\beta\cos\theta$ of @eq:dop-angle-series vanishes.
:::

## Exercises

::: answer exr:dop-radar
(a) $D^2 f$. (b) \qty{4833}{Hz}. (c) About $\qty{5e-4}{Hz}$.
:::

::: solution exr:dop-radar
(a) The car moves toward the gun, so it receives the frequency $Df$. It sends that frequency back as a source that moves toward the gun, and the gun receives $D \times Df = D^2 f$. (b) Here $\beta = 30/299\,792\,458 = 1.0007 \times 10^{-7}$. By @eq:dop-factor, $D^2 = (1 + \beta)/(1 - \beta)$, so $D^2 - 1 = 2\beta/(1 - \beta) = 2.0014 \times 10^{-7}$. The shift is $2.0014 \times 10^{-7} \times 24.15 \times 10^9 = \qty{4833}{Hz}$. (c) Expand $D^2 = (1 + \beta)(1 + \beta + \beta^2 + \dots) = 1 + 2\beta + 2\beta^2 + \dots$. The part of second order is $2\beta^2 f = 2 \times (1.0007 \times 10^{-7})^2 \times 24.15 \times 10^9 = \qty{4.8e-4}{Hz}$, far below what the gun resolves.
:::

::: answer exr:dop-relay
(a) Each factor is $\sqrt{0.5/1.5} = 0.5774$, and their product is $1/3$. (b) $0.8c$, and $D = 1/3$. (c) The logarithm of $D$ is the rapidity, and rapidities add.
:::

::: solution exr:dop-relay
(a) The relay recedes from the source at $0.5c$, so $\beta = -0.5$ and $D_1 = \sqrt{0.5/1.5} = 0.5774$. The receiver recedes from the relay at $0.5c$, so $D_2 = 0.5774$ too. The receiver gets the frequency $D_2 D_1 f_0$, and $D_1 D_2 = 0.5/1.5 = 1/3$. (b) By @eq:lrt-add the receiver moves relative to the source at $(0.5 + 0.5)/(1 + 0.25) = 0.8$ times $c$. At $\beta = -0.8$, @eq:dop-factor gives $D = \sqrt{0.2/1.8} = 1/3$, the same as (a). (c) By @sec:dop-doppler, $D = e^\phi$ with $\phi$ the rapidity of approach, here negative. Two boosts in a row add their rapidities (@eq:lrt-rapidity-sum), so their factors multiply: $e^{\phi_1}e^{\phi_2} = e^{\phi_1 + \phi_2}$.
:::

::: answer exr:dop-second-order
Light: 1.01005038. Moving source: 1.01010101. Moving listener: 1.01000000. Each difference is close to $\beta^2/2 = 5 \times 10^{-5}$.
:::

::: solution exr:dop-second-order
At $\beta = 0.01$ the factor of light is $\sqrt{1.01/0.99} = 1.01005038$. The factor of a moving source is $1/0.99 = 1.01010101$, and that of a moving listener is $1.01000000$. By @eq:dop-series, light has the term $\beta^2/2 = 5.0 \times 10^{-5}$ beyond $1 + \beta$, and the moving source has $\beta^2 = 1.0 \times 10^{-4}$. The differences are $1.01005038 - 1.01000000 = 5.04 \times 10^{-5}$ and $1.01010101 - 1.01005038 = 5.06 \times 10^{-5}$. Both are $5.0 \times 10^{-5}$ to two figures; the small rest comes from the terms of third order.
:::

::: answer exr:dop-five-angles
\qty{288.7}{nm}, \qty{433.0}{nm}, \qty{577.4}{nm}, \qty{721.7}{nm} and \qty{866.0}{nm}. The three at $60°$, $90°$ and $120°$ are visible.
:::

::: solution exr:dop-five-angles
At $0.5c$, $\gamma = 1/\sqrt{0.75} = 1.1547$. By @eq:dop-angle the wavelength is $\lambda = \gamma(1 - \beta\cos\theta)\lambda_0 = 577.35\,(1 - 0.5\cos\theta)$ nm. At $\theta = 0$ the bracket is 0.5, and $\lambda = \qty{288.7}{nm}$, in the ultraviolet. At $60°$ it is 0.75 and $\lambda = \qty{433.0}{nm}$. At $90°$ it is 1 and $\lambda = \qty{577.4}{nm}$. At $120°$ it is 1.25 and $\lambda = \qty{721.7}{nm}$. At $180°$ it is 1.5 and $\lambda = \qty{866.0}{nm}$, in the infrared. Only the three middle values lie between \qty{380}{nm} and \qty{750}{nm}.
:::

::: answer exr:dop-no-shift-limits
(a) $\cos\theta_0 \approx \beta/2 \to 0$ as $\beta \to 0$, and $\cos\theta_0 \to 1$ as $\beta \to 1$. (b) $\beta = 2\sqrt{2}/3 = 0.9428$, where $\gamma = 3$. (c) $29.8°$ and $17.0°$.
:::

::: solution exr:dop-no-shift-limits
(a) At low speeds $1/\gamma = 1 - \beta^2/2 + \dots$, so $1 - 1/\gamma \approx \beta^2/2$ and $\cos\theta_0 \approx \beta/2$. This tends to 0, and $\theta_0$ tends to $90°$. As $\beta \to 1$, $1/\gamma \to 0$, and $\cos\theta_0 \to 1/1 = 1$, so $\theta_0 \to 0$. (b) Try $\gamma = 3$, where $\beta = \sqrt{1 - 1/9} = 2\sqrt{2}/3 = 0.9428$. Then $\cos\theta_0 = (2/3)/(2\sqrt{2}/3) = 1/\sqrt{2}$, and $\theta_0 = 45°$. The value of $\cos\theta_0$ grows with $\beta$, so this is the only speed. (c) At $0.99c$, $\gamma = 7.0888$ and $\cos\theta_0 = 0.85893/0.99 = 0.86761$, so $\theta_0 = 29.8°$. At $0.999c$, $\gamma = 22.366$ and $\cos\theta_0 = 0.95529/0.999 = 0.95625$, so $\theta_0 = 17.0°$.
:::

::: answer exr:dop-two-formulas
(a) and (b) $1/(\gamma(1 - \beta\cos\theta)) = \gamma(1 + \beta\cos\theta')$. (c) Both give $1/\gamma$.
:::

::: hint exr:dop-two-formulas
Put the fraction of @eq:dop-aberration over the common denominator $1 + \beta\cos\theta'$. The terms in $\beta\cos\theta'$ cancel, and $1 - \beta^2 = 1/\gamma^2$.
:::

::: solution exr:dop-two-formulas
(a) With @eq:dop-aberration,

$$
1 - \beta\cos\theta = \frac{(1 + \beta\cos\theta') - \beta(\cos\theta' + \beta)}{1 + \beta\cos\theta'} = \frac{1 - \beta^2}{1 + \beta\cos\theta'} = \frac{1}{\gamma^2(1 + \beta\cos\theta')} .
$$

The terms $\beta\cos\theta'$ and $-\beta\cos\theta'$ cancel in the numerator, and $1 - \beta^2 = 1/\gamma^2$. (b) Put (a) into @eq:dop-angle:

$$
\frac{f}{f_0} = \frac{1}{\gamma(1 - \beta\cos\theta)} = \frac{\gamma^2(1 + \beta\cos\theta')}{\gamma} = \gamma(1 + \beta\cos\theta') ,
$$

which is @eq:dop-angle-source. (c) At $\theta = 90°$ the inverse of @eq:dop-aberration gives $\cos\theta' = (0 - \beta)/(1 - 0) = -\beta$. Then @eq:dop-angle-source gives $\gamma(1 - \beta^2) = 1/\gamma$, and @eq:dop-angle gives $1/\gamma$ directly.
:::

::: answer exr:dop-headlight-electron
$\gamma = 1957$, and the half angle is \qty{0.511}{mrad}, or $0.0293°$.
:::

::: solution exr:dop-headlight-electron
$\gamma = 1000/0.511 = 1957$. By @eq:dop-headlight, $\sin\theta_\mathrm{h} = 1/1957 = 5.11 \times 10^{-4}$. For so small an angle the sine equals the angle in radians, so $\theta_\mathrm{h} = \qty{0.511}{mrad}$. In degrees this is $5.11 \times 10^{-4} \times 180/\pi = 0.0293°$.
:::

::: answer exr:dop-ship-star
(a) $60°$. (b) Bluer by $\gamma = 1.155$. (c) More than $60°$ from the direction of motion.
:::

::: solution exr:dop-ship-star
(a) In the frame of the stars the light of the star travels across the motion, with $\cos\theta = 0$. In the frame of the ship it has $\cos\theta' = (0 - 0.5)/(1 - 0) = -0.5$, so it comes from the direction with the cosine $+0.5$ toward the front, at $60°$ from the direction of motion. (b) The boost of the four-momentum to the frame of the ship gives $E' = \gamma(E - \beta p_x c)$ with $p_x = 0$, so $E' = \gamma E$. At $0.5c$, $\gamma = 1/\sqrt{0.75} = 1.155$, and the light is shifted toward the blue by that factor. (c) The stars at $90°$ in the frame of the stars appear at $60°$, and the half of the sky ahead of the ship crowds inside that cone. The stars behind the ship fill the rest of the sky of the crew, more than $60°$ from the direction of motion.
:::

::: answer exr:dop-cone-energy
(a) $\beta = 0.99499$ and $\theta_\mathrm{h} = 5.74°$. (b) 19.95, 10 and 0.0501. (c) $\theta' = 154.8°$ and $\theta = 25.2°$, the angle of no shift.
:::

::: hint exr:dop-cone-energy
For (c) set $\gamma(1 + \beta\cos\theta') = 1$ in @eq:dop-angle-source, and put the result into @eq:dop-aberration.
:::

::: solution exr:dop-cone-energy
(a) $\beta = \sqrt{1 - 1/\gamma^2} = \sqrt{0.99} = 0.99499$. By @eq:dop-headlight, $\sin\theta_\mathrm{h} = 0.1$, so $\theta_\mathrm{h} = 5.74°$. (b) By @eq:dop-angle-source the energy is multiplied by $\gamma(1 + \beta\cos\theta')$. At $\theta' = 0$ this is $10 \times 1.99499 = 19.95$. At $90°$ it is $\gamma = 10$. At $180°$ it is $10 \times 0.00501 = 0.0501$. (c) The energy keeps its value where $\gamma(1 + \beta\cos\theta') = 1$, so $\cos\theta' = -(1 - 1/\gamma)/\beta = -0.9/0.99499 = -0.90453$ and $\theta' = 154.8°$. By @eq:dop-aberration,

$$
\cos\theta = \frac{-0.90453 + 0.99499}{1 - 0.99499 \times 0.90453} = \frac{0.090453}{0.100000} = 0.90453 ,
$$

so $\theta = 25.2°$. This is the angle of no shift of @eq:dop-no-shift, since $(1 - 1/\gamma)/\beta = 0.9/0.99499 = 0.90453$. The ray that keeps its energy leaves the source toward the back, and the boost turns it forward to $25.2°$.
:::

::: answer exr:dop-is-h3
(a) $\beta = 3.108 \times 10^{-3}$, \qty{932}{km/s}. (b) \qty{1.511}{nm} and \qty{2.35}{pm}. (c) 0.915.
:::

::: solution exr:dop-is-h3
(a) At the same kinetic energy, $\frac{1}{2}Mv^2$ is the same for both ions, so $v^2$ goes as $1/M$. The ion $\mathrm{H_3^+}$ has $3/2$ of the mass of $\mathrm{H_2^+}$, and its atoms have $1/\sqrt{3/2} = 1/1.2247$ of the speed of the atoms from $\mathrm{H_2^+}$. So $\beta = 3.806 \times 10^{-3}/1.2247 = 3.108 \times 10^{-3}$, and $v = 3.108 \times 10^{-3} \times \qty{2.998e5}{km/s} = \qty{932}{km/s}$. (b) The first-order shift is $\beta\lambda_0 = 3.108 \times 10^{-3} \times \qty{486.1}{nm} = \qty{1.511}{nm}$. By @eq:dop-mean-shift the mean moves by $\frac{1}{2}\beta^2\lambda_0 = 4.829 \times 10^{-6} \times \qty{486.1}{nm} = \qty{2.35}{pm}$. (c) $2.15/2.35 = 0.915$. In @fig:dop-ives it is the filled circle near \qty{1.5}{nm}, which lies further below the curve, as a fraction, than every other point except the open circle near \qty{1.4}{nm}.
:::

::: answer exr:dop-ring-lasers
(a) $\beta = 0.33838$. (b) \qty{385.73}{nm} and \qty{780.25}{nm}. (c) $1.5 \times 10^{-9}$, smaller than the error.
:::

::: solution exr:dop-ring-lasers
(a) The two conditions of @sec:dop-ives-stilwell give $\nu_\mathrm{p}/\nu_1 = \sqrt{(1 + \beta)/(1 - \beta)}$ and $\nu_2/\nu_\mathrm{a} = \sqrt{(1 + \beta)/(1 - \beta)}$. Their product is $\nu_\mathrm{p}\nu_2/(\nu_\mathrm{a}\nu_1) = (1 + \beta)/(1 - \beta)$. With the numbers,

$$
\frac{\nu_\mathrm{p}\nu_2}{\nu_\mathrm{a}\nu_1} = 2.022797 \times 1.0000363 = 2.022870 , \qquad \beta = \frac{2.022870 - 1}{2.022870 + 1} = 0.33838 .
$$

(b) $\lambda = c/\nu$, so $\lambda_\mathrm{p} = 2.99792458 \times 10^{8}/7.7721033 \times 10^{14} = \qty{385.73}{nm}$ and $\lambda_\mathrm{a} = 2.99792458 \times 10^{8}/3.8422553 \times 10^{14} = \qty{780.25}{nm}$. (c) The products are $\nu_\mathrm{a}\nu_\mathrm{p} = 2.9862405 \times 10^{17}\ \mathrm{MHz^2}$ and $\nu_1\nu_2$ smaller by $2.95 \times 10^{-9}$ of it. The square root halves this, $1.5 \times 10^{-9}$, the value that the experiment gives. It is smaller than its error of $2.3 \times 10^{-9}$, so the clocks of the ions agree with the factor $\gamma$. This part needs twelve significant digits, and ordinary double precision keeps about sixteen.
:::

::: answer exr:dop-z-large
(a) $0.8c$ and $0.96c$. (b) Their redshifts come from the expansion of the universe, whose rule is not @eq:dop-z-beta.
:::

::: solution exr:dop-z-large
(a) At $z = 2$, $(1 + z)^2 = 9$, and $\beta = 8/10 = 0.8$. At $z = 6$, $(1 + z)^2 = 49$, and $\beta = 48/50 = 0.96$. (b) @eq:dop-z-beta holds for a source that moves away in the same inertial frame as the receiver. The light of a distant quasar crosses an expanding universe, and the stretch of space on the way gives most of its redshift (@sec:dop-astronomy). No inertial frame holds both the quasar and us, so the formula of this chapter does not give their speed apart.
:::

::: answer exr:dop-jet-five
(a) $\gamma \ge 5.10$, and $\theta \le 22.6°$. (b) $3.4°$ and $19.2°$; the largest, $7.02c$, at $8.1°$.
:::

::: solution exr:dop-jet-five
(a) By @eq:dop-apparent-max the apparent speed is at most $\gamma\beta$. So $\gamma\beta \ge 5$, and with $\gamma^2 = 1 + \gamma^2\beta^2$ this gives $\gamma \ge \sqrt{26} = 5.10$. For $\beta \to 1$, @eq:dop-apparent becomes $\sin\theta/(1 - \cos\theta) = \cot(\theta/2)$, and it falls as $\theta$ grows. A slower blob has a smaller apparent speed at every angle. So $\cot(\theta/2) \ge 5$, and $\theta \le 2\arctan(1/5) = 22.6°$. (b) Solve $0.99\sin\theta = 5\,(1 - 0.99\cos\theta)$ by trying angles: the two roots are $\theta = 3.4°$ and $\theta = 19.2°$. At $0.99c$, $\gamma = 7.09$, and the largest apparent speed is $\gamma\beta = 7.02$, at $\cos\theta = 0.99$, or $8.1°$. It lies between the two roots.
:::

::: answer exr:dop-jet-clock
(a) $\tau/D$. (b) \qty{0.309}{yr}, or 113 days. (c) \qty{6.10}{yr}.
:::

::: hint exr:dop-jet-clock
In the frame of the quasar the ticks are $\gamma\tau$ apart. Then use the delay of @der:dop-apparent.
:::

::: solution exr:dop-jet-clock
(a) The clock moves at $\beta c$, so in the frame of the quasar two ticks are $t = \gamma\tau$ apart (@eq:tdl-dilation). By @der:dop-apparent they arrive $t\,(1 - \beta\cos\theta) = \gamma\,(1 - \beta\cos\theta)\,\tau$ apart. By @eq:dop-angle this is $\tau/D$. The ticks of the clock are crests of a slow wave, and they obey the same factor as the light. (b) In @ex:dop-jet, $D = 3.236$, so a year of the blob reaches us in $1/3.236 = \qty{0.309}{yr}$, or 113 days. (c) For the blob that recedes, $D = 0.1640$, and its year takes $1/0.1640 = \qty{6.10}{yr}$ to reach us. The two blobs age at the same rate, yet we watch one age twenty times faster than the other.
:::

::: answer exr:dop-gnss-drift
(a) \qty{240}{m/s}. (b) \qty{1260}{Hz}. (c) About a quarter of the largest rate and shift.
:::

::: solution exr:dop-gnss-drift
(a) A clock fast by the fraction $8 \times 10^{-7}$ adds $c$ times that fraction to every rate: $8 \times 10^{-7} \times \qty{2.998e8}{m/s} = \qty{240}{m/s}$. (b) The shift changes by the same fraction of the frequency: $8 \times 10^{-7} \times \qty{1575.42e6}{Hz} = \qty{1260}{Hz}$. (c) The largest rate on an Earth that does not turn is \qty{929}{m/s} and the largest shift \qty{4883}{Hz}. The drift is about a quarter of each, which is why step 5 of @lab:dop-gnss takes it off.
:::

::: answer exr:dop-gnss-elevation
(b) $\varphi = 35.24°$, $\rho = \qty{21672}{km}$, \qty{657}{m/s} and \qty{3453}{Hz}. (c) Zero.
:::

::: solution exr:dop-gnss-elevation
(a) In the triangle of the centre $C$, the observer $O$ and the satellite $S$, the angle at $O$ is $90° + e$, because the zenith lies along $CO$. By the rule of sines, $\sin S/R = \sin(90° + e)/a = \cos e/a$, so the angle at $S$ is $\arcsin(R\cos e/a)$. The three angles add up to $180°$, which gives $\varphi = 90° - e - \arcsin(R\cos e/a)$. (b) At $e = 45°$, $R\cos e/a = 6371 \times 0.7071/26\,562 = 0.1696$, whose arcsine is $9.76°$. So $\varphi = 35.24°$. Then

$$
\rho = \sqrt{a^2 + R^2 - 2aR\cos\varphi} = \sqrt{26\,562^2 + 6371^2 - 2 \times 26\,562 \times 6371 \times 0.8167} = \qty{21672}{km} .
$$

The rate is $vR\sin\varphi/\rho = 3874 \times 6371 \times 0.5770/21\,672 = \qty{657}{m/s}$, and the shift is $657 \times 5.255 = \qty{3453}{Hz}$. (c) At $e = 90°$, $\varphi = 0$, so $\sin\varphi = 0$, and the rate and the shift vanish.
:::
