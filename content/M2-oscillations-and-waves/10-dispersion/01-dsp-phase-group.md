---
title: Phase and group velocity
---

Flick the end of a string, as in Chapter 6, and the pulse reaches the far end with its shape unchanged. Do the same with the chain of beads of Chapter 5. Now a trail of small wiggles follows the pulse, and the trail grows longer as the pulse travels. To see where the wiggles come from, look at the waves that each medium can carry. A harmonic wave $y = A\cos(\omega t - kx)$ has the amplitude $A$, the wave number $k = 2\pi/\lambda$, where $\lambda$ is the wavelength, and the angular frequency $\omega$. A medium does not carry every pair of $k$ and $\omega$. For each wave number it allows one angular frequency, and the rule $\omega(k)$ is the [dispersion relation]{.idx} of the medium (Chapter 5). On a string with the tension $F_\mathrm{T}$ and the mass per length $\mu$, Chapter 6 found $\omega = vk$ with $v = \sqrt{F_\mathrm{T}/\mu}$. The graph of $\omega(k)$ is then a straight line through the origin. On the [chain of beads]{.idx key="chain of beads!dispersion of"} of Chapter 5 the graph bends. This section shows what the bend does to a wave.

## The speed of a crest {#sec:dsp-phase-velocity}

Follow one crest of the wave $y = A\cos(\omega t - kx)$. At a crest the phase $\omega t - kx$ has a fixed value, for example zero. So the crest is at $x = (\omega/k)\,t$, and it moves at the speed $\omega/k$.

::: definition def:dsp-phase-velocity (Phase velocity and dispersion)
The **phase velocity** of a harmonic wave is the speed of its crests,
$$ v_\mathrm{p} = \frac{\omega}{k}. $$ {#eq:dsp-phase-velocity}
A medium has **dispersion** when the phase velocity depends on the wave number.
:::

On the string, $v_\mathrm{p} = vk/k = v$ for every wave number: the string has no dispersion. A wave of any shape is a sum of harmonic waves (Chapters 8 and 9), and on the string all of them move at the same speed. So the sum moves at that speed too, and a pulse keeps its shape. When the harmonic waves move at different speeds, their sum changes its shape as it moves. The simplest sum shows how.

## Two waves of close wave numbers {#sec:dsp-two-waves}

Add two harmonic waves with the same amplitude $A$ and the close wave numbers $k_1$ and $k_2$. Each wave has its own angular frequency, $\omega_1 = \omega(k_1)$ and $\omega_2 = \omega(k_2)$, from the dispersion relation. @fig:dsp-two-waves (a) shows the two waves at one time. In some places their crests line up and the waves add. A few wavelengths further on, a crest of one meets a trough of the other and the waves cancel. Their sum, in @fig:dsp-two-waves (b), is a chain of groups.

::: figure fig:dsp-two-waves {fig=m2-10-two-waves width=1 interactive=dsp-two-waves}
(a) Two waves with the wave numbers $k_1$ and $k_2$, close to each other. (b) Their sum at $t = 0$ (grey) and at a later time $t_1$ (red), with the envelope of the later sum (dashed). This example has $v_\mathrm{g} = v_\mathrm{p}/2$, as on deep water. Follow the crest that starts at the top of the middle group: at $t_1$ it is no longer at the top. On the web page you change the dispersion relation, and the crests and the envelope move at their two speeds.
:::

This is the picture of [beats]{.idx key="beats!in space"} in Chapter 4, now in space instead of in time. The groups move, and the next derivation finds their speed.

::: derivation der:dsp-group-velocity (The speed of the groups)
The two waves are $y_1 = A\cos(\omega_1t - k_1x)$ and $y_2 = A\cos(\omega_2t - k_2x)$. Write their mean values and their differences as
$$ \bar{k} = \frac{k_1 + k_2}{2}, \quad \bar{\omega} = \frac{\omega_1 + \omega_2}{2}, \quad \Delta k = k_2 - k_1, \quad \Delta\omega = \omega_2 - \omega_1. $$
Chapter 4 used the identity that turns a sum of two cosines into a product: $\cos\theta_1 + \cos\theta_2$ is twice the cosine of half the difference times the cosine of half the sum. Here $\theta_1 = \omega_1t - k_1x$ and $\theta_2 = \omega_2t - k_2x$. Half their sum is $\bar{\omega}t - \bar{k}x$, and half their difference is $(\Delta k\,x - \Delta\omega\,t)/2$. The cosine is an even function, so the sign does not matter, and
$$ y_1 + y_2 = 2A\cos\left(\frac{\Delta k\,x - \Delta\omega\,t}{2}\right)\cos(\bar{\omega}t - \bar{k}x). $$ {#eq:dsp-two-wave-sum}
The second factor is the [carrier]{.idx key="wave packet!carrier"}: a harmonic wave with the mean wave number. Its crests move at $\bar{\omega}/\bar{k}$, which is the phase velocity at $\bar{k}$ when $\Delta k$ is small. The first factor changes slowly with $x$ because $\Delta k$ is small. It is the [envelope]{.idx key="wave packet!envelope"}, and it sets the height of the carrier at each place. The envelope depends on $x$ and $t$ only through the combination $\Delta k\,x - \Delta\omega\,t$. So a point of fixed height on the envelope, for example a node, keeps $\Delta k\,x - \Delta\omega\,t$ fixed, and it moves at the speed $\Delta\omega/\Delta k$.

Now let $k_2$ come close to $k_1$. The ratio $\Delta\omega/\Delta k$ is the slope of the chord between two points of the graph of $\omega(k)$. As $\Delta k \to 0$ the chord becomes the tangent, and by the definition of the derivative the speed of the envelope becomes
$$ v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k}. $$ {#eq:dsp-group-velocity}
:::

@fig:dsp-group-xt draws the sum in the plane of $x$ and $t$. Each crest moves along a line $x - v_\mathrm{p}t = \text{const}$, and each node of the envelope along a line $x - v_\mathrm{g}t = \text{const}$. The lines of the crests cross the lines of the nodes, so the crests pass through the groups.

::: figure fig:dsp-group-xt {fig=m2-10-group-xt width=1}
The sum of @eq:dsp-two-wave-sum in the plane of position and time, for $v_\mathrm{p} = 2v_\mathrm{g}$. The shading is dark where the envelope is large. Each thin line is the path of one crest; each dashed line is the path of a node of the envelope. A crest enters a group at its rear edge and leaves it at its front edge.
:::

::: definition def:dsp-group-velocity (Group velocity)
The **group velocity** of a wave with the dispersion relation $\omega(k)$ is $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$, the speed of the envelope of a group of waves with wave numbers close to $k$.
:::

The energy of the wave is where the envelope is large, so the energy moves with the groups, at $v_\mathrm{g}$. A signal, for example a message sent by switching a wave on and off, also moves at $v_\mathrm{g}$. No single crest carries energy from one end of the medium to the other.

Now the answer to the question of @fig:dsp-predict. On deep water the dispersion relation is $\omega = \sqrt{gk}$, which @sec:dsp-water states and checks. Then $v_\mathrm{p} = \omega/k = \sqrt{g/k}$, and
$$ v_\mathrm{g} = \frac{\mathrm{d}}{\mathrm{d}k}\sqrt{gk} = \frac{1}{2}\sqrt{\frac{g}{k}} = \frac{v_\mathrm{p}}{2}. $$
So the crest moves twice as fast as the group. It does not stay in the middle: it moves to the front of the group and dies out there, while new crests grow at the rear. For swell with the period $T = \qty{10}{s}$, $\omega = 2\pi/T = \qty{0.628}{rad/s}$ and $k = \omega^2/g = \qty{0.0402}{rad/m}$, so the wavelength is \qty{156}{m}, the crests move at $v_\mathrm{p} = \qty{15.6}{m/s}$ and the groups at $v_\mathrm{g} = \qty{7.8}{m/s}$. Watch a group of waves from a pier and you can see crests run through it.

## The chord and the tangent {#sec:dsp-chord-tangent}

The graph of $\omega(k)$ shows both speeds at once, as @fig:dsp-chord-tangent shows. Take a point $(k_0, \omega(k_0))$ on the graph. The phase velocity $\omega(k_0)/k_0$ is the slope of the chord from the origin to the point. The group velocity is the slope of the tangent at the point.

::: figure fig:dsp-chord-tangent {fig=m2-10-chord-tangent width=0.62}
The dispersion relation of the chain of beads of Chapter 5. At the wave number $k_0$, the chord from the origin (solid) is steeper than the tangent (dashed), so $v_\mathrm{g} < v_\mathrm{p}$ there.
:::

Three cases follow from the shape of the graph:

- a straight line through the origin, $\omega = vk$: the chord and the tangent are the same line, and $v_\mathrm{g} = v_\mathrm{p} = v$ for all $k$;
- a graph that bends down, as for the chain of beads and for deep water: the tangent is less steep than the chord, so $v_\mathrm{g} < v_\mathrm{p}$, and the crests run forward through the groups;
- a graph that bends up, as for a stiff string (@sec:dsp-stiff-string) and for short ripples on water (@sec:dsp-water): $v_\mathrm{g} > v_\mathrm{p}$, and the crests fall back through the groups.

## The chain of beads again {#sec:dsp-chain}

Chapter 5 found the dispersion relation of a long chain of beads of mass $m$, a distance $a$ apart, joined by links of spring constant $\kappa$:
$$ \omega = 2\sqrt{\frac{\kappa}{m}}\,\left|\sin\frac{ka}{2}\right|. $$ {#eq:dsp-chain}
@fig:dsp-chain-model shows the chain and two of its waves. A cord stretched to the tension $F_\mathrm{T}$, with beads tied on it, behaves in the same way for small sideways motions. The sideways force of one length of cord on a bead is $F_\mathrm{T}$ times the slope of that length. The slope is the difference of the sideways positions of the two beads divided by $a$. So each length acts as a spring with $\kappa = F_\mathrm{T}/a$.

::: figure fig:dsp-chain-model {fig=m2-10-chain-model width=1}
(a) The chain of beads: masses $m$ a distance $a$ apart, joined by links of spring constant $\kappa$. (b) A wave of wavelength $4a$ on a beaded cord, at one time. The beads move across the cord, and the dashed sine curve through them is the wave. (c) The shortest wave, $\lambda = 2a$: each bead moves opposite to its neighbours.
:::

For $0 < k \le \pi/a$ the two velocities are
$$ v_\mathrm{p} = \frac{\omega}{k} = a\sqrt{\frac{\kappa}{m}}\;\frac{\sin(ka/2)}{ka/2}, \qquad v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = a\sqrt{\frac{\kappa}{m}}\,\cos\frac{ka}{2}. $$ {#eq:dsp-chain-velocities}
The group velocity follows from the chain rule: the derivative of $\sin(ka/2)$ with respect to $k$ is $(a/2)\cos(ka/2)$. @fig:dsp-chain-velocities draws both.

::: figure fig:dsp-chain-velocities {fig=m2-10-chain-velocities width=1}
(a) The dispersion relation of the chain from $-\pi/a$ to $\pi/a$. Near $k = 0$ it follows the dotted straight lines of long waves. (b) The phase velocity and the group velocity as fractions of the speed $a\sqrt{\kappa/m}$ of long waves. At $k = \pi/a$ the group velocity is zero, but the phase velocity is not.
:::

Read the three regions of the graph.

- Long waves, $ka \ll 1$. Then $\sin(ka/2) \approx ka/2$ and $\cos(ka/2) \approx 1$, so $v_\mathrm{p} \approx v_\mathrm{g} \approx a\sqrt{\kappa/m}$. When a wave is many beads long, the gaps between the beads make no difference. It moves as on a uniform string with $\mu = m/a$ and $F_\mathrm{T} = \kappa a$, and $\sqrt{F_\mathrm{T}/\mu} = a\sqrt{\kappa/m}$ is the same speed.
- Shorter waves. The sine grows more slowly than its argument, so the graph bends down and $v_\mathrm{g} < v_\mathrm{p}$. Short waves are slower than long ones.
- The shortest wave, $k = \pi/a$ and $\lambda = 2a$. Each bead moves opposite to its neighbours, as in @fig:dsp-chain-model (c). The phase velocity is $2a\sqrt{\kappa/m}/\pi$, but the group velocity is $a\sqrt{\kappa/m}\cos(\pi/2) = 0$. The pattern is a standing wave, and no energy moves along the chain.

The largest angular frequency is $2\sqrt{\kappa/m}$. Drive one end of the chain at a higher frequency than that and no wave travels. The beads near the drive shake, and the motion dies out along the chain.

The simulation `chain` (sims/M2/chain) drives one end of a chain of 400 beads in this way. In units with $m = \kappa = a = 1$ the cut-off is $\qty{2}{rad/s}$. At $\qty{1}{rad/s}$ the front of the wave moves at 0.835 bead spacings per second, close to the group velocity 0.866 from @eq:dsp-chain-velocities. At $\qty{2.5}{rad/s}$ no front moves along the chain: the amplitude falls by the factor 0.25 from each bead to the next, and each bead moves opposite to its neighbours.

::: example ex:dsp-beads (Waves on a cord of nuts)
A cord carries nuts of mass $m = \qty{10}{g}$, one every $a = \qty{10}{cm}$, and is stretched to the tension $F_\mathrm{T} = \qty{20}{N}$, as in Chapter 5. (a) Find the highest frequency that can travel along the cord. (b) Find the phase velocity and the group velocity of waves of wavelength $\lambda = \qty{40}{cm}$. (c) Compare them with the speed on a cord of the same mass per length without beads. @fig:dsp-beads-example shows the dispersion relation.

*Estimate.* A cord with no beads and the mass per length $\mu = m/a = \qty{0.10}{kg/m}$ carries waves at $\sqrt{F_\mathrm{T}/\mu} \approx \qty{14}{m/s}$. A wave \qty{40}{cm} long spans only four beads, so the beads should matter, and the wave should move somewhat more slowly.

*Solution.* Each length of cord acts as a spring with $\kappa = F_\mathrm{T}/a = \qty{200}{N/m}$, so $\sqrt{\kappa/m} = \qty{141.4}{rad/s}$.

(a) The largest angular frequency is $2\sqrt{\kappa/m} = \qty{283}{rad/s}$, and the highest frequency is $f = \qty{283}{rad/s}/(2\pi) = \qty{45.0}{Hz}$.

(b) The wave number is $k = 2\pi/\lambda = \qty{15.71}{rad/m}$, so $ka = \pi/2$. Then $\omega = \qty{283}{rad/s} \times \sin(\pi/4) = \qty{200}{rad/s}$, and by @eq:dsp-chain-velocities
$$ v_\mathrm{p} = \frac{\omega}{k} = \frac{\qty{200}{rad/s}}{\qty{15.71}{rad/m}} = \qty{12.7}{m/s}, \qquad v_\mathrm{g} = a\sqrt{\frac{\kappa}{m}}\cos\frac{\pi}{4} = \qty{14.14}{m/s} \times 0.7071 = \qty{10.0}{m/s}. $$
(c) Without beads both speeds are $\sqrt{F_\mathrm{T}/\mu} = \qty{14.1}{m/s}$. On the beaded cord the crests of this wave are 10 percent slower, and the groups 29 percent slower.
:::

::: figure fig:dsp-beads-example {fig=m2-10-beads-example width=0.8}
The dispersion relation of the cord of nuts of @ex:dsp-beads at three tensions, up to $k = \pi/a = \qty{31.4}{rad/m}$. On the curve for \qty{20}{N}, the dot marks waves \qty{40}{cm} long, with the chord and the tangent. The dotted line is a cord without beads at \qty{20}{N}. A higher tension raises the whole curve but does not move its end in $k$.
:::

::: check chk:dsp-phase-group
1. The dispersion relation of a medium is the straight line $\omega = \qty{50}{rad/s} + (\qty{2.0}{m/s})\,k$. Find $v_\mathrm{g}$, and $v_\mathrm{p}$ at $k = \qty{10}{rad/m}$ and at $k = \qty{100}{rad/m}$. Does the medium have dispersion?
2. Two waves have $k_1 = \qty{10.0}{rad/m}$ with $\omega_1 = \qty{20.0}{rad/s}$, and $k_2 = \qty{10.5}{rad/m}$ with $\omega_2 = \qty{20.6}{rad/s}$. Find the speed of the crests and the speed of the envelope of their sum.
3. The cord of @ex:dsp-beads is driven at \qty{45.0}{Hz}. At what speed does energy move along the cord?
:::
