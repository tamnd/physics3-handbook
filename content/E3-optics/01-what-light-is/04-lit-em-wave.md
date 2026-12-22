---
title: Light as an electromagnetic wave
---

The wave model of @sec:lit-waves says that light is a wave, but not what waves. E1 gives the answer: light is a wave of the electric and the magnetic field. This section recalls that result, finds the size of the fields in a beam of light, and shows what a detector of light measures. At the end, weak light shows a grain that no wave of a field has.

## Maxwell's speed

E1, Chapter 13, derives a wave equation from Maxwell's equations in vacuum. Its waves move at the speed $1/\sqrt{\varepsilon_0\mu_0}$ (@eq:emw-c), and this number is \qty{2.998e8}{m/s}, the speed of light. Maxwell compared his number with the speeds of Fizeau and Foucault, and in 1865 he concluded that light is an electromagnetic wave [@maxwell1865]. In 1888 Heinrich Hertz made such waves with sparks and found that they reflect, refract and interfere as light does [@hertz1888].

In a plane wave the fields $\mathbf{E}$ and $\mathbf{B}$ are at right angles to each other and to the direction of the wave, and $B_0 = E_0/c$ (@eq:emw-b0). The wave is transverse, as the polarization of @sec:lit-waves requires. Red light of \qty{650}{nm} is such a wave, with the frequency \qty{461}{THz} of @ex:lit-frequency. So is the microwave of an oven, with a frequency of \qty{2.45}{GHz}, and both move at $c$ in vacuum.

## The irradiance

A beam of light carries energy. E1 gives the flow of energy in the fields by the Poynting vector $\mathbf{S}$ (@eq:emw-poynting). Its size changes twice in each period of the wave, too fast for any instrument. What instruments and eyes respond to is the mean flow.

::: definition def:lit-irradiance (Irradiance)
The **irradiance** $I$ on a surface is the mean power of the light that falls on the surface, for each unit of its area. Its unit is the $\mathrm{W/m^2}$. For a plane wave in vacuum, on a surface at a right angle to the wave, it is the mean of $\lvert\mathbf{S}\rvert$ over many periods,
$$ I = \frac{1}{2}\,c\,\varepsilon_0 E_0^2 , \qquad E_0 = \sqrt{\frac{2I}{c\,\varepsilon_0}} . $$ {#eq:lit-irradiance}
:::

E1 calls the same quantity the intensity and writes it with the same letter (@eq:emw-intensity). Optics keeps the word intensity for a power in each unit of solid angle, as in the luminous intensity of @sec:lit-measuring, so this volume uses irradiance. A beam of the power $P$ that falls evenly on the area $A$ gives $I = P/A$. Sunlight above the air has $I = \qty{1361}{W/m^2}$ [@kopp2011], and E1 finds its field amplitude, $E_0 = \qty{1.01}{kV/m}$ (@ex:emw-sunlight).

::: example ex:lit-pointer-field (The field of a laser pointer)
A red laser pointer sends \qty{1.0}{mW} in a beam \qty{1.0}{mm} across. Find the irradiance in the beam and the amplitudes of its fields. Take the power as spread evenly over the beam.

*Estimate.* A milliwatt on a square millimetre is $10^{-3}/10^{-6} = \qty{1000}{W/m^2}$, about the irradiance of sunlight. So the field is about \qty{1}{kV/m}.

*Solution.* The area of the beam is $\pi(\qty{0.50e-3}{m})^2 = \qty{7.85e-7}{m^2}$, so $I = P/A = \qty{1273}{W/m^2}$. By @eq:lit-irradiance,
$$ E_0 = \sqrt{\frac{2 \times \qty{1273}{W/m^2}}{\const{c}\times\const{epsilon_0}}} = \qty{979}{V/m} , $$
and $B_0 = E_0/c = \qty{3.27}{\micro T}$.

*Check.* The units: $\mathrm{W\,m^{-2}}$ divided by $\mathrm{m\,s^{-1}\,F\,m^{-1}}$ is $\mathrm{V^2/m^2}$, because a watt is a volt times an ampere and a farad is an ampere second per volt. The field agrees with the estimate, and it is almost the field of sunlight.
:::

The pointer is no brighter on a card than sunlight, but it is much more dangerous for the eye. The Sun is a disc \qty{9.3}{mrad} wide, and the eye makes an image of it about \qty{0.16}{mm} across on the retina. Through a pupil \qty{2}{mm} wide, sunlight at the ground puts about \qty{3}{mW} into that image, so the irradiance there is about \qty{1.5e5}{W/m^2}. The beam of the pointer is parallel, and the eye focuses it to a spot about \qty{30}{\micro m} across, a limit set by diffraction. Its milliwatt then gives about \qty{1.4e6}{W/m^2}, ten times more than the image of the Sun. This is why the labs of this volume use only a weak red pointer and never let the beam or its reflection enter an eye. @fig:lit-fields compares the fields of some common light.

::: figure fig:lit-fields {fig=e3-01-fields width=1}
The field amplitude $E_0$ against the irradiance $I$ by @eq:lit-irradiance, on logarithmic scales, for the light of Sirius, the full Moon, a desk under a lamp, a pointer of \qty{1}{mW}, sunlight above the air, and the beam of the pointer focused on the retina, in a spot \qty{30}{\micro m} across. The irradiances of Sirius and the Moon come from their magnitudes, as if their light had the spectrum of the Sun.
:::

## What a detector measures

The field of red light changes its sign $9.2 \times 10^{14}$ times in each second. No detector can follow it. A photodiode, the sensor of a phone camera, a photographic film and the eye respond to the energy that the light gives them. Their signal grows with the square of the field, averaged over the time in which they respond. A detector of this kind is a **square-law detector**.

For a sine wave, the mean of $\cos^2$ over many periods is $\tfrac{1}{2}$, so the mean of $E^2$ is $\tfrac{1}{2}E_0^2$, and the signal is proportional to the irradiance (@fig:lit-square-law). A fast photodiode responds in about \qty{1}{ns}, which is $4.6 \times 10^{5}$ periods of red light. A silicon photodiode gives a current of about \qty{0.4}{mA} for each milliwatt of red light. The eye averages over some hundredths of a second, which is about $10^{13}$ periods.

::: figure fig:lit-square-law {fig=e3-01-square-law width=1 interactive=lit-square-law}
What a square-law detector sees. (a) The field $E$ of red light, \qty{461}{THz}, over four periods, about \qty{9}{fs}. (b) Its square $E^2$, which changes twice in each period, and the mean $\tfrac{1}{2}E_0^2$ (dashed), which a detector reports. (c) A wave of half the amplitude: the mean falls to a quarter. In the moving figure, slow the field down by a factor of $10^{14}$, so that one period takes about \qty{0.2}{s}. Then shorten the time over which the detector averages, and see its reading follow $E^2$.
:::

The detector loses the phase of the wave. Two waves that differ only in their phase give the same reading. To see a phase you must add a second wave and measure the irradiance of the sum: this is interference, the subject of Chapter 7. It is also the reason why a photograph records the irradiance of light but not its phase. The hologram, which records the phase too, is a photograph of the sum of two waves.

## Photons in weak light

Make the light weaker and weaker, and the square-law picture fails. A sensitive detector stops giving a smooth signal and gives separate clicks. Light gives its energy in packets of the size $h\nu$, with the Planck constant $h$. These packets are the photons of Q1, Chapter 4. For red light of \qty{650}{nm}, $h\nu = \qty{3.06e-19}{J}$, or \qty{1.91}{eV}.

::: example ex:lit-photon-rate (The photons of a laser pointer)
How many photons does the pointer of @ex:lit-pointer-field send in each second? How far apart are they along the beam, on average?

*Estimate.* A milliwatt is $10^{-3}$ J in each second, and each photon carries about $3 \times 10^{-19}$ J, so about $3 \times 10^{15}$ photons leave each second.

*Solution.* The number per second is $P/(h\nu) = \qty{1.0e-3}{W}/\qty{3.06e-19}{J} = \qty{3.27e15}{s^{-1}}$. In one second the first of them goes \qty{3.00e8}{m}, so the mean distance between them along the beam is $\qty{3.00e8}{m}/(3.27 \times 10^{15}) = \qty{9.2e-8}{m}$, about \qty{92}{nm}.

*Check.* The unit of $P/(h\nu)$ is $\mathrm{J\,s^{-1}}/\mathrm{J} = \mathrm{s^{-1}}$. A distance of \qty{92}{nm} is a seventh of a wavelength, so the beam is a dense stream, and the wave picture works well for it.
:::

In 1909 Geoffrey Taylor photographed the fringes in the shadow of a needle with light so weak that the longest exposure took about three months [@taylor1909]. The photons were then hundreds of metres apart along the beam, so there was almost never more than one in the apparatus. The fringes were as sharp as with strong light. @fig:lit-photons shows how such a picture builds up. Each photon makes one dot at one place, and the wave sets only the probability of each place. Only many dots show the pattern of the wave.

::: figure fig:lit-photons {fig=e3-01-photons width=1}
A simulated picture of two-slit fringes in weak light, made of single photons: (a) 20 photons, (b) 200 and (c) 2000. (d) 20 000 photons counted in narrow strips, with the irradiance of the wave pattern (line). Each dot is one photon. The program puts each photon at a random place, with a probability proportional to the irradiance of the wave pattern. The pattern is not a measurement.
:::

So light is neither a stream of small balls nor a smooth wave. It gives its energy in photons, and the wave tells where the photons can arrive. For a beam of a milliwatt, the photons are so many that the wave and the irradiance of this section describe everything that you can measure. Q1 takes the photons further, and Q6 treats weak light with the quantum theory.

::: check chk:lit-em-wave
1. Light of \qty{500}{nm} and a microwave of \qty{2.45}{GHz} move in vacuum. Which is faster? Find the wavelength of the microwave.
2. The irradiance of a beam grows by a factor of 4. By what factor does the amplitude of its electric field grow?
3. Why does a photodiode give the same current for two beams of the same power that differ only in their phase?
4. Find the energy of a photon of green light of \qty{532}{nm}, in joules and in electronvolts.
:::
