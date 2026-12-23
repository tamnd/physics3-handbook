---
title: "The Compton shift"
---

Why should a wave change its wavelength when an electron scatters it? In the classical picture it cannot. The electric field of the X-ray shakes the electron at the frequency of the wave, so the electron radiates at that same frequency. This picture gives a scattered ray with the wavelength of the primary ray, at every angle. Compton's spectra of 1923 had a second peak at a longer wavelength, @fig:xry-opening. This section shows that one collision of a photon with an electron explains that peak, and the peak that does not move too.

## Two peaks where one was expected

To look for a change of wavelength, Compton needed the spectrum of the rays scattered at one known angle, @fig:xry-compton-setup. The K-alpha rays of a molybdenum target fall on a block of graphite, and a little of their energy leaves the block in all directions. Two slits pick out the rays that leave at one angle $\theta$ from the primary beam, the [[scattering-angle]]. A Bragg spectrometer with a crystal of calcite then measures their wavelengths, as in @sec:xry-bragg [@compton1923].

::: figure fig:xry-compton-setup {fig=q1-05-compton-setup width=1 alt="A plan of an experiment seen from above. On the left, a box labelled X-ray tube, Mo target, sends a beam to the right onto a small block labelled graphite. From the block a second beam leaves downwards to the right at an angle labelled theta from the dotted line that continues the first beam. The second beam passes through two narrow slits and falls on a crystal labelled calcite. From the crystal a reflected beam goes to a box labelled ionization chamber."}
The plan of Compton's experiment, not to scale [@compton1923]. The rays scattered by the graphite through the angle $\theta$ pass two slits and are reflected by the calcite crystal of a Bragg spectrometer. The crystal and the chamber turn to measure the scattered rays at each wavelength.
:::

At each scattering angle the spectrometer found two peaks. One stayed at the wavelength of the primary line, and Compton called it the unmodified ray. The other, the modified ray, had a longer wavelength. The difference grew with the angle, from less than a picometre at $45°$ to about $\qty{4}{pm}$ at $135°$. The next section reads the numbers from his figure. This lengthening of the wavelength in scattering is the **Compton effect**. The shift is small, about 3 percent of the wavelength at $90°$, but Compton could place a peak to about $\qty{0.1}{pm}$ [@compton1923].

## A collision of a photon and an electron

Compton's idea was to treat the X-ray as a stream of photons, each with the energy and the momentum of Chapter 4. A photon of wavelength $\lambda$ has

$$
E = \frac{hc}{\lambda}, \qquad p = \frac{h}{\lambda}
$$ {#eq:xry-photon}

by @eq:pho-momentum. One photon meets one electron. After the collision the photon goes off at the angle $\theta$ with a new wavelength $\lambda'$, and the electron recoils, @fig:xry-compton-collision. The electron carries away energy, so the photon keeps less, and less energy means a longer wavelength.

::: figure fig:xry-compton-collision {fig=q1-05-compton-collision width=1 interactive=compton-collision alt="Two panels side by side. The left panel, labelled before, shows a wavy arrow labelled p coming from the left towards a dot labelled electron at rest. The right panel, labelled after, shows a wavy arrow labelled p prime leaving the same point upwards to the right at an angle theta above the dotted line of the first direction, and a straight arrow labelled p e leaving downwards to the right at an angle phi below the same line."}
A photon of the momentum $\mathbf{p}$ meets an electron at rest (left). After it the photon has the momentum $\mathbf{p}'$ at the angle $\theta$. The electron has $\mathbf{p}_\mathrm{e}$ at the angle $\varphi$ on the other side (right). The arrows are drawn for $\theta = 60°$ and a photon of $\qty{17.4}{keV}$; the lengths of $\mathbf{p}$ and $\mathbf{p}'$ differ by less than 2 percent. In the moving version you set $\theta$ and the energy of the photon, and read $\lambda'$ and $\varphi$.
:::

Two conditions make the calculation simple. The electron is taken as free, so no force of the atom acts on it during the collision. This holds when the energy that it takes is much larger than the energy that binds it. The electron is also taken at rest, which holds when its own momentum in the atom is small next to the momentum that it receives. For the outer electrons of carbon both conditions hold well. A carbon atom loses its first electron at $\qty{11.26}{eV}$ [@kramida2026], and at $90°$ the electron takes about $\qty{580}{eV}$, as the example below shows. The two inner electrons of carbon are another case, which the last part of this section treats.

::: derivation der:xry-compton (The Compton shift from energy and momentum)
Before the collision the photon has the energy $pc$ and the momentum $\mathbf{p}$. The electron has the energy $m_\mathrm{e}c^2$ and no momentum. After it the photon has $p'c$ and $\mathbf{p}'$, and the electron has the energy $E_\mathrm{e}$ and the momentum $\mathbf{p}_\mathrm{e}$.

The energy is conserved:

$$
pc + m_\mathrm{e}c^2 = p'c + E_\mathrm{e}.
$$ {#eq:xry-c-energy}

The momentum is conserved as a vector, $\mathbf{p} = \mathbf{p}' + \mathbf{p}_\mathrm{e}$. So the three momenta form a triangle, @fig:xry-momentum-triangle, with the angle $\theta$ between $\mathbf{p}$ and $\mathbf{p}'$. The law of cosines gives the third side:

$$
p_\mathrm{e}^2 = p^2 + p'^2 - 2pp'\cos\theta.
$$ {#eq:xry-c-momentum}

The electron obeys @eq:fst-energy-momentum, $E_\mathrm{e}^2 = (p_\mathrm{e}c)^2 + (m_\mathrm{e}c^2)^2$. Take $E_\mathrm{e}$ from @eq:xry-c-energy and square it:

$$
E_\mathrm{e}^2 = \bigl((p - p')c + m_\mathrm{e}c^2\bigr)^2 = (p - p')^2c^2 + 2(p - p')m_\mathrm{e}c^3 + (m_\mathrm{e}c^2)^2.
$$

Set this equal to $(p_\mathrm{e}c)^2 + (m_\mathrm{e}c^2)^2$ with @eq:xry-c-momentum. The term $(m_\mathrm{e}c^2)^2$ cancels, and after division by $c^2$,

$$
p^2 - 2pp' + p'^2 + 2(p - p')m_\mathrm{e}c = p^2 + p'^2 - 2pp'\cos\theta.
$$

The squares $p^2$ and $p'^2$ cancel too, and what is left is

$$
(p - p')\,m_\mathrm{e}c = pp'(1 - \cos\theta).
$$

Divide by $pp'm_\mathrm{e}c$. Then $1/p' - 1/p = (1 - \cos\theta)/(m_\mathrm{e}c)$, and with $1/p = \lambda/h$ from @eq:xry-photon,

$$
\lambda' - \lambda = \frac{h}{m_\mathrm{e}c}(1 - \cos\theta).
$$ {#eq:xry-compton}
:::

::: figure fig:xry-momentum-triangle {fig=q1-05-momentum-triangle width=0.8 alt="A triangle of three arrows. A long horizontal arrow labelled p points to the right. From its tail a second arrow labelled p prime points up to the right at an angle theta above it, almost as long as p. A third arrow labelled p e goes from the tip of p prime to the tip of p and closes the triangle. The angle theta is marked between p and p prime at their common tail."}
The conservation of momentum as a triangle, $\mathbf{p} = \mathbf{p}' + \mathbf{p}_\mathrm{e}$, drawn for $\theta = 60°$. The law of cosines in this triangle gives @eq:xry-c-momentum. The side $\mathbf{p}_\mathrm{e}$ is the momentum of the recoil electron.
:::

::: theorem thm:xry-compton (The Compton shift) {lean="none: the algebra of der:xry-compton is a target of the Lean list of Q1 that is not written yet"}
A photon of wavelength $\lambda$ that is scattered by a free electron at rest through the angle $\theta$ leaves with the wavelength $\lambda'$, where
$$
\lambda' - \lambda = \lambda_\mathrm{C}(1 - \cos\theta), \qquad \lambda_\mathrm{C} = \frac{h}{m_\mathrm{e}c} = \qty{2.42631}{pm}.
$$
The result uses the conservation of energy and momentum, $E = pc$ for the photon and @eq:fst-energy-momentum for the electron. It does not hold for an electron that the atom holds firmly during the collision.
:::

## The size of the shift

The constant $\lambda_\mathrm{C} = h/(m_\mathrm{e}c)$ is the **Compton wavelength** of the electron. In the units of Chapter 2 it is $hc/(m_\mathrm{e}c^2) = \qty{1239.842}{keV.pm}/\qty{510.999}{keV} = \qty{2.42631}{pm}$. The shift grows from zero at $\theta = 0$ to $\lambda_\mathrm{C}$ at $90°$ and to $2\lambda_\mathrm{C} = \qty{4.853}{pm}$ when the photon comes straight back, @fig:xry-shift-angle.

::: figure fig:xry-shift-angle {fig=q1-05-shift-angle width=0.8 alt="A plot of the shift of the wavelength in picometres, from 0 to 5, against the scattering angle theta from 0 to 180 degrees. A curve shaped like an S rises from 0 at 0 degrees through 2.43 at 90 degrees to 4.85 at 180 degrees. Three dots on the curve at 45, 90 and 135 degrees are labelled 0.71, 2.43 and 4.14."}
The Compton shift $\lambda_\mathrm{C}(1 - \cos\theta)$ against the scattering angle, by @thm:xry-compton. The dots mark the three angles of Compton's experiment.
:::

The incoming wavelength is not in @eq:xry-compton: every wavelength shifts by the same amount at a given angle. Then why did nobody see the effect in visible light? The shift as a part of the wavelength depends on $\lambda$. For molybdenum K-alpha at $\qty{71.07}{pm}$ it is 3.4 percent at $90°$. For green light at $\qty{500}{nm}$ it is $\qty{2.43}{pm}$ in $\qty{500000}{pm}$, five parts in a million, too small for any spectrometer of the time. The effect needed X-rays.

::: example ex:xry-shift-90 (The shift at $90°$)
Molybdenum K-alpha rays of $\lambda = \qty{71.07}{pm}$ are scattered at $90°$ by a free electron at rest. Find the new wavelength, the energies of the photon before and after, and the energy of the electron.

At $90°$, $\cos\theta = 0$, so $\lambda' = \lambda + \lambda_\mathrm{C} = 71.07 + 2.4263 = \qty{73.496}{pm}$. The photon energies are $E = hc/\lambda = \qty{1239.842}{keV.pm}/\qty{71.07}{pm} = \qty{17.445}{keV}$ and $E' = \qty{1239.842}{keV.pm}/\qty{73.496}{pm} = \qty{16.869}{keV}$. The electron takes the difference, $K = E - E' = \qty{0.576}{keV}$, so 3.3 percent of the energy of the photon.

The electron moves at the angle $\varphi$ below the first direction. Its momentum has the components $p$ along the beam and $-p'$ across it, because the photon leaves at right angles. So $\tan\varphi = p'/p = \lambda/\lambda' = 0.9670$, and $\varphi = \qty{44.04}{°}$.
:::

## The recoil electron

The energy of the electron follows from the shift. Write $\varepsilon = E/(m_\mathrm{e}c^2)$ for the energy of the photon in units of the rest energy of the electron. Because $\lambda_\mathrm{C}/\lambda = E/(m_\mathrm{e}c^2)$, @eq:xry-compton becomes $\lambda'/\lambda = 1 + \varepsilon(1 - \cos\theta)$, and $E' = E\lambda/\lambda'$. The electron takes the rest:

$$
K = E - E' = E\,\frac{\varepsilon(1 - \cos\theta)}{1 + \varepsilon(1 - \cos\theta)}.
$$ {#eq:xry-recoil}

For X-rays $\varepsilon$ is small: $0.034$ for molybdenum K-alpha. Then the electron gets at most 6.4 percent of the energy, at $180°$. For the gamma rays of radioactive nuclei $\varepsilon$ is near 1, and the electron can take most of the energy, @fig:xry-recoil.

::: figure fig:xry-recoil {fig=q1-05-recoil width=0.8 alt="A plot of the fraction of the photon energy that the electron takes, from 0 to 0.8, against the scattering angle from 0 to 180 degrees. A lower curve labelled 17.4 keV rises slowly from 0 to about 0.06 at 180 degrees. An upper curve labelled 662 keV rises from 0 through about 0.56 at 90 degrees to about 0.72 at 180 degrees."}
The fraction $K/E$ of the photon energy that goes to the recoil electron, by @eq:xry-recoil, for molybdenum K-alpha ($\qty{17.4}{keV}$) and for gamma rays of $\qty{662}{keV}$.
:::

::: example ex:xry-recoil-662 (The recoil electron at $180°$)
A photon of $\qty{662}{keV}$ is scattered straight back by a free electron. Find the energy of the scattered photon and of the electron.

Here $\varepsilon = 662/510.999 = 1.2955$ and $1 - \cos 180° = 2$. So $E' = E/(1 + 2\varepsilon) = \qty{662}{keV}/3.5910 = \qty{184.35}{keV}$, and the electron takes $K = 662 - 184.35 = \qty{477.65}{keV}$, 72 percent of the energy.

No angle gives the electron more. In a detector of gamma rays the recoil electrons stop and give up their energy. Their spectrum ends at this largest value, the Compton edge, below the peak of the full energy [@knoll2000].
:::

## The unshifted line

What about the peak that does not move? @eq:xry-compton assumes a free electron. An electron that the atom holds firmly cannot leave with a small recoil. Then the photon scatters from the whole atom, and the mass $m_\mathrm{e}$ in the formula becomes the mass $M$ of the atom. For carbon, $M = \qty{12.000}{u}$, and $h/(Mc) = \qty{1.1e-4}{pm}$. No spectrometer of 1923 could see that shift, so the ray seems unmodified.

Compton gave a rough rule for the electrons that count as firmly held. The unmodified ray appears when the energy given to the electron cannot free it from the atom [@woo1926]. The four outer electrons of carbon are bound by tens of electronvolts at most. The two inner ones are bound by some hundreds: the ion $\mathrm{C}^{4+}$, which has only these two, needs $\qty{392}{eV}$ to lose one [@kramida2026]. A free electron would take $\qty{173}{eV}$ at $45°$, $\qty{576}{eV}$ at $90°$ and $\qty{961}{eV}$ at $135°$. So at small angles the inner electrons scatter with the whole atom, and the unmodified peak is strong.

The data agree with this rule. Compton found the modified ray less intense at small angles and more intense at large angles [@compton1923]. Woo measured the ratio of the two peaks for five scatterers, from paraffin to sulfur. The ratio grew with the angle, and at each angle it was larger for lighter elements. For lithium at $110°$ the unmodified peak almost vanished [@woo1926]. Heavy atoms have more electrons in firmly bound shells, so the unmodified peak grows with the atomic number. The shift of the modified peak does not. Compton and Woo found that peak where the formula puts it for seven light scatterers, from lithium to aluminium [@compton1924].

Part of the unmodified ray has another cause. Graphite is made of small crystals, and some of them reflect the primary rays by Bragg's law. Compton named this part himself, and he noted that it cannot explain the whole unmodified ray [@compton1923].

::: check chk:xry-shift
1. Find the Compton shift at $60°$ and at $180°$.
2. A photon of $\qty{100}{keV}$ is scattered at $90°$ by a free electron. Find the energy of the electron.
3. Why does the shift not depend on the wavelength of the incoming photon, while the shift as a fraction of the wavelength does?
:::
