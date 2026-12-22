---
title: Wave packets and spreading
---

Two waves give an endless chain of groups. A real pulse is one group: a short burst of waves, with still water or a still string on both sides. A single group needs many waves with wave numbers in a band, as Chapter 9 found for a short burst of sound. This section builds such a group, follows it as it moves, and finds how fast it spreads.

## A packet as a sum of waves {#sec:dsp-packet-sum}

::: definition def:dsp-wave-packet (Wave packet)
A **wave packet** is a wave whose amplitude is large only in a limited region of space. It is a sum of harmonic waves with wave numbers in a band around a central wave number $k_0$.
:::

The simplest packet to compute has the shape of a bell curve, a [Gaussian]{.idx key="wave packet!Gaussian"}. At $t = 0$, with the peak height $y_0$, it is
$$ y(x, 0) = y_0e^{-x^2/w^2}\cos(k_0x). $$ {#eq:dsp-gauss-packet}
The cosine is the carrier, with the wavelength $2\pi/k_0$. The Gaussian factor is the envelope. Its peak is at $x = 0$, and at $x = \pm w$ it has fallen to $1/e = 0.37$ of its peak value. So $w$ is the half-width of the envelope at the level $1/e$. This book uses this width for every packet.

The packet is a sum of the harmonic waves $\cos(kx)$, with the amplitude $A(k)$ for each wave number. Chapter 9 wrote such a sum with complex exponentials, and here the sum becomes an integral over $k$:
$$ y(x, 0) = \mathrm{Re}\int_{-\infty}^{\infty} A(k)\,e^{ikx}\,\mathrm{d}k, \qquad A(k) = \frac{y_0w}{2\sqrt{\pi}}\,e^{-(k - k_0)^2w^2/4}. $$ {#eq:dsp-gauss-spectrum}
The amplitudes form a Gaussian too, centred on $k_0$. @der:dsp-packet-spreading below does the integral; at $t = 0$ it gives @eq:dsp-gauss-packet back. @fig:dsp-packet-sum adds nine of these waves by hand and shows that their sum is already close to the packet.

::: figure fig:dsp-packet-sum {fig=m2-10-packet-sum width=1}
A packet built from nine waves. (a) The amplitudes of the waves follow the Gaussian of @eq:dsp-gauss-spectrum. (b) The nine waves, each with its amplitude, and their sum. The waves are in step near $x = 0$ and out of step further away. The dashed envelope is the packet made of all the wave numbers in the band.
:::

The amplitude $A(k)$ falls to $1/e$ of its peak at $k - k_0 = \pm 2/w$. So the band of wave numbers has the half-width $2/w$, and the product of the two half-widths is
$$ w \times \frac{2}{w} = 2, $$
whatever the width of the packet. A short packet needs a wide band of wave numbers, and a narrow band gives a long packet, as @fig:dsp-packet-widths shows. This is the rule of Chapter 9 for a burst of sound, now in space. There the duration times the width of the spectrum is about one. The exact number depends on how the widths are measured; with the half-widths at $1/e$ it is 2.

::: figure fig:dsp-packet-widths {fig=m2-10-packet-widths width=1}
(a) The envelopes of three Gaussian packets, with $w = 0.5$ (dotted), 1 (solid) and 2 (dashed). (b) The amplitudes $A(k)$ of the same packets, which fall to $1/e$ at $k - k_0 = \pm 2/w$. The narrowest packet has the widest band.
:::

Now let each wave move. The wave with the wave number $k$ has the angular frequency $\omega(k)$ from the dispersion relation, so at the time $t$ it is $\mathrm{Re}\,e^{i(kx - \omega(k)t)}$. This is the complex conjugate of the form $e^{i(\omega t - kx)}$ of Chapter 6. The real part is the same, and quantum physics (Q1) uses this form for packets, so we use it here. The packet is
$$ y(x, t) = \mathrm{Re}\int_{-\infty}^{\infty} A(k)\,e^{i(kx - \omega(k)t)}\,\mathrm{d}k. $$ {#eq:dsp-packet}
The whole question of this section is what @eq:dsp-packet does as $t$ grows.

## The peak moves at the group velocity {#sec:dsp-packet-peak}

The amplitudes are large only for $k$ near $k_0$. Near $k_0$ write the dispersion relation as a [Taylor series]{.idx} (math3:N1):
$$ \omega(k) \approx \omega(k_0) + v_\mathrm{g}\,(k - k_0) + \tfrac{1}{2}\,\omega''\,(k - k_0)^2, $$ {#eq:dsp-taylor}
where $v_\mathrm{g}$ and $\omega'' = \mathrm{d}^2\omega/\mathrm{d}k^2$ are taken at $k_0$. @fig:dsp-taylor shows the curve and its first two approximations.

::: figure fig:dsp-taylor {fig=m2-10-taylor width=0.7}
The deep-water relation $\omega = \sqrt{gk}$ near $k_0$. The tangent (first order) follows the curve only close to $k_0$; the parabola (second order) follows it over the shaded band of a packet. The first-order term moves the packet, and the second-order term spreads it.
:::

Keep only the first-order term. Put $q = k - k_0$ in @eq:dsp-packet. Then $kx - \omega(k)t = k_0x - \omega(k_0)t + q\,(x - v_\mathrm{g}t)$, and the factor $e^{i(k_0x - \omega(k_0)t)}$ does not depend on $q$, so it comes out of the integral:
$$ y(x, t) \approx \mathrm{Re}\left[e^{i(k_0x - \omega(k_0)t)}\int_{-\infty}^{\infty} A(k_0 + q)\,e^{iq(x - v_\mathrm{g}t)}\,\mathrm{d}q\right]. $$
The integral is the envelope at $t = 0$, but with $x - v_\mathrm{g}t$ in place of $x$. So the envelope keeps its shape and moves at $v_\mathrm{g}$, while the crests of the carrier move at the phase velocity $\omega(k_0)/k_0$. This is the result of @sec:dsp-phase-group again, now for a single packet: its peak moves at the group velocity. @fig:dsp-packet-move shows the packet at three times.

::: figure fig:dsp-packet-move {fig=m2-10-packet-move width=1 interactive=dsp-packet}
A Gaussian packet at three equal steps of time, computed as a sum of 801 waves. The vertical lines move at $v_\mathrm{g}$. (a) A medium without dispersion, $\omega = vk$, with $v$ equal to the group velocity of (b): the packet keeps its shape. (b) Deep water: the peak moves at $v_\mathrm{g}$ in the same way, but the packet grows wider and lower. Look at the waves inside the wide packet: they are longer at the front than at the rear. On the web page you choose the dispersion relation, the width and the time, and the packet moves and spreads.
:::

## The width grows {#sec:dsp-packet-width}

The second-order term of @eq:dsp-taylor changes the shape of the envelope. For a Gaussian packet the integral can be done exactly with this term, and the result shows how the width grows. Write $w_0$ for the width at $t = 0$.

::: derivation der:dsp-packet-spreading (The width of a Gaussian packet)
Use @eq:dsp-taylor with all three terms and $q = k - k_0$. The phase of each wave is
$$ kx - \omega(k)t = k_0x - \omega(k_0)t + q\,(x - v_\mathrm{g}t) - \tfrac{1}{2}\,\omega''t\,q^2. $$
Put this and $A(k)$ of @eq:dsp-gauss-spectrum, with $w = w_0$, into @eq:dsp-packet, and take out the factor that does not depend on $q$. With $\xi = x - v_\mathrm{g}t$, the distance from the moving centre,
$$ y = \mathrm{Re}\left[e^{i(k_0x - \omega(k_0)t)}\,\frac{y_0w_0}{2\sqrt{\pi}}\int_{-\infty}^{\infty} e^{-\alpha q^2 + iq\xi}\,\mathrm{d}q\right], \qquad \alpha = \frac{w_0^2 + 2i\omega''t}{4}. $$
The two terms in $q^2$ have been put together into $\alpha q^2$. The integral is a Gaussian integral:
$$ \int_{-\infty}^{\infty} e^{-\alpha q^2 + iq\xi}\,\mathrm{d}q = \sqrt{\frac{\pi}{\alpha}}\;e^{-\xi^2/(4\alpha)}. $$
This standard result holds also for a complex $\alpha$, when the real part of $\alpha$ is positive, as it is here. The factor in front becomes $(y_0w_0/(2\sqrt{\pi}))\sqrt{4\pi/(w_0^2 + 2i\omega''t)}$, so
$$ y = \mathrm{Re}\left[e^{i(k_0x - \omega(k_0)t)}\,\frac{y_0w_0}{\sqrt{w_0^2 + 2i\omega''t}}\,\exp\left(-\frac{\xi^2}{w_0^2 + 2i\omega''t}\right)\right]. $$
At $t = 0$ this is @eq:dsp-gauss-packet, which checks the amplitudes of @eq:dsp-gauss-spectrum. The envelope is the size of the complex number in the brackets. The size of $e^{z}$ is $e^{\mathrm{Re}\,z}$, and
$$ \mathrm{Re}\,\frac{1}{w_0^2 + 2i\omega''t} = \frac{w_0^2}{w_0^4 + 4\omega''^2t^2}. $$
So the envelope is a Gaussian $e^{-\xi^2/w^2}$ with
$$ w^2 = \frac{w_0^4 + 4\omega''^2t^2}{w_0^2}, \qquad\text{that is}\qquad w(t) = w_0\sqrt{1 + \left(\frac{t}{t_\mathrm{s}}\right)^2}, \quad t_\mathrm{s} = \frac{w_0^2}{2|\omega''|}. $$ {#eq:dsp-packet-width}
The size of $w_0^2 + 2i\omega''t$ is $\sqrt{w_0^4 + 4\omega''^2t^2} = w_0w$, so the height of the envelope at its centre is $y_0w_0/\sqrt{w_0w} = y_0\sqrt{w_0/w}$.
:::

Read @eq:dsp-packet-width.

- The packet spreads only through $\omega''$, the bend of the graph of $\omega(k)$. The time $t_\mathrm{s}$ sets the scale: for $t \ll t_\mathrm{s}$ the width hardly changes, at $t = t_\mathrm{s}$ it is $\sqrt{2}\,w_0$, and at $t = \sqrt{3}\,t_\mathrm{s}$ it has doubled.
- For $t \gg t_\mathrm{s}$ the width grows in proportion to the time, $w \approx 2|\omega''|t/w_0$. This has a simple meaning. The band of wave numbers has the half-width $2/w_0$, so the group velocities in the packet differ from $v_\mathrm{g}$ by up to about $|\omega''| \times 2/w_0$. After a long time each part of the packet has moved at its own group velocity, and the parts are spread over $2|\omega''|t/w_0$.
- A narrow packet has a wide band, so it spreads faster: $t_\mathrm{s}$ grows as $w_0^2$. At late times the packet that started narrowest is the widest.
- The height falls as $\sqrt{w_0/w}$, so the square of the height times the width stays the same. The energy of the packet does not go away; the same energy is spread over a longer stretch.

The simulation `packet` (sims/M2/packet) tests @eq:dsp-packet-width without the Taylor series. It moves a Gaussian packet with the exact $\omega(k)$ of four media, each scaled so that $k_0 = 1$ and $\omega(k_0) = 1$, and with $w_0 = 14.1$, a little more than two wavelengths. After the time 200, about 32 periods, the width has grown by the factor 2.688 on a stiff string, where @eq:dsp-packet-width gives 2.693, and by the factor 1.121 on deep water, where it gives 1.118. The centre of the packet moves at the mean of the group velocity over the band, and this mean differs from $v_\mathrm{g}$ at $k_0$ by 0.2 percent at most.

## How long until a packet spreads {#sec:dsp-spreading-time}

::: example ex:dsp-swell-spread (A group of swell spreads)
A group of swell with the period $T = \qty{10}{s}$ crosses deep water. At the start the group has the width $w_0 = \qty{1.0}{km}$. Use the deep-water relation $\omega^2 = gk$, which @sec:dsp-water states. (a) Find the spreading time $t_\mathrm{s}$. (b) How long does the group take to double its width, and how far does it travel in that time? (c) What is its width when it reaches a coast \qty{3000}{km} away? @fig:dsp-spreading shows the width against time for three starting widths.

*Estimate.* As in @sec:dsp-phase-group, $\omega = 2\pi/T = \qty{0.628}{rad/s}$, $k_0 = \omega^2/g = \qty{0.04024}{rad/m}$ and $v_\mathrm{g} = \omega/(2k_0) = \qty{7.81}{m/s}$. The band of wave numbers is $k_0 \pm 2/w_0 = k_0 \pm \qty{0.0020}{rad/m}$. With $v_\mathrm{g} = \tfrac{1}{2}\sqrt{g/k}$, the group velocity at the two edges of the band is \qty{8.01}{m/s} and \qty{7.62}{m/s}, a difference of \qty{0.39}{m/s}. At that rate two parts of the group separate by $w_0$ in about $\qty{1000}{m}/(\qty{0.39}{m/s}) \approx \qty{2600}{s}$. So the width should change in an hour or two.

*Solution.* (a) From $\omega = \sqrt{gk}$, $\mathrm{d}\omega/\mathrm{d}k = \tfrac{1}{2}g^{1/2}k^{-1/2}$ and $\omega'' = -\tfrac{1}{4}g^{1/2}k^{-3/2}$. At $k_0$,
<!-- phb:allow N001 phb does not read |omega''|; the chain is checked by hand: 97.0 m^2/s and 5160 s -->
$$ |\omega''| = \frac{1}{4}\sqrt{g}\,k_0^{-3/2} = \qty{97.0}{m^2/s}, \qquad t_\mathrm{s} = \frac{w_0^2}{2|\omega''|} = \frac{(\qty{1000}{m})^2}{2 \times \qty{97.0}{m^2/s}} = \qty{5160}{s} = \qty{1.43}{h}. $$
(b) The width doubles at $t = \sqrt{3}\,t_\mathrm{s} = \qty{2.48}{h}$. In that time the group travels $v_\mathrm{g}t = \qty{7.81}{m/s} \times \qty{8930}{s} = \qty{69.7}{km}$.

(c) The group reaches the coast after $t = \qty{3000}{km}/(\qty{7.81}{m/s}) = \qty{3.84e5}{s} = \qty{107}{h}$, which is about 75 times $t_\mathrm{s}$. Then @eq:dsp-packet-width gives $w \approx w_0 \times 75 = \qty{75}{km}$. A short group of swell becomes a long train of waves, with its longer waves in front. @sec:dsp-swell-wake uses this order to find the distance of a storm.
:::

::: figure fig:dsp-spreading {fig=m2-10-spreading width=0.8}
The width of a group of swell of period \qty{10}{s} against time, from @eq:dsp-packet-width, for three starting widths. The dot marks $t_\mathrm{s}$ for $w_0 = \qty{1}{km}$, and the dotted line is its late-time line $2|\omega''|t/w_0$. The narrowest group starts to spread soonest and then grows fastest.
:::

## No spreading without dispersion {#sec:dsp-no-spreading}

On a string, $\omega = vk$. Then $\omega'' = 0$, the time $t_\mathrm{s}$ is infinite, and @eq:dsp-packet-width says that the width never changes. In fact the result does not need the Gaussian shape or the Taylor series.

::: derivation der:dsp-no-dispersion (A medium without dispersion)
Let $\omega(k) = vk$ for all $k$, with a constant $v$. For every $k \ne 0$,
$$ v_\mathrm{p} = \frac{vk}{k} = v, \qquad v_\mathrm{g} = \frac{\mathrm{d}(vk)}{\mathrm{d}k} = v, $$
so the group velocity and the phase velocity are equal. Put $\omega(k) = vk$ into @eq:dsp-packet. Then $kx - \omega(k)t = k(x - vt)$, and
$$ y(x, t) = \mathrm{Re}\int_{-\infty}^{\infty} A(k)\,e^{ik(x - vt)}\,\mathrm{d}k = y(x - vt, 0). $$
A wave of any shape moves at the speed $v$ and keeps its shape exactly.
:::

::: lean der:dsp-no-dispersion
Lean checks the three steps for $\omega(k) = vk$ with any real $v$: $vk/k = v$ for $k \ne 0$, the derivative of $vk$ is $v$, and $y(x, t) = y(x - vt, 0)$ at each $x$ and $t$. It takes $y$ as in @eq:dsp-packet, the real part of the integral over $k$ of $A(k)\,e^{i(kx - \omega(k)t)}$, for any complex function $A$. Lean needs no condition on $A$, because the two integrands are equal at each $k$.
:::

@fig:dsp-packet-move (a) shows this case. A pulse on a string arrives at the far end with the shape it had at the start, and this is why a medium without dispersion can carry a signal far. The reverse also holds: when the graph of $\omega(k)$ bends near $k_0$, $\omega'' \ne 0$ and every packet spreads in a time of the order of $t_\mathrm{s}$. A straight graph that does not go through the origin is a special case. Then $\omega'' = 0$ and the envelope keeps its shape, but $v_\mathrm{p} \ne v_\mathrm{g}$, so the crests still slide through the envelope.

::: check chk:dsp-packets
1. Two packets on deep water have the same $k_0$. One starts \qty{1}{km} wide and the other \qty{2}{km} wide. Which has the longer spreading time, and by what factor?
2. A Gaussian packet travels \qty{30}{m} along a uniform string without beads. How does its width change?
3. A packet on the chain of beads has its central wave number at $k_0 = \pi/a$. Does its peak move? Does it spread?
:::
