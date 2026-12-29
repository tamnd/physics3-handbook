---
title: Slower in matter
---

In 1850 Foucault found that light is slower in water than in air (@sec:lit-waves). The electromagnetic wave of @sec:lit-em-wave moves at $c$ only in vacuum. In glass, water or air it drives the electrons of the material, and the electrons send out waves of their own. The sum of all these waves is a wave that moves more slowly. This section gives the number that measures the slowing, and three of its results.

## The refractive index

::: definition def:lit-refractive-index (Refractive index)
The **refractive index** $n$ of a transparent material is the ratio of the speed of light in vacuum to the speed $v$ of light in the material:
$$ n = \frac{c}{v} . $$ {#eq:lit-index}
:::

The index has no unit. It is 1 for vacuum, and more than 1 for all common transparent materials. The table gives some values for yellow light. For air the index is so close to 1 that, for most work, light in air moves at $c$. Chapter 2 shows that the index also sets how much a ray bends at a surface, and Chapter 13 shows that it changes a little with the wavelength (@sec:lim-dispersion).

The table gives the index for yellow light of \qty{589}{nm}, near \qty{20}{°C}, and the speed of light in each material [@haynes2016; @hecht2017].

| Material | $n$ | $v$ ($10^8\ \mathrm{m/s}$) |
| --- | --- | --- |
| Air, at 1 atm and \qty{0}{°C} | 1.000293 | 2.997 |
| Water | 1.333 | 2.249 |
| Ethanol | 1.361 | 2.203 |
| Fused silica (the glass of an optical fibre) | 1.458 | 2.056 |
| Crown glass (N-BK7) | 1.517 | 1.976 |
| Diamond | 2.417 | 1.240 |

## The wavelength in matter

When light goes from air into water, the waves on the two sides of the surface must match at the surface at all times. So the frequency does not change. The speed falls to $c/n$, and the wavelength, the speed divided by the frequency (@eq:lit-nu-lambda), falls by the same factor:
$$ \nu_n = \nu , \qquad \lambda_n = \frac{v}{\nu} = \frac{\lambda}{n} , $$ {#eq:lit-lambda-n}
where $\lambda$ is the wavelength in vacuum. M2 found the same rule for a wave that goes from one rope into a second rope. @fig:lit-into-water shows the wave of red light as it enters water.

::: figure fig:lit-into-water {fig=e3-01-into-water width=1}
Red light enters water at a right angle to its surface. Above the surface the wavelength is \qty{650}{nm}. Below it the wave moves at $c/n$ and its wavelength falls to $\lambda/n = \qty{488}{nm}$, with $n = 1.331$ for red light. The frequency, \qty{461}{THz}, is the same on both sides, and so is the colour.
:::

::: example ex:lit-red-in-water (Red light in water)
Red light of the wavelength \qty{650}{nm} in air goes into water, where $n = 1.331$ for this light. Find its speed, its frequency and its wavelength in the water.

*Estimate.* The index is about $4/3$, so the speed and the wavelength fall to about three quarters: about \qty{2.2e8}{m/s} and \qty{490}{nm}.

*Solution.* The speed is $v = c/n = \qty{2.998e8}{m/s}/1.331 = \qty{2.25e8}{m/s}$. The frequency is the frequency in air, $\nu = c/\lambda = \qty{4.61e14}{Hz}$, as in @ex:lit-frequency. The wavelength is $\lambda_n = \lambda/n = \qty{650}{nm}/1.331 = \qty{488}{nm}$.

*Check.* The speed divided by the frequency, $\qty{2.25e8}{m/s}/\qty{4.61e14}{Hz}$, is \qty{488}{nm}, the same wavelength. A wavelength of \qty{488}{nm} in air is blue, but the light in the water is not blue: @sec:lit-misconceptions explains why.
:::

## The optical path length

Light needs the time $n d/c$ to go a distance $d$ in a material of index $n$. This is the time that it needs for a distance $nd$ in vacuum. For a path through several materials, or through a material whose index changes along the path, the times add.

::: definition def:lit-optical-path (Optical path length)
The **optical path length** of a path is the sum of the lengths of its parts, each multiplied by the refractive index along it:
$$ L_\mathrm{opt} = \sum_i n_i d_i = \int n\,\mathrm{d}s , \qquad t = \frac{L_\mathrm{opt}}{c} . $$ {#eq:lit-optical-path}
The time $t$ is the time that light needs for the path.
:::

The optical path also counts the waves on the path. A length $d$ in the material holds $d/\lambda_n = n d/\lambda$ wavelengths, so the number of waves on a path is $L_\mathrm{opt}/\lambda$. Two paths of the same length in metres can hold different numbers of waves. This is the base of interference in Chapter 7, and of Fermat's principle of least time in Chapter 2.

A plate of glass \qty{1.0}{mm} thick has the optical path $1.517 \times \qty{1.0}{mm} = \qty{1.517}{mm}$ (@fig:lit-optical-path). A thin plate changes the time of light by only some picoseconds, but it changes the number of waves by hundreds. An optical fibre is a thread of fused silica with an index of about 1.47 for the light in it. A signal needs $1.47 \times \qty{1000}{m}/c = \qty{4.9}{\micro s}$ for each kilometre of fibre, against \qty{3.3}{\micro s} in vacuum. A fibre across the Atlantic, about \qty{6000}{km}, so adds about \qty{10}{ms} to a message.
::: figure fig:lit-optical-path {fig=e3-01-optical-path width=1}
Two short pulses of light leave the left side together. The lower one crosses a glass plate \qty{1.0}{mm} thick with $n = 1.517$. It needs \qty{5.06}{ps} for the plate, against \qty{3.34}{ps} for the same length of air, so it arrives \qty{1.72}{ps} later. Its optical path is \qty{0.517}{mm} longer, which is 795 wavelengths of red light. The pulses are drawn shorter than real pulses.
:::


## The index and the dielectric constant

Maxwell's theory gives a value for the index. In a material with the dielectric constant $\kappa$ of E1, the factor $\varepsilon_0$ in the wave equation becomes $\kappa\varepsilon_0$. The wave then moves at $c/\sqrt{\kappa}$, if the material is not magnetic, and
$$ n = \sqrt{\kappa} . $$ {#eq:lit-maxwell-index}

For air, @eq:lit-maxwell-index works well. The dielectric constant of air at \qty{0}{°C} and 1 atm is 1.00059, and its square root is 1.000295, against the index 1.000293. For liquids, @fig:lit-n-kappa compares the index of yellow light with the square root of the dielectric constant measured at low frequency. For liquids whose molecules have no electric dipole, such as benzene, the two agree within a few percent. For polar liquids they do not agree at all. Water has $\sqrt{\kappa} = 8.9$ but $n = 1.333$.

::: figure fig:lit-n-kappa {fig=e3-01-n-kappa width=0.9}
The refractive index $n$ of yellow light at \qty{20}{°C} [@haynes2016] against the square root of the dielectric constant $\kappa$ at low frequency and \qty{25}{°C} [@maryott1951], for eleven liquids. The line is $n = \sqrt{\kappa}$. The three liquids with no dipole lie near the line. The polar liquids lie far to the right of it, and water is the farthest.
:::

The cause is the frequency. E1 measures $\kappa$ in a capacitor, where the field changes slowly or not at all. In a slow field the dipoles of water molecules turn to follow the field, and they give the large $\kappa$. Light changes its field $10^{15}$ times in each second, and the molecules are too heavy to turn so fast. Only the electrons follow, and they give the index. So the index depends on the frequency of the light. Chapter 13 builds this dependence from a model of electrons on springs (@sec:lim-lorentz) and shows how it gives the colours of a prism (@sec:lim-dispersion).

::: check chk:lit-matter
1. Find the speed of light in diamond, with $n = 2.417$.
2. Green light has the wavelength \qty{532}{nm} in vacuum. Find its frequency and its wavelength in glass with $n = 1.52$.
3. A path has \qty{2.0}{cm} of water ($n = 1.333$) and \qty{3.0}{cm} of air. Find its optical path length and the time that light needs for it.
4. Why does the index of water differ from the square root of its dielectric constant?
:::
