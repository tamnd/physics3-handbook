---
title: Two beams of light
---

M2 added the waves of two speakers and found loud and quiet lines in a room (@sec:itf-two-intensity). Light is a wave too, so two beams of light should make bright and dark fringes. Yet two lamps in a room never paint dark bands on the wall. What is different about light, and how do we add two of its waves? This section adds the fields of two beams, finds how strong their fringes are, and then finds the conditions that light needs.

## Adding two fields

A beam of light carries an electric field that swings across the beam about $5 \times 10^{14}$ times a second. Take two beams of one frequency that meet at a point, with their fields along the same line. The field at the point is the sum of the two fields, because Maxwell's equations are linear. As in M2, we write each field as the real part of a complex field, $E_j(t) = \mathrm{Re}\,[\tilde{E}_j e^{i\omega t}]$. Let the first beam have the complex amplitude $E_1$, and let the second lead it by the phase difference $\delta$, so that $\tilde{E}_2 = E_2 e^{i\delta}$.

No eye or detector can follow the swings of the field. It measures the irradiance, the mean power for each unit of area over many periods. For a wave in air @eq:lit-irradiance gives $I = \tfrac12 c\varepsilon_0 E_0^2$. For a complex amplitude $\tilde{E}$ the amplitude $E_0$ is its modulus $\lvert\tilde{E}\rvert$, so that $I = \tfrac12 c\varepsilon_0\lvert\tilde{E}\rvert^2$.

::: derivation der:ifr-two-beam (The irradiance of two beams)
The complex amplitude of the sum is $E_1 + E_2e^{i\delta}$, and its squared modulus is
$$ \lvert E_1 + E_2e^{i\delta} \rvert^2 = (E_1 + E_2e^{i\delta})(E_1 + E_2e^{-i\delta}) = E_1^2 + E_2^2 + E_1E_2\,(e^{i\delta} + e^{-i\delta}) = E_1^2 + E_2^2 + 2E_1E_2\cos\delta . $$
Multiply by $\tfrac12 c\varepsilon_0$. Each beam by itself gives $I_j = \tfrac12 c\varepsilon_0 E_j^2$, so $E_1E_2$ becomes $\sqrt{I_1I_2}$, and
$$ I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\cos\delta . $$ {#eq:ifr-two-beam}
:::

This is @eq:itf-two-general of M2, now for the irradiance of light. The last term is the interference term, and the pattern of bright and dark places that it makes is called **two-beam interference**. The complex amplitudes are arrows in the plane, the phasors of @fig:ifr-phasors, and the irradiance is proportional to the squared length of their sum. With $E_2 = 0.6E_1$ and $\delta = 60^\circ$ the sum has the length $1.4E_1$, and $I = 1.96I_1$. At $\delta = 180^\circ$ the arrows point against each other, and $I$ falls to $0.16I_1$.

::: figure fig:ifr-phasors {fig=e3-07-phasors width=0.8}
Two phasors and their sum, tip to tail. (a) $E_2 = 0.6E_1$ is turned by $\delta = 60^\circ$, and the sum $E$ has the length $1.4E_1$. (b) At $\delta = 180^\circ$ the two point against each other, and the sum has the length $0.4E_1$.
:::

The phase difference comes from the paths. Light needs the time $L_\mathrm{opt}/c$ for a path of the optical length $L_\mathrm{opt}$ (@eq:lit-optical-path). Two beams from one source that reach the point by two paths are thus out of step by the difference $\Delta L_\mathrm{opt}$ of their paths, and
$$ \delta = \frac{2\pi\,\Delta L_\mathrm{opt}}{\lambda} , $$ {#eq:ifr-phase}
where $\lambda$ is the wavelength in vacuum. A reflection can add half a turn, as @sec:ifr-films shows. A path difference of one wavelength, about half a micrometre, turns $\delta$ by a full turn. So two beams of light can sense a change of path far smaller than a hair.

@fig:ifr-two-beam draws @eq:ifr-two-beam against $\delta$. The irradiance is largest, $(\sqrt{I_1} + \sqrt{I_2})^2$, where $\delta$ is a whole number of turns, and smallest, $(\sqrt{I_1} - \sqrt{I_2})^2$, where it is an odd number of half turns. The mean of $\cos\delta$ over a turn is zero, so the mean irradiance is $I_1 + I_2$. The dark places do not destroy light: the light that is missing from them is in the bright places, as M2 found for sound (@sec:itf-energy).

::: figure fig:ifr-two-beam {fig=e3-07-two-beam width=1 interactive=ifr-two-beams}
The irradiance of two beams against their phase difference $\delta$, in units of $I_1$, with the mean $I_1 + I_2$ as a dashed line. (a) Equal beams: $I$ runs from $4I_1$ to zero. (b) $I_2 = I_1/4$: $I$ runs from $I_\mathrm{max} = 2.25I_1$ to $I_\mathrm{min} = 0.25I_1$. In the moving figure, set the two irradiances and the phase, and watch the phasors and the point on the curve follow.
:::

## The visibility of the fringes

How weak can one beam be before its fringes are lost? The answer lies in the contrast of the fringes, which compares the bright places with the dark places.

::: definition def:ifr-visibility (Fringe visibility)
The **fringe visibility** of fringes with the largest irradiance $I_\mathrm{max}$ and the smallest irradiance $I_\mathrm{min}$ is
$$ \mathcal{V} = \frac{I_\mathrm{max} - I_\mathrm{min}}{I_\mathrm{max} + I_\mathrm{min}} . $$ {#eq:ifr-visibility-def}
It is 1 when the dark places are black, and 0 when there are no fringes at all.
:::

For two beams, @eq:ifr-two-beam gives $I_\mathrm{max} - I_\mathrm{min} = 4\sqrt{I_1I_2}$ and $I_\mathrm{max} + I_\mathrm{min} = 2(I_1 + I_2)$, so that
$$ \mathcal{V} = \frac{2\sqrt{I_1 I_2}}{I_1 + I_2} . $$ {#eq:ifr-visibility}
Equal beams give $\mathcal{V} = 1$, and a beam with a quarter of the power of the other gives 0.8, as in @fig:ifr-two-beam (b). Even a beam with one percent of the power gives $\mathcal{V} = 0.198$, and these fringes are plain to see. The fields add, not the powers, and one percent of the power is ten percent of the field. @exr:ifr-max-visibility shows that $\mathcal{V}$ can never exceed 1.

::: example ex:ifr-glass-faces (The two faces of a glass plate)
Green light of \qty{550}{nm} falls along the normal on a thin plate of N-BK7 glass with $n = 1.51852$. The front face reflects one beam, and a second beam passes the front face, reflects from the back face and passes the front face again. Find $I_2/I_1$ and the visibility of their fringes, and leave out the weaker beams that bounce more than once.

*Estimate.* Each face reflects about 4 percent, and the second beam loses a few percent at each pass through the front face. So the two beams are almost equal, and $\mathcal{V}$ should be close to 1.

*Solution.* @eq:frs-normal-rt gives $R = (0.51852/2.51852)^2 = 0.04239$ at each face. With the incident irradiance $I_0$ the first beam has $I_1 = RI_0$. The second beam passes the front face, reflects and passes again, so that $I_2 = (1 - R)\,R\,(1 - R)\,I_0$. Then
$$ \frac{I_2}{I_1} = (1 - R)^2 = 0.9170 , \qquad \mathcal{V} = \frac{2\sqrt{0.9170}}{1.9170} = 0.99906 . $$

*Check.* A beam that bounces once more inside the plate carries $R^2(1 - R)^2I_0$, about $0.0016I_1$, so leaving it out changes little.
:::

## Why light needs care

The two faces of a window give beams as equal as these, yet a window shows no fringes and no colours. Chapter 6 added the powers of the beams of a window, not their fields (@sec:frs-energy), and this part shows why that was right.

The answer is in the source. A lamp sends out light from a great many atoms. Each atom sends a short burst of wave with its own phase, as M2 described for sound (@sec:itf-random-phases). So the phase of lamplight jumps at random, many millions of times in a millisecond. Two lamps jump independently, so their phase difference $\delta$ wanders over all values. The mean of $\cos\delta$ is then zero, and the irradiances add (@eq:itf-incoherent). @fig:ifr-phase-jumps shows a simulated model of two such sources.

::: figure fig:ifr-phase-jumps {fig=e3-07-phase-jumps width=1}
A simulated model of two lamps, not measured data. The phase of each source jumps to a new random value at random times, once for each unit of time on average. (a) The phases $\phi_1$ and $\phi_2$ of the two sources. (b) The value $\cos\delta$ of their difference, and its running mean, which goes to zero, so the interference term is lost over a measurement.
:::

One source that is split into two beams behaves differently. A jump in its phase reaches both beams, so $\delta$ stays fixed, but only if the beams arrive together. If one path is longer, the two parts of the light that meet at the point left the source at different times. They then come from different bursts, and their phases are not related. The time over which a source keeps its phase is its coherence time $\tau_\mathrm{c}$, and in this time light travels the coherence length $\ell_\mathrm{c} = c\tau_\mathrm{c}$.

The coherence length depends on the spread of wavelengths in the light. Fringes of the wavelength $\lambda$ and of $\lambda + \Delta\lambda$ start together where the paths are equal. With each fringe the second colour falls behind by $\Delta\lambda/\lambda$ of a fringe. After about $\lambda/\Delta\lambda$ fringes the bright places of one colour fill the dark places of the other. So the fringes fade when the path difference reaches about
$$ \ell_\mathrm{c} \approx \frac{\lambda^2}{\Delta\lambda} , $$ {#eq:ifr-coherence-length}
a rule that Chapter 8 makes precise. White light runs from about 400 to \qty{700}{nm}, so $\lambda \approx \qty{550}{nm}$ and $\Delta\lambda \approx \qty{300}{nm}$. Then $\ell_\mathrm{c} \approx 550^2/300\ \mathrm{nm} \approx \qty{1}{\micro m}$, and white light makes fringes only where the two paths are equal to within about a micrometre.

A window \qty{3}{mm} thick sends its second beam about \qty{9}{mm} of optical path farther than the first. This is thousands of coherence lengths, so the powers of the two beams add, as Chapter 6 assumed. A soap film is a few tenths of a micrometre thick, and its two beams differ by less than a coherence length. So the film shows colours and the window does not. A laser keeps its phase over centimetres or more, and its light makes fringes even when the two paths differ by much more.

One more condition comes from the fields themselves, since only the parts of the two fields along the same line add. Two beams with crossed fields, one vertical and one horizontal, give $I = I_1 + I_2$ at every point (@exr:ifr-crossed). So fringes of light need one source split into two beams, two paths equal to within $\ell_\mathrm{c}$, and fields that are not crossed. @sec:ifr-young splits the wave across its front with two slits, and @sec:ifr-films splits it at the faces of a thin film.

::: check chk:ifr-two-beams
1. Two beams with $I_1 = \qty{4.0}{W/m^2}$ and $I_2 = \qty{1.0}{W/m^2}$ meet. Find $I_\mathrm{max}$, $I_\mathrm{min}$ and the visibility of their fringes.
2. Two beams of \qty{600}{nm} from one source reach a point with the optical path difference \qty{0.75}{\micro m}. Find $\delta$, and say whether the point is bright, dark or in between.
3. The field of one beam is 10 percent of the field of the other. Find the visibility of their fringes.
4. Why do the two headlamps of a car make no fringes on a wall?
:::
