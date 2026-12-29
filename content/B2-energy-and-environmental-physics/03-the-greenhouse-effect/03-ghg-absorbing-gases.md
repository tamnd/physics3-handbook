---
title: Why some gases absorb
---

Chapter 2 promised to show which gases of the air count for the infrared, and why not the whole air (@sec:ebl-planets). The air is mostly nitrogen, oxygen and argon. In dry air near the ground they make up 78.08, 20.95 and 0.934 percent of the molecules, 99.96 percent in all [@williams2024earth]. Yet these three gases take in almost no infrared, and the absorbing is done by the few molecules left over.

## A dipole that changes

Light is a wave of electric and magnetic fields. Its electric field pushes on the charges of a molecule, the positive nuclei one way and the negative electrons the other. A molecule takes energy from the wave only if the wave can drive one of its motions in step.

A molecule vibrates in a few fixed patterns, its normal modes (M2), each with its own frequency. Infrared light at that frequency can drive the mode, as a push at the right moment drives a swing. But the field can only grab the mode if the motion moves charge. The test is the electric dipole moment of the molecule, $\mathbf{p} = q\mathbf{d}$ for two charges $\pm q$ at the distance $d$ (E1, @eq:efl-dipole-moment).

::: definition def:ghg-active-gas (Infrared-active gas)
An **infrared-active gas** is a gas whose molecules can vibrate or rotate in a way that changes their electric dipole moment. Such a molecule absorbs and emits infrared at the frequencies of those motions. In the air the main ones are water vapour, carbon dioxide, methane and ozone.
:::

A molecule of nitrogen, N$_2$, has two equal atoms. It can only stretch, and the stretched molecule is still the same at both ends. Its dipole stays zero at every moment, so the field of the light finds nothing to push. The same holds for oxygen, O$_2$. An atom of argon cannot vibrate at all. The three gases that make up 99.96 percent of dry air are thus clear to infrared.

@fig:ghg-modes compares these molecules with carbon dioxide and water. A molecule with three or more atoms has more than one mode, and some of them move charge.

::: figure fig:ghg-modes {fig=b2-03-modes width=1}
How molecules vibrate. Nitrogen only stretches, and stays the same at both ends, so its dipole stays zero. Carbon dioxide has a symmetric stretch, which keeps the dipole at zero. Its bend at $\qty{15.0}{µm}$ and its antisymmetric stretch at $\qty{4.26}{µm}$ change it. Water is bent and has a dipole even at rest; its bend at $\qty{6.27}{µm}$ changes it. The arrows show the motion of the atoms, not to scale.
:::

## The bands of carbon dioxide and water

Spectroscopy gives the frequency of a mode as the wave number $\tilde\nu = 1/\lambda$, the number of waves in a centimetre, as F3 does (F3, @ex:eig-co2). A wave number of $\qty{667}{cm^-1}$ is a wavelength of $1/(\qty{667}{cm^-1}) = \qty{15.0}{µm}$.

Carbon dioxide is straight, O=C=O, with no dipole at rest. Its three modes are measured at these wave numbers [@herzberg1945; @cccbdb2022]:

| Mode | Wave number ($\mathrm{cm^{-1}}$) | Wavelength (µm) | Dipole changes? |
| --- | --- | --- | --- |
| Bend | 667 | 15.0 | yes |
| Symmetric stretch | 1333 | 7.50 | no |
| Antisymmetric stretch | 2349 | 4.26 | yes |

: The three modes of the carbon dioxide molecule, with their fundamental wave numbers [@herzberg1945; @cccbdb2022]. The bend has two equal modes, in two planes. {#tbl:ghg-co2-modes}

In the symmetric stretch the two oxygen atoms move out and in together. The molecule stays the same at both ends, and its dipole stays zero, so this mode does not absorb (F3, @fig:eig-co2-data). In the antisymmetric stretch the carbon moves against both oxygens, and in the bend the molecule folds. Both move charge to one side, so both absorb.

The bend matters most for the climate. Its band at $\qty{15}{µm}$ lies close to the peak of the infrared of the Earth, at $\qty{10}{µm}$ to $\qty{11}{µm}$ (@ex:ghg-peaks). The antisymmetric stretch at $\qty{4.26}{µm}$ lies where the Earth sends out almost nothing.

Water, H$_2$O, is bent, so it has a dipole even at rest. All three of its modes change it: the bend at $\qty{1595}{cm^-1}$, or $\qty{6.27}{µm}$, and two stretches near $\qty{2.7}{µm}$, at $\qty{3657}{cm^-1}$ and $\qty{3756}{cm^-1}$ [@cccbdb2022]. A molecule with a dipole also absorbs as it turns, and water absorbs this way over the long wavelengths beyond $\qty{15}{µm}$ [@pierrehumbert2010]. With its bend and its turning, water vapour absorbs over large parts of the infrared of the Earth, on both sides of the window.

Methane, CH$_4$, has four modes; two change its dipole, at $\qty{1306}{cm^-1}$ ($\qty{7.66}{µm}$) and $\qty{3019}{cm^-1}$ ($\qty{3.31}{µm}$). Ozone, O$_3$, has a strong band at $\qty{1042}{cm^-1}$, or $\qty{9.60}{µm}$ [@cccbdb2022].

@fig:ghg-bands places these bands on the spectrum of the ground. Between about $\qty{8}{µm}$ and $\qty{13}{µm}$ there is no strong band except that of ozone, and water absorbs only weakly there. This is the window of Section 1, through which part of the infrared of the ground escapes.

::: figure fig:ghg-bands {fig=b2-03-bands width=1}
The centres of the infrared bands of water, carbon dioxide, methane and ozone, on the spectrum of a black body at $\qty{288}{K}$ [@cccbdb2022]. The shaded strip from $\qty{8}{µm}$ to $\qty{13}{µm}$ is the window. The bend of carbon dioxide at $\qty{15}{µm}$ sits on the long side of the peak. Each band is wider than its centre: the molecule also turns as it vibrates, which adds many lines on each side.
:::

## How a beam fades

Send a beam of infrared of one wavelength up through a gas that absorbs it. Each thin slice of gas takes the same small share of the beam that reaches it. A1 met the same rule for X-rays in the air (A1, @eq:tel-attenuation). If $\Sigma$ is the mass of the absorbing gas on each square metre of the path, the power left is
$$ P = P_0\,e^{-\kappa\Sigma} . $$ {#eq:ghg-beam}
The mass attenuation coefficient $\kappa$, in $\mathrm{m^2/kg}$, depends strongly on the wavelength. It is large at the centre of a band and small between bands. E3 calls this the law of Beer and Lambert.

The exponential has a sharp edge. Each time $\kappa\Sigma$ grows by 1, the power of the beam drops to $1/e \approx 0.37$ of what it was. If a gas has $\kappa\Sigma = 10$ on the way up, only $e^{-10} = 4.5 \times 10^{-5}$ of the beam gets through. So even a rare gas can be black at the centre of its band, if the column holds enough of it.

::: example ex:ghg-column (All the carbon dioxide above a square metre)
In 2024 the carbon dioxide in dry air was $\qty{424.61}{µmol/mol}$ [@noaagml2026]. Find the moles and the mass of carbon dioxide above each square metre of the ground. How thick a layer would it make as a pure gas at $\qty{101325}{Pa}$ and $\qty{288}{K}$? Take the mean molar mass of air as $\qty{28.97}{g/mol}$ and of carbon dioxide as $\qty{44.01}{g/mol}$.

*Estimate.* The air above a square metre weighs about 10 tonnes, some $\qty{3.5e5}{mol}$. Four in ten thousand of that is about $\qty{140}{mol}$. One mole of gas at room conditions fills about $\qty{24}{L}$, so the layer is a few metres thick.

*Solution.* By @eq:tel-air-column the column of air is $\Sigma = p/g = \qty{101325}{Pa}/\qty{9.81}{m/s^2} = \qty{1.033e4}{kg/m^2}$. That is $\qty{1.033e4}{kg/m^2}/\qty{0.02897}{kg/mol} = \qty{3.565e5}{mol/m^2}$. The carbon dioxide is
$$ n = 424.61\times10^{-6} \times \qty{3.565e5}{mol/m^2} = \qty{151.4}{mol/m^2} , $$
with the mass $\qty{151.4}{mol/m^2} \times \qty{0.04401}{kg/mol} = \qty{6.66}{kg/m^2}$. As a pure gas it fills the volume $nRT/p$ on each square metre, so the layer is
$$ h = \frac{\qty{151.4}{mol/m^2} \times \const{R} \times \qty{288}{K}}{\qty{101325}{Pa}} = \qty{3.58}{m} . $$

*Check.* The whole column of air, squeezed to the pressure at the ground and $\qty{288}{K}$, would be $\qty{8.43}{km}$ thick. The share $\qty{3.58}{m}/\qty{8430}{m} = 4.25\times10^{-4}$ is the share of carbon dioxide we started with.
:::

A layer of pure carbon dioxide $\qty{3.58}{m}$ thick is far more gas than the centre of a strong band needs to be black. The next figure shows that the air is indeed black there.

## The Earth seen from space

Satellites measure the infrared that leaves the Earth, wave number by wave number. @fig:ghg-cris shows one spectrum, measured by the instrument CrIS on the satellite NOAA-20 over the open sea west of the Philippines [@han2012cris]. The curves of Planck for $\qty{300}{K}$ and $\qty{220}{K}$ are drawn with it. On this axis the curve for $\qty{300}{K}$ is highest at the left edge, not near $\qty{10}{µm}$. Counted per unit of wave number, its peak lies near $\qty{590}{cm^-1}$, or $\qty{17}{µm}$. Equal steps of wave number are not equal steps of wavelength, so the two ways of counting put the peak at different places. The radiation is the same.

::: figure fig:ghg-cris {fig=b2-03-cris width=1}
The infrared that leaves the Earth, measured by CrIS on NOAA-20 at 12.56° N, 118.71° E [@han2012cris]. The time was 05:29 UTC on 15 April 2025, near 13:20 local solar time. The field of view is the one with the warmest window in the area, a sign of a clear sky. The dashed curves are black bodies at $\qty{300}{K}$ and $\qty{220}{K}$. The window near $\qty{900}{cm^-1}$ matches the warm sea. The bite near $\qty{667}{cm^-1}$ is the bend of carbon dioxide, with its sharp central peak. The dip near $\qty{1042}{cm^-1}$ is ozone, and the low part from $\qty{1300}{cm^-1}$ to $\qty{1750}{cm^-1}$ is the bend of water. The gaps are the edges of the three bands of the instrument.
:::

A useful way to read such a spectrum is the *brightness temperature*. It is the temperature of a black body with the same radiance at that wave number. In the window near $\qty{900}{cm^-1}$ the brightness temperature is about $\qty{298}{K}$. This infrared comes from the sea itself, through air that is nearly clear.

In the band of carbon dioxide, from $\qty{650}{cm^-1}$ to $\qty{700}{cm^-1}$, the brightness temperature falls to $\qty{212}{K}$ to $\qty{224}{K}$. Only a sharp peak at the centre is warmer. No part of the sea is that cold, so the infrared here must come from high, cold air. In the standard atmosphere the air is at $\qty{216.65}{K}$ from $\qty{11}{km}$ to $\qty{20}{km}$ [@ussa1976]. The infrared of the sea and of the lower air at this wave number is all absorbed on the way up.

The sharp peak at $\qty{668}{cm^-1}$, at $\qty{249}{K}$, comes from still higher, since above $\qty{20}{km}$ the standard air warms again with height [@ussa1976]. At the centre of the band the gas absorbs so strongly that the infrared which escapes comes from these warmer heights.

The other bands tell the same story. Ozone falls to $\qty{265}{K}$ near $\qty{1041}{cm^-1}$. In the bend of water, from $\qty{1300}{cm^-1}$ to $\qty{1750}{cm^-1}$, the brightness temperature jumps from line to line between $\qty{213}{K}$ and $\qty{286}{K}$. The antisymmetric stretch of carbon dioxide shows $\qty{228}{K}$ to $\qty{254}{K}$ from $\qty{2280}{cm^-1}$ to $\qty{2360}{cm^-1}$. At $\qty{2500}{cm^-1}$ the spectrum is bright by day, since the sea there also reflects some sunlight.

This answers the question of Chapter 2. What counts for the infrared is not the mass of the air but its infrared-active gases. They make up about one molecule in a hundred, mostly water vapour [@williams2024earth], but in their bands they make the air black. In these bands the Earth radiates from cold heights, so it sends out less than a black body at the temperature of the ground.

::: check chk:ghg-gases
1. Why does a molecule of oxygen not absorb infrared, while a molecule of carbon dioxide does?
2. The bend of carbon dioxide is at $\qty{667}{cm^-1}$. Find its wavelength.
3. A gas has $\kappa\Sigma = 3$ at one wavelength. What share of a beam gets through?
4. In @fig:ghg-cris the brightness temperature in the band of carbon dioxide is near $\qty{216}{K}$. Why is it not the temperature of the sea?
:::
