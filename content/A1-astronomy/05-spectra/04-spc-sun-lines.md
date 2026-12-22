---
title: The lines of the Sun
---

Spread the light of the Sun with a good spectroscope, and the continuous band of colours is crossed by thousands of dark lines. By the third of Kirchhoff's laws (@sec:spc-lines) they form an absorption spectrum. The gas of the outer layers of the Sun, cooler than the layers below, takes out the wavelengths of its own atoms. This section reads these lines: who found them, which elements they show, how they led to a new element, and what the Sun is made of. Never look at the Sun, with the eye or through any instrument: the spectra here come from an atlas made with a telescope.

## Fraunhofer's lines

In 1802 William Wollaston looked at sunlight through a narrow slit and a prism, and saw a few dark lines across the spectrum. He took them for the borders between the colours [@wollaston1802]. Joseph Fraunhofer, a maker of lenses in Munich, found the lines again in 1814 with a better prism and a small telescope. He mapped more than 500 of them, and gave the strongest the letters A to H, from the red to the violet [@fraunhofer1817]. He used the lines as fixed marks of colour, to measure how much each kind of glass bends each colour.

Each dark line of the spectrum of the Sun is a **Fraunhofer line**. @fig:spc-fraunhofer-solar shows the visible part of the spectrum from a modern atlas, measured at Kitt Peak with a resolving power of more than 300 000 [@kurucz2005]. The letters still in use mark the strongest lines. C, F and h are the Balmer lines H$\alpha$, H$\beta$ and H$\delta$ of hydrogen. D is sodium, E is iron, b is magnesium, and H and K are calcium that has lost one electron, Ca II [@kramida2026].

::: figure fig:spc-fraunhofer-solar {fig=a1-05-fraunhofer-solar width=1}
The spectrum of the Sun seen as a star, from $\qty{380}{nm}$ to $\qty{700}{nm}$ in two rows, from the Kitt Peak atlas [@kurucz2005]. The flux is divided by the continuum, so that 1 is the level with no line, and averaged over steps of $\qty{0.05}{nm}$, which makes the narrowest lines look shallower than they are. Wavelengths are in air. The letters mark the strongest lines, at their wavelengths in the NIST Atomic Spectra Database [@kramida2026]. The band B comes from the oxygen of the Earth's air.
:::

Not every dark line comes from the Sun. Sunlight crosses the air of the Earth before it reaches a spectroscope on the ground, and the oxygen and the water of the air add lines of their own. Fraunhofer's A and B are bands of oxygen in the air. The atlas divides out most lines of the air, but the band B stays in it [@kurucz2005].

A dark line is not black. In the cores of the lines D, H and K the flux falls below 0.08 of the continuum, and in H$\alpha$ to 0.18 [@kurucz2005]. The atoms of the outer layers absorb the photons of their lines, and send them out again in all directions. Fewer of them go on towards the Earth, and the line looks dark against its bright neighbours.

## The sodium D lines

Fraunhofer's D is a close pair of lines, D1 at $\qty{589.592}{nm}$ and D2 at $\qty{588.995}{nm}$ in air [@kramida2026]. They are the yellow lines of sodium in the flame of Bunsen, and the lines that Kirchhoff made darker with his flame. So there is sodium in the Sun. The same reasoning, line by line, shows iron, magnesium, calcium and many other elements of the Earth in the Sun.

::: example ex:spc-sodium-photon (The energy of a photon of the D line)
Find the energy of one photon of the line D2 of sodium, $\lambda_\mathrm{air} = \qty{588.995}{nm}$, in joules and in electronvolts.

@eq:spc-photon-energy needs the wavelength in vacuum. Air at this wavelength has the refractive index 1.000277, so the wavelength in vacuum is longer by this factor:
$$ \lambda_\mathrm{vac} = 1.000277 \times \qty{588.995}{nm} = \qty{589.158}{nm} . $$
Then
$$ E = \frac{hc}{\lambda_\mathrm{vac}} = \frac{\const[4]{h} \times \const[4]{c}}{\qty{589.158e-9}{m}} = \qty{3.372e-19}{J} . $$
One electronvolt is $\qty{1.602e-19}{J}$, so $E = \qty{2.10}{eV}$. The line D1 gives $\qty{2.10}{eV}$ too: the upper levels of the two lines differ by only $\qty{0.002}{eV}$.
:::

## Helium

On 18 August 1868 a total eclipse of the Sun crossed India. At Guntoor, Jules Janssen turned a spectroscope on the prominences, the red clouds of gas that show at the edge of the Sun during an eclipse. He saw bright lines, the emission spectrum of a hot thin gas, and on the next day he found that he could see them without an eclipse [@launay2021]. Norman Lockyer in England found the same method on his own. On 20 October 1868 he saw the bright lines of a prominence in full daylight [@lockyer1868].

One of the bright lines was yellow, close to the D lines but at neither of them. It was named D3, and its wavelength is $\qty{587.562}{nm}$ in air [@kramida2026]. No element known on the Earth gave a line there. Lockyer came to think that it belonged to an element not yet found on the Earth, and the name helium, from the Greek *helios*, the Sun, came into use [@jensen2004]. In 1895 William Ramsay freed a gas from the mineral cleveite, and its spectrum showed the line D3: helium on the Earth [@ramsay1895].

::: figure fig:spc-sodium-helium {fig=a1-05-sodium-helium width=1}
The helium line of 1868 beside the sodium D lines. Top: the spectrum of the Sun from $\qty{587}{nm}$ to $\qty{590}{nm}$ in air, from the Kitt Peak atlas, in steps of $\qty{0.01}{nm}$ [@kurucz2005]. The lines D2 and D1 of sodium are dark, with cores far below the continuum. At the place of D3 (dashed) the flux of the disk of the Sun stays near the continuum. Bottom: the bright lines of the laboratory, sodium D2 and D1, and helium at $\qty{587.562}{nm}$ [@kramida2026], the line that Janssen and Lockyer saw bright in the prominences.
:::

@fig:spc-sodium-helium shows why helium was found in the prominences and not in the dark lines. On the disk of the Sun the flux at D3 stays above 0.95 of the continuum: there is no dark line there. The lower level of D3 lies about $\qty{21}{eV}$ above the ground state of helium [@kramida2026]. In the outer layers of the Sun, near $\qty{5800}{K}$, almost no helium atom is excited that high, so almost none can absorb D3. The gas of the prominences is hotter and gives the line.

## What the Sun is made of

The lines show which elements are in the gas of the Sun. How much of each is a harder question. The depth of a line depends on the number of atoms, and also on the temperature and the density, which set how many atoms sit in the lower level of the line. Helium is the extreme case. Astronomers compute models of the outer layers of the Sun, and fit their lines to the measured ones, line by line.

The part of the mass of a body that an element makes up is its mass fraction. Astronomers write $X$ for hydrogen, $Y$ for helium and $Z$ for all the heavier elements together, so that $X + Y + Z = 1$. For the outer layers of the Sun today, Asplund, Amarsi and Grevesse give $X = 0.7438$, $Y = 0.2423$ and $Z = 0.0139$ [@asplund2021]. Helium has no lines in the light of the disk, so $Y$ comes from helioseismology, the study of the sound waves that cross the Sun [@asplund2021].

::: figure fig:spc-sun-makeup {fig=a1-05-sun-makeup width=0.8}
The make-up of the outer layers of the Sun by mass, for the ten elements with the largest mass fractions, on a log scale [@asplund2021]. Hydrogen and helium are the mass fractions $X$ and $Y$ of the paper. For the other elements the mass fraction comes from their abundance by number. The error bars are the uncertainties of the paper. Together the ten elements hold 99.97 percent of the mass.
:::

@fig:spc-sun-makeup shows the elements with the largest shares. Almost three quarters of the mass is hydrogen, and almost a quarter is helium. Oxygen comes third, with 0.6 percent of the mass, then carbon, neon and iron. Everything that is not hydrogen or helium makes up 1.4 percent. These are the values of the outer layers. In the core the Sun turns hydrogen into helium, so the core holds more helium than the surface.

::: check chk:spc-sun-lines
1. Which elements give the Fraunhofer lines C, F and D?
2. Why does the band B tell us nothing about the gas of the Sun?
3. A photon of the line D2 carries $\qty{2.10}{eV}$. Find the energy of a photon of the helium line D3, at $\qty{587.562}{nm}$ in air.
4. Why did helium get its name about 27 years before anyone found it on the Earth?
5. What fraction of the mass of the Sun is neither hydrogen nor helium? Which element has the largest share of it?
:::
