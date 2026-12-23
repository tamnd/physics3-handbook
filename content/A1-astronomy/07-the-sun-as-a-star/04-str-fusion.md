---
title: Fusion in the core
---

Eddington's idea needs two protons to touch, and protons push each other away. So how does fusion happen at all, and why is it slow enough to last for billions of years? This section follows the reactions in the core, weighs what goes in against what comes out, and finds how long the fuel lasts.

## A wall of charge

Two protons repel each other by the Coulomb force. To fuse, they must come within about $\qty{2}{fm}$ of each other, where the strong nuclear force takes over. At that distance the energy of the repulsion is
$$ U = \frac{\alpha \hbar c}{r} , $$ {#eq:str-coulomb-barrier}
since $e^2/(4\pi\varepsilon_0) = \alpha \hbar c$. With $r = \qty{2e-15}{m}$ this is $U = \qty{1.15e-13}{J}$, or $\qty{0.72}{MeV}$. The protons of the core have far less. At the central temperature of $\qty{1.56e7}{K}$, which @sec:str-interior finds, a typical energy is $k_\mathrm{B} T = \const{k_B} \times \qty{1.56e7}{K} = \qty{2.15e-16}{J}$, or $\qty{1.34}{keV}$, so the wall is about 530 times higher.

A few protons are much faster than the typical one, but not nearly enough. In a gas the share of particles with an energy above $U$ falls roughly as $e^{-U/k_\mathrm{B}T}$, and for $U/k_\mathrm{B}T = 530$ this is about $10^{-230}$. The Sun holds about $10^{57}$ protons, so by this count not one of them would ever climb the wall.

Quantum physics opens a way through. In 1928 George Gamow showed that a particle can pass through a barrier that it has too little energy to climb [@gamow1928]. This tunnelling explained the alpha decay of heavy nuclei. Its chance falls steeply as the barrier gets higher and wider, but it is not zero. In 1929 Robert Atkinson and Fritz Houtermans applied it to protons in the stars [@atkinson1929]. Most fusions come from protons with an energy near $\qty{6}{keV}$, between the many slow ones that seldom tunnel and the few fast ones [@carroll2007]. Even so, a fusion is rare, and the Sun burns slowly.

## The proton-proton chain

In 1938 Hans Bethe and Charles Critchfield worked out the first step [@bethe1938], and Bethe followed the rest of the chain in 1939 [@bethe1939]. In the Sun most helium is made by three reactions, the **proton-proton chain**, @fig:str-pp-chain:
$$ \begin{aligned} {}^{1}\mathrm{H} + {}^{1}\mathrm{H} &\to {}^{2}\mathrm{H} + \mathrm{e}^+ + \nu_\mathrm{e} , \\ {}^{2}\mathrm{H} + {}^{1}\mathrm{H} &\to {}^{3}\mathrm{He} + \gamma , \\ {}^{3}\mathrm{He} + {}^{3}\mathrm{He} &\to {}^{4}\mathrm{He} + {}^{1}\mathrm{H} + {}^{1}\mathrm{H} . \end{aligned} $$
The first two steps happen twice for each third step. In all, four protons become one nucleus of helium, two positrons $\mathrm{e}^+$, two neutrinos $\nu_\mathrm{e}$ and gamma rays.

::: figure fig:str-pp-chain {fig=a1-07-pp-chain width=1 interactive=str-pp-chain}
The proton-proton chain. Red circles are protons and grey circles are neutrons. Two protons join into a deuteron, and one of them turns into a neutron, giving out a positron and a neutrino. A third proton makes helium-3. Two nuclei of helium-3 make one of helium-4 and give back two protons. The first two steps happen twice for each helium nucleus.
:::

The first step is the bottleneck. While the two protons touch, one of them must turn into a neutron, and only the weak force can do that. So it almost never happens in the short time of a touch. On average a proton in the core of the Sun waits billions of years for it [@carroll2007]. The deuteron that it makes captures a proton within seconds, and the rest of the chain follows. This slow first step is why the Sun shines steadily for billions of years and does not explode.

The chain has two side branches. Helium-3 can also join a helium-4 nucleus and make beryllium-7. Beryllium-7 then captures an electron or, rarely, a proton, and both ways end in two nuclei of helium-4. These branches make few nuclei in the Sun, but their neutrinos have more energy. @sec:str-interior uses them to look into the core.

## Four protons and a helium nucleus

Where does the energy come from? The helium nucleus is lighter than the four protons that made it. With the masses of CODATA in atomic mass units, $m_\mathrm{p} = \qty{1.0072765}{u}$ and $m_\alpha = \qty{4.0015062}{u}$ for the nucleus of helium-4 [@mohr2025]. The mass lost is $\Delta m = 4 m_\mathrm{p} - m_\alpha = \qty{0.027600}{u}$, and as a fraction of the mass
$$ \frac{\Delta m}{4 m_\mathrm{p}} = \frac{4 m_\mathrm{p} - m_\alpha}{4 m_\mathrm{p}} = 0.00685 . $$ {#eq:str-mass-defect}
So 0.7 percent of the mass of the protons turns into energy, @fig:str-mass-bar. One atomic mass unit is worth $\qty{931.494}{MeV}$, so $\Delta m\, c^2 = \qty{25.71}{MeV}$.

::: figure fig:str-mass-bar {fig=a1-07-mass-bar width=0.8}
The mass of four protons against the mass of one helium-4 nucleus, in atomic mass units [@mohr2025]. The helium nucleus is lighter by $\qty{0.0276}{u}$, 0.7 percent of the mass. On bars of this length the difference is too small to see. The right side shows only the ends of the bars, from $\qty{3.98}{u}$ to $\qty{4.04}{u}$, drawn about ninety times larger.
:::

The two positrons add a little more. Each one soon meets an electron of the gas, and the pair turns into gamma rays. Count the two electrons with the protons, and the whole energy is the mass of four hydrogen atoms minus that of one helium atom. That is $\qty{26.73}{MeV}$ for each helium nucleus, 0.71 percent of the mass, the number of @sec:str-energy-source. The neutrinos leave the Sun at once and carry about 2 percent of it with them, while the rest heats the core.

::: example ex:str-mass-loss (The mass that the Sun loses)
The Sun sends out $L_\odot = \qty{3.828e26}{W}$. How much mass does it turn into energy each second, and how much hydrogen does it burn? Take 0.71 percent of the mass of hydrogen as the energy.

By $E = mc^2$ the mass lost each second is
$$ \frac{L_\odot}{c^2} = \frac{\qty{3.828e26}{W}}{(\const{c})^2} = \qty{4.26e9}{kg/s} , $$
over four million tonnes each second. This is 0.71 percent of the hydrogen that burns, so the Sun burns $\qty{4.26e9}{kg/s} / 0.0071 = \qty{6.0e11}{kg/s}$, some 600 million tonnes of hydrogen each second. In $\qty{4.57e9}{yr}$, or $\qty{1.44e17}{s}$, it has lost $\qty{6.1e26}{kg}$, only 0.03 percent of its mass.
:::

At this rate the Sun has burned $\qty{6.0e11}{kg/s} \times \qty{1.44e17}{s} = \qty{8.6e28}{kg}$ of hydrogen in its life, 4.3 percent of its mass. This is the 4.4 percent of @sec:str-energy-source, as it should be.

## How long the Sun will last

The Sun cannot burn all its hydrogen. Fusion needs the heat and the density of the core, and the gas of the outer layers never comes down to it. Models of the Sun say that its present stage ends when about a tenth of its mass has turned into helium [@carroll2007]. The time that a star spends burning hydrogen in its core is its **main-sequence lifetime**, and Chapter 8 shows where the name comes from.

::: example ex:str-lifetime (The lifetime of the Sun)
Suppose that the Sun turns a tenth of its mass into helium, with 0.71 percent of that mass going into energy. How long does it last at today's power?

The energy is $E = 0.1 \times 0.0071 \times M_\odot c^2 = 0.1 \times 0.0071 \times \qty{1.988e30}{kg} \times (\const{c})^2 = \qty{1.27e44}{J}$. At the rate $L_\odot$ it lasts
$$ t = \frac{E}{L_\odot} = \frac{\qty{1.27e44}{J}}{\qty{3.828e26}{W}} = \qty{3.3e17}{s} , $$
or $\qty{1.05e10}{yr}$. The Sun is $\qty{4.57e9}{yr}$ old, so it is a little less than halfway through.
:::

Ten billion years is far longer than coal or gravity can give, and this time fits the age of the rocks. Other stars follow the same rule: the lifetime goes as the fuel over the power, $M/L$. A star of 10 solar masses that is 5000 times as luminous as the Sun lasts $10/5000$ of ten billion years, about 20 million years. A small star of 0.2 solar masses shines with 0.005 times the luminosity of the Sun, so it lasts hundreds of billions of years. That is far longer than the age of the Universe.

## The CNO cycle

Bethe found a second way to make helium in 1939 [@bethe1939]. In the **CNO cycle**, a nucleus of carbon-12 captures four protons one by one, with two beta decays between them. At the end it gives out a helium-4 nucleus and becomes carbon-12 again, @fig:str-cno. Carbon, nitrogen and oxygen take part, but none of them is used up. The net reaction and the energy are the same as for the proton-proton chain, four protons into one helium nucleus.

::: figure fig:str-cno {fig=a1-07-cno width=0.8}
The CNO cycle. A carbon-12 nucleus captures a proton and becomes nitrogen-13, which decays to carbon-13. Two more captures give nitrogen-14 and oxygen-15, which decays to nitrogen-15. The last proton gives carbon-12 and a helium-4 nucleus. The capture by nitrogen-14 is the slowest step. Carbon is shaded red, nitrogen and oxygen grey.
:::

Why does the Sun use the chain and not the cycle? In the cycle the protons must tunnel into a nucleus of charge 6 or 7, through a wall six or seven times higher. So the CNO cycle needs a hotter core, and it depends on the temperature far more strongly. Near the temperature of the solar core the proton-proton chain grows as about $T^4$, but the CNO cycle grows as about $T^{20}$ [@carroll2007]. In the Sun the CNO cycle gives only about 1 percent of the power, and the Borexino experiment saw its neutrinos in 2020 [@borexino2020]. In stars of more than about 1.3 solar masses the core is hotter, and the CNO cycle gives most of the power.

::: check chk:str-fusion
1. Why does the Coulomb barrier between a proton and a carbon nucleus stand six times higher than between two protons, at the same distance?
2. Which step of the proton-proton chain sets its pace, and which force acts in it?
3. How many protons go into one helium nucleus, and how many neutrinos come out?
4. Four protons have the mass $\qty{4.0291}{u}$. What fraction of it turns into energy when they become a helium nucleus of $\qty{4.0015}{u}$?
5. A star has twice the mass of the Sun and is 16 times as luminous. How long does it stay on the main sequence?
:::
