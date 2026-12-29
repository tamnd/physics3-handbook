---
title: The Doppler factor along the line
---

A source of light and a receiver move toward each other or apart along the line that joins them. The source gives light of the frequency $f_0$ in its own frame. This section finds the frequency $f$ that the receiver measures, first by counting wave crests and then from the four-momentum of a photon.

## The crests as signals

A wave of light is a train of crests. In the frame of the source a crest leaves every $T_0 = 1/f_0$. Treat each crest as a signal. Chapter 6 found the time between two signals that a source sends to a receiver while the two move apart at $\beta c$ (@der:twn-signal-rate). The crests arrive $\kappa T_0$ apart, with $\kappa = \sqrt{(1 + \beta)/(1 - \beta)}$, and while the two come closer they arrive $T_0/\kappa$ apart. The derivation used only time dilation and the travel time of each signal, so it holds for crests as well as for radio pulses once a year.

The frequency is the inverse of the time between crests. So the receiver measures $f = f_0/\kappa$ when the two move apart, and $f = \kappa f_0$ when they come closer. Write both cases as one formula. Let $\beta c$ be the speed at which the source and the receiver come closer, with $\beta < 0$ when they move apart. The ratio of the two frequencies is then

$$
D = \frac{f}{f_0} = \sqrt{\frac{1 + \beta}{1 - \beta}} .
$$ {#eq:dop-factor}

The number $D$ is the Doppler factor. Light that approaches has $D > 1$, and its frequency rises. Light that recedes has $D < 1$, and its frequency falls. This change of frequency with the motion of the source or the receiver is the **relativistic Doppler effect**.

The wavelength changes the other way. In each frame the light moves at $c$, so $\lambda = c/f$ and $\lambda_0 = c/f_0$. Their ratio is

$$
\frac{\lambda}{\lambda_0} = \frac{f_0}{f} = \frac{1}{D} = \sqrt{\frac{1 - \beta}{1 + \beta}} .
$$ {#eq:dop-wavelength}

The source always gives the wavelength $\lambda_0$ in its own frame. The light of a source that recedes arrives with a longer wavelength, toward the red end of the spectrum. The light of a source that approaches arrives with a shorter wavelength, toward the blue end.

Two facts follow at once. First, turn the direction round. A source that approaches at $\beta c$ has the factor $D(\beta)$, and one that recedes at the same speed has $D(-\beta)$. Their product is

$$
D(\beta)\,D(-\beta) = \sqrt{\frac{1 + \beta}{1 - \beta}} \sqrt{\frac{1 - \beta}{1 + \beta}} = 1 .
$$

The shift on the way out undoes the shift on the way in. Second, in @exr:lrt-doppler-rapidity you found that $\gamma(1 + \beta) = e^\phi$, with $\phi$ the rapidity of @eq:lrt-rapidity. The same product is $D$, since $\gamma(1 + \beta) = (1 + \beta)/\sqrt{(1 - \beta)(1 + \beta)} = \sqrt{(1 + \beta)/(1 - \beta)}$. So $D = e^\phi$, and $\ln D$ is the rapidity of the receiver relative to the source.

## The factor from the four-momentum of a photon

Light also comes in photons. A photon has no mass, so its energy and its momentum are tied by $E = pc$ (@eq:emc-relation with $m = 0$). Its energy is $E = hf$, with $h$ the Planck constant, as Q1 shows. The boost of the four-momentum gives the factor again, without counting crests.

::: derivation der:dop-photon (The Doppler factor from the four-momentum)
Let the source be at rest in the frame $S$, and let it send a photon along the $+x$ axis. In $S$ the photon has the energy $E_0 = hf_0$ and the momentum $p_x = E_0/c$, with $p_y = p_z = 0$. Its four-momentum is

$$
P = \left( \frac{E_0}{c},\ \frac{E_0}{c},\ 0,\ 0 \right) .
$$

Let the receiver be at rest in the frame $S'$, which moves along $x$ at $\beta' c$ relative to $S$. The first row of the boost (@eq:fvc-boost) gives the energy in $S'$:

$$
\frac{E'}{c} = \gamma \left( \frac{E_0}{c} - \beta' p_x \right) = \gamma\,(1 - \beta')\,\frac{E_0}{c} .
$$

The receiver moves along $+x$, away from the source, when $\beta' > 0$, and toward it when $\beta' < 0$. Its speed of approach is therefore $\beta c$ with $\beta = -\beta'$, and the energy that it measures is

$$
E' = \gamma\,(1 + \beta)\,E_0 = \frac{1 + \beta}{\sqrt{(1 - \beta)(1 + \beta)}}\,E_0 = \sqrt{\frac{1 + \beta}{1 - \beta}}\,E_0 .
$$

The middle step writes $\gamma = 1/\sqrt{1 - \beta^2}$ as $1/\sqrt{(1 - \beta)(1 + \beta)}$. In $S'$ the photon has $E' = hf$, so $f/f_0 = E'/E_0$, and this is @eq:dop-factor.
:::

The two routes agree, and they had to. The count of crests is a matter of clocks and travel times. The energy of a photon is a component of a four-vector. Both change by the factor $D$, and @eq:dop-factor holds for every kind of light, from radio waves to gamma rays.

## Light is not sound

Sound also changes its pitch with motion, but its shift depends on more than the speed of approach. Sound travels through air, and the air has a frame of its own. Let $c_\mathrm{s}$ be the speed of sound and $\beta_\mathrm{s} = v/c_\mathrm{s}$. A source that moves toward a listener at rest in the air gives the factor $1/(1 - \beta_\mathrm{s})$: each wave crest leaves from a point nearer to the listener. A listener who moves toward a source at rest in the air finds the factor $1 + \beta_\mathrm{s}$: the listener meets the crests sooner. At $\beta_\mathrm{s} = 0.5$ these are 2 and 1.5. The two cases have the same speed of approach and different shifts. So the shift at a known speed tells whether the source or the listener moves through the air.

Light has no air. By the first postulate no experiment can tell whether the source or the receiver moves, so the shift of light can depend only on the speed at which the two approach. @eq:dop-factor is a function of that speed and of nothing else. It is also the geometric mean of the two factors of sound, with $\beta$ in place of $\beta_\mathrm{s}$:

$$
\sqrt{\frac{1}{1 - \beta} \times (1 + \beta)} = \sqrt{\frac{1 + \beta}{1 - \beta}} .
$$

At low speeds the three factors agree to first order. Expand them in powers of $\beta$. For the moving source $1/(1 - \beta) = 1 + \beta + \beta^2 + \dots$, and for the moving listener the factor is $1 + \beta$. For light write $D = (1 + \beta)(1 - \beta^2)^{-1/2}$, and use $(1 - x)^{-1/2} = 1 + x/2 + \dots$:

$$
D = (1 + \beta)\left( 1 + \frac{\beta^2}{2} + \dots \right) = 1 + \beta + \frac{\beta^2}{2} + \dots
$$ {#eq:dop-series}

The terms of first order are the same, $1 + \beta$. They differ in the second order, where light lies halfway between the two cases of sound. @fig:dop-factor shows the three curves over the whole range of speeds.

::: figure fig:dop-factor {fig=r1-10-factor width=1}
The Doppler factor $D = f/f_0$ against the speed of approach $\beta$, on a logarithmic scale of $D$; negative $\beta$ means that the source and the receiver move apart. The solid curve is light, @eq:dop-factor. The dashed curve is sound from a source that moves through the air, $1/(1 - \beta)$. The dotted curve is sound heard by a listener who moves through the air, $1 + \beta$. For sound, $\beta$ is the speed divided by the speed of sound. Near $\beta = 0$ the three curves touch. On the logarithmic scale the curve of light is symmetric: $D(-\beta) = 1/D(\beta)$.
:::

::: example ex:dop-factor-06 (A source at $0.6c$, toward and away)
*Problem.* A source gives the red line of hydrogen at \qty{656.3}{nm}. Find the Doppler factor and the wavelength received when the source approaches at $0.6c$ and when it recedes at $0.6c$. Compare with sound at the same ratio of speeds.

*Solution.* Approach first. By @eq:dop-factor, with $\beta = 0.6$,

$$
D = \sqrt{\frac{1.6}{0.4}} = \sqrt{4} = 2 .
$$

The frequency doubles, and by @eq:dop-wavelength the wavelength halves to \qty{328.2}{nm}, in the ultraviolet. Now recession, with $\beta = -0.6$:

$$
D = \sqrt{\frac{0.4}{1.6}} = \frac{1}{2} .
$$

The wavelength doubles to \qty{1312.6}{nm}, in the infrared. Neither line is visible to the eye.

For sound with $\beta_\mathrm{s} = 0.6$, a source that approaches gives $1/0.4 = 2.5$, and a listener who approaches finds $1.6$. A source that recedes gives $1/1.6 = 0.625$, and a listener who recedes finds $0.4$.

*Check.* The two factors of light multiply to $2 \times 0.5 = 1$. Their values lie between those of sound: $2$ is the geometric mean of $2.5$ and $1.6$, and $0.5$ is that of $0.625$ and $0.4$.
:::

::: check chk:dop-doppler
1. A source recedes at $0.8c$ and gives light of \qty{500}{nm} in its own frame. Find the Doppler factor and the wavelength received.
2. A line that a star gives at \qty{500.0}{nm} reaches you at \qty{501.0}{nm}. Is the star approaching or receding, and at what speed?
3. A friend says that a source that approaches you at $0.5c$ and a receiver that approaches a source at $0.5c$ should give different shifts, as for sound. What do you answer?
:::
