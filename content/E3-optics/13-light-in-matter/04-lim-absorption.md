---
title: Absorption
---

Glass is clear in the visible because its resonances lie far away. A material with an absorption band near the visible takes some colours out of white light and lets the others through. How fast does light die in such a material, and why is a deep pool of clean water blue?

## The law of Beer and Lambert

@sec:lim-resonance found that the irradiance in an absorbing material falls as $\mathrm{e}^{-\alpha_\mathrm{a}z}$, with $\alpha_\mathrm{a} = 4\pi\kappa/\lambda$ (@eq:lim-alpha). A picture of separate absorbers gives the same law, and it ties $\alpha_\mathrm{a}$ to the number of absorbers.

::: derivation der:lim-beer (Light through a layer of absorbers)
A beam of area $S$ crosses a material with $N$ absorbers per unit volume. Each absorber takes the light that falls on an area $\sigma$, its absorption cross-section. A thin layer of thickness $\mathrm{d}z$ holds $NS\,\mathrm{d}z$ absorbers. If the layer is thin enough, they do not hide one another, so together they block the area $N\sigma S\,\mathrm{d}z$. The share of the light that the layer takes is this area divided by $S$:
$$ \frac{\mathrm{d}I}{I} = -N\sigma\,\mathrm{d}z . $$
Each layer takes the same share of what reaches it. Integrate from the face, where $I = I_0$, to the depth $z$:
$$ I(z) = I_0\,\mathrm{e}^{-\alpha_\mathrm{a}z} , \qquad \alpha_\mathrm{a} = N\sigma . $$ {#eq:lim-beer}
:::

This is the **Beer-Lambert law**. Lambert stated in 1760 that equal layers take equal shares of the light [@lambert1760]. Beer measured in 1852 how red light dies in coloured solutions, and found that the absorption grows with the amount of the dye [@beer1852]. In @eq:lim-beer both appear: the thickness in $z$, and the amount of absorber in $N$.

Chemists often use the absorbance $A_{10} = \log_{10}(I_0/I)$. By @eq:lim-beer, $A_{10} = \alpha_\mathrm{a}z/\ln 10 = 0.434\,\alpha_\mathrm{a}z$. An absorbance of 1 passes a tenth of the light, and 2 passes a hundredth. For a dye in solution they write $A_{10} = \varepsilon_\mathrm{m}c\ell$, with the concentration $c$, the path $\ell$ and the molar absorption coefficient $\varepsilon_\mathrm{m}$.

The derivation shows when the law holds.

- The absorbers must act each on its own. A strong beam can lift so many absorbers into their upper level that fewer are left to absorb, and then $\alpha_\mathrm{a}$ falls as $I$ grows.
- Light that is scattered out of the beam is lost from it too. In a cloudy material, such as milk, the same law holds with an extinction coefficient for absorption and scattering together, as in B1 (@eq:col-extinction).
- The law describes the light inside the material. Each face of a slab also reflects a few per cent (@eq:frs-normal-rt). Data sheets give the internal transmittance, without the reflections.

## Glass in the ultraviolet

The ultraviolet edge of glass follows @eq:lim-beer. SCHOTT gives an internal transmittance of 0.30 at \qty{300}{nm} for a slab of N-BK7 \qty{10}{mm} thick [@schott2014nbk7]. A thickness $z$ passes $0.30^{z/(10\,\mathrm{mm})}$. A lens \qty{2}{mm} thick passes $0.30^{0.2} = 0.79$, and a prism \qty{25}{mm} thick passes $0.30^{2.5} = 0.049$. So a thin lens of crown glass lets some ultraviolet light through, while a thick one stops it. The absorption coefficient is $\alpha_\mathrm{a} = -\ln(0.30)/\qty{10}{mm} = \qty{120}{m^{-1}}$. By @eq:lim-alpha, $\kappa = \alpha_\mathrm{a}\lambda/(4\pi) = 2.9 \times 10^{-6}$. Even where the glass absorbs strongly for a lens maker, $\kappa$ is tiny next to $n = 1.55$.

## The colour of water

Pure water absorbs a little in the red end of the visible. Pope and Fry measured its absorption from \qty{380}{nm} to \qty{700}{nm} in a cavity with white walls, where scattered light is not lost [@pope1997]. Their coefficient is smallest, \qty{0.0044}{m^{-1}}, at \qty{417.5}{nm}. It is $\qty{0.0092}{m^{-1}}$ at \qty{450}{nm}, \qty{0.34}{m^{-1}} at \qty{650}{nm} and \qty{0.62}{m^{-1}} at \qty{700}{nm} (@fig:lim-water).

::: example ex:lim-water-red (The water that halves red light)
Pure water has $\alpha_\mathrm{a} = \qty{0.624}{m^{-1}}$ at \qty{700}{nm} and \qty{0.0092}{m^{-1}} at \qty{450}{nm} [@pope1997]. What depth of water halves red light of \qty{700}{nm}, and what depth halves blue light of \qty{450}{nm}? A pool \qty{2}{m} deep has a white floor. What share of each colour comes back up to the surface?

*Estimate.* At \qty{0.6}{m^{-1}}, one metre takes about half of the red light.

*Solution.* By @eq:lim-beer the irradiance falls to half where $\alpha_\mathrm{a}z = \ln 2$. For red light,
$$ z_{1/2} = \frac{\ln 2}{\qty{0.624}{m^{-1}}} = \qty{1.11}{m} . $$
For blue light $z_{1/2} = 0.693/\qty{0.0092}{m^{-1}} = \qty{75}{m}$. The light that the floor sends back has gone down and up, \qty{4}{m} in all. Of the red light $\mathrm{e}^{-0.624 \times 4} = 0.082$ comes back, and of the blue light $\mathrm{e}^{-0.0092 \times 4} = 0.964$.

*Check.* The pool returns twelve times as much blue light as red light, so its floor looks blue-green. A glass of water is only \qty{0.1}{m} deep, and it passes \qty{94}{\%} of the red light. Water looks clear in a glass and blue in a deep pool.
:::

A cross-section shows how weak this absorption is. A cubic metre of water holds $N = 3.34 \times 10^{28}$ molecules. At \qty{700}{nm}, @eq:lim-beer gives $\sigma = \alpha_\mathrm{a}/N = \qty{1.9e-29}{m^2}$. A molecule of water is about \qty{0.3}{nm} across, so it presents about $10^{-19}\ \mathrm{m^2}$. It catches a red photon that falls on only about two ten-billionths of that area.

::: figure fig:lim-water {fig=e3-13-water width=1}
The absorption of pure water. (a) The absorption coefficient against the wavelength, on a logarithmic scale. The dots are the measurements of Pope and Fry, from \qty{380}{nm} to \qty{700}{nm} [@pope1997]. The line is the older table of Segelstein, from the data set `refractive-index`, which reaches further into the infrared. Below about \qty{500}{nm} it lies well above the dots, almost nine times at \qty{417.5}{nm}. (b) The share of white light of equal power at each wavelength that is left after 1, 4, 10 and 30 metres of water. It uses the values of Pope and Fry, and those of Segelstein above \qty{700}{nm}. The squares show its colour, brightness included.
:::

The figure shows that the older table, of Segelstein [@segelstein1981], agrees with Pope and Fry in the red, but lies far above them in the blue. Where the absorption is this weak, light scattered out of a beam is hard to tell from light absorbed. The integrating cavity keeps the scattered light, so it measures only the absorption.

Why does water absorb in the red at all? Its electrons absorb only in the ultraviolet, and its molecules vibrate in the infrared. The stretch of the bond between oxygen and hydrogen absorbs near \qty{3}{\mu m}, the last term of the Sellmeier fit of water (@tbl:lim-resonances). Braun and Smirnov showed that the red absorption comes from overtones of this vibration [@braun1993]. A photon of red light starts four or more quanta of vibration at once. These overtones are weak, with bands at \qty{760}{nm}, \qty{660}{nm} and \qty{605}{nm}. They saw the blue colour by looking at white light through a tube of water \qty{3}{m} long. Heavy water, $\mathrm{D_2O}$, has heavier atoms, so all its vibrations lie lower in frequency. Its overtones move out of the visible, and heavy water is colourless. Braun and Smirnov call water "the only example from nature in which color originates from vibrational transitions".

::: check chk:lim-absorption
1. A layer \qty{5}{mm} thick passes \qty{80}{\%} of the light inside it. What share does a layer \qty{20}{mm} thick pass?
2. A dye solution has the absorbance 0.30 in a cell \qty{10}{mm} long. What absorbance does it have at twice the concentration in a cell \qty{5}{mm} long?
3. Use the values of Pope and Fry at \qty{650}{nm} to find the depth of water that halves the light of that colour.
4. Why does a cloudy material not obey @eq:lim-beer with only the absorption coefficient?
:::
