---
title: Could there be life?
---

Of all the questions about other planets, the one asked most is whether anything lives there. Physics cannot answer it yet, but it can narrow the search. Life on the Earth needs liquid water, and water is liquid only in a range of temperatures. The temperature of a planet depends first on how far it is from its star. This section finds that temperature, the zone where water could be liquid, and the signs of life that a telescope might see.

## The equilibrium temperature

A planet warms up until it gives off as much power as it takes in. Let the star have the luminosity $L$, and the planet the radius $R_\mathrm{p}$, at the distance $a$. The flux of starlight at the planet is $L/(4\pi a^2)$, by @eq:tel-inverse-square. The planet catches it on a disk of area $\pi R_\mathrm{p}^2$. It reflects the share $A$ of that light, its albedo, and absorbs the rest. Take the planet to spin fast enough, or to have winds strong enough, to spread the heat over its whole surface. It then radiates as a black body at the temperature $T$ from the area $4\pi R_\mathrm{p}^2$, by @eq:spc-stefan. The balance of the two powers is
$$ (1 - A)\, \frac{L}{4\pi a^2}\, \pi R_\mathrm{p}^2 = 4\pi R_\mathrm{p}^2\, \sigma T^4 . $$
The radius cancels, and the temperature is
$$ T_\mathrm{eq} = \left( \frac{(1 - A) L}{16 \pi \sigma a^2} \right)^{1/4} = T_\star\, (1 - A)^{1/4} \sqrt{\frac{R_\star}{2a}} , $$ {#eq:exo-teq}
where the second form puts $L = 4\pi R_\star^2 \sigma T_\star^4$ from @eq:str-luminosity-radius. This is the **equilibrium temperature**. It does not depend on the size of the planet. It falls as $1/\sqrt{a}$, more slowly than the flux.

::: example ex:exo-teq (The Earth without its air)
Find the equilibrium temperature of the Earth, with $A = 0.30$, $T_\odot = \qty{5772}{K}$ and $R_\odot = \qty{6.957e8}{m}$.

$$ T_\mathrm{eq} = \qty{5772}{K} \times 0.70^{1/4} \times \sqrt{\frac{\qty{6.957e8}{m}}{2 \times \qty{1.496e11}{m}}} = \qty{5772}{K} \times 0.9147 \times 0.04822 = \qty{255}{K} , $$
or $\qty{-18}{°C}$. The mean temperature of the surface is $\qty{288}{K}$, or $\qty{15}{°C}$.
:::

The surface of the Earth is $\qty{33}{K}$ warmer than $T_\mathrm{eq}$. Water vapour and carbon dioxide in the air let sunlight through. They absorb part of the infrared that the ground gives off, and send part of it back down. This is the greenhouse effect. For Venus, with $A = 0.76$ at $\qty{0.723}{au}$, @eq:exo-teq gives $\qty{229}{K}$, colder than the Earth. Its thick air of carbon dioxide holds the surface at $\qty{737}{K}$. For Mars, with its thin air, $T_\mathrm{eq} = \qty{210}{K}$ is close to the real mean. @fig:exo-teq draws $T_\mathrm{eq}$ against the distance from the Sun.

::: figure fig:exo-teq {fig=a1-13-teq width=0.8}
The equilibrium temperature against the distance from the Sun, for the albedos 0 and 0.30, with the planets of the Solar System at their own albedos. The band marks the temperatures at which water is liquid at the pressure of the Earth's air.
:::

## The habitable zone

How far from a star must a planet be for water to stay liquid on its surface? The **habitable zone** is the range of distances where a planet of rock, with air like the Earth's, could keep liquid water on its surface. Too close, and the oceans boil away. The water vapour traps more heat, which boils more water, until the oceans are lost. Too far, and even a thick air of carbon dioxide cannot keep the water from freezing. Models of the air of such planets put the edges for the Sun at $\qty{0.99}{au}$ and $\qty{1.70}{au}$ [@kopparapu2013]. The Earth lies inside the zone, just beyond its inner edge.

The edges are set by the flux of starlight. A star of luminosity $L$ gives the same flux at the distance $d$ as the Sun at $d_\odot$ if $L/d^2 = L_\odot/d_\odot^2$. So the zone scales as
$$ d = d_\odot \sqrt{\frac{L}{L_\odot}} . $$ {#eq:exo-hz}
For a cool star the edges lie a little farther out than this. Its red light is reflected less by the air and absorbed more by water vapour. @fig:exo-hz draws the zone, and lets you move it with the luminosity of the star.

::: example ex:exo-hz (The zone of a red dwarf)
A red dwarf has the luminosity $0.020\,L_\odot$. Find the edges of its habitable zone.

By @eq:exo-hz, with $\sqrt{0.020} = 0.141$,
$$ d_\mathrm{in} = \qty{0.99}{au} \times 0.141 = \qty{0.140}{au} , \qquad d_\mathrm{out} = \qty{1.70}{au} \times 0.141 = \qty{0.240}{au} . $$
The whole zone lies inside the orbit of Mercury. A star like this has about a third of the mass of the Sun, so a planet there circles it in one to two and a half months.
:::

## TRAPPIST-1

A red dwarf $\qty{12.4}{pc}$ away, TRAPPIST-1, holds seven planets of about the size of the Earth. Michaël Gillon and his colleagues found the first three from their transits in 2016, and the other four in 2017 [@gillon2016; @gillon2017]. The star has only 9 percent of the mass of the Sun, and a luminosity of $0.000553\,L_\odot$ [@agol2021]. All seven orbits would fit inside that of Mercury, with periods from 1.5 to 19 days. The timing of their transits shows how they pull on one another. From it come their masses, and densities close to that of the Earth.

By @eq:exo-hz, the habitable zone of TRAPPIST-1 runs from $\qty{0.023}{au}$ to $\qty{0.040}{au}$. Planets e and f lie in it, at $\qty{0.029}{au}$ and $\qty{0.038}{au}$, and g a little beyond. With the correction for a cool star, g lies inside too. Planet e gets 65 percent of the flux that the Earth gets.

::: figure fig:exo-hz {fig=a1-13-hz width=1 interactive=exo-habitable}
The habitable zone of the Sun (top) and of TRAPPIST-1 (bottom), with the orbits of the planets. The bottom panel is magnified 30 times. In the moving figure you set the luminosity of the star, and the zone moves by @eq:exo-hz.
:::

Being in the zone does not make a planet a home. A young red dwarf flares often, and its flares can strip the air from close planets. Planets this close are probably locked by tides, with one side always facing the star. Whether the planets of TRAPPIST-1 keep any air is one of the first questions put to JWST. It found that b and c, the two closest, have no thick air of carbon dioxide [@greene2023; @zieba2023].

## Air seen in transit

In a transit, part of the starlight passes through the thin ring of air around the planet. At wavelengths where a gas of that air absorbs, the ring blocks light, and the planet looks a little larger. The depth then changes with the wavelength. A plot of the depth against the wavelength is a **transmission spectrum** (@fig:exo-ring). It shows which gases the air holds.

::: figure fig:exo-ring {fig=a1-13-ring width=0.8}
Light from the star passes through the ring of air around a planet in transit. At wavelengths where a gas absorbs, the ring is opaque higher up, and the planet blocks more light. Not to scale: the ring is drawn many times thicker than it is.
:::

How thick is the ring? The pressure of an air falls by a factor $e$ over the scale height
$$ H = \frac{k_\mathrm{B} T}{\mu\, m_\mathrm{u}\, g} , $$ {#eq:exo-scale-height}
where $\mu$ is the mass of a molecule in atomic mass units and $g$ is the gravity at the surface. The atomic mass unit is $m_\mathrm{u} = \qty{1.661e-27}{kg}$. The ring is a few scale heights thick. A gas that absorbs strongly adds about $2 R_\mathrm{p} H/R_\star^2$ to the depth for each scale height. A hot giant with light air of hydrogen has a large $H$, and gives the largest signal. In 2022 JWST found carbon dioxide in the air of the hot giant WASP-39 b. It showed as a bump in the transmission spectrum at $\qty{4.3}{\micro m}$ [@jwst2023]. @fig:exo-jwst shows that spectrum.

::: figure fig:exo-jwst {fig=a1-13-jwst width=1}
The transmission spectrum of WASP-39 b from JWST: the transit depth against the wavelength, with error bars. The bump near $\qty{4.3}{\micro m}$ is due to carbon dioxide, and the others to water and sodium. Data: JWST [@rustamkulov2023].
:::

## Signs of life

What gas would show that something lives on a planet? A **biosignature** is a gas, or a mix of gases, that is hard to explain without life. On the Earth, oxygen comes almost all from plants and algae. Without them, it would combine with rocks and vanish in a few million years. In air with oxygen, methane lasts only about ten years, so seeing both together means that something keeps making both.

No single gas is a sure sign, though. Ultraviolet light can split water high in the air. The hydrogen then escapes to space and leaves oxygen behind, with no life at all [@meadows2018]. Volcanoes give off methane. A claim of life needs a gas, its amount, and the whole planet around it: its star, its temperature and its other gases. On the Earth, sea life makes the gas dimethyl sulfide. In 2025 one team reported signs of it in the air of the mini-Neptune K2-18 b [@madhusudhan2025]. Other teams found that the same data are explained as well without it [@luque2025]. Such claims need more data and more than one team.

::: check chk:exo-habitable
1. Find $T_\mathrm{eq}$ for a planet with $A = 0.30$ at $\qty{4}{au}$ from the Sun, by scaling from the Earth.
2. Why is the mean temperature of the Earth higher than its equilibrium temperature?
3. A star has the luminosity $4\,L_\odot$. Find the edges of its habitable zone.
4. Why does a planet with an air of hydrogen give a larger transmission signal than one of the same size with an air of carbon dioxide?
:::
