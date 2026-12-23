---
title: White dwarfs
---

At the end of @sec:die-giants a red giant has thrown off its outer layers, and a small hot core is left. @fig:die-ring shows what that looks like from outside. A ring of glowing gas surrounds a faint blue star, the core of the old giant. In a few tens of thousands of years the ring will fade, and only the star will be left. What is this star, and what holds it up when its fusion has stopped?

::: figure fig:die-ring {fig=a1-09-ring width=0.8}
The Ring Nebula (M57) in the infrared, by the NIRCam camera of the James Webb Space Telescope [@esawebb2023ring]. The small circle at the centre marks the white dwarf, the bare core of the star that made the nebula. The bright ring is gas that the star threw off; ultraviolet light from the hot dwarf makes it glow. The ring is 88 by 60 arcseconds [@odell2013a]. The Gaia parallax of the central star, 1.27 thousandths of an arcsecond [@vallenari2023], puts it 790 parsecs away, so the ring is 1.1 by 0.75 light-years. Image: ESA/Webb, NASA, CSA, M. Barlow, N. Cox, R. Wesson (CC BY 4.0), drawn here as a negative of a small grey copy, so that the brightest gas is darkest.
:::

## A shell of gas

Near the end of its life on the asymptotic giant branch, a star like the Sun loses its outer layers in a slow wind. In the Ring Nebula this gas still moves outward at only about $\qty{19}{km/s}$ [@odell2013a]. The core that is left is hot, more than $\qty{100000}{K}$ at first, and small. Its ultraviolet light strips the electrons from the atoms of the gas around it. When the electrons are caught again, the atoms send out the bright lines of @sec:spc-lines, and the shell glows. Such a glowing shell is a **planetary nebula**. William Herschel gave them the name in the 1780s because they looked like the round disks of planets in his telescope [@hoskin2014]. They have nothing to do with planets.

A planetary nebula lasts only a short time. Its gas spreads out and thins, and the core fades as it cools. Images of the Ring taken years apart show it growing. Each year, each part moves outward by about one four-thousandth of its distance from the star [@odell2013b]. So the gas left the star about 4000 years ago. We see each nebula for only a few tens of thousands of years, a moment in the life of a star. The core lasts far longer, and it is the subject of the rest of this section.

## Sirius B

The first star of this kind that astronomers measured is a companion of Sirius, the brightest star in the night sky. Chapter 8 tells how it was found by its pull on Sirius, and how its radius follows from its luminosity and its temperature. In 1915 Walter Adams took its spectrum and found it white, like Sirius itself [@adams1915]. A white star is hot, so each square metre of it sends out much light. Yet the companion gives out about a thousand times less light than Sirius A. A hot star that gives so little light must be small.

The modern numbers come from the Hubble Space Telescope and a century of measurements of the orbit [@bond2017]. Sirius B has $M = 1.018 \pm 0.011\,M_\odot$, $T_\mathrm{eff} = \qty{25369}{K}$ and $L = 0.02448\,L_\odot$, against $24.74\,L_\odot$ for Sirius A. Its radius from @eq:str-teff is $R = 0.008098\,R_\odot$, or $\qty{5634}{km}$, smaller than the Earth; Chapter 8 draws it to scale beside our planet.

A star of this kind, small, hot and faint, is a **white dwarf**. Not all white dwarfs are white: the old ones have cooled to yellow and red. The name stays from the first ones found.

::: example ex:die-sirius-b-density (The density of Sirius B)
Find the mean density of Sirius B from $M = 1.018\,M_\odot$ and $R = 0.008098\,R_\odot$. What is the mass of a teaspoon of it, $\qty{5}{cm^3}$?

In SI units $M = 1.018 \times \qty{1.988e30}{kg} = \qty{2.024e30}{kg}$ and $R = 0.008098 \times \qty{6.957e8}{m} = \qty{5.634e6}{m}$, which is $\qty{5634}{km}$. The volume is
$$ V = \frac{4}{3} \pi R^3 = \frac{4}{3} \pi \times (\qty{5.634e6}{m})^3 = \qty{7.49e20}{m^3} , $$
and the mean density is
$$ \rho = \frac{M}{V} = \frac{\qty{2.024e30}{kg}}{\qty{7.49e20}{m^3}} = \qty{2.70e9}{kg/m^3} . $$
That is 2.7 million times the density of water. A teaspoon holds $\qty{2.70e9}{kg/m^3} \times \qty{5e-6}{m^3} = \qty{1.35e4}{kg}$, the mass of a loaded lorry.
:::

The density of the Sun in @ex:str-density was $\qty{1410}{kg/m^3}$, so Sirius B is two million times denser than the Sun. Its atoms cannot be whole. An atom is about $\qty{1e-10}{m}$ across, and at this density the nuclei sit only about $\qty{2e-12}{m}$ apart. The electrons no longer belong to one nucleus. They form a sea that fills the whole star.

## What holds it up

A white dwarf makes no energy by fusion. Its light is the heat that the core kept from its life as a star, and it slowly runs out. The Sun is held up by the pressure of a hot gas, as @sec:str-interior showed. Can heat hold up a white dwarf too? Use the rough rule of @ex:str-central-pressure for the pressure that the weight of a star needs at its centre, $P \approx G M^2 / R^4$. For Sirius B,
$$ P \approx \frac{\const{G} \times (\qty{2.024e30}{kg})^2}{(\qty{5.634e6}{m})^4} = \qty{2.7e23}{Pa} . $$
That is ten million times the pressure at the centre of the Sun. A gas of the density of Sirius B at $\qty{1e7}{K}$, as hot as the core of the Sun, gives only about $\qty{1.3e20}{Pa}$. That is two thousand times too little, and the star cools further every year. So the pressure must come from something that does not need heat.

It comes from the electrons. Quantum physics forbids two electrons to be in the same state. When electrons are squeezed close together, each one is confined to a small space, about the spacing $d$ between them. An electron confined to a length $d$ must move, with a momentum of at least about $\hbar / d$, even at zero temperature. Q1, Chapter 12 gives this uncertainty relation. In a white dwarf the electrons are packed so closely that this motion, not the heat, sets their pressure. It is called *degeneracy pressure*, from an old name for the state of such a gas, which R. H. Fowler first applied to white dwarfs in 1926 [@fowler1926].

We can estimate it. Pressure is the flow of momentum through each square metre each second. With $n_\mathrm{e}$ electrons in each cubic metre, the spacing is $d = n_\mathrm{e}^{-1/3}$. So each electron has a momentum $p \approx \hbar n_\mathrm{e}^{1/3}$ and a speed $v = p / m_\mathrm{e}$. The pressure is about $n_\mathrm{e}$ times $p$ times $v$:
$$ P_\mathrm{deg} \approx \frac{\hbar^2 n_\mathrm{e}^{5/3}}{m_\mathrm{e}} . $$ {#eq:die-degeneracy-pressure}
The light electron mass in the denominator is why electrons, not nuclei, give this pressure. In a white dwarf of carbon and oxygen each nucleus brings one electron for each two nucleons, so $n_\mathrm{e} = \rho / (2 m_\mathrm{p})$. For Sirius B the mean density gives $n_\mathrm{e} = \qty{8.1e35}{m^{-3}}$. The rule for the weight took $\rho \approx M/R^3$, four times the mean density. By the same rule $n_\mathrm{e} \approx \qty{3.4e36}{m^{-3}}$, and @eq:die-degeneracy-pressure gives about $\qty{9e22}{Pa}$, the same size as the pressure that the weight needs. Heat is not needed: the crowded electrons hold up the star.

## The size of a white dwarf

Now turn the estimate around. Take the same rough rules as before, $\rho \approx M / R^3$ and $P \approx G M^2 / R^4$, and ask for the radius at which the two pressures are equal. With $n_\mathrm{e} = M / (2 m_\mathrm{p} R^3)$,
$$ \frac{\hbar^2}{m_\mathrm{e}} \left( \frac{M}{2 m_\mathrm{p} R^3} \right)^{5/3} = \frac{G M^2}{R^4} , $$
and the radius is
$$ R \approx \frac{\hbar^2}{G\, m_\mathrm{e}\, (2 m_\mathrm{p})^{5/3}} \, M^{-1/3} . $$ {#eq:die-wd-radius}

The power $-1/3$ is the surprise. A heavier white dwarf is smaller. More mass weighs more, so it squeezes the electrons closer before their pressure can hold it.

::: example ex:die-wd-radius (The radius of a white dwarf of 0.6 solar masses)
Most white dwarfs have masses near $0.6\,M_\odot$ [@carroll2007]. Estimate the radius of one from @eq:die-wd-radius, and compare it with the Earth.

The constant in front is
$$ \frac{\hbar^2}{G\, m_\mathrm{e}\, (2 m_\mathrm{p})^{5/3}} = \frac{(\qty{1.0546e-34}{J.s})^2}{\const{G} \times \qty{9.109e-31}{kg} \times (\qty{3.345e-27}{kg})^{5/3}} = \qty{2.44e16}{m.kg^{1/3}} . $$
With $M = 0.6 \times \qty{1.988e30}{kg} = \qty{1.193e30}{kg}$, $M^{1/3} = \qty{1.06e10}{kg^{1/3}}$, so
$$ R \approx \frac{\qty{2.44e16}{m.kg^{1/3}}}{\qty{1.06e10}{kg^{1/3}}} = \qty{2.3e6}{m} , $$
about $\qty{2300}{km}$, a third of the radius of the Earth.
:::

Procyon B and 40 Eridani B have masses close to this. Their measured radii are 8600 and 9100 kilometres [@bond2015; @bond2017b], about four times the estimate. For a sum that only keeps the powers, this is close. The estimate gets the size right: a star with the mass of the Sun shrinks to the size of a planet. It also gets the rule right, that more mass means a smaller star. @fig:die-wd-mass-radius tests that rule against the white dwarfs whose masses and radii are both measured.

::: figure fig:die-wd-mass-radius {fig=a1-09-wd-mass-radius width=1}
Radius against mass for white dwarfs, with error bars. Sirius B, Procyon B and 40 Eridani B are measured in binaries of visual stars [@bond2017; @bond2015; @bond2017b]; the others eclipse their companions [@parsons2017]. The curve is the full theory of Chandrasekhar for cold carbon and oxygen [@chandrasekhar1935], which uses the exact pressure of the electrons at all speeds. It drops to zero radius at the Chandrasekhar limit, $1.44\,M_\odot$. The dashed curve is @eq:die-wd-radius times 3.8, so that it meets the full curve at 0.6 solar masses, with its power $-1/3$.
:::

The points follow the curve: the heavier dwarfs are the smaller ones. They sit a little above it. A real white dwarf is still warm and has a thin outer layer of hydrogen or helium, which the cold theory leaves out.

## The Chandrasekhar limit

The estimate has a flaw, and it matters for the heaviest dwarfs. In Sirius B the electrons move at about a third of the speed of light, by $v = \hbar n_\mathrm{e}^{1/3} / m_\mathrm{e}$. In a heavier dwarf they are packed closer and move faster still. But no electron can go faster than light. Close to $c$, each electron still brings the momentum $p \approx \hbar n_\mathrm{e}^{1/3}$, but its speed stops at $c$. So the pressure grows more slowly with the density:
$$ P_\mathrm{deg} \approx \hbar\, c\, n_\mathrm{e}^{4/3} . $$
Set this equal to $G M^2 / R^4$, with $n_\mathrm{e} = M / (2 m_\mathrm{p} R^3)$ as before:
$$ \hbar\, c \left( \frac{M}{2 m_\mathrm{p} R^3} \right)^{4/3} = \frac{G M^2}{R^4} . $$
Both sides go as $R^{-4}$, so the radius cancels. The equation holds for one mass only:
$$ M \approx \left( \frac{\hbar c}{G} \right)^{3/2} \frac{1}{(2 m_\mathrm{p})^2} . $$ {#eq:die-chandrasekhar}

What does it mean that the radius cancels? A lighter star is held up at some radius, as before. A heavier star is not held up at any radius. If it shrinks, the weight and the pressure grow in the same proportion, and the weight stays ahead. Nothing stops the collapse.

::: example ex:die-chandrasekhar (The largest mass of a white dwarf)
Evaluate @eq:die-chandrasekhar.

$\hbar c / G = (\qty{1.0546e-34}{J.s} \times \qty{2.998e8}{m/s}) / \const{G} = \qty{4.74e-16}{kg^2}$, and its power $3/2$ is $\qty{1.03e-23}{kg^3}$. With $(2 m_\mathrm{p})^2 = (\qty{3.345e-27}{kg})^2 = \qty{1.12e-53}{kg^2}$,
$$ M \approx \frac{\qty{1.03e-23}{kg^3}}{\qty{1.12e-53}{kg^2}} = \qty{9.2e29}{kg} = 0.46\,M_\odot . $$
:::

The estimate gives half a solar mass. The full calculation solves the balance of pressure and weight at each radius inside the star, with the pressure of electrons at all speeds. Subrahmanyan Chandrasekhar did it from 1930 to 1935 [@chandrasekhar1931; @chandrasekhar1935]. He found the same form as @eq:die-chandrasekhar with a number in front, and the limit is $1.44\,M_\odot$ for carbon and oxygen [@carroll2007]. This largest mass of a white dwarf is the **Chandrasekhar limit**. No white dwarf has been found above it.

The limit explains why a star like the Sun ends as a white dwarf. Its core holds far less than $1.44\,M_\odot$ when its fusion stops. Stars born with up to about $8\,M_\odot$ shed enough mass to end below the limit [@woosley2002]. A heavier core is not held up at all, and @sec:die-massive-stars follows it.

## A white dwarf cools

With no fusion and no shrinking, a white dwarf has only its stored heat. In the MIST model, the star of one solar mass leaves a white dwarf of $0.54\,M_\odot$, with a surface at $\qty{47600}{K}$ and a centre at $\qty{6.4e7}{K}$ [@choi2016]. The heat sits in the nuclei. The electrons fill the lowest states that are free, so they can hold almost none of it.

::: example ex:die-wd-heat (How long the heat lasts)
Take the white dwarf of the model as half carbon and half oxygen by mass, all at $\qty{6.4e7}{K}$. Find its store of heat, and how long the store would last at the luminosity of Sirius B, $0.0245\,L_\odot$.

A nucleus of carbon has 12 nucleons and one of oxygen 16, so the mean nucleus has $1 / (0.5/12 + 0.5/16) = 13.7$ nucleons. The number of nuclei is
$$ N = \frac{M}{13.7\, m_\mathrm{u}} = \frac{0.54 \times \qty{1.988e30}{kg}}{13.7 \times \qty{1.661e-27}{kg}} = 4.7 \times 10^{55} . $$
Each nucleus holds $\tfrac{3}{2} k_\mathrm{B} T$ of heat, so the store is
$$ E = \tfrac{3}{2} N k_\mathrm{B} T = 1.5 \times 4.7 \times 10^{55} \times \qty{1.381e-23}{J/K} \times \qty{6.4e7}{K} = \qty{6.3e40}{J} . $$
At $0.0245 \times \qty{3.828e26}{W} = \qty{9.4e24}{W}$ it lasts $\qty{6.3e40}{J} / \qty{9.4e24}{W} = \qty{6.7e15}{s}$, or 210 million years.
:::

Two hundred million years is short beside the age of the Sun. But a white dwarf does not keep its brightness. As it cools it grows fainter, so it loses its heat more slowly. At a ten-thousandth of the luminosity of the Sun, the same store would last 50 billion years. So a white dwarf fades fast at first and then more and more slowly, and grows redder as its surface cools. None has had time to go dark: the oldest white dwarfs are still visible, cool and faint.

::: check chk:die-white-dwarfs
1. A white dwarf has the mass $0.6\,M_\odot$ and the radius $\qty{8700}{km}$. Find its mean density, and compare it with Sirius B.
2. Why can heat not hold up a white dwarf for long? Give two reasons.
3. By @eq:die-wd-radius, how much smaller is a white dwarf of $1.2\,M_\odot$ than one of $0.6\,M_\odot$?
4. In @eq:die-degeneracy-pressure the electron mass appears in the denominator. A carbon nucleus goes with 6 electrons, an oxygen nucleus with 8. Why do the nuclei give far less pressure than the electrons?
5. Why does the radius cancel in the estimate of the Chandrasekhar limit, and what does that tell you?
:::
