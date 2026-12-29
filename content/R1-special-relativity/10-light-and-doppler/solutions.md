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
