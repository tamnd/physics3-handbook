---
title: Spectral classes
---

Spread the light of Vega and of the Sun into spectra, and the two rainbows carry different dark lines. Vega shows the four lines of hydrogen of @sec:spc-lines, broad and dark. The Sun shows those lines weaker, and many more lines of metals. Two of its strongest lines lie in the violet, the lines H and K of @sec:spc-sun-lines at 396.8 and $\qty{393.4}{nm}$ [@kramida2026]. They come from calcium atoms that have lost one electron, Ca II. A colour index gives one number for a star. Its lines give a pattern, and the pattern sorts the stars more finely.

## Letters for the spectra

From 1885, Edward Pickering at Harvard College Observatory photographed the spectra of stars. A prism sat in front of the lens of his telescope [@hearnshaw2010, p. 92]. One plate then held the short spectra of many stars at once. Someone had to sort them. In the 1880s Williamina Fleming sorted the spectra by the strength of their hydrogen lines [@fraknoi2022, Section 17.3]. The stars with the strongest lines were class A, the next class B, and so on.

Hydrogen by itself was a poor guide. Its lines are weak both in the hottest stars and in the coolest, so two stars far apart in temperature could share a letter. In the 1890s Annie Jump Cannon kept seven of the letters. She put them in a new order, by the other lines of the spectra [@fraknoi2022, Section 17.3]. Her order is
$$ \mathrm{O} \quad \mathrm{B} \quad \mathrm{A} \quad \mathrm{F} \quad \mathrm{G} \quad \mathrm{K} \quad \mathrm{M} , $$
and the sequence was later found to run from the hottest stars to the coolest. Cannon classified about 500 000 stars in her lifetime, up to three a minute, by eye. The work of Harvard over some 40 years led to the Henry Draper Catalogue [@hearnshaw2010, p. 92].

Each class is cut into ten subclasses, numbered 0 to 9 from hot to cool [@fraknoi2022, Section 17.3]. A B0 star is the hottest kind of B star, and a B9 star is a little hotter than an A0 star. The Sun is a G2 star. The **spectral class** of a star is this letter and number, read from the pattern of the lines in its spectrum. The table gives the classes with the temperatures of their surfaces and their strongest lines.

| Class | $T_\mathrm{eff}$ (K) | Strongest lines | Example |
| --- | --- | --- | --- |
| O | above 30 000 | ionized and neutral helium, weak hydrogen | Alnitak |
| B | 10 000 to 30 000 | neutral helium, strong hydrogen | Rigel |
| A | 7500 to 10 000 | the strongest hydrogen, weak ionized calcium | Vega |
| F | 6000 to 7500 | strong hydrogen and ionized calcium | Procyon |
| G | 5200 to 6000 | ionized calcium, weaker hydrogen, metals | the Sun |
| K | 3700 to 5200 | ionized calcium, neutral metals, weak hydrogen | Arcturus |
| M | 2400 to 3700 | neutral metals, bands of titanium oxide | Betelgeuse |

The temperatures and the lines are those of Fraknoi and others [@fraknoi2022, Table 17.2]. The types of the examples are those of Hipparcos [@vanleeuwen2007]. @fig:hrd-class-spectra sketches one spectrum of each class, from O5 to M2. The hydrogen lines grow from O to A and then fade. The lines of helium belong to the hot stars, and the lines of calcium to the cool ones.

::: figure fig:hrd-class-spectra {fig=a1-08-class-spectra width=1}
A sketch of the visible spectra of seven stars of the main sequence. Their temperatures are those of the mean dwarfs of classes O5 to M2 [@pecaut2013]. Five kinds of line are drawn, with wavelengths from NIST [@kramida2026]. They are the Balmer lines of hydrogen, neutral helium (He I) and ionized helium (He II, $\qty{468.6}{nm}$). The others are the K and H lines of ionized calcium (Ca II) and a line of neutral calcium (Ca I, $\qty{422.7}{nm}$). The strength of each kind follows the model of @fig:hrd-line-strength, and a wider stroke marks a stronger line. Real spectra hold thousands more lines of metals, and the M stars broad bands of molecules, which the sketch leaves out.
:::

Cannon's order is not the order of the alphabet, so it must be learned. Its meaning came twenty years later, from the physics of the atom.

## Why the lines follow the temperature

Every star is made mostly of hydrogen, yet the hydrogen lines of the Sun are faint. Why? A Balmer line is absorbed by an atom whose electron sits in the level $n = 2$ of @eq:spc-levels, $\qty{10.2}{eV}$ above the ground state. In a gas at the temperature $T$, the share of the atoms in a level of energy $\Delta E$ above the ground falls as $e^{-\Delta E / k_\mathrm{B} T}$. At $\qty{5772}{K}$, $k_\mathrm{B} T = \qty{0.497}{eV}$, and only a few neutral hydrogen atoms in $10^9$ have their electron in $n = 2$. At $\qty{9700}{K}$, $k_\mathrm{B} T = \qty{0.836}{eV}$, and the share grows about four thousand times, to a few in $10^5$.

A hotter gas does not keep this up. Its collisions also tear the electron from the atom. The [[ionization-energy>|ionization energy]] of hydrogen is only $\qty{13.6}{eV}$, so above about $\qty{10000}{K}$ most of the hydrogen is ionized. An ion has no electron left to absorb a Balmer line. So the Balmer lines need a middle temperature: hot enough to lift the electron to $n = 2$, and cool enough to keep it.

Meghnad Saha wrote down the balance of ionization in a hot gas in 1920. In 1921 he used it to explain the Harvard sequence as a sequence of temperature [@saha1921; @hearnshaw2010, p. 93]. @fig:hrd-line-strength follows his reasoning. For each kind of line it multiplies two fractions. The first is the share of the atoms in the right stage of ionization, from Saha's equation. The second is the share of that stage in the lower level of the line.

::: figure fig:hrd-line-strength {fig=a1-08-line-strength width=0.8}
A model of the strength of five kinds of absorption line against the temperature, on a log scale that grows to the left. Each curve is the fraction of the atoms of an element in the stage and the level that absorb the line. It comes from Saha's equation [@saha1921] and the factor $e^{-\Delta E / k_\mathrm{B} T}$, and is scaled to its own peak. The pressure of the free electrons is held at $\qty{20}{Pa}$, a value chosen for the sketch, not a model of an atmosphere. The letters on top mark the classes over their temperatures in the table above [@fraknoi2022, Table 17.2]. Ionized helium peaks in class O, neutral helium in class B, hydrogen in class A and ionized calcium in classes F to G.
:::

In the model the Balmer lines peak near $\qty{9850}{K}$, in class A, as Fleming's strongest class demands. Each kind of line has its own window. Ionized helium needs the hottest gas, because $\qty{48.4}{eV}$ separates the ground state of $\text{He}^+$ from the level that absorbs at $\qty{468.6}{nm}$. Ionized calcium needs only $\qty{6.1}{eV}$ to form, so it is common already at the temperature of the Sun. Neutral calcium survives only in the coolest stars. The pattern of lines in a spectrum thus reads off a temperature. The model is a sketch: it holds the pressure fixed and leaves out the molecules that mark the M stars. Its peaks show the trend, not the exact temperatures of the classes.

Cecilia Payne carried the reasoning further in her thesis at Harvard in 1925 [@hearnshaw2010, p. 94]. She used Saha's theory to turn the strengths of the lines into the amounts of 18 elements in the atmospheres of stars. The make-up came out much the same from star to star. The differences between the spectra come mostly from the temperature, not from what the stars are made of. She also found far more hydrogen and helium than anything else, a result that she herself doubted. Russell confirmed the high share of hydrogen in the Sun in 1929 [@hearnshaw2010, p. 95].

::: example ex:hrd-hydrogen-share (Hydrogen in the level n = 2)
How many times larger is $e^{-\Delta E / k_\mathrm{B} T}$ for the level $n = 2$ of hydrogen at $\qty{9700}{K}$ than at $\qty{5772}{K}$? Take $\Delta E = \qty{10.2}{eV}$.

With $k_\mathrm{B} = \const{k_B}$, the energy $k_\mathrm{B} T$ is $\qty{0.4974}{eV}$ at $\qty{5772}{K}$ and $\qty{0.8359}{eV}$ at $\qty{9700}{K}$. The exponents are
$$ \frac{\qty{10.2}{eV}}{\qty{0.4974}{eV}} = 20.51 , \qquad \frac{\qty{10.2}{eV}}{\qty{0.8359}{eV}} = 12.20 . $$
The ratio of the two factors is $e^{20.51 - 12.20} = e^{8.31} = 4.1 \times 10^3$. A temperature 1.7 times higher gives four thousand times more atoms ready to absorb a Balmer line. The exponential makes the lines a sharp thermometer, as long as the atoms are not yet ionized.
:::

## A second letter for the size

Two stars of the same class can differ greatly in luminosity. Rigel and Regulus are both late B stars. From their parallaxes, Rigel has $M_V = -6.9$ and Regulus $M_V = -0.6$ [@vanleeuwen2007]. Rigel is thus about 350 times more luminous in $V$. Their classes are close, so their temperatures are close too. By @eq:str-luminosity-radius, a star that is more luminous at the same temperature must be larger.

The spectra show the difference. Antonia Maury at Harvard marked out stars with sharp, narrow lines in 1897. In 1909 Ejnar Hertzsprung showed that these stars are highly luminous [@hearnshaw2010, p. 93]. A giant spreads its mass over a far larger volume, so the gas at its surface is thin and at low pressure. Its atoms collide less often, so its lines are narrower. In a dense dwarf, the collisions widen the lines. Payne found low pressures in the atmospheres of the sharp-lined stars [@hearnshaw2010, p. 94].

In 1943 William Morgan, Philip Keenan and Edith Kellman added a second part to the class, written as a Roman numeral [@morgan1943, Introduction]. Class I holds the supergiants, II the bright giants, III the normal giants, IV the subgiants and V the stars of the main sequence. The **luminosity class** of a star is this numeral, read from the lines whose width or strength depends on the pressure. For the A stars, for example, it is read from the wings of the hydrogen lines [@morgan1943]. The Sun is G2 V, Rigel B8 Ia and Betelgeuse M2 Ib [@vanleeuwen2007].

@fig:hrd-luminosity-classes plots the bright stars by their type and their absolute magnitude. At each spectral type the classes stack in order. Aldebaran, a K5 III giant, has $M_V = -0.7$ [@vanleeuwen2007], while the mean K5 dwarf has $M_V = 7.3$ [@pecaut2013]. The giant sends out about 1500 times more light in $V$. Deneb, of class A2 Ia, is about 670 times brighter in $V$ than Mizar, of class A2 V.

::: figure fig:hrd-luminosity-classes {fig=a1-08-luminosity-classes width=0.8}
Absolute magnitude $M_V$ against spectral type for the bright stars of the sky, of Orion and of the Big Dipper, by luminosity class. Types, magnitudes and parallaxes are from Hipparcos [@vanleeuwen2007], with no correction for dust. The bars span the parallax plus and minus its error where they are longer than the mark. Stars with no luminosity class are left out, and so is Dubhe, whose type is that of two stars blended. The line is the main sequence of the mean dwarfs [@pecaut2013], and the cross is the Sun. At one spectral type, class I lies above class III, and class III above class V.
:::

A full type such as G2 V thus gives two things: a temperature from the letter and number, and a size from the numeral. @sec:hrd-the-diagram puts both on one diagram.

::: check chk:hrd-spectral-classes
1. Put the classes of these stars in order from the hottest to the coolest: K2, A0, M5, B5, G8, F2.
2. Why are the Balmer lines weak in a star of $\qty{30000}{K}$, and also weak in a star of $\qty{4000}{K}$?
3. A star shows strong lines of ionized helium. What is its class?
4. Two stars are both of class K0. One is K0 III and the other K0 V. Which is larger, and which has the narrower lines?
:::
