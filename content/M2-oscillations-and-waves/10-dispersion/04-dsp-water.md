---
title: Water waves
---

Waves on water are the most familiar dispersive waves. A long ocean swell runs faster than a short wave of the wind, and a ripple from a raindrop spreads in a way that a wave on a string never does. Two forces pull a raised water surface back to flat: gravity, and the [surface tension]{.idx} $\gamma_\mathrm{s}$ of the water. On water of depth $h$, waves of the wave number $k$ have the angular frequency
$$ \omega^2 = \left(g k + \frac{\gamma_\mathrm{s} k^3}{\rho}\right)\tanh(k h), $$ {#eq:dsp-water}
where $\rho$ is the density of the water and $g = \const{g}$ [@lighthill2001]. We state this relation here and do not derive it. Its derivation needs the flow of the water under the waves, and Volume M5 (Fluid Mechanics) derives it. In this section we use it as a given dispersion relation and read the physics out of it. For water at $\qty{20}{°C}$ we take $\gamma_\mathrm{s} = \qty{0.0728}{N/m}$ and $\rho = \qty{998}{kg/m^3}$.

First check the units. The factor $\tanh(kh)$ is a pure number, because $kh$ has no unit. The first term $gk$ has the unit $\mathrm{m/s^2} \cdot \mathrm{m^{-1}} = \mathrm{s^{-2}}$. The second term has the unit $(\mathrm{N/m}) \cdot \mathrm{m^{-3}}/(\mathrm{kg/m^3}) = \mathrm{N/(kg\,m)} = \mathrm{s^{-2}}$. Both agree with $\omega^2$. The relation has three parts: gravity, which is strongest for long waves; surface tension, which grows as $k^3$ and wins for short waves; and the depth, which enters only through $\tanh(kh)$.

## Deep and shallow water {#sec:dsp-deep-shallow}

@fig:dsp-water-tanh shows the factor $\tanh(kh)$. For small $kh$ it is close to $kh$, and for large $kh$ it is close to 1. At $h = \lambda/2$, that is at $kh = \pi$, it is already $0.996$. So the water is deep for a wave when the depth is more than about half the wavelength. Then the bottom has almost no effect on the wave, and
$$ \omega^2 = g k + \frac{\gamma_\mathrm{s} k^3}{\rho} \qquad (kh \gg 1). $$ {#eq:dsp-water-deep}

::: figure fig:dsp-water-tanh {fig=m2-10-water-tanh width=0.9}
The depth factor $\tanh(kh)$ of @eq:dsp-water. The dashed line is $kh$, the form for shallow water; the dotted line is 1, the form for deep water. The point is $h = \lambda/2$.
:::

For a long wave on [shallow water]{.idx key="water waves!shallow water"}, $kh \ll 1$, and $\tanh(kh) \approx kh$. A long wave has a small $k$, so the term of surface tension is also small. Then $\omega^2 = g h k^2$, and
$$ \omega = \sqrt{g h}\,k, \qquad v_\mathrm{p} = v_\mathrm{g} = \sqrt{g h} \qquad (kh \ll 1). $$ {#eq:dsp-shallow}
This is the relation $\omega = vk$ of Chapter 6, with no dispersion. All long waves on shallow water move at the same speed, and the speed depends only on the depth. At $kh = 0.3$, which is $h = \lambda/21$, the factor $\tanh(kh)/(kh)$ is $0.971$, so the speed differs from $\sqrt{gh}$ by only 1.5 percent. "Shallow" depends on the wave: the open ocean is shallow water for a wave that is hundreds of kilometres long.

::: example ex:dsp-tsunami (The speed of a tsunami)
An earthquake under the sea lifts the floor of an ocean $\qty{4000}{m}$ deep, and a tsunami with a period of about 20 minutes moves out. Find its speed, and check that it is a wave in shallow water.

*Estimate.* $gh \approx \qty{10}{m/s^2} \times \qty{4000}{m} = \qty{40000}{m^2/s^2}$, so $v \approx \qty{200}{m/s}$, the speed of an airliner.

*Solution.* Assume shallow water. By @eq:dsp-shallow,
$$ v = \sqrt{g h} = \sqrt{\const{g} \times \qty{4000}{m}} = \qty{198}{m/s} = \qty{713}{km/h}. $$
With the period $T = \qty{1200}{s}$, the wavelength is $\lambda = vT = \qty{238}{km}$, and $kh = 2\pi h/\lambda = 0.106$.

*Check.* $kh \ll 1$, so the assumption holds: the full @eq:dsp-water changes the speed by the factor $\sqrt{\tanh(kh)/(kh)} = 0.998$. Near the coast the wave slows down, as @fig:dsp-tsunami-depth shows: $\qty{31.3}{m/s}$ at a depth of $\qty{100}{m}$ and $\qty{9.9}{m/s}$ at $\qty{10}{m}$. The back of the wave, still in deeper water, catches up with the front, and the wave grows tall.
:::

::: figure fig:dsp-tsunami-depth {fig=m2-10-tsunami-depth width=0.9}
The speed $\sqrt{gh}$ of long waves against the depth. (a) Over the open ocean. (b) Near the coast, on a scale 60 times smaller in depth.
:::

@fig:dsp-water-regimes is a map of the regions where each limit holds. A wave is in deep water above the band and in shallow water below it. The same swell can be in deep water over the ocean and in shallow water near a beach.

::: figure fig:dsp-water-regimes {fig=m2-10-water-regimes width=0.9}
The kinds of water waves by wavelength and depth. The shaded band lies between $h = \lambda/2$ and $h = \lambda/21$: above it the water is deep for the wave, below it the water is shallow. Waves shorter than $\qty{1.71}{cm}$ are capillary waves. The points are a tsunami over the ocean, a swell of $\qty{10}{s}$ over the ocean and near a beach, and a ripple of $\qty{1}{cm}$ on a pond.
:::

## Gravity waves and capillary waves {#sec:dsp-gravity-capillary}

In deep water, @eq:dsp-water-deep has two terms. The gravity term $gk$ wins for small $k$, and the term of surface tension $\gamma_\mathrm{s}k^3/\rho$ wins for large $k$. They are equal at
$$ k_\mathrm{c} = \sqrt{\frac{\rho g}{\gamma_\mathrm{s}}} = \qty{367}{rad/m}, \qquad \lambda_\mathrm{c} = 2\pi\sqrt{\frac{\gamma_\mathrm{s}}{\rho g}} = \qty{1.71}{cm}. $$ {#eq:dsp-crossover}
Waves much longer than $\lambda_\mathrm{c}$ are [gravity waves]{.idx key="water waves!gravity"}, with $\omega^2 = gk$. A **capillary wave** is a water wave much shorter than $\lambda_\mathrm{c}$, so that surface tension, not gravity, pulls the surface back. For it $\omega^2 = \gamma_\mathrm{s}k^3/\rho$. The small [ripples]{.idx} that a light wind makes on a pond, and the rings round a falling drop, are capillary waves. @fig:dsp-water-relation shows @eq:dsp-water on logarithmic scales, where each limit is a straight line.

::: figure fig:dsp-water-relation {fig=m2-10-water-relation width=0.9 interactive=dsp-water-relation}
@eq:dsp-water for water $\qty{10}{m}$ deep, on logarithmic scales. The dotted line is the shallow-water form @eq:dsp-shallow, and the dashed line is the deep-water form @eq:dsp-water-deep. The slope of the curve is 1 for shallow water, $1/2$ for gravity waves and $3/2$ for capillary waves.
:::

::: derivation der:dsp-gravity-group (The group velocity of gravity waves and capillary waves)
For gravity waves in deep water, $\omega = \sqrt{gk}$. Then
$$ v_\mathrm{p} = \frac{\omega}{k} = \sqrt{\frac{g}{k}}, \qquad v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{1}{2}\sqrt{\frac{g}{k}} = \frac{v_\mathrm{p}}{2}. $$ {#eq:dsp-gravity-group}
For capillary waves, $\omega = \sqrt{\gamma_\mathrm{s}/\rho}\,k^{3/2}$. Then
$$ v_\mathrm{p} = \sqrt{\frac{\gamma_\mathrm{s}k}{\rho}}, \qquad v_\mathrm{g} = \frac{3}{2}\sqrt{\frac{\gamma_\mathrm{s}}{\rho}}\,k^{1/2} = \frac{3}{2}\,v_\mathrm{p}. $$ {#eq:dsp-capillary-group}
Both results are special cases of one rule: if $\omega \propto k^p$, then $v_\mathrm{g} = p\,v_\mathrm{p}$.
:::

::: lean der:dsp-gravity-group
Lean checks the rule of the last line: for $k > 0$ and any real $c$ and $p$, the function $ck^p$ has the derivative $p\,(ck^p/k)$, so $v_\mathrm{g} = p\,v_\mathrm{p}$. It also checks @eq:dsp-gravity-group directly: for $g > 0$, the derivative of $\sqrt{gk}$ is $\sqrt{gk}/(2k)$. The capillary waves are the rule with $p = 3/2$.
:::

So a group of gravity waves moves at half the speed of its crests. In a group from a stone thrown into a lake, new crests appear at the back of the group, run forward through it and vanish at the front. A group of capillary waves does the opposite: its crests appear at the front and run backward. @sec:dsp-swell-speed uses @eq:dsp-gravity-group for the swell of the ocean.

::: example ex:dsp-deep-swell (A swell of 10 seconds)
A swell on the open ocean has the period $T = \qty{10}{s}$. Find its wavelength, its phase velocity and its group velocity.

*Estimate.* For gravity waves in deep water, $v_\mathrm{p} = g/\omega = gT/(2\pi) \approx \qty{10}{m/s^2} \times \qty{10}{s}/6 \approx \qty{16}{m/s}$.

*Solution.* $\omega = 2\pi/T = \qty{0.628}{rad/s}$. From $\omega^2 = gk$, $k = \omega^2/g = \qty{0.0402}{rad/m}$, so $\lambda = 2\pi/k = \qty{156}{m}$. Then
$$ v_\mathrm{p} = \frac{\omega}{k} = \qty{15.6}{m/s}, \qquad v_\mathrm{g} = \frac{v_\mathrm{p}}{2} = \qty{7.8}{m/s}. $$

*Check.* The wave is much longer than $\qty{1.71}{cm}$: the term of surface tension is $\gamma_\mathrm{s}k^2/(\rho g) = 1.2 \times 10^{-8}$ of the gravity term. The water is deep for the wave where $h > \lambda/2 = \qty{78}{m}$, which is true over the open ocean.
:::

## The slowest water waves {#sec:dsp-min-speed}

The phase velocity of gravity waves falls as $k$ grows, and the phase velocity of capillary waves rises. So the phase velocity in deep water has a [least value]{.idx key="phase velocity!least, of water waves"} between them. @fig:dsp-water-speeds shows both velocities against the wavelength.

::: figure fig:dsp-water-speeds {fig=m2-10-water-speeds width=0.9}
The phase velocity and the group velocity on deep water, @eq:dsp-water-deep, against the wavelength on a logarithmic scale. The phase velocity has its least value at $\lambda_\mathrm{c} = \qty{1.71}{cm}$, where the two curves cross.
:::

::: derivation der:dsp-min-speed (The least phase velocity of water waves)
Divide @eq:dsp-water-deep by $k^2$:
$$ v_\mathrm{p}^2 = \frac{g}{k} + \frac{\gamma_\mathrm{s}k}{\rho}. $$
The first term falls and the second term rises with $k$. Set the derivative to zero:
$$ \frac{\mathrm{d}(v_\mathrm{p}^2)}{\mathrm{d}k} = -\frac{g}{k^2} + \frac{\gamma_\mathrm{s}}{\rho} = 0, \qquad k = \sqrt{\frac{\rho g}{\gamma_\mathrm{s}}} = k_\mathrm{c}. $$
So the minimum is at the crossover of @eq:dsp-crossover, where the two terms are equal, each $g/k_\mathrm{c} = \sqrt{g\gamma_\mathrm{s}/\rho}$. Then
$$ v_\mathrm{min} = \left(\frac{4 g\gamma_\mathrm{s}}{\rho}\right)^{1/4}. $$ {#eq:dsp-min-speed}
At the minimum the group velocity equals the phase velocity. From $\omega = k v_\mathrm{p}$, $v_\mathrm{g} = v_\mathrm{p} + k\,\mathrm{d}v_\mathrm{p}/\mathrm{d}k$, and the last term is zero where $v_\mathrm{p}$ has its minimum.
:::

::: example ex:dsp-ripple-minimum (The slowest ripple)
Find the least phase velocity of waves on deep water at $\qty{20}{°C}$, its wavelength and its frequency.

*Estimate.* $g\gamma_\mathrm{s}/\rho \approx \qty{10}{m/s^2} \times \qty{0.07}{N/m}/(\qty{1000}{kg/m^3}) = \qty{7e-4}{m^3/s^4}$. Four times this is about $3 \times 10^{-3}$, and its fourth root is about $0.23$. So $v_\mathrm{min} \approx \qty{0.23}{m/s}$.

*Solution.* By @eq:dsp-min-speed,
$$ v_\mathrm{min} = \left(\frac{4 \times \const{g} \times \qty{0.0728}{N/m}}{\qty{998}{kg/m^3}}\right)^{1/4} = \qty{0.231}{m/s}. $$
It occurs at $\lambda_\mathrm{c} = \qty{1.71}{cm}$, so the frequency is $f = v_\mathrm{min}/\lambda_\mathrm{c} = \qty{13.5}{Hz}$.

*Check.* At this point both terms of $v_\mathrm{p}^2$ are equal, with $k_\mathrm{c} = \qty{367}{rad/m}$, each $g/k_\mathrm{c} = \qty{0.0268}{m^2/s^2}$, and $\sqrt{2 \times 0.0268} = 0.231$. A thin stick held still in a stream that moves slower than $\qty{0.23}{m/s}$ makes no steady pattern of waves, because no water wave can stand still against so slow a flow. In a faster stream the stick makes short capillary waves upstream and long gravity waves downstream.
:::

::: check chk:dsp-water
1. For a wave of wavelength $\qty{10}{m}$, is water $\qty{2}{m}$ deep shallow, deep, or between?
2. Why does a tsunami move at the same speed whatever its period, while a swell does not?
3. A group of short ripples of wavelength $\qty{5}{mm}$ travels on a pond. Do its crests move forward through the group or backward?
:::
