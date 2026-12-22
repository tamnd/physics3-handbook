---
title: Line spectra
---

A hot dense body glows with a continuous band of colours (@sec:spc-blackbody). The light of a flame coloured by salt, or of a lamp of thin gas, is different. A grating spreads it into a few sharp bright lines, with dark gaps between them. Where do these lines come from? This section answers, and shows how the lines tell one element from another. The same lines, dark this time, cross the spectrum of the Sun and of the stars.

## Kirchhoff and Bunsen

Around 1859 in Heidelberg, the chemist Robert Bunsen heated salts in the hot, nearly colourless flame of the gas burner that bears his name. Each metal coloured the flame: sodium yellow, lithium red, potassium violet. The physicist Gustav Kirchhoff proposed to send the light of the flame through a prism. Their spectroscope had a slit, a prism and a small telescope, so that each colour formed its own image of the slit, a line.

They found that each metal gives its own set of bright lines, at the same places whatever the salt and whatever the flame [@kirchhoff1860b]. Sodium gives a bright yellow line and lithium a bright red one. Even a trace of a metal, far too small for a chemical test, still shows its lines. So the lines could find new elements, and they did. In a second paper they described two new metals, found in a mineral water and in a mineral by lines that no known element gave [@kirchhoff1861]. They named them caesium and rubidium, from the Latin words for sky blue and dark red, the colours of their brightest lines.

Kirchhoff then asked what a flame does to light that passes through it. He sent sunlight through a flame with salt in it before the light reached the prism. If the flame only added its own light, its bright yellow lines would fill in the two dark lines D of the solar spectrum (@sec:spc-sun-lines). The two pairs lie at the same place. Instead, the dark lines became darker. With the light of a glowing cylinder of lime, whose spectrum has no lines, two dark lines appeared where the flame had given bright ones [@kirchhoff1860]. So a flame absorbs the same wavelengths that it emits.

## Three kinds of spectra

These experiments come down to three rules [@fraknoi2022, Section 5.3], drawn in @fig:spc-kirchhoff-cases. First, a hot dense body, a solid, a liquid or a dense gas, gives a continuous spectrum, with every wavelength present and no lines. Second, a hot thin gas gives bright lines on a dark background, at wavelengths set by its atoms: this is an **emission spectrum**. Third, a thin gas cooler than a hot dense body behind it takes light out of the continuous spectrum at the same wavelengths. The dark lines that it leaves make an **absorption spectrum**.

::: figure fig:spc-kirchhoff-cases {fig=a1-05-kirchhoff-cases width=1 interactive=spc-kirchhoff}
Kirchhoff's laws of spectra, a sketch not to scale. A hot dense body gives a continuous spectrum (top). A hot thin gas seen against a dark sky gives an emission spectrum of bright lines (middle). A cooler thin gas in front of a hot dense body gives an absorption spectrum, dark lines in the continuous spectrum at the wavelengths of the bright lines (bottom). The gas here is hydrogen, with its four visible lines in air from the NIST Atomic Spectra Database [@kramida2026].
:::

The three rules together are **Kirchhoff's laws of spectra**. But why does a gas absorb exactly where it emits? Behind the rules lies a law that Kirchhoff found in 1860. At a given temperature, a body emits most at the wavelengths at which it absorbs most [@kirchhoff1860]. A thin gas absorbs only at the wavelengths of its lines, so it can emit only there.

The words "hot" and "cooler" compare the gas with what lies behind it. So the same cloud gives bright lines against the dark sky, and dark lines in front of a hotter source. The word "thin" has a meaning too: the light crosses a thin gas with few absorptions. In a dense gas the light is absorbed and sent out again many times before it escapes, and the spectrum becomes continuous.

## The lines of hydrogen

Which spectrum should we try to explain first? Hydrogen, the lightest atom, has the simplest one. A tube of hydrogen at low pressure, with a current through it, shows four visible lines: red, blue-green, blue and violet. Astronomers call them H$\alpha$, H$\beta$, H$\gamma$ and H$\delta$. In 1885 Johann Balmer, a teacher in Basel, found a rule for their wavelengths [@balmer1885]:
$$ \lambda = B\,\frac{n^2}{n^2 - 4}, \qquad n = 3, 4, 5, \ldots $$ {#eq:spc-balmer}
Here $n$ is a whole number, and Balmer took $B = \qty{364.56}{nm}$ from the wavelengths that Anders Ångström had measured. The line $n = 3$ is H$\alpha$, $n = 4$ is H$\beta$, and so on. All the lines of hydrogen that obey @eq:spc-balmer make up the **Balmer series**. As $n$ grows, the fraction $n^2/(n^2 - 4)$ falls towards 1, so the lines crowd towards the limit $\lambda = B$, in the near ultraviolet.

::: example ex:spc-h-beta (The wavelength of H-beta)
Find the wavelength of H$\beta$, the line $n = 4$, from Balmer's formula with $B = \qty{364.56}{nm}$. Compare it with the wavelength measured today, $\qty{486.135}{nm}$ in air [@kramida2026].

With $n = 4$, $n^2 = 16$ and $n^2 - 4 = 12$, so @eq:spc-balmer gives
$$ \lambda = \qty{364.56}{nm} \times \frac{16}{12} = \qty{486.08}{nm} . $$
The formula falls short by $\qty{0.055}{nm}$, about 1 part in 9000, because Balmer's constant came from older measurements. The value from the modern lines, $B = \qty{364.60}{nm}$ (@fig:spc-balmer-inverse), gives $\qty{486.13}{nm}$.
:::

Balmer's formula looks simpler when it is turned upside down.

::: derivation der:spc-balmer-inverse (The inverse wavelengths of the Balmer series)
Invert @eq:spc-balmer, and take the factor 4 out of the bracket:
$$ \frac{1}{\lambda} = \frac{n^2 - 4}{B\,n^2} = \frac{1}{B} \left( 1 - \frac{4}{n^2} \right) = \frac{4}{B} \left( \frac{1}{2^2} - \frac{1}{n^2} \right) . $$ {#eq:spc-balmer-inverse}
So $1/\lambda$ is a straight line in $1/n^2$. Its slope is $-4/B$, and it meets the axis $1/n^2 = 0$ at $1/B$, the inverse of the limit of the series.
:::

@fig:spc-balmer-inverse puts the lines $n = 3$ to 20 from NIST on these axes, and they fall on a straight line. The fit gives $B = \qty{364.60}{nm}$, and its slope is $-4$ times its intercept to better than 1 part in $10^4$. Why 4? It is $2^2$, which suggests that 2 is a whole number of the same kind as $n$. The next part of the section shows what both numbers count.

::: figure fig:spc-balmer-inverse {fig=a1-05-balmer-inverse width=0.8}
The Balmer series of hydrogen on the axes of @eq:spc-balmer-inverse: the inverse wavelength against $1/n^2$ for the lines $n = 3$ to 20, with wavelengths in air from the NIST Atomic Spectra Database [@kramida2026]. The line is a least-squares fit. It meets the vertical axis at $1/B$, which gives $B = \qty{364.60}{nm}$, the limit of the series. The uncertainties of the wavelengths are far smaller than the dots.
:::

## The levels of hydrogen

Balmer's rule fits the lines, but it does not say why they are there. In 1913 Niels Bohr explained them with a model of the atom, the [[bohr-model>]] [@bohr1913]. In this model the electron of hydrogen can have only certain energies, the [[energy-level>|energy levels]] of the atom:
$$ E_n = -\frac{\qty{13.6}{eV}}{n^2}, \qquad n = 1, 2, 3, \ldots $$ {#eq:spc-levels}
The energies are in electronvolts: $\qty{1}{eV}$ is the energy that an electron gains across a voltage of $\qty{1}{V}$, $\qty{1.602e-19}{J}$. The zero of energy is the electron free and at rest, far from the proton, so a bound electron has a negative energy. The level $n = 1$, at $\qty{-13.6}{eV}$, is the [[ground-state>|ground state]], and the others are [[excited-state>|excited states]]. To free the electron from the ground state takes $\qty{13.6}{eV}$, the [[ionization-energy>|ionization energy]] of hydrogen.

How does such an atom make light? An atom in a higher level can fall to a lower one. It sends out the difference of energy as one [[photon>]], a packet of light. The energy of a photon and its wavelength are tied by
$$ E = \frac{hc}{\lambda} , $$ {#eq:spc-photon-energy}
where $h = \const[4]{h}$ is the [[planck-constant>|Planck constant]] and $c$ is the speed of light. The wavelength here is the wavelength in vacuum. With the exact values of $h$, $c$ and $\qty{1}{eV}$, $hc = \qty{1239.84}{eV nm}$. So a photon of red light at $\qty{700}{nm}$ carries $\qty{1.77}{eV}$, and one of violet light at $\qty{400}{nm}$ carries $\qty{3.10}{eV}$, @fig:spc-photon-energy.

::: figure fig:spc-photon-energy {fig=a1-05-photon-energy width=0.8}
The energy of one photon against its wavelength in vacuum, @eq:spc-photon-energy, from $\qty{100}{nm}$ to $\qty{1000}{nm}$, with the visible band in colour. The dots mark four lines of this chapter: Lyman $\alpha$ of hydrogen in the ultraviolet, the green line of mercury, the sodium line D2 and H$\alpha$. For the lines of the visible, NIST gives the wavelength in air [@kramida2026], and the dots use the wavelength in vacuum, 1.000277 times longer.
:::

Wavelengths measured in air are shorter than in vacuum, because light is slower in air. In the visible the factor is 1.00028, so the difference shows only in the fourth figure. NIST lists the visible lines in air, and so does this chapter. But in @eq:spc-photon-energy the wavelength must be the one in vacuum.

::: derivation der:spc-balmer-bohr (Balmer's formula from the levels)
A jump from the level $n$ down to the level 2 sends out a photon of energy $E = E_n - E_2$. By @eq:spc-levels,
$$ E = \qty{13.6}{eV} \left( \frac{1}{2^2} - \frac{1}{n^2} \right) . $$
With $1/\lambda = E/(hc)$ from @eq:spc-photon-energy, this is @eq:spc-balmer-inverse, with $4/B = \qty{13.6}{eV}/(hc)$. The model gives $B = 4 \times \qty{1239.84}{eV nm} / \qty{13.6}{eV} = \qty{364.7}{nm}$, in vacuum. Balmer's 2 is the lower level of the jump, and his $n$ is the upper one.
:::

::: example ex:spc-h-alpha (H-alpha from the levels)
Find the wavelength of the photon that a hydrogen atom sends out when it falls from the level $n = 3$ to the level $n = 2$.

By @eq:spc-levels the two levels are
$$ E_3 = -\frac{\qty{13.6}{eV}}{9} = \qty{-1.511}{eV} , \qquad E_2 = -\frac{\qty{13.6}{eV}}{4} = \qty{-3.40}{eV} . $$
The photon carries the difference,
$$ E = \qty{-1.511}{eV} - (\qty{-3.40}{eV}) = \qty{1.889}{eV} , $$
and @eq:spc-photon-energy gives its wavelength in vacuum,
$$ \lambda = \frac{hc}{E} = \frac{\qty{1239.84}{eV nm}}{\qty{1.889}{eV}} = \qty{656}{nm} . $$
This is the red line H$\alpha$. NIST gives $\qty{656.279}{nm}$ in air [@kramida2026], which is $\qty{656.46}{nm}$ in vacuum. The model agrees to the three figures of $\qty{13.6}{eV}$.
:::

@fig:spc-hydrogen-levels draws the levels to scale with the jumps that give the lines. The jumps that end on the level 2 give the Balmer series. Those that end on the level 1 carry $\qty{10.2}{eV}$ or more, so they give the Lyman series in the ultraviolet, between $\qty{122}{nm}$ and $\qty{91}{nm}$. Those that end on the level 3 give the Paschen series in the infrared, beyond $\qty{820}{nm}$. @fig:spc-hydrogen-series shows the three series on one axis of wavelength. Only the Balmer series falls in the visible, and this is why it was found first.

::: figure fig:spc-hydrogen-levels {fig=a1-05-hydrogen-levels width=0.8 interactive=spc-hydrogen}
The energy levels of hydrogen in the Bohr model, @eq:spc-levels, to scale for $n = 1$ to 6 and $n = \infty$ at zero energy. The arrows are jumps: to the level 1 for the Lyman series, to the level 2 for the Balmer series (in the colour of each line) and to the level 3 for the Paschen series. The longer the arrow, the larger the energy of the photon and the shorter its wavelength.
:::

::: figure fig:spc-hydrogen-series {fig=a1-05-hydrogen-series width=1}
The Lyman, Balmer and Paschen series of hydrogen on a log axis of wavelength, from the NIST Atomic Spectra Database [@kramida2026]. NIST gives the Lyman lines in vacuum and the others in air; the difference does not show at this scale. The visible band is in colour. Each series crowds towards its limit on the side of the short wavelengths.
:::

The same picture holds for every atom, with levels of its own, and it also explains the dark lines of Kirchhoff. An atom can absorb a photon whose energy matches the gap between its level and a higher one, and jump up. So the atoms of a cool gas take out the photons of the wavelengths that they would send out when hot.

## Fingerprints of the elements

Each element has its own levels, and so its own set of lines. @fig:spc-element-strips shows the visible lines of hydrogen, helium, sodium and mercury [@kramida2026]. A set of lines marks an element as a fingerprint marks a person. No two elements share the same set, and a few lines at the right wavelengths are enough. Sodium, for example, has a yellow pair at $\qty{589.0}{nm}$ and $\qty{589.6}{nm}$, which merge at the scale of the figure. Mercury has a strong green line at $\qty{546.1}{nm}$, a violet pair and a yellow pair.

::: figure fig:spc-element-strips {fig=a1-05-element-strips width=1}
The visible lines of four elements, with wavelengths in air from the NIST Atomic Spectra Database [@kramida2026]. For helium and sodium the strips show the strongest lines. The height of a line shows its strength on a log scale within its own strip, so the strips cannot be compared with each other. Each element has a pattern of its own.
:::

An atom that has lost an electron, an ion, has other levels and so other lines. Astronomers write the neutral atom with I and the ion that has lost one electron with II. So He I is helium, and Ca II is calcium with one electron gone. Molecules give bands of many close lines. The lines of a lamp tell what it holds. A sodium street lamp shines in the yellow pair of sodium, and a fluorescent tube shows the lines of mercury. @sec:spc-dvd-lab uses these lines to calibrate a spectroscope made at home.

A line tells that an element is there. Its strength is another matter, because it depends also on the temperature and the density of the gas. @sec:spc-sun-lines shows how this affects the reading of the Sun.

::: check chk:spc-lines
1. A tube of thin neon gas glows red when a current passes through it. What kind of spectrum does it give? What kind does the hot filament of an old light bulb give?
2. A cool cloud of sodium vapour lies between you and a hot lamp with a continuous spectrum. Where in the spectrum do the dark lines appear?
3. Use Balmer's formula with $B = \qty{364.56}{nm}$ to find the wavelength of the line $n = 5$.
4. Find the energy of the level $n = 4$ of hydrogen, and the energy of the photon of the jump from 4 down to 2. Which line is it?
5. Which photon carries more energy, one of red light at $\qty{650}{nm}$ or one of blue light at $\qty{450}{nm}$? By what factor?
:::
