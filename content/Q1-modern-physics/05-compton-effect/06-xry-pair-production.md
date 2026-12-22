---
title: "Pair production and annihilation"
---

Can light turn into matter? A photon of $\qty{1.022}{MeV}$ carries the rest energy of two electrons, so energy does not forbid it. But charge must be conserved too, so the photon can only make an electron together with a particle of the opposite charge. This section tells how that particle was found in 1932 and why the photon needs a nucleus nearby. Then it turns to the reverse process, which hospitals use today.

## Anderson's positron

The particle turned up in pictures of cosmic rays, where nobody was looking for it. The magnet of a cloud chamber bends positive and negative tracks in opposite senses. That tells the sign only if you know which way the particle moved.

::: experiment xp:xry-anderson1932 (The positive electron, 1932)
Carl Anderson at the California Institute of Technology photographed cosmic rays in a vertical cloud chamber. Its magnetic field was 15,000 gauss, $\qty{1.5}{T}$ [@anderson1933]. A lead plate $\qty{6}{mm}$ thick crossed the chamber. On 2 August 1932 a track crossed the plate, @fig:xry-anderson. Below the plate the product of the field and the radius of the track was $\qty{0.21}{T.m}$, and above it $\qty{0.075}{T.m}$. For a particle of the mass of the electron, Anderson gave these as $\qty{63}{MeV}$ and $\qty{23}{MeV}$. A particle loses energy in lead, so it crossed the plate upwards. The bend in the known field then fixes the sign of its charge: positive. A proton with the curvature above the plate would stop in about $\qty{5}{mm}$ of air, but the track runs on for more than $\qty{5}{cm}$. In 1300 photographs Anderson found 15 positive particles that crossed the plate, and none of them could be a proton. He put the charge below twice $e$ and the mass below 20 electron masses, and called the particle the **positron**. His first short report had appeared in 1932 [@anderson1932].
:::

::: figure fig:xry-anderson {fig=q1-05-anderson width=0.8 alt="A circle that stands for the chamber, with a thick horizontal bar across its middle labelled lead plate. A curved track comes up from the bottom, bends gently to the left and crosses the bar. Above the bar the track bends more sharply to the left and ends in an arrow. The part below the bar is labelled 63 MeV and the part above it 23 MeV. A small circle with a cross in the upper right is labelled B."}
A scheme of Anderson's photograph of 1932, not a copy [@anderson1933]. The radii of the two parts are drawn in the ratio of Anderson's values of $Br$, 14 cm and 5 cm at $\qty{1.5}{T}$. The field points into the page, and the track bends to the left, as a positive charge does when it moves up.
:::

The radius $r$ of the track gives the momentum, $p = |q|Br$, and so the energy by @eq:fst-energy-momentum. The plate fixes which way the particle went. Without it, a positive particle moving up and a negative particle moving down leave the same curved track.

::: example ex:xry-anderson-proton (Could the track be a proton?)
Above the plate Anderson's track has $Br = \qty{0.075}{T.m}$. Find the kinetic energy that a proton with this track would have, and the energy of an electron or a positron.

For a charge $e$, $pc = ecBr$, and $pc$ in MeV is $299.79$ times $Br$ in tesla metres, so $pc = \qty{22.48}{MeV}$. For a proton, with $m_\mathrm{p}c^2 = \qty{938.27}{MeV}$, @eq:fst-energy-momentum gives the kinetic energy
$$
K = \sqrt{(pc)^2 + (m_\mathrm{p}c^2)^2} - m_\mathrm{p}c^2 = \qty{0.269}{MeV}.
$$
This is Anderson's figure of about $\qty{0.3}{MeV}$, and such a slow proton stops within millimetres of air. For a particle of the mass of the electron, $pc$ is 44 times $m_\mathrm{e}c^2$, so its energy is close to $pc = \qty{22.5}{MeV}$. Anderson rounded this to $\qty{23}{MeV}$. Below the plate, $Br = \qty{0.21}{T.m}$ gives $pc = \qty{62.96}{MeV}$, and the radius $r = Br/B$ is $\qty{14.0}{cm}$; above it the radius is $\qty{5.0}{cm}$.
:::

## Light into matter

The change of a photon into an electron and a positron is **pair production**. A gamma ray leaves no track in a cloud chamber, so the pair appears as two tracks that start from one point and bend apart.

A photon cannot do this by itself in empty space. Its energy and momentum obey $E = pc$, and the pair must carry the same momentum $p$. By @eq:fst-energy-momentum, two bodies of the total mass $2m_\mathrm{e}$ and the momentum $p$ have at least the energy $\sqrt{(pc)^2 + (2m_\mathrm{e}c^2)^2}$, more than $pc$. So energy and momentum cannot both be conserved. A nucleus near the path takes up the difference of momentum, @fig:xry-pair.

::: figure fig:xry-pair {fig=q1-05-pair width=0.8 alt="A wavy arrow labelled photon comes from the left to a dot labelled nucleus. From the dot two curved tracks go to the right. The upper track, labelled e plus, bends upwards, and the lower track, labelled e minus, bends downwards. A small circle with a cross in the upper right is labelled B."}
Pair production near a nucleus. The photon leaves no track; the electron and the positron bend in opposite senses in the field $B$, which points into the page.
:::

::: derivation der:xry-pair-threshold (The least energy for a pair near a nucleus)
A photon of energy $E_\gamma$ meets a nucleus of mass $M$ at rest. At the least energy that makes a pair, the electron, the positron and the nucleus move off together. Any motion of one relative to the others costs more energy. Then the three move as one body of mass $2m_\mathrm{e} + M$ with the momentum $E_\gamma/c$ of the photon. The energy is conserved, and @eq:fst-energy-momentum gives the energy of this body:
$$
E_\gamma + Mc^2 = \sqrt{E_\gamma^2 + (2m_\mathrm{e} + M)^2c^4}.
$$
Square both sides. The term $E_\gamma^2$ cancels, and $2E_\gamma Mc^2 + M^2c^4 = (4m_\mathrm{e}^2 + 4m_\mathrm{e}M + M^2)c^4$. So
$$
E_\gamma = 2m_\mathrm{e}c^2\left(1 + \frac{m_\mathrm{e}}{M}\right).
$$ {#eq:xry-pair-threshold}
:::

The factor $m_\mathrm{e}/M$ is the share of the energy that the nucleus takes as it recoils. For a heavy nucleus it is tiny, and the threshold is $2m_\mathrm{e}c^2 = \qty{1.022}{MeV}$ to four figures. Near a free electron, $M = m_\mathrm{e}$, and the threshold doubles to $4m_\mathrm{e}c^2 = \qty{2.044}{MeV}$.

::: example ex:xry-pair-lead (The threshold near a lead nucleus)
Find the least energy of a photon that makes a pair near a nucleus of lead 208 at rest, with $Mc^2 = \qty{1.937e5}{MeV}$ and $m_\mathrm{e}c^2 = \qty{0.51099895}{MeV}$.

Here $m_\mathrm{e}/M = 0.51099895/193700 = 2.638 \times 10^{-6}$. Then @eq:xry-pair-threshold gives $E_\gamma = \qty{1.0219979}{MeV} \times (1 + 2.638 \times 10^{-6}) = \qty{1.0220006}{MeV}$. The recoil of the nucleus costs only $\qty{2.70}{eV}$.
:::

## Matter into light

The reverse process is **annihilation**: an electron and a positron disappear, and photons take their energy. A positron in matter slows down and then meets an electron. If both are nearly at rest, the total momentum is zero. One photon cannot carry zero momentum and the energy $2m_\mathrm{e}c^2$, because its energy is $pc$. So the least number is two photons, and they leave back to back with equal momenta.

Each of the two photons has the energy $m_\mathrm{e}c^2 = \qty{511}{keV}$. Its wavelength is $hc/(m_\mathrm{e}c^2) = h/(m_\mathrm{e}c)$, the Compton wavelength $\qty{2.426}{pm}$ of @sec:xry-compton-shift. So $\lambda_\mathrm{C}$ is the wavelength of a photon whose energy equals the rest energy of the electron.

## Pairs in a hospital

A scanner for positron emission tomography, PET, uses this back-to-back pair. A patient receives a sugar marked with fluorine 18, a nucleus that emits positrons. Each positron annihilates close to where it was made. A ring of detectors records the two photons of $\qty{511}{keV}$ that arrive at the same time, @fig:xry-pet. The point of annihilation lies on the line between the two detectors, the line of response. Many such lines cross where the sugar collects.

::: figure fig:xry-pet {fig=q1-05-pet width=0.8 alt="A ring of small rectangles labelled detectors around an oval labelled body. Inside the oval, a dot a little to the left of the centre sends two wavy arrows in opposite directions to two rectangles of the ring, each arrow labelled 511 keV. A dashed line joins the two rectangles through the dot. A small mark at the middle of the dashed line is labelled middle, and the distance from it to the dot is labelled delta x."}
A PET scanner seen along the axis of the ring. The two photons of an annihilation reach opposite detectors; the dashed line between them is the line of response. The difference of their arrival times places the point at the distance $\Delta x$ from the middle of the line.
:::

A modern scanner also times the two photons. If the point is $\Delta x$ from the middle of the line, one photon travels $2\Delta x$ further than the other, so it arrives later by $\Delta t = 2\Delta x/c$. Then
$$
\Delta x = \frac{c\,\Delta t}{2}.
$$ {#eq:xry-pet}
With a timing error of $\qty{0.4}{ns}$, the point is fixed to $\qty{6.0}{cm}$ along the line. This does not give a sharp image by itself, but it tells the computer which part of each line to trust.

::: check chk:xry-pair
1. Why can a photon of $\qty{1.5}{MeV}$ not make a pair in empty space?
2. A photon of $\qty{5}{MeV}$ makes a pair near a lead nucleus. Neglect the recoil of the nucleus. What is the sum of the kinetic energies of the electron and the positron?
3. In a PET scanner one photon arrives $\qty{0.2}{ns}$ before the other. How far from the middle of the line is the point of annihilation?
:::
