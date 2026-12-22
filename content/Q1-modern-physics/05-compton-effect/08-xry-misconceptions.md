---
title: Misconceptions
---

Six wrong ideas about X-rays, the Compton effect and pairs come up again and again. Each one below comes with the evidence against it.

::: misconception mis:xry-shift-depends-wavelength (The Compton shift depends on the wavelength of the light)
The shift $\Delta\lambda = \lambda_\mathrm{C}(1 - \cos\theta)$ contains no $\lambda$ (@eq:xry-compton, @sec:xry-compton-shift). Scattered at $90°$ by a free electron at rest, every photon gets $\qty{2.426}{pm}$ longer, from a gamma ray to a radio wave. What depends on the wavelength is the share of it. For the molybdenum line at $\qty{71.07}{pm}$ the shift is 3.4 percent, and the photon gives $\qty{0.576}{keV}$ to the electron (@ex:xry-shift-90). For green light at $\qty{500}{nm}$ the same shift is $5 \times 10^{-6}$ of the wavelength, too small to see in a spectrum. Compton's three angles fit one line through the origin with the slope $\lambda_\mathrm{C}$ (@lab:xry-compton-fit).
:::

::: misconception mis:xry-different-kind (X-rays are a different kind of thing from light)
X-rays are light of short wavelength. They are electromagnetic waves, and they come in photons of energy $hc/\lambda$, as visible light does (@sec:xry-xrays). Laue's crystal diffracted them as a grating diffracts light, and Bragg's law is the grating condition for planes in depth (@sec:xry-bragg). The CD of @lab:xry-cd-grating does for red light what rock salt does for X-rays, at a similar ratio $\lambda/d$. The names X-ray and gamma ray tell where a photon comes from, not what it is.
:::

::: misconception mis:xry-unshifted-error (The unshifted peak is a mistake of the experiment)
The peak at the first wavelength is real physics. A photon that meets an electron held firmly by the atom scatters from the whole atom. Then the mass in @eq:xry-compton is the mass of the atom, and for carbon the shift is only $\qty{1.1e-4}{pm}$ (@sec:xry-compton-shift). The peak behaves as this picture says, and not as a fault of the apparatus would. Woo found that it grows against the shifted peak as the atomic number rises, and shrinks at larger angles [@woo1926]. A scatter from the walls or a fault of the spectrometer would show no such pattern.
:::

::: misconception mis:xry-bragg-normal (The Bragg angle is the angle from the normal)
In Bragg's law $2d\sin\theta = n\lambda$ the angle $\theta$ is the glancing angle between the beam and the planes, and the beam turns through $2\theta$ (@fig:xry-bragg-angle, @sec:xry-bragg). In optics the angles of reflection are counted from the normal, and so is the grating angle of the CD (@lab:xry-cd-grating). The two habits clash. The first order of the molybdenum line on rock salt is at $\qty{7.241}{°}$ from the planes. Put $\qty{7.241}{°}$ from the normal into Bragg's law, and the glancing angle is $\qty{82.76}{°}$. This gives $d = \qty{35.8}{pm}$, about eight times too small.
:::

::: misconception mis:xry-pair-empty-space (A photon can make a pair in empty space)
A single photon never turns into an electron and a positron by itself, whatever its energy. The photon has $E = pc$, but a pair with the momentum $p$ has an energy of at least $\sqrt{(pc)^2 + (2m_\mathrm{e}c^2)^2}$, which is more. So energy and momentum cannot both be conserved (@sec:xry-pair-production). A nucleus nearby takes the spare momentum, and then $\qty{1.022}{MeV}$ is enough (@eq:xry-pair-threshold). For the same reason a pair at rest cannot annihilate into one photon. It gives two photons of $\qty{511}{keV}$ that leave back to back.
:::

::: misconception mis:xry-heavier-larger (A heavier scatterer gives a larger shift)
The shifted peak moves by the same amount for every scatterer. Compton and Woo scattered the molybdenum line from seven light scatterers, from lithium to aluminium. For each one they found the shifted peak where @eq:xry-compton puts it [@compton1924]. The shift depends only on the angle and on the mass of the electron, and every atom has the same electrons (@sec:xry-compton-shift). What changes with the scatterer is the height of the two peaks. A heavier atom holds more of its electrons firmly, so its unshifted peak is stronger [@woo1926].
:::
