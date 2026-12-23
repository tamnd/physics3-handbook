---
title: Alpha, beta and gamma
---

A smoke alarm on the ceiling holds a speck of americium, and a sheet of paper would stop all its rays. The rays of other sources go through a hand, or through a brick. Chapter 1 told how uranium, radium and polonium were found, and how Rutherford sorted their rays into kinds (@sec:cri-new-rays). This section asks what the three kinds are. We sort them by how far they go and by how a magnet bends them. Then we write each decay as an equation that counts charges and nucleons.

## How far they go

The rays of a source are told apart first by what stops them, @fig:dcy-ranges. **Alpha rays** of a few MeV stop in about $\qty{4}{cm}$ of air. A sheet of paper stops them, and so does the dead outer layer of the skin. **Beta rays** of about $\qty{1}{MeV}$ go through paper and through air for a few metres, and a few millimetres of aluminium stop them. **Gamma rays** have no range at all. A layer of matter takes away the same share of them, whatever the layers before it have done.

So gamma rays fall off as an exponential. Each thin layer $\mathrm{d}x$ removes the share $\mu\,\mathrm{d}x$ of the rays that reach it, so $\mathrm{d}I/\mathrm{d}x = -\mu I$ and

$$
I(x) = I_0 e^{-\mu x}.
$$ {#eq:dcy-attenuation}

The **attenuation coefficient** $\mu$ depends on the material and on the energy of the rays. For the gamma rays of cobalt-60, near $\qty{1.25}{MeV}$, NIST gives $\mu/\rho = \qty{0.05876}{cm^2/g}$ for lead [@hubbell2004]. With $\rho = \qty{11.35}{g/cm^3}$, $\mu = \qty{0.6669}{cm^{-1}}$. A layer of $\ln 2/\mu = \qty{1.04}{cm}$ of lead then halves the rays. The same law with time in place of thickness is the subject of Section 2.

::: figure fig:dcy-ranges {fig=q1-07-ranges width=1 alt="A scheme with a small source on the left and three horizontal arrows going right, labelled alpha, beta and gamma from top to bottom. Three vertical slabs stand side by side: a thin sheet labelled paper, a thicker plate labelled aluminium, a few mm, and a thick block labelled lead, a few cm. The alpha arrow ends at the paper. The beta arrow passes the paper and ends in the aluminium. The gamma arrow passes the paper and the aluminium and enters the lead, where it becomes thinner and fainter, and a weaker arrow leaves the lead on the right."}
What stops the three kinds of rays, a scheme not to scale. A sheet of paper stops alpha rays of a few MeV, and a few millimetres of aluminium stop beta rays of about $\qty{1}{MeV}$. Lead weakens gamma rays by the same factor in each centimetre and never stops them all.
:::

::: example ex:dcy-lead-shield (A lead shield for cobalt-60)
How thick must a lead wall be to let through 1 percent of the gamma rays of cobalt-60? Take $\mu = \qty{0.6669}{cm^{-1}}$.

By @eq:dcy-attenuation, $I/I_0 = 0.01$ when $\mu x = \ln 100 = 4.605$, so $x = 4.605/(\qty{0.6669}{cm^{-1}}) = \qty{6.91}{cm}$. Each further $\qty{6.91}{cm}$ cuts the rays by another factor of 100. The law holds for a narrow beam, where a ray that is scattered leaves the beam. Behind a thick wall a broad beam gets some scattered rays back, so a real wall is made a little thicker.
:::

## How a magnet bends them

A magnetic field tells the charge and the momentum of a ray. A charge $q$ with the momentum $p$ at right angles to a field $B$ moves on a circle of radius $r = p/(|q|B)$, @eq:mag-radius. Beta rays bend strongly, in the same sense as cathode rays, and Chapter 1 noted that they have the same ratio of charge to mass. They are fast electrons. Gamma rays do not bend at all, so they carry no charge. Alpha rays bend only in strong fields, the other way. In 1903 Rutherford bent them with strong magnetic and electric fields [@rutherford1903]. He found a positive charge, and a ratio of charge to mass near that of a hydrogen ion. This ratio is thousands of times smaller than that of the electron. So the alpha rays are charged atoms, not electrons.

::: example ex:dcy-two-radii (An alpha and a beta in the same field)
An alpha particle of $\qty{5.0}{MeV}$ and an electron of $\qty{1.0}{MeV}$ cross a field of $\qty{0.10}{T}$ at right angles. Find the radius of each path. Take $m_\alpha c^2 = \qty{3727.38}{MeV}$ and $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$.

By @eq:fst-pc-from-k, $pc = \sqrt{K^2 + 2Kmc^2}$. For the alpha particle $pc = \sqrt{25 + 2 \times 5.0 \times 3727.38}\ \mathrm{MeV} = \qty{193.1}{MeV}$. With $q = 2e$, the radius is $r = pc/(2ecB) = \qty{193.1e6}{V}/(2 \times \qty{2.998e8}{m/s} \times \qty{0.10}{T}) = \qty{3.22}{m}$. For the electron $pc = \sqrt{1 + 2 \times 0.511}\ \mathrm{MeV} = \qty{1.422}{MeV}$, and with $q = e$ the radius is $\qty{4.74}{cm}$. The electron bends on a circle 68 times smaller. The alpha particle has five times the energy, but 136 times the momentum.
:::

@fig:dcy-bending draws both paths to scale. Over $\qty{20}{cm}$ the alpha path leaves its straight line by only $\qty{6}{mm}$. The sketch @fig:cri-three-rays of Chapter 1 bends it far more, to show the sense of the bend.

::: figure fig:dcy-bending {fig=q1-07-bending width=1 alt="A plot to scale of a rectangular region of 20 cm by 12 cm with crosses that mark a field into the page. Three paths start at a dot on the left edge, 2 cm below the top, and go right. The gamma path is a straight horizontal line to the right edge. The alpha path is almost straight and ends at the right edge about 6 mm above the gamma line. The beta path curves down strongly on a half circle of radius 4.74 cm and comes back to the left edge below the dot. A scale bar is labelled 5 cm."}
An alpha particle of $\qty{5.0}{MeV}$, an electron of $\qty{1.0}{MeV}$ and a gamma ray in a field of $\qty{0.10}{T}$ into the page, drawn to scale. The radii are $\qty{3.22}{m}$ and $\qty{4.74}{cm}$, by @ex:dcy-two-radii.
:::

## The alpha particle is helium

A charge of $2e$ with the mass of a helium atom fits Rutherford's ratio. So does a charge $e$ with the mass of a hydrogen molecule. In 1908 Rutherford and Geiger counted the alpha particles of radium one by one and measured the charge that they carried in all [@rutherford1908]. Each one carried $2e$, so it had the mass of about four hydrogen atoms. The test of 1909 was direct: collect the alpha particles in an empty space and look at the light of the gas they leave there.

::: experiment xp:dcy-royds (Rutherford and Royds catch the alpha particles, 1909)
Rutherford and Thomas Royds took the emanation of about $\qty{140}{mg}$ of radium, the gas now called radon [@rutherford1909]. They put it into a fine glass tube A about $\qty{1.5}{cm}$ long. Its wall was less than $\qty{0.01}{mm}$ thick, as thick as about $\qty{2}{cm}$ of air in stopping power. The alpha particles of the emanation and of its products, with ranges of 4.3, 4.8 and $\qty{7}{cm}$ in air, went through the wall. The helium already in the gas could not. A wider tube T, $\qty{7.5}{cm}$ long and $\qty{1.5}{cm}$ wide, closed A from outside and was pumped empty. After some days a column of mercury pushed the gas of T up into a fine spectrum tube V, and a discharge made it glow. After 24 hours no helium line was seen. After 2 days the yellow line of helium was faint, and after 4 days the yellow and green lines were bright. After 6 days all the strong lines of helium were seen. In a control run they put helium into A, about ten times the volume of the emanation. After 8 days T showed no trace of helium.
:::

::: figure fig:dcy-royds-tube {fig=q1-07-royds-tube width=0.4 alt="A scheme in a vertical cut. A thin vertical glass tube labelled A sits inside a wider glass tube labelled T. A narrow tube from the top of A goes up to a tap. The bottom of T opens into a tube full of mercury, labelled H, that can rise. At the top of T a fine capillary tube labelled V carries two electrodes. Short arrows from A point outward through its wall into T."}
The apparatus of Rutherford and Royds (1909), a scheme after their description [@rutherford1909]. The emanation fills the thin tube A. Its alpha particles cross the wall of A and stop in the empty tube T. The mercury H then pushes the gas of T into the spectrum tube V.
:::

The control run rules out a leak through the glass. So the helium in T came in through the wall as alpha particles, which picked up two electrons each once they stopped. The alpha particle is the nucleus of helium, ${}^{4}_{2}\mathrm{He}$, with a charge of $2e$ and a mass of $\qty{4.0015}{u}$.

## Decay equations

A nucleus that sends out a ray becomes another nucleus. This is **radioactivity**: the change of a nucleus, without any cause from outside, with the emission of a particle or a photon. Write a nucleus as ${}^{A}_{Z}\mathrm{X}$, with the charge number $Z$ below and the mass number $A$ above (@sec:rth-protons-neutrons). In every decay the sum of the charges and the number of nucleons stay the same, on both sides of the arrow. The masses do not: the products weigh less, and the difference is the energy of the decay, the subject of Section 5.

In **alpha decay** the nucleus sends out a helium nucleus, so $Z$ falls by 2 and $A$ by 4:

$$
{}^{226}_{88}\mathrm{Ra} \rightarrow {}^{222}_{86}\mathrm{Rn} + {}^{4}_{2}\mathrm{He}.
$$ {#eq:dcy-radium-alpha}

In **beta decay** a neutron of the nucleus turns into a proton, and an electron leaves. Then $Z$ grows by 1 and $A$ stays the same. A neutral particle of almost no mass, the antineutrino $\bar{\nu}$, leaves with the electron; Section 5 tells why physicists needed it:

$$
{}^{14}_{6}\mathrm{C} \rightarrow {}^{14}_{7}\mathrm{N} + \mathrm{e}^- + \bar{\nu}.
$$ {#eq:dcy-carbon-beta}

Some nuclei turn a proton into a neutron and send out a positron, the antiparticle of the electron (@sec:xry-pair-production), with a neutrino. In this decay $Z$ falls by 1. A nucleus left in an excited state then falls to its ground state and sends out a photon. This is **gamma decay**, and $Z$ and $A$ do not change. Cobalt-60 shows both steps. It beta decays to nickel-60 in an excited state, written with a star. The nickel then sends out two gamma rays, of $\qty{1.17}{MeV}$ and $\qty{1.33}{MeV}$:

$$
{}^{60}_{27}\mathrm{Co} \rightarrow {}^{60}_{28}\mathrm{Ni}^{*} + \mathrm{e}^- + \bar{\nu}, \qquad {}^{60}_{28}\mathrm{Ni}^{*} \rightarrow {}^{60}_{28}\mathrm{Ni} + \gamma.
$$ {#eq:dcy-cobalt}

On a chart of the nuclides, with the neutron number $N = A - Z$ across and $Z$ up, each kind of decay is a fixed step, @fig:dcy-decay-moves. Uranium-238 makes an alpha step and then two beta steps, and it arrives at uranium-234: the same element, four nucleons lighter. Soddy and Fajans saw this pattern of steps in 1913, before anyone knew what was inside a nucleus.

::: figure fig:dcy-decay-moves {fig=q1-07-decay-moves width=0.8 alt="A grid with the neutron number N across, from 140 to 146, and the charge number Z up, from 89 to 93. Four squares are filled and labelled U 238 at N 146 and Z 92, Th 234 at N 144 and Z 90, Pa 234 at N 143 and Z 91, and U 234 at N 142 and Z 92. An arrow labelled alpha goes from U 238 two squares left and two down to Th 234. An arrow labelled beta minus goes one square left and one up to Pa 234, and another goes one left and one up to U 234. A small legend at the right shows the alpha step as minus 2 in N and in Z, and the beta minus step as minus 1 in N and plus 1 in Z."}
The first three decays of uranium-238 on a chart of the nuclides. An alpha decay moves a nucleus two squares down and two to the left. A beta decay moves it one square up and one to the left. After three steps the nucleus is uranium again, uranium-234.
:::

::: check chk:dcy-three-rays
1. A source behind a sheet of paper still sends rays through it, and a magnet does not bend them. Which kinds of rays can they be?
2. How many centimetres of lead halve the gamma rays of cobalt-60, and how many cut them to one eighth?
3. Polonium-210 decays by alpha decay, and lead-210 by beta decay. Write both decays as equations.
:::
