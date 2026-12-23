---
title: Lines in the Sun and in flames
---

A pinch of salt turns a candle flame yellow, and the yellow light falls at $\qty{589}{nm}$. The Sun has two dark lines at the same place, the D lines of Volume A1 (@sec:spc-sun-lines). Fraunhofer saw in 1814 that a bright double line of lamplight sits exactly at his dark line D [@fraunhofer1817]. The levels of Section 2 explain the match. They also explain why a gas absorbs only some of its own lines, and why a flame shows so few of them.

## One pair of levels, two kinds of line

By Bohr's rule @eq:bhr-frequency, an atom that falls from a level $E_\mathrm{u}$ to a lower level $E_\mathrm{l}$ sends out a photon of the energy $h\nu = E_\mathrm{u} - E_\mathrm{l}$. The jump can also run upwards. An atom in the level $E_\mathrm{l}$ takes in a photon of the same energy and rises to $E_\mathrm{u}$. Photons of other energies pass it by, @fig:bhr-absorption. So a gas absorbs light at the wavelengths of its own lines. Below its ionization energy it absorbs at no others.

::: figure fig:bhr-absorption {fig=q1-08-absorption width=1 alt="Two panels. Panel a, emission: two horizontal levels labelled E u above and E l below, a downward arrow from the upper to the lower level and a wavy arrow leaving to the right, labelled h nu. Below the levels a dark strip carries one bright yellow line. Panel b, absorption: the same two levels, a wavy arrow labelled h nu coming in from the left and an upward arrow from the lower to the upper level. Below them a strip of colours from violet to red carries one dark line at the same place as the bright line of panel a."}
One pair of levels gives both kinds of line. (a) An atom falls from $E_\mathrm{u}$ to $E_\mathrm{l}$ and sends out a photon: a bright line on a dark ground. (b) An atom in $E_\mathrm{l}$ takes in a photon of the same energy: a dark line at the same wavelength in a continuous spectrum.
:::

Kirchhoff tested this in 1859 with the sodium flame of Bunsen's burner [@kirchhoff1859]. When he sent weak sunlight through the flame, bright D lines filled the dark ones. Strong sunlight made the dark lines darker than without the flame. Then he put a lamp of glowing lime behind the flame. Its light has no dark lines of its own, but through the flame it showed the two D lines dark. Which kind of line you see depends on what lies behind the gas, as Kirchhoff's laws state (@sec:spc-lines). In front of a hotter source the gas takes out more light than it adds, and the line is dark. Against a dark ground only its own light is left.

## Which atoms can absorb

An atom absorbs a line only if it sits in the lower level of that line. In a gas at the temperature $T$, collisions share the atoms out among the levels. The Boltzmann factor of Chapter 1, @eq:cri-boltzmann, then sets the ratio of the numbers of atoms in two levels:
$$
\frac{N_\mathrm{u}}{N_\mathrm{l}} = \frac{g_\mathrm{u}}{g_\mathrm{l}}\,e^{-(E_\mathrm{u} - E_\mathrm{l})/k_\mathrm{B}T}.
$$ {#eq:bhr-populations}
Here $g$ is the number of states of a level that share its energy. The level $n$ of hydrogen has $g_n = 2n^2$ states, a count that Volume Q2 derives. @eq:bhr-populations holds when collisions are frequent enough to set the shares, as in a flame or in the gas at the surface of the Sun.

::: example ex:bhr-who-absorbs (Who absorbs H$\alpha$ in the Sun)
Section 2 showed that cold hydrogen has almost no atom in the level $n = 2$, the lower level of H$\alpha$ (@sec:bhr-bohr-model). Find the share of hydrogen atoms in $n = 2$ at the surface of the Sun, $\qty{5772}{K}$ [@prsa2016].

The level $n = 2$ lies $\qty{10.20}{eV}$ above the ground level (@eq:bhr-energy), and $g_2/g_1 = 8/2 = 4$. At $\qty{5772}{K}$, $k_\mathrm{B}T = \qty{0.4974}{eV}$, so the exponent of @eq:bhr-populations is $-20.50$. Then $N_2/N_1 = 4e^{-20.50} = 5.0 \times 10^{-9}$.

Only 5 atoms in $10^9$ sit in $n = 2$. But the Sun holds so much hydrogen that these few still make H$\alpha$ one of its strongest dark lines. At room temperature the same formula gives about $10^{-175}$, so a cold gas absorbs only the Lyman lines, in the ultraviolet.
:::

For sodium in a candle flame, take $\qty{1700}{K}$ as a round value for the hot zone. The level 3p lies $\qty{2.104}{eV}$ above the ground level 3s, and it has 6 states against 2. Then @eq:bhr-populations gives $N_\mathrm{3p}/N_\mathrm{3s} = 3e^{-14.36} = 1.7 \times 10^{-6}$. Nearly every sodium atom of the flame sits in its ground level. The few in 3p give out the yellow light, and the many in 3s can take it in. A line whose lower level is the ground level is a **resonance line**. In a cool gas it is the strongest line, in emission and in absorption.

## Sodium: one electron outside a core

Why does sodium glow yellow at all, when the first step up in hydrogen costs $\qty{10.2}{eV}$? Sodium has 11 electrons. Ten of them form a small tight core around the nucleus, with a total charge of $+e$. The eleventh electron moves mostly outside the core, where it feels the charge $e$, as the electron of hydrogen does. So its levels resemble those of hydrogen, but they lie lower. In 1890 Rydberg fitted them with a number $n^*$ in place of $n$ [@rydberg1890]:
$$
E_\infty - E = \frac{hcR_\mathrm{Na}}{n^{*2}}, \qquad n^* = n - \delta.
$$ {#eq:bhr-quantum-defect}
Here $E_\infty$ is the ionization limit, and $R_\mathrm{Na}$ is the constant of @eq:bhr-rm for the mass of the sodium core. The number $\delta$ is the **quantum defect**; for hydrogen it is zero.

NIST lists the levels of sodium, with the ionization limit $\qty{41449.451}{cm^{-1}}$ above the ground level [@kramida2026]. With $R_\mathrm{Na} = \qty{109734.70}{cm^{-1}}$ from the AME2020 mass [@wang2021], @eq:bhr-quantum-defect gives the values of @tbl:bhr-sodium-defects. The letters s, p and d name kinds of level of growing angular momentum, which Volume Q2 explains. For a level with two values of $J$, such as 3p, the table uses the mean energy weighted by the numbers of states.

| Level | $n$ | $E_\infty - E$ (eV) | $n^*$ | $\delta$ |
| --- | --- | --- | --- | --- |
| 3s | 3 | 5.139 | 1.627 | 1.373 |
| 4s | 4 | 1.948 | 2.643 | 1.357 |
| 5s | 5 | 1.023 | 3.647 | 1.353 |
| 3p | 3 | 3.035 | 2.117 | 0.883 |
| 4p | 4 | 1.386 | 3.133 | 0.867 |
| 5p | 5 | 0.794 | 4.138 | 0.862 |
| 3d | 3 | 1.522 | 2.990 | 0.010 |
| 4d | 4 | 0.856 | 3.988 | 0.012 |
| 5d | 5 | 0.547 | 4.987 | 0.013 |

: The binding energies of sodium from the NIST levels [@kramida2026], with $n^*$ and the quantum defect $\delta$ from @eq:bhr-quantum-defect. {#tbl:bhr-sodium-defects}

For each kind of level the defect barely changes with $n$: about 1.36 for s, 0.87 for p and 0.01 for d. An s electron has the least angular momentum, so its path dips far into the core. There the ten inner electrons hide less of the nuclear charge $11e$, and the electron is bound more tightly. A d electron stays outside the core, and its levels lie within one percent of those of hydrogen, @fig:bhr-sodium-levels.

::: figure fig:bhr-sodium-levels {fig=q1-08-sodium-levels width=1 alt="An energy axis from minus 5.5 to 0 eV, with four columns of short horizontal lines labelled s, p, d and H. The s column has its lowest line at minus 5.14 eV, labelled 3s, then lines at minus 1.95 and minus 1.02 eV. The p column starts at minus 3.04 eV, labelled 3p, then minus 1.39 and minus 0.79 eV. The d column starts at minus 1.52 eV. The H column has lines at minus 1.51, minus 0.85 and minus 0.54 eV, level with the d column. A yellow arrow from 3p down to 3s is labelled 589 nm."}
The levels of sodium with $n = 3$ to 5 [@kramida2026], measured from the ionization limit, beside the levels $n = 3$ to 5 of hydrogen. The s and p levels lie well below those of hydrogen, and the d levels almost on them. The arrow is the D light, from 3p to 3s.
:::

Without the defect all the levels $n = 3$ would lie $\qty{1.51}{eV}$ below the limit, and sodium would have no yellow line. The core pulls 3s down to $\qty{5.139}{eV}$ and 3p to $\qty{3.035}{eV}$ below the limit, and the step between them, $\qty{2.104}{eV}$, is the yellow D light. The level 3p is itself split in two, $\qty{0.0021}{eV}$ apart, by the magnetism of the spin of the electron (Chapter 10). The upper part gives D2 at $\qty{588.995}{nm}$ and the lower part D1 at $\qty{589.592}{nm}$. The upper part has 4 states and the lower part 2, so in a thin flame D2 is twice as bright as D1.

## The colours of flames

A flame is too cool to lift atoms high. At $\qty{1700}{K}$ the energy $k_\mathrm{B}T$ is only $\qty{0.15}{eV}$, so only the lowest excited levels hold a useful share of atoms. A metal in a flame therefore shows mainly its resonance lines, @fig:bhr-flames. Bunsen and Kirchhoff used them in 1860 to tell the metals apart by their flames [@kirchhoff1860b].

::: figure fig:bhr-flames {fig=q1-08-flames width=1 alt="Five dark strips above one another, labelled lithium, sodium, potassium, calcium and strontium, with a wavelength axis from 380 to 800 nm below. Lithium has one red line at 670.8 nm. Sodium has a yellow line at 589 nm. Potassium has a pair of dark red lines at 766.5 and 769.9 nm and a weak violet pair at 404.4 and 404.7 nm. Calcium has a violet line at 422.7 nm and two broad bands drawn as boxes near 554 and 622 nm, labelled CaOH. Strontium has a blue line at 460.7 nm and two boxes near 606 and 682 nm, labelled SrOH. A grey band beyond 700 nm is labelled the eye sees little."}
The lines of five metals in a flame: the resonance lines of the atoms [@kramida2026], and for potassium the weaker violet pair. The boxes mark the broad bands of the molecules CaOH and SrOH near their centres [@gaydon1974]. Beyond $\qty{700}{nm}$ the eye sees little.
:::

Lithium glows red at $\qty{670.8}{nm}$, and sodium yellow. The resonance pair of potassium, at $\qty{766.5}{nm}$ and $\qty{769.9}{nm}$, lies at the red edge of seeing. With it the eye sees the weak violet pair at $\qty{404.4}{nm}$ and $\qty{404.7}{nm}$, so the flame looks lilac. Calcium and strontium have their resonance lines in the violet and the blue, at $\qty{422.7}{nm}$ and $\qty{460.7}{nm}$. Yet calcium makes a flame orange and strontium makes it crimson. In the flame most of their atoms join with OH into the molecules CaOH and SrOH. A molecule has many close levels of vibration and rotation, so it gives broad bands instead of lines. CaOH has bands near $\qty{554}{nm}$ and $\qty{622}{nm}$, and SrOH near $\qty{606}{nm}$ and $\qty{682}{nm}$ [@gaydon1974]. The red of fireworks comes from these strontium bands.

## The width of a dark line

A line of the Sun has a width, and the width carries information. The atoms of the hot gas move towards us or away from us, and each one sees the light shifted by the Doppler effect (@eq:spc-radial-velocity). Atoms of mass $m$ at the temperature $T$ have the typical speed $v = \sqrt{2k_\mathrm{B}T/m}$ along the line of sight. Their shifts spread a narrow line into a bell curve, whose full width at half its depth is
$$
\Delta\lambda_\mathrm{D} = 2\sqrt{\ln 2}\;\frac{v}{c}\,\lambda.
$$ {#eq:bhr-doppler-width}
This holds when the speeds follow the Maxwell distribution and each atom by itself has a much narrower line.

For hydrogen at $\qty{5772}{K}$, $v = \qty{9.76}{km/s}$, and @eq:bhr-doppler-width gives $\Delta\lambda_\mathrm{D} = \qty{0.0356}{nm}$ at H$\alpha$. A sodium atom is 23 times heavier, so $v = \qty{2.04}{km/s}$ and $\Delta\lambda_\mathrm{D} = \qty{0.0067}{nm}$ at D2. The lines of the Kitt Peak atlas are much wider, @fig:bhr-solar-lines [@kurucz2005]. H$\alpha$ is about $\qty{0.15}{nm}$ wide at half its depth, 4.2 times the Doppler width, and D2 is $\qty{0.0555}{nm}$ wide, 8.3 times.

::: figure fig:bhr-solar-lines {fig=q1-08-solar-lines width=1 alt="Two panels of the solar flux divided by the continuum against the wavelength. Panel a, H alpha, from 655.5 to 657.1 nm: a dip with its bottom at 0.18 near 656.28 nm and wide sloping sides that reach about 0.9 half a nanometre from the centre. A thin narrow dip of the same depth, much narrower, is drawn on its centre. Panel b, sodium D2, from 588.9 to 589.1 nm: a dip with its bottom at 0.05 near 588.995 nm and steep sides. A thin dip of the same depth is drawn on it, about eight times narrower."}
H$\alpha$ (a) and D2 of sodium (b) in the spectrum of the Sun, from the Kitt Peak atlas [@kurucz2005], with wavelengths in air. The thin curves are the Doppler profiles of @eq:bhr-doppler-width at $\qty{5772}{K}$ with the same depth. Both lines are several times wider than the heat motion of the atoms makes them.
:::

Two causes widen the lines further. Both lines are so strong that their cores take out nearly all the light. So each line stays dark far out on its flanks, where fewer atoms absorb. And collisions widen the line of each atom. For hydrogen the electric fields of the ions and electrons nearby widen it most. A phone spectrometer cannot see any of this, because its resolution is about $\qty{1}{nm}$ (@lab:cri-phone-spectrometer). In the lab of Section 8 every line has the width of the instrument.

::: check chk:bhr-sun-and-flames
1. A sodium lamp shines through a glass cell of sodium vapour at room temperature. Does the vapour absorb the D light? Does it absorb the sodium lines at $\qty{330.2}{nm}$, which end on 3s?
2. Use $\delta = 1.35$ to estimate the binding energy of the level 7s of sodium, and compare it with the NIST value $\qty{0.4262}{eV}$.
3. Why does a strontium flame look red, though the resonance line of the strontium atom is blue?
:::
