---
title: Supernovae
---

On the night of 23 February 1987, Ian Shelton was taking photographs at Las Campanas Observatory in Chile. On a plate of the Large Magellanic Cloud, a small galaxy near our own, he found a star of magnitude 5. Since the night before it had brightened by at least 8 magnitudes [@kunkel1987]. It was the first exploding star since 1604 that people could see with the eye [@arnett1989], and it was named SN 1987A. But the star had sent a signal before its light. Hours earlier, two tanks of water in mines in Japan and the United States had caught a short burst of neutrinos from the same star. What happened inside it in those hours?

@sec:die-massive-stars left a massive star with a core of iron that its electrons can no longer hold up. This section follows the collapse of that core and the explosion that it drives. An exploding star of this kind is a **supernova**, the SN of SN 1987A, the one that we watched most closely. Then the section turns to the explosion of a white dwarf, and to where the atoms of your body were made.

## The core falls in

When the iron core reaches about the Chandrasekhar limit, two things take away its pressure [@janka2012]. The electrons are pushed into the protons of the nuclei, which turn into neutrons and send out a neutrino each:
$$
\mathrm{p} + \mathrm{e}^- \to \mathrm{n} + \nu_\mathrm{e}.
$$
Fewer electrons means less pressure. At the same time the heat breaks some iron nuclei apart into helium nuclei and neutrons. This costs energy, which the core takes from its heat. With less pressure, the core falls in on itself.

The fall takes less than a second. The outer part of the core falls at up to about $\qty{70000}{km/s}$, nearly a quarter of the speed of light [@carroll2007]. A core a few thousand kilometres across shrinks to a ball a few tens of kilometres across. Its protons have become neutrons, and it is now a young neutron star, the subject of @sec:die-neutron-stars.

The fall stops when the centre reaches the density of an atomic nucleus, about $\qty{2e17}{kg/m^3}$ [@carroll2007]. There the nuclei touch, and the matter becomes stiff. The inner core overshoots to about twice that, $\qty{4e17}{kg/m^3}$ to $\qty{5e17}{kg/m^3}$, and springs back [@woosley2005]. The gas still falling in hits it. A shock wave forms and runs outward. @fig:die-collapse shows the steps.

::: figure fig:die-collapse {fig=a1-09-collapse width=1}
The collapse of an iron core in four steps, not to scale. (a) The iron core, of about $1.5\,M_\odot$ and about as large as the Earth, at the centre of the onion of @fig:die-onion. (b) The core loses its pressure and falls in, in less than a second. (c) The centre reaches the density of a nucleus, stiffens and springs back, and a shock wave runs outward. (d) Neutrinos from the hot new neutron star heat the gas behind the shock and push it through the star. The numbers follow @woosley2005.
:::

In the models the shock does not get far by itself [@janka2012]. It spends its energy breaking up the iron that falls through it, and it stalls 100 to 200 kilometres from the centre. The neutrinos start it again. The new neutron star is so hot that it pours out neutrinos. A small part of them is caught in the gas behind the shock, and heats it. The heated gas pushes the shock outward again, and it runs through the whole star. How exactly this happens is still worked out with large computer models.

The shock takes hours to reach the surface of the star, and only then does the star brighten. The neutrinos leave the core at once and pass through the star unhindered. That is why the neutrinos of SN 1987A arrived hours before its light.

## The energy of the collapse

The energy of the explosion comes from the fall itself. When a mass $M$ shrinks from a large size to a ball of radius $R$, gravity gives up an energy of about
$$
E \approx \frac{G M^2}{R}.
$$ {#eq:die-collapse-energy}
For a ball of the same density everywhere, a careful sum gives three fifths of this. The rough form is enough here, because the radius before the fall is a hundred times larger and adds almost nothing.

::: example ex:die-collapse-energy (The energy of a collapsing core)
The inner $1.4\,M_\odot$ of the core collapses into a neutron star of radius $\qty{10}{km}$ [@woosley2005]. Estimate the energy that it gives up, and compare it with all the light of the Sun over its life of ten billion years.

$M = 1.4 \times \qty{1.989e30}{kg} = \qty{2.78e30}{kg}$. Then
$$
E \approx \frac{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.78e30}{kg})^2}{\qty{1e4}{m}} = \qty{5.2e46}{J}.
$$
For a uniform ball, three fifths of this is $\qty{3.1e46}{J}$. So the collapse gives about $\qty{3e46}{J}$.

The Sun sends out $\qty{3.828e26}{W}$. In ten billion years, or $\qty{3.16e17}{s}$, that is $\qty{1.2e44}{J}$. The collapse gives a few hundred times as much, in about ten seconds.
:::

Almost all of this energy leaves as neutrinos. The gas that is thrown out carries about $\qty{1e44}{J}$ as motion, about 1 percent. Only about $\qty{1e42}{J}$, a hundredth of that again, leaves as light [@carroll2007; @janka2012]. Even this small part makes the star shine for weeks as brightly as a whole galaxy. So the explosion we see is a side effect. The main event is a flash of neutrinos that we cannot see with any telescope.

## SN 1987A

Old photographs of the Large Magellanic Cloud showed the star that exploded, Sanduleak $-69^\circ\,202$. It was a blue supergiant of about $20\,M_\odot$ [@arnett1989]. The Cloud is about 50 kiloparsecs away [@pietrzynski2019], so its light and its neutrinos had travelled for about 160 000 years.

Two detectors caught the neutrinos. Kamiokande II, a tank of water in a mine in Japan, recorded 11 events within 13 seconds [@hirata1987]. They began at 7:35:35 UT on 23 February, give or take a minute. The IMB detector, in a salt mine in Ohio, recorded 8 events within 6 seconds, at the same time within the errors of its clock [@bionta1987]. In each event a neutrino hit a particle in the water and sent it off at high speed, and the tank saw its flash. The energies were 7.5 to 36 MeV in Kamiokande and 19 to 39 MeV in IMB. Nineteen neutrinos were the first ever caught from outside the Solar System. @fig:die-sn1987a shows each event with its energy.

::: figure fig:die-sn1987a {fig=a1-09-sn1987a width=1}
The neutrinos of SN 1987A: the energy of each event against the time after the first event at its detector, 11 at Kamiokande II [@hirata1987] and 8 at IMB [@bionta1987], as listed by @fiorillo2023.
:::

The number and the energies of the events fit a burst of a few times $\qty{1e46}{J}$, as the collapse of a core into a neutron star predicts [@arnett1989]. @ex:die-sn1987a-neutrinos shows why so few were caught out of so many.

::: example ex:die-sn1987a-neutrinos (How many neutrinos passed through Kamiokande?)
Take $\qty{3e46}{J}$ of neutrinos, shared about equally among their six kinds [@janka2012]. Water detectors catch mostly one kind, the electron antineutrino. Take each to carry about $\qty{15}{MeV}$, inside the range of the measured events. How many passed through the Kamiokande tank, a cylinder of water about $\qty{16}{m}$ across and $\qty{16}{m}$ tall, at a distance of $\qty{50}{kpc}$?

The electron antineutrinos carry $\qty{3e46}{J} / 6 = \qty{5e45}{J}$. One of them carries $15 \times \qty{1.602e-13}{J} = \qty{2.4e-12}{J}$. So there were $\qty{5e45}{J} / \qty{2.4e-12}{J} = 2.1 \times 10^{57}$ of them.

At $d = 50\,000 \times \qty{3.086e16}{m} = \qty{1.54e21}{m}$ they are spread over a sphere of area $4\pi d^2 = \qty{3.0e43}{m^2}$. Through each square metre passed $2.1 \times 10^{57} / \qty{3.0e43}{m^2} = 7 \times 10^{13}$ of them.

The tank, seen from the side, is about $\qty{16}{m} \times \qty{16}{m} = \qty{256}{m^2}$. About $2 \times 10^{16}$ electron antineutrinos passed through it. Kamiokande caught 11, about one in $10^{15}$. Neutrinos pass through matter almost as if it were not there.
:::

The light rose for nearly three months and then faded. Its fading followed the decay of cobalt 56, which loses half of itself every 77 days [@arnett1989]. The explosion had made about $0.07\,M_\odot$ of radioactive nickel 56. The nickel decays into cobalt in a few days, and the cobalt into iron. Each decay heats the gas, and the gas glows. So we watched new iron being made.

A neutron star should be left at the centre, but for decades none was seen. In 2024 the James Webb Space Telescope found lines of argon at the centre of the remnant. The argon has lost several electrons, so something hot at the centre lights it. The best explanation is a young neutron star hidden in the dust [@fransson2024].

## The guest star of 1054

Astronomers sort supernovae by their spectra. Those with lines of hydrogen are type II, and those without are type I [@carroll2007]. SN 1987A showed hydrogen. A type II supernova is a **core-collapse supernova**, the explosion of a massive star whose core collapses. Its lines of hydrogen come from the envelope that the star still has. A star that has already lost its envelope can explode in the same way without them. The guest star of 1054, which opened this chapter, was one too, and the Crab Nebula is its remnant [@hester2008]. @fig:die-crab-1054 shows where it stood among the stars of the Bull.

::: figure fig:die-crab-1054 {fig=a1-09-crab-1054 width=0.8}
The place of the guest star of 1054 in the sky, at the tip of a horn of the Bull, where the Crab Nebula is today. The Chinese record put the guest star near zeta Tauri [@stephenson2002]. The stars are placed from the Bright Star Catalogue [@hoffleit1991].
:::

The nebula is still growing. If we measure how fast, we can run it backwards to its start.

::: example ex:die-crab-age (The age of the Crab Nebula from its growth)
In late 1969 the Crab Nebula was 290 by 420 arcseconds across. Its edges moved outward at 0.175 and 0.253 arcseconds a year along the short and the long axis [@trimble1973]. If the gas has always moved at this speed, when did it start?

Along the short axis the edge is 145 arcseconds from the centre. At 0.175 arcseconds a year it took $145 / 0.175 = 829$ years. Along the long axis, $210 / 0.253 = 830$ years. Both give a start about 830 years before 1969.9, around the year 1140.
:::

The answer is not 1054. It is near, but later by about 90 years. The gas has sped up since the explosion. The pulsar at the centre blows out a wind of fast particles that pushes the gas from inside [@hester2008]. @sec:die-neutron-stars finds the power of that wind.

## A white dwarf explodes

Not every supernova is a collapse. A white dwarf in a close binary can pull gas off its companion, or merge with a second white dwarf [@maoz2014]. Its mass grows towards the Chandrasekhar limit of @sec:die-white-dwarfs, and its centre heats as it shrinks. Near the limit, carbon ignites at the centre.

In an ordinary star that would be harmless. The core would heat, expand and cool, and the burning would slow. But a white dwarf is held up by its electrons, not by its heat, as in the helium flash of @sec:die-giants. The burning heats the star without making it expand, and the heat speeds the burning. In about a second the burning runs through the whole star, and it blows apart (@fig:die-type-ia). Nothing is left behind.

::: figure fig:die-type-ia {fig=a1-09-type-ia width=0.8}
A type Ia supernova. (a) A white dwarf pulls gas off a companion star, and its mass grows towards $1.44\,M_\odot$. (b) Carbon ignites at the centre, and the burning runs through the star. (c) The star blows apart and leaves nothing behind.
:::

A white dwarf has no hydrogen, so these supernovae have no hydrogen lines. They are called **type Ia supernovae**, after a line of silicon in their spectra. The name has nothing to do with the luminosity class Ia of Chapter 8. A typical one makes about $0.6\,M_\odot$ of nickel 56 [@maoz2014]. Its decay, through cobalt to iron, powers the light, as in SN 1987A, but with nearly ten times more nickel. At its peak a type Ia shines as brightly as a few billion Suns.

Each white dwarf explodes near the same mass, so each type Ia reaches nearly the same brightness. That makes them markers of distance across the universe, and Chapter 11 uses them to measure the distances of far galaxies.

## Where the elements come from

A body of 70 kilograms holds about 43 kilograms of oxygen, 16 of carbon, 7 of hydrogen, 1.8 of nitrogen and 1.0 of calcium. It also holds about 4 grams of iron, most of it in the blood [@icrp1975]. Almost none of these atoms was made on the Earth.

Hydrogen and most of the helium are older than any star. They were made in the first minutes of the universe, as Chapter 12 shows. Every heavier atom was made in a star, by **stellar nucleosynthesis**, and @fig:die-abundances names the stars for each [@johnson2019].

::: figure fig:die-abundances {fig=a1-09-abundances width=1}
The abundance of the elements in the Sun, by number of atoms, against atomic number, on a log scale with hydrogen set to $10^{12}$, from @asplund2021. Hydrogen and helium come from the first minutes of the universe. The elements up to iron come from fusion in stars; those beyond iron come from the capture of neutrons. The even elements stand above their odd neighbours, and iron stands above the elements around it.
:::

Much of the carbon and nitrogen comes from stars like those of @sec:die-giants. They mix it up to their surface and lose it in their winds. Oxygen, neon, magnesium, silicon and much of the calcium come from massive stars, and their supernovae throw them out. Much of the iron comes from type Ia supernovae, the rest from the collapse of massive stars [@johnson2019].

Beyond iron, fusion costs energy, as @sec:die-massive-stars showed. The heavier elements are built another way: a nucleus captures neutrons one by one, and some of the neutrons then turn into protons. In giant stars this goes slowly, with years or more between captures. In the collisions of two neutron stars, and perhaps in rare supernovae, it goes in a second or less. This fast way makes elements like gold and uranium [@johnson2019]. Burbidge, Burbidge, Fowler and Hoyle laid out most of this picture in 1957 [@burbidge1957].

So the oxygen that you breathe, the carbon of your cells and the calcium of your bones were made in stars. Those stars died before the Sun was born, and their gas went into the cloud that formed the Solar System.

::: check chk:die-supernovae
1. Name two ways in which the iron core loses its pressure before it collapses.
2. Why did the neutrinos of SN 1987A arrive hours before its light?
3. A core of $1.4\,M_\odot$ collapses to a radius of $\qty{20}{km}$ instead of $\qty{10}{km}$. By what factor does @eq:die-collapse-energy change the energy?
4. The Crab Nebula traced back gives a start around 1140, not 1054. What does that tell us about the gas?
5. Why does a type Ia supernova leave no neutron star behind?
:::
