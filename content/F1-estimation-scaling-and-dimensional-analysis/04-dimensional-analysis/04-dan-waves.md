---
title: Waves on strings and on water
---

A wave carries a shape along a string or across water at a speed $v$. Rayleigh's method finds how $v$ depends on the quantities that pull the medium back and on its inertia.

## Waves on a string

A string under the tension $F$ has the mass $\mu$ per length. The tension pulls a bent piece back toward the line, and the mass slows its motion (@fig:dan-string). Try $v = C F^{x} \mu^{y}$, with $\dim F = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ and $\dim \mu = \mathsf{M}\mathsf{L}^{-1}$. The equations are
$$ \mathsf{M}:\ x + y = 0, \qquad \mathsf{L}:\ x - y = 1, \qquad \mathsf{T}:\ -2x = -1 , $$
so $x = \frac{1}{2}$, $y = -\frac{1}{2}$ and $v = C\sqrt{F/\mu}$. The volume Oscillations and Waves (M2) solves the equation of the string and finds $C = 1$. A tighter string carries waves faster, and a heavier string carries them more slowly.

::: figure fig:dan-string {fig=f1-04-string width=0.8}
A pulse on a string under the tension $F$, with the mass $\mu$ per length. The tension at the two ends of a bent piece pulls it back toward the line, and the pulse moves with the speed $v$.
:::

::: example ex:dan-string (The speed on a guitar string)
A string has $\mu = \qty{1.50}{g/m}$ and the tension $F = \qty{60.0}{N}$. Find the speed of a wave on it, with $C = 1$.

*The units.* $\mu = \qty{1.50e-3}{kg/m}$.

*The speed.* $v = \sqrt{60.0/(1.50 \times 10^{-3})} = \sqrt{40\,000} = 200$ m/s.

*Check.* $\dim\sqrt{F/\mu} = (\mathsf{M}\mathsf{L}\mathsf{T}^{-2}/\mathsf{M}\mathsf{L}^{-1})^{1/2} = \mathsf{L}\mathsf{T}^{-1}$, a speed.
:::

## Waves on water

A wave on the sea has the wavelength $\lambda$, the distance from one crest to the next. Take water deeper than half a wavelength, so that the depth does not matter. Gravity pulls a crest back down, so the list has $g$, $\lambda$ and the density $\rho$ of the water. Only $\rho$ has the dimension $\mathsf{M}$, so its exponent is zero, as for the mass of the bob. The only speed that $g$ and $\lambda$ make is $\sqrt{g\lambda}$, so
$$ v = C\sqrt{g\lambda} . $$
Long waves are faster than short ones. A swell of 100 m outruns a chop of 10 m.

Small ripples are pulled back by the surface tension $\gamma_\mathrm{s}$ of the water, a force per length, with $\dim\gamma_\mathrm{s} = \mathsf{M}\mathsf{T}^{-2}$. Now the list is $\gamma_\mathrm{s}$, $\rho$ and $\lambda$, and the method gives $v = C\sqrt{\gamma_\mathrm{s}/(\rho\lambda)}$. Short ripples are faster than long ones, the opposite of gravity waves.

The full theory adds the squares of the two speeds [@lighthill2001]:
$$ v^{2} = \frac{g\lambda}{2\pi} + \frac{2\pi\gamma_\mathrm{s}}{\rho\lambda} . $$ {#eq:dan-water}
Each term has the form that the method found, with a constant that it did not find. The volume Oscillations and Waves (M2), Chapter 10, uses this relation. For water at 20 °C, take $\gamma_\mathrm{s} = \qty{0.0728}{N/m}$ and $\rho = \qty{998}{kg/m^3}$, as there.

::: example ex:dan-ocean-wave (The speed of a swell)
Find the speed of a gravity wave of 100 m on water deeper than 50 m, with $g = \const{g_n}$.

*The method with $C = 1$.* With $C = 1$, $\sqrt{g\lambda} = \sqrt{9.80665 \times 100} = 31.3$ m/s.

*With the constant.* The first term of @eq:dan-water gives $C = 1/\sqrt{2\pi} = 0.399$. So $v = 0.399 \times 31.3 = 12.5$ m/s, which is 45 km/h. The second term adds less than one part in a million at this wavelength.
:::

The constant here is not near 1. The method gives the form of a law and the ratio of two speeds, but an estimate with $C = 1$ can be wrong by a factor of 2.5.

## Where the two kinds meet

The two terms of @eq:dan-water are equal at one wavelength (@fig:dan-water-waves). Dimensional analysis finds its scale. From $g$, $\gamma_\mathrm{s}$ and $\rho$ the only length is $\sqrt{\gamma_\mathrm{s}/(\rho g)}$, which is 2.73 mm for water. Waves much longer than this are gravity waves, and much shorter ones are ripples.

::: example ex:dan-ripples (The wavelength where the two terms are equal)
Use @eq:dan-water to find the wavelength at which the two terms are equal for water.

*Set them equal.* $g\lambda/(2\pi) = 2\pi\gamma_\mathrm{s}/(\rho\lambda)$ gives $\lambda^{2} = 4\pi^{2}\gamma_\mathrm{s}/(\rho g)$.

*The wavelength.* $\lambda = 2\pi\sqrt{\gamma_\mathrm{s}/(\rho g)} = 17.1$ mm.

*Check.* The answer is the length scale of the method times $2\pi$. At this wavelength the speed is the smallest that any wave on water can have, 0.231 m/s.
:::

::: figure fig:dan-water-waves {fig=f1-04-water-waves width=1 interactive=dan-water-waves}
The speed of waves on water against the wavelength, on log-log axes. The dashed lines are the two terms of @eq:dan-water: the ripples, of slope $-1/2$, and the gravity waves, of slope $1/2$. The curve is the full relation. Its lowest point is at the wavelength where the two lines cross.
:::

::: check chk:dan-waves
1. The tension of a string is made 4 times larger. By what factor does the speed of its waves change?
2. A gravity wave on the sea has 4 times the wavelength of another. Which one is faster, and by what factor?
3. Why can the density of the water not appear in the speed of gravity waves?
:::
