---
title: Impedance matching
---

Before an ultrasound scan the doctor spreads a gel on your skin. The gel is not a medicine. Without it the sound would hardly enter your body. A wave passes a join with no echo only when the two impedances are equal (@sec:trw-reflection). Often we want the energy to go on: from a probe into the body, from a trumpet into the room, from a cable into an aerial. When the impedances differ, we can still help the wave across. **Impedance matching** is a change at the join that lets most of the power go on. In this section we try three ways: a filler of nearly the right impedance, a layer a quarter of a wavelength thick, and a gradual change.

## Sound into the body

Sound in a tube of the cross-section $A_\mathrm{c}$ is a longitudinal wave. @sec:trw-power treated it with $\mu \to \rho A_\mathrm{c}$ and $F_\mathrm{T} \to YA_\mathrm{c}$. The same changes in @eq:trw-z give
$$ Z = \sqrt{(YA_\mathrm{c})(\rho A_\mathrm{c})} = \rho v A_\mathrm{c} , $$ {#eq:trw-rho-v}
with $v = \sqrt{Y/\rho}$. For sound in air or in water, $v$ is the speed of sound in that medium. When a wave meets a flat boundary at right angles, the area is the same on the two sides, so only the [impedance per area]{.idx key="impedance!per area"} $\rho v$ enters $\mathcal{R}$ and $\mathcal{T}$. By @eq:trw-energy, the fraction of the power that crosses is
$$ \frac{Z_2}{Z_1}\,\mathcal{T}^2 = \frac{4Z_1Z_2}{(Z_1 + Z_2)^2} . $$

::: example ex:trw-ultrasound (Why the doctor uses a gel)
An [ultrasound probe]{.idx key="ultrasound, medical"} sends sound into the body. Between the probe and the skin there is either a thin layer of air or a [gel]{.idx key="gel, ultrasound"}. Air has $\rho = \qty{1.20}{kg/m^3}$ and $v = \qty{343}{m/s}$. Soft tissue has $\rho = \qty{1.06e3}{kg/m^3}$ and $v = \qty{1540}{m/s}$. The gel is mostly water, with $\rho = \qty{1.00e3}{kg/m^3}$ and $v = \qty{1480}{m/s}$. Find the fraction of the power that crosses from the air into the skin, and from the gel into the skin. The sound meets the skin at right angles.

*Solution.* The impedances per area $\rho v$ are \qty{412}{kg/(m^2 s)} for air, \qty{1.63e6}{kg/(m^2 s)} for tissue and \qty{1.48e6}{kg/(m^2 s)} for the gel. From air into tissue the fraction is
$$ \frac{4 \times 412 \times 1.63 \times 10^{6}}{(1.63 \times 10^{6} + 412)^2} = 1.01 \times 10^{-3} . $$
Only one part in a thousand crosses, and the rest comes back. From the gel into tissue the fraction is
$$ \frac{4 \times 1.48 \times 10^{6} \times 1.63 \times 10^{6}}{(1.48 \times 10^{6} + 1.63 \times 10^{6})^2} = 0.998 . $$
The gel lets almost all the sound through (@fig:trw-ultrasound-gel). The sound must also cross the boundary from the probe into the air, where the loss is even larger, so a gap of air would leave almost nothing for the scan.
:::

::: figure fig:trw-ultrasound-gel {fig=m2-07-ultrasound-gel width=1}
Sound from an ultrasound probe at the skin, (a) with a gap of air and (b) with a gel. The widths of the arrows show the powers; the thinnest arrow is drawn wider than its true share so that it shows.
:::

## The quarter-wave layer

The gel works because its impedance is close to that of tissue. When no such material exists, a [thin layer]{.idx key="quarter-wave layer"} between the two media can still remove the echo, for one frequency. Take a harmonic wave that comes from a string with the impedance $Z_1$, and a layer of length $d$ and impedance $Z_2$ between it and a string with the impedance $Z_3$. The wave is a long train, so its echoes from the two ends of the layer overlap.

::: derivation der:trw-quarter (The quarter-wave layer)
Choose $Z_2 = \sqrt{Z_1 Z_3}$. Then $Z_1/Z_2 = Z_2/Z_3$, and @eq:trw-coefficients gives the same reflection coefficient $r = (Z_1 - Z_2)/(Z_1 + Z_2)$ at the two joins, for a wave that comes from the left. A wave in the layer that comes back to the first join from the right has the coefficient $-r$. The coefficients of the first join are $1 + r$ into the layer and $1 - r$ out of it.

Choose $d = \lambda_2/4$, a quarter of the wavelength in the layer. A trip across the layer and back has the length $\lambda_2/2$, so it delays a harmonic wave by half a period and turns it upside down: a factor $-1$.

Now add the echoes in the first string. The first echo comes from the first join: $r$. The second enters the layer, reflects at the second join and comes back out: $(1 + r)\,r\,(-1)\,(1 - r) = -r(1 - r^2)$. Each later echo makes one more trip inside the layer, with the factor $(-r)\,r\,(-1) = r^2$. The sum is
$$ r - r(1 - r^2)\left(1 + r^2 + r^4 + \dots\right) = r - r(1 - r^2)\,\frac{1}{1 - r^2} = 0 . $$
:::

::: lean der:trw-quarter
Lean checks this derivation for $Z_1 > 0$, $Z_3 > 0$ and $Z_2 = \sqrt{Z_1 Z_3}$. It shows that the two joins have the same coefficient $r$. For $k_2 d = \pi/2$, with $k_2 = 2\pi/\lambda_2$, it shows that the trip across the layer and back turns $\cos\theta$ into $-\cos\theta$. For $|r| < 1$, it shows with the geometric series of Mathlib that the sum of the echoes is $0$.
:::

So a layer with
$$ Z_2 = \sqrt{Z_1 Z_3} , \qquad d = \frac{\lambda_2}{4} $$ {#eq:trw-quarter}
reflects nothing at that frequency. The echoes cancel, so all the energy goes on into the third string.

::: example ex:trw-layer (A layer between two strings)
A string of \qty{1.0}{g/m} ($Z_1 = \qty{0.100}{kg/s}$) carries a wave of \qty{500}{Hz} toward a string of \qty{81}{g/m}, both at \qty{10}{N}. Find the reflection coefficient with no layer. Then find the mass per length and the length of a quarter-wave layer.

*Solution.* $Z_3 = \sqrt{(\qty{10}{N})(\qty{0.081}{kg/m})} = \qty{0.900}{kg/s}$. With no layer, $\mathcal{R} = (0.100 - 0.900)/(0.100 + 0.900) = -0.80$, and $0.80^2 = 0.64$ of the energy comes back. The layer needs $Z_2 = \sqrt{0.100 \times 0.900}\ \mathrm{kg/s} = \qty{0.300}{kg/s}$. From $Z = \sqrt{F_\mathrm{T}\mu}$,
$$ \mu_2 = \frac{Z_2^2}{F_\mathrm{T}} = \frac{(\qty{0.300}{kg/s})^2}{\qty{10}{N}} = \qty{9.0e-3}{kg/m} . $$
The speed in the layer is $\sqrt{(\qty{10}{N})/(\qty{9.0e-3}{kg/m})} = \qty{33.33}{m/s}$, so $\lambda_2 = (\qty{33.33}{m/s})/(\qty{500}{Hz}) = \qty{66.7}{mm}$, and $d = \lambda_2/4 = \qty{16.7}{mm}$.
:::

The program `sims/M2/join` sends a tone of \qty{500}{Hz} through the strings of @ex:trw-layer. With no layer the reflection is 0.8. With the quarter-wave layer it is $4 \times 10^{-13}$ of the incident wave. With a layer of half a wavelength it is 0.8 again, because then a trip across the layer and back takes a whole period and the echoes no longer cancel. @fig:trw-quarter-layer shows the reflection for each thickness.

::: figure fig:trw-quarter-layer {fig=m2-07-quarter-layer width=1 interactive=trw-matching-layer}
(a) A wave meets a layer between two strings and makes two echoes, one from each end of the layer. (b) The size of the reflection coefficient of @ex:trw-layer against the thickness of the layer, in wavelengths of the layer.
:::

The layer works for one frequency, and for those near it. The probe of an ultrasound scanner sends short pulses, which contain a band of frequencies. Its ceramic has an impedance about twenty times that of tissue, so the probe has a [matching layer]{.idx key="quarter-wave layer!in an ultrasound probe"} on its face. For a short pulse the best single layer has an impedance a little closer to that of the body than $\sqrt{Z_1Z_3}$, about $(Z_1Z_3^2)^{1/3}$ [@desilets1978]. The thin [coating on a camera lens]{.idx key="antireflection coating"} works in the same way for light.

## A gradual change

A third way avoids the join. Let the [impedance change slowly]{.idx key="impedance!gradual change of"}, over a wavelength or more. Each short step of the change makes a small echo, and the echoes of all the steps arrive with all phases and cancel. @fig:trw-gradual (b) shows this for a change from $Z_1$ to $9Z_1$ spread over the length $l$, with the speed the same along the change, as for sound in a tube of growing width. A step, $l = 0$, reflects 0.8 of the wave, as in @ex:trw-layer. A change over one wavelength or more reflects less than 0.02.

::: figure fig:trw-gradual {fig=m2-07-gradual width=1}
(a) The bell of a trumpet: the tube widens slowly. (b) The size of the reflection coefficient at a gradual change of the impedance by a factor of 9, against the length of the change in wavelengths.
:::

The [bell of a trumpet]{.idx key="trumpet!bell of"} is such a change. The tube widens slowly into the room, so its impedance $\rho vA_\mathrm{c}$ grows slowly. Sound with a wavelength shorter than the bell leaves the tube with little echo. Sound with a longer wavelength sees an abrupt end and reflects back into the tube, and Chapter 8 shows how reflections at the ends of a tube make its notes.

The same ideas hold for electric signals. A signal in a [coaxial cable]{.idx} is a wave, and E1 Chapter 13 found that its energy flows in the space between the wire and the tube. A cable has an [impedance]{.idx key="coaxial cable!impedance of"} too, measured in ohms. Engineers end a cable with a resistor equal to its impedance, for the reason of the dashpot with $b = Z$: the resistor takes the wave as if the cable went on, and no echo comes back.

::: check chk:trw-matching
1. Steel has $\rho v = \qty{3.96e7}{kg/(m^2 s)}$ and water \qty{1.48e6}{kg/(m^2 s)}. Find the fraction of the power of a sound wave in water that crosses into a steel wall at right angles.
2. A layer matches a string of $Z_1 = \qty{0.20}{kg/s}$ to a string of $Z_3 = \qty{0.80}{kg/s}$. Find the impedance of the layer.
3. The layer of @ex:trw-layer is used at \qty{1000}{Hz}. How thick is it now in wavelengths of the layer, and how much does it reflect?
4. Why does a gradual change of the impedance work for many frequencies, and a quarter-wave layer for one?
:::
