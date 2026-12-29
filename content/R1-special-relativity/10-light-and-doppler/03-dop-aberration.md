---
title: Aberration and the headlight effect
---

A boost changes the energy of a photon, and it also changes its direction. The space part of the four-momentum points along the path of the light, and the boost mixes it with the energy. This section finds the angle of a ray in two frames, and then what it does to the light of a fast source.

## The angle of a ray in two frames

Take the frames of @sec:dop-any-angle: the receiver at rest in $S$, the source at rest in $S'$, and $S'$ moving at $\beta c$ along the $x$ axis of $S$. A photon travels at the angle $\theta'$ to the $x$ axis in $S'$ and at the angle $\theta$ in $S$.

::: derivation der:dop-aberration (The angle of a ray in two frames)
In $S'$ the photon has the energy $E'$, and its four-momentum is

$$
P' = \frac{E'}{c} \left( 1,\ \cos\theta',\ \sin\theta',\ 0 \right) .
$$

The boost from $S'$ to $S$ has $-\beta$ in place of $\beta$ (@eq:lrt-inverse). Its first two rows give the energy and the momentum along $x$ in $S$:

$$
\frac{E}{c} = \gamma\,\frac{E'}{c}\,(1 + \beta\cos\theta') ,
\qquad
p_x = \gamma\,\frac{E'}{c}\,(\cos\theta' + \beta) .
$$

The momentum across the motion does not change, so $p_y = (E'/c)\sin\theta'$. In $S$ the photon still has $|\mathbf{p}| = E/c$, so the cosine of its angle there is $p_x/(E/c)$. The factors $\gamma E'/c$ cancel:

$$
\cos\theta = \frac{\cos\theta' + \beta}{1 + \beta\cos\theta'} .
$$ {#eq:dop-aberration}

The sine follows from $p_y$ in the same way, $\sin\theta = p_y/(E/c)$:

$$
\sin\theta = \frac{\sin\theta'}{\gamma\,(1 + \beta\cos\theta')} .
$$ {#eq:dop-aberration-sin}
:::

You met @eq:dop-aberration in @exr:lrt-light-any-angle, from the addition of velocities. Here it comes from the same boost that gave the Doppler factor. The change in the direction of a ray from one frame to another is the **relativistic aberration**. To go from $S$ back to $S'$, swap the primes and change the sign of $\beta$: $\cos\theta' = (\cos\theta - \beta)/(1 - \beta\cos\theta)$.

Every ray leans toward the direction of motion of $S'$, except the two along the $x$ axis. At $\theta' = 0$ the cosine stays 1, and at $\theta' = 180°$ it stays $-1$. A ray at $\theta' = 90°$ has $\cos\theta = \beta$. At $0.6c$ that is $53.1°$, as @exr:lrt-light-any-angle found.

## The aberration of starlight again

Chapter 1 treated the tilt of a telescope as rain on a walker, and found $\tan\alpha = \beta$ (@eq:gal-aberration). Now let the light of a star fall straight down in the frame $S$ of the Sun, and let the telescope move with the Earth at $\beta c$ along $x$. The telescope is at rest in $S'$.

The light falls straight down in $S$, so $\cos\theta = 0$. The inverse of @eq:dop-aberration gives its direction in the frame of the telescope:

$$
\cos\theta' = \frac{0 - \beta}{1 - 0} = -\beta .
$$

In $S'$ the light has a part $-\beta c$ along $x$: it comes slanting from in front. The telescope must lean forward by the angle $\alpha$ from the vertical, with

$$
\sin\alpha = \beta .
$$ {#eq:dop-starlight}

The Galilean rule gave $\tan\alpha = \beta$. For the Earth, $\beta = 0.994 \times 10^{-4}$, and both rules give 20.5 seconds of arc. They differ by about $\beta^3/2$, or $5 \times 10^{-13}$ rad, far below what any telescope can measure.

The two rules agree in number, but they do not tell the same story. In Chapter 1 the light was a wave in an ether, and the tilt needed that ether to stand still while the Earth moved through it (@sec:gal-ways-out). Here there is no ether. The direction of a ray depends on the frame, as its frequency does, and the Lorentz transformation fixes both. The tilt depends only on the velocity of the telescope relative to the frame in which the light falls straight down. Over the year the Earth changes its velocity by about \qty{60}{km/s}, and the star traces the small ellipse that Bradley saw [@bradley1729].

## The headlight effect

Let the source give light equally in all directions in its own frame $S'$. Half of its photons then leave with $\theta'$ below $90°$, toward the front. In $S$ the ray at $\theta' = 90°$ travels at $\cos\theta = \beta$ by @eq:dop-aberration, and by @eq:dop-aberration-sin its sine is $1/\gamma$. Every ray of the front half of $S'$ ends up closer to the axis. So in $S$ half of the photons of the source travel within a cone about its velocity, with the half angle $\theta_\mathrm{h}$ given by

$$
\sin\theta_\mathrm{h} = \frac{1}{\gamma} .
$$ {#eq:dop-headlight}

At $0.6c$ the half angle is $53.1°$, at $0.9c$ it is $25.8°$, and at $0.99c$ it is $8.1°$. When $\gamma$ is large, $\theta_\mathrm{h} \approx 1/\gamma$ in radians. The light of a fast source is thrown forward like the beam of a headlight, and @fig:dop-headlight shows how the rays crowd toward the front.

::: figure fig:dop-headlight {fig=r1-10-headlight width=1 interactive=dop-headlight}
Twelve rays that a source sends $30°$ apart in its own frame, drawn in two frames. (a) The frame of the source: the rays spread evenly, and the two rays at $90°$ to the $x$ axis, in the accent colour, split the photons into a front half and a back half. (b) The frame in which the source moves to the right at $0.8c$: each ray turns by @eq:dop-aberration toward the motion. The two rays from $90°$ now lie at $36.9°$ to the motion, where $\sin\theta_\mathrm{h} = 1/\gamma = 0.6$, and the shaded cone between them holds the front half of the photons. The rays at $0°$ and $180°$ keep their direction.
:::

The beam is brighter than the count of rays shows. By @eq:dop-angle-source the light sent forward also arrives at a higher frequency, so each photon in the cone carries more energy than it had in $S'$. At $0.8c$ a photon sent straight ahead has its energy multiplied by $\gamma(1 + \beta) = 3$, and one sent straight back by $1/3$. Over the front half of $S'$ the factor $1 + \beta\cos\theta'$ has the mean $1 + \beta/2$, and over the back half $1 - \beta/2$. So the photons in the cone carry the fraction $(1 + \beta/2)/2$ of the energy, 70 percent at $0.8c$ and close to three quarters at high speeds.

The same rule acts on a traveller who looks out. Let the stars be at rest in $S$, and let a ship move through them at $\beta c$. A star at $90°$ in $S$ sends light that travels in $S$ with $\cos\theta = 0$. In the frame of the ship that light has $\cos\theta' = -\beta$, so it comes from a direction with the cosine $+\beta$ toward the front. The whole half of the sky ahead of the ship in $S$ crowds into the cone of @eq:dop-headlight around the direction of motion. At $0.9c$ that cone has the half angle $25.8°$. The stars in it also look bluer: by the factor $\gamma$ at the edge of the cone, and by the factor of @eq:dop-factor straight ahead.

::: example ex:dop-synchrotron (The beam of a storage ring)
*Problem.* A storage ring keeps electrons at \qty{6}{GeV} on a circle. Each electron radiates as it turns. In its own frame it sends light over a broad range of directions, and in the laboratory most of the light falls within the headlight cone. Find the half angle of the cone, and the width of the beam \qty{30}{m} from the ring.

*Solution.* The rest energy of the electron is \qty{0.511}{MeV}, so

$$
\gamma = \frac{E}{mc^2} = \frac{6000}{0.511} = 11\,742 .
$$

Then $\beta$ is so close to 1 that $\sin\theta_\mathrm{h} = 1/\gamma$ is small, and the angle in radians equals its sine:

$$
\theta_\mathrm{h} = \frac{1}{11\,742} = 8.5 \times 10^{-5}\ \mathrm{rad} = \qty{85}{\micro rad} .
$$

The cone is $2\theta_\mathrm{h} = \qty{170}{\micro rad}$ across. At \qty{30}{m} it is $30 \times 1.7 \times 10^{-4} = \qty{5.1e-3}{m}$, or about \qty{5}{mm}, wide.

*Check.* In the plane of the ring the beam sweeps round with the electron, so it is wide in that plane. Across the plane it stays a few millimetres thick, which is why sources of synchrotron light give such narrow beams of X-rays.
:::

::: check chk:dop-aberration
1. A source at $0.6c$ sends a ray at $\theta' = 60°$ in its own frame. At what angle does the ray travel in the laboratory?
2. Find the half angle of the headlight cone at $\gamma = 100$, in degrees and in radians.
3. A friend says that the aberration of starlight shows that the Earth moves through an ether. What do you answer?
:::
