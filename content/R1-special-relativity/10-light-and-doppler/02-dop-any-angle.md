---
title: Any angle, the transverse effect
---

The lamp of @fig:dop-opening does not move along the line to the observer. Its light reaches the observer at an angle to its motion, and the angle changes as the lamp goes by. This section finds the Doppler factor for light that travels at any angle to the motion of the source.

## The factor at any angle

Let the receiver be at rest in the frame $S$, and let the source move at $\beta c$ along the $+x$ axis of $S$. The source is at rest in the frame $S'$, and in $S'$ it gives light of the frequency $f_0$. A photon leaves the source and reaches the receiver. In $S$ it travels in a straight line that makes the angle $\theta$ with the $+x$ axis, the direction of motion of the source.

::: derivation der:dop-angle (The Doppler factor at any angle)
In $S$ the photon has the energy $E = hf$ and the momentum $E/c$, along the direction $(\cos\theta, \sin\theta, 0)$. Its four-momentum is

$$
P = \frac{E}{c} \left( 1,\ \cos\theta,\ \sin\theta,\ 0 \right) .
$$

The frame $S'$ of the source moves at $\beta c$ along $x$. The first row of the boost (@eq:fvc-boost) gives the energy of the photon in $S'$:

$$
\frac{E'}{c} = \gamma \left( \frac{E}{c} - \beta\,\frac{E}{c}\cos\theta \right) = \gamma\,(1 - \beta\cos\theta)\,\frac{E}{c} .
$$

In $S'$ the photon has the frequency of the source, so $E' = hf_0$. Divide $E = hf$ by $E' = hf_0$:

$$
\frac{f}{f_0} = \frac{1}{\gamma\,(1 - \beta\cos\theta)} .
$$ {#eq:dop-angle}
:::

The angle $\theta$ belongs to the frame of the receiver: it is the angle between the velocity of the source and the path of the light, both measured in $S$. Light that travels along the motion, at $\theta = 0$, reaches a receiver ahead of the source. Then $1 - \beta\cos\theta = 1 - \beta$, and $1/(\gamma(1 - \beta))$ is the factor $\sqrt{(1 + \beta)/(1 - \beta)}$ of @eq:dop-factor. At $\theta = 180°$ the light goes back to a receiver behind the source, and the factor is that of a source that recedes.

## The transverse Doppler effect

At $\theta = 90°$ the light leaves the source at right angles to its motion, in the frame of the receiver. The cosine is zero, and @eq:dop-angle gives

$$
f = \frac{f_0}{\gamma} .
$$ {#eq:dop-transverse}

The frequency is lower, and the light is shifted toward the red, though the source neither approaches nor recedes. This shift of light that crosses the motion of its source is the **transverse Doppler effect**.

It is time dilation and nothing else. Count the crests in $S$. The clock of the source runs slow by the factor $\gamma$ (@eq:tdl-dilation), so the source sends its crests $\gamma T_0$ apart. While the light leaves at right angles, the distance from the source to the receiver does not change to first order. So the crests arrive as far apart as they left, and the frequency is $f_0/\gamma$. The light is a clock that the receiver reads from a distance, and it runs slow.

The effect is small at low speeds. Expand @eq:dop-angle with $1/\gamma = 1 - \beta^2/2 + \dots$ and $1/(1 - x) = 1 + x + x^2 + \dots$, with $x = \beta\cos\theta$:

$$
\frac{f}{f_0} = 1 + \beta\cos\theta + \beta^2 \left( \cos^2\theta - \frac{1}{2} \right) + \dots
$$ {#eq:dop-angle-series}

The term of first order, $\beta\cos\theta$, is the shift of sound and of Newton's physics, with the part of the velocity along the path of the light. At $90°$ it vanishes, and the first term that remains is $-\beta^2/2$. At \qty{1000}{km/s} that is $5.6 \times 10^{-6}$, against $3.3 \times 10^{-3}$ for the first-order shift of light along the motion. @sec:dop-ives-stilwell shows how an experiment of 1938 separated the two.

## The view from the source

The same photon can be described from $S'$. Let it leave the source at the angle $\theta'$ to the $+x$ axis in $S'$. Its four-momentum in $S'$ is $(E'/c)(1, \cos\theta', \sin\theta', 0)$, with $E' = hf_0$. The boost from $S'$ back to $S$ has $-\beta$ in place of $\beta$ (@eq:lrt-inverse), so its first row gives

$$
\frac{E}{c} = \gamma \left( \frac{E'}{c} + \beta\,\frac{E'}{c}\cos\theta' \right) , \qquad \frac{f}{f_0} = \gamma\,(1 + \beta\cos\theta') .
$$ {#eq:dop-angle-source}

Light that the source sends at right angles in its own frame, $\theta' = 90°$, arrives with $f = \gamma f_0$, shifted toward the blue.

So one source has two transverse effects of opposite sign. They do not contradict each other, because they belong to different photons. A photon sent at $90°$ in $S'$ does not travel at $90°$ in $S$: @sec:dop-aberration shows that it leans forward, with $\cos\theta = \beta$. Put this angle into @eq:dop-angle:

$$
\frac{f}{f_0} = \frac{1}{\gamma\,(1 - \beta^2)} = \frac{\gamma^2}{\gamma} = \gamma .
$$

The two formulas agree on this photon. The question "what is the transverse shift?" needs the frame in which the angle is $90°$. In the frame of the receiver it is $1/\gamma$, the redshift of a slow clock.

## The angle with no shift

Between the blue light ahead and the red light at $90°$ there is a direction in which the frequency does not change. Set $f = f_0$ in @eq:dop-angle. Then $\gamma(1 - \beta\cos\theta) = 1$, and

$$
\cos\theta_0 = \frac{1 - 1/\gamma}{\beta} .
$$ {#eq:dop-no-shift}

At $0.6c$, $\gamma = 1.25$ and $\cos\theta_0 = 0.2/0.6 = 1/3$, so $\theta_0 = 70.5°$. At low speeds $1 - 1/\gamma \approx \beta^2/2$ and $\cos\theta_0 \approx \beta/2$, so $\theta_0$ lies a little before $90°$. Sound has its angle of no shift at $90°$ exactly. @fig:dop-angle draws the factor at two speeds.

::: figure fig:dop-angle {fig=r1-10-angle width=1 interactive=dop-factor}
The Doppler factor $f/f_0$ of @eq:dop-angle against the angle $\theta$ between the motion of the source and the path of the light, in the frame of the receiver. The source moves at $0.2c$ (solid) and at $0.6c$ (dashed). The horizontal line marks $f = f_0$. Each curve crosses it at a dot, at its angle of no shift, $84.2°$ at $0.2c$ and $70.5°$ at $0.6c$. The dotted vertical line marks $90°$. At $90°$ the factors are $1/\gamma$: 0.980 and 0.800.
:::

::: example ex:dop-passing (The lamp that passes)
*Problem.* The lamp of @fig:dop-opening gives \qty{532}{nm} in its own frame and moves at $0.2c$. Find the wavelength that the observer receives from it at $\theta = 0$, $90°$ and $180°$, and the angle of no shift. Then answer the Predict question of the chapter, for a lamp at $0.6c$.

*Solution.* At $0.2c$, $\gamma = 1/\sqrt{0.96} = 1.0206$. The wavelength is $\lambda = \lambda_0 f_0/f$, and by @eq:dop-angle

$$
\lambda = \gamma\,(1 - \beta\cos\theta)\,\lambda_0 .
$$

At $\theta = 0$ this is $1.0206 \times 0.8 \times 532 = \qty{434.4}{nm}$, violet. At $90°$ it is $1.0206 \times 532 = \qty{543.0}{nm}$, a yellower green. At $180°$ it is $1.0206 \times 1.2 \times 532 = \qty{651.6}{nm}$, red. By @eq:dop-no-shift, $\cos\theta_0 = (1 - 1/1.0206)/0.2 = 0.1010$, and $\theta_0 = 84.2°$.

At $0.6c$, $\gamma = 1.25$, and the light sent at $90°$ arrives at $1.25 \times 532 = \qty{665}{nm}$. It is red. The lamp then moves straight across the line of sight, and its colour still changes.

*Check.* The wavelengths at $0$ and $180°$ are the two cases of @eq:dop-wavelength, $532\sqrt{0.8/1.2} = 434.4$ and $532\sqrt{1.2/0.8} = 651.6$. Their product is $532^2$, as $D(\beta)\,D(-\beta) = 1$ requires.
:::

::: check chk:dop-any-angle
1. A source moves at $0.8c$. Find $f/f_0$ for light that travels at $90°$ to its motion in the frame of the receiver, and for light sent at $90°$ in the frame of the source.
2. Find the angle of no shift at $0.8c$.
3. At \qty{30}{km/s}, about the speed of the Earth round the Sun, how large is the transverse shift $1 - 1/\gamma$?
:::
