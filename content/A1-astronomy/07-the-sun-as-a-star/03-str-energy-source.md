---
title: What could power the Sun?
---

The Sun sends out $\qty{3.83e26}{W}$, and it has done so for a long time. How long, and what feeds it? In the nineteenth century the question set physicists against geologists and biologists. Physics knew two sources of heat, chemistry and gravity. Neither could keep the Sun shining for as long as the rocks and the fossils seemed to need. To settle it, we first date the Earth, then try the two old sources, and then follow the way out that opened in 1920.

## How old is the Earth?

Some atoms are clocks. A nucleus of uranium-238 decays, through a chain of short-lived steps, into lead-206. Half of any amount of it is gone after $\qty{4.468e9}{yr}$, its half-life. Uranium-235 decays into lead-207 with the half-life $\qty{7.04e8}{yr}$. A third kind of lead, lead-204, is made by no decay, so its amount in a rock stays fixed. The ratios of the lead isotopes to lead-204 then grow with time, at rates set by the uranium in the rock.

::: derivation der:str-isochron (The lead isochron)
A body formed at a time $t$ ago, with lead of the ratios $x_0 = {}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ and $y_0 = {}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$, and since then it lost and gained no uranium and no lead. A nucleus decays with the constant chance $\lambda$ per unit time, so a number $N$ of nuclei today was $N e^{\lambda t}$ at the start, and $N(e^{\lambda t} - 1)$ of them have decayed. Let $\mu$ be the ratio of uranium-238 to lead-204 in the body today. Let $k$ be the ratio of uranium-238 to uranium-235, the same in all bodies of the Solar System. With $\lambda_8$ and $\lambda_5$ for the two kinds of uranium, the ratios today are
$$ x = x_0 + \mu \left( e^{\lambda_8 t} - 1 \right) , \qquad y = y_0 + \frac{\mu}{k} \left( e^{\lambda_5 t} - 1 \right) . $$
Eliminate $\mu$, which differs from body to body:
$$ \frac{y - y_0}{x - x_0} = \frac{e^{\lambda_5 t} - 1}{k \left( e^{\lambda_8 t} - 1 \right)} . $$ {#eq:str-isochron}
The right side depends only on $t$. So bodies that formed at one time from one lead lie on a straight line through $(x_0, y_0)$, whatever their uranium. The slope of the line gives their age.
:::

In 1956 Clair Patterson measured the lead in three stony meteorites and two iron ones [@patterson1956]. The iron meteorites hold almost no uranium, so their lead is close to the lead of the start. The five points lie on one line, @fig:str-isochron. Its slope is 0.603. With today's half-lives and $k = 137.88$, @eq:str-isochron gives $t = \qty{4.51e9}{yr}$. Patterson, with the half-lives of his day, gave $\qty{4.55e9}{yr} \pm \qty{0.07e9}{yr}$. He also showed that lead from the floor of the ocean, a mix of the lead of the whole Earth, falls on the same line. So the Earth and the meteorites formed together.

::: figure fig:str-isochron {fig=a1-07-isochron width=0.8}
The lead isochron of Patterson [@patterson1956]. The ratio of lead-207 to lead-204 against that of lead-206 to lead-204, in three stony meteorites (Nuevo Laredo, Forest City and Modoc) and two iron meteorites (Henbury and Canyon Diablo). The solid line is the fit to the five points, of slope 0.603. The dashed lines show the slopes of @eq:str-isochron for ages of 3.0 and 6.0 billion years, through the lead of the iron meteorites.
:::

The ages have since become far more precise. The oldest solid grains of the Solar System, white inclusions in some meteorites, formed $\qty{4567.30e6}{yr} \pm \qty{0.16e6}{yr}$ ago [@connelly2012]. The Earth is about $\qty{4.54e9}{yr}$ old, to about 1 percent [@dalrymple2001]. Grains of the mineral zircon from Western Australia, $\qty{4.4e9}{yr}$ old, carry the mark of liquid water [@wilde2001]. The Sun formed with the Solar System, and for most of that time it has kept the Earth warm enough for liquid water.

That takes a great deal of energy. To shine at today's power for $t = \qty{4.57e9}{yr}$, the Sun must give out
$$ \frac{L_\odot t}{M_\odot} = \frac{\qty{3.828e26}{W} \times \qty{1.44e17}{s}}{\qty{1.988e30}{kg}} = \qty{2.8e13}{J/kg} $$
for each kilogram of its mass. Models of the Sun say that it was about 30 percent fainter when it was young [@gough1981], which lowers the need a little but does not change its size. This number is the test of every source of power.

## A chemical Sun

The first guess is a fire, which turns chemical energy into heat. Coal gives about $\qty{3e7}{J/kg}$ when it burns, counting only the mass of the coal. That is a large amount in daily life, and the next example shows how far it falls short.

::: example ex:str-coal (A Sun of coal)
Suppose that the Sun were made of coal that burns at the rate needed to send out $L_\odot = \qty{3.828e26}{W}$, and that the coal gives $\qty{3e7}{J/kg}$. Leave out the oxygen. Find how long it could shine.

The whole energy is $E = M_\odot \times \qty{3e7}{J/kg} = \qty{1.988e30}{kg} \times \qty{3e7}{J/kg} = \qty{6.0e37}{J}$. At the rate $L_\odot$ it lasts
$$ t = \frac{E}{L_\odot} = \frac{\qty{6.0e37}{J}}{\qty{3.828e26}{W}} = \qty{1.6e11}{s} , $$
or $\qty{4.9e3}{yr}$, as one year is $\qty{3.156e7}{s}$. The oxygen to burn the coal would add 2.7 times its mass and no more energy. So a real Sun of coal and oxygen would last less, about 1300 years.
:::

A Sun of coal lit when the pyramids of Egypt were built, about 4500 years ago, would be nearly burnt out today. No better fuel can save it, because the best chemical fuels give at most a few times more than coal for each kilogram. Why is chemistry so weak? A reaction moves electrons between atoms and gives a few electronvolts for each atom. But an atom of carbon holds 12 nucleons, so coal gives only $\qty{3e7}{J/kg} \times \const{m_p} = \qty{5.0e-20}{J}$, or $\qty{0.31}{eV}$, for each nucleon. The need of $\qty{2.8e13}{J/kg}$ is, for each nucleon, $\qty{2.8e13}{J/kg} \times \const{m_p} = \qty{4.6e-14}{J}$, or $\qty{0.29}{MeV}$. That is about a million times more than chemistry gives.

## A shrinking Sun

Gravity is the other source of heat that the nineteenth century knew. A stone that falls gains kinetic energy, and when it lands the energy becomes heat. A ball of gas that shrinks is like many stones falling together: each layer moves a little towards the centre, and the gas is heated. On 7 February 1854 Hermann von Helmholtz, in a lecture in Königsberg, proposed that the Sun shrinks and so turns gravitational energy into heat [@kragh2016]. He computed that if the diameter of the Sun shrank by one ten-thousandth, the heat would cover its losses for about 2100 years.

::: derivation der:str-contraction (The energy of a shrinking ball)
Take a ball of mass $M$ and radius $R$ with the same density $\rho$ throughout. Build it layer by layer, bringing each shell in from far away. When it has grown to the radius $r$, it holds $m(r) = \frac{4}{3}\pi r^3 \rho$. Bring the next shell, of the mass $\mathrm{d}m = 4\pi r^2 \rho\, \mathrm{d}r$, from far away to its surface. By @eq:gravitational-potential-energy, the potential energy changes by $-G m(r)\, \mathrm{d}m / r$. Add up all the shells:
$$ U = -\int_0^R \frac{G}{r} \cdot \frac{4}{3}\pi r^3 \rho \cdot 4\pi r^2 \rho \, \mathrm{d}r = -\frac{16\pi^2}{15} G \rho^2 R^5 = -\frac{3}{5} \frac{G M^2}{R} , $$
with $\rho = 3M/(4\pi R^3)$ in the last step. If the radius shrinks by $\mathrm{d}R$, the energy falls by $\frac{3}{5}GM^2\,\mathrm{d}R/R^2$. Not all of it can leave as light. A ball of gas that holds itself up against its weight must get hotter inside as it shrinks. A2 shows that half of the energy freed heats the gas, and half can be radiated. So a ball of luminosity $L$ that shrinks steadily needs
$$ L = \frac{3}{10} \frac{G M^2}{R^2} \left| \frac{\mathrm{d}R}{\mathrm{d}t} \right| . $$ {#eq:str-shrink-rate}
:::

For the Sun, @eq:str-shrink-rate gives $|\mathrm{d}R/\mathrm{d}t| = 10 L_\odot R_\odot^2/(3GM_\odot^2) = \qty{2.3e-6}{m/s}$, or $\qty{74}{m}$ a year. In a thousand years the radius would shrink by $\qty{74}{km}$, and the angular radius by $\qty{0.1}{″}$. No measurement of the nineteenth century could see that, so looking at the Sun could not rule the contraction out. Only the age of the Sun could test it.

How long can the squeeze last? Its time scale is the gravitational energy over the power. Leave out the factor that depends on the inside of the star, and define the **Kelvin-Helmholtz time**
$$ t_\mathrm{KH} = \frac{G M^2}{R L} . $$ {#eq:str-kh}

::: example ex:str-kh (The Kelvin-Helmholtz time of the Sun)
Find $t_\mathrm{KH}$ for the Sun. Then suppose that the Sun shrank from a thin cloud to its present size with a uniform density. Find how long it could have shone at today's power.

By @eq:str-kh,
$$ t_\mathrm{KH} = \frac{\const{G} \times (\qty{1.988e30}{kg})^2}{\qty{6.957e8}{m} \times \qty{3.828e26}{W}} = \qty{9.90e14}{s} = \qty{3.14e7}{yr} . $$
A uniform ball has $|U| = \frac{3}{5}GM^2/R$, and half of it was radiated, so the Sun could have shone for $\frac{3}{10} t_\mathrm{KH} = \qty{9.4e6}{yr}$.
:::

The real Sun is much denser at the centre than at the edge, so its gas fell farther and $|U|$ is larger than for a uniform ball. Models of the Sun give two to three times as much, and the time grows to some 20 to 30 million years. Helmholtz and Kelvin found about 20 million years [@kragh2016]. The factor in front of $t_\mathrm{KH}$ changes with the model, and it stays between about 0.3 and 1. The Kelvin-Helmholtz time says that gravity can feed the Sun for some tens of millions of years, and not for billions.

## Kelvin and the geologists

In 1862 William Thomson, later Lord Kelvin, took up the contraction. He wrote that it seems "on the whole most probable that the sun has not illuminated the earth for 100,000,000 years, and almost certain that he has not done so for 500,000,000 years" [@thomson1862sun]. In the same year he found an age of the Earth from its cooling. The heat that flows out through the crust, and the rise of the temperature with depth in mines, gave 20 to 400 million years. Later he narrowed it to 20 to 40 million years [@england2007].

The geologists and the biologists needed more. In 1859, in the first edition of *On the Origin of Species*, Charles Darwin looked at the Weald, a valley in the south of England. He estimated that its wearing away took about 300 million years [@darwin1859]. Evolution by natural selection needed long times, and Kelvin's physics seemed to forbid them. Kelvin's numbers came from physics that looked sound, so most physicists sided with him.

Yet his physics had two flaws. In 1895 the engineer John Perry showed that the inside of the Earth may carry heat better than its crust, for instance by slow flow. Then the cooling takes far longer, billions of years [@england2007]. In 1896 Henri Becquerel found radioactivity, and in 1903 Pierre Curie and Albert Laborde found that radium gives out heat without pause [@kragh2016]. Radioactive rocks heat the Earth from inside, and they also date it. In 1913 Arthur Holmes gave an age of 1.6 billion years from the decay of uranium [@dalrymple2001]. The ages kept growing until Patterson's, @fig:str-age-history.

::: figure fig:str-age-history {fig=a1-07-age-history width=1}
Estimates of the age of the Earth and of the time the Sun has shone, against the year of the estimate, on a log scale of time. Darwin's time for the Weald (1859) [@darwin1859]. Kelvin's ages of the Sun and of the cooling Earth (1862) and his later range (1897) [@thomson1862sun; @england2007]. Holmes (1913) [@dalrymple2001]; Patterson (1956) [@patterson1956]; the oldest grains of the Solar System (2012) [@connelly2012]. Bars show the ranges that the authors gave.
:::

Radioactivity saved the age of the Earth, but not the Sun. Rutherford proposed in 1905 that a few parts in a million of radium in the Sun would keep it shining [@kragh2016]. Radium decays with a half-life of 1600 years, and the spectrum of the Sun showed no sign of it. The Sun needed a source a million times richer than coal for each kilogram, and one made of the common elements of the stars.

## Eddington and the mass of atoms

In 1920 Francis Aston weighed atoms with his new mass spectrograph. He found that the atom of helium has the mass 4, in units where oxygen has 16, while hydrogen has 1.008 [@aston1920]. Four hydrogen atoms have the mass 4.032, and one helium atom 4.000. If four hydrogen atoms could join into one of helium, the mass $4.032 - 4.000 = 0.032$, or 0.8 percent of the mass, would disappear. By $E = mc^2$ (@eq:fst-rest-energy) it would come out as energy.

In August 1920 Arthur Eddington took this up in his address to the British Association in Cardiff [@eddington1920]. Suppose that the stars are made partly of hydrogen that slowly turns into helium. Then, he said, "if 5 per cent. of a star's mass consists initially of hydrogen atoms, which are gradually being combined to form more complex elements, the total heat liberated will more than suffice for our demands, and we need look no further for the source of a star's energy." Today's masses give 0.71 percent, not 0.8. For each kilogram of hydrogen that turns into helium, the energy is $0.0071\, c^2 = \qty{6.4e14}{J/kg}$, 21 million times that of coal. To give $\qty{2.8e13}{J/kg}$ of the whole Sun, $2.8 \times 10^{13} / 6.4 \times 10^{14} = 4.4$ percent of its mass must have turned into helium so far. That is close to the 5 percent of Eddington.

@fig:str-timescales sets the three sources side by side, each as the time it could feed the Sun at today's power.

::: figure fig:str-timescales {fig=a1-07-timescales width=1 interactive=str-timescales}
How long each source could keep the Sun shining at today's power, on a log scale of time in years. A Sun of coal lasts a few thousand years (@ex:str-coal), and the shrinking Sun tens of millions of years (@ex:str-kh). The fusion of hydrogen into helium in a tenth of its mass lasts about 10 billion years. The age of the Earth and of the oldest grains of the Solar System, 4.5 to 4.6 billion years, is marked for comparison [@connelly2012].
:::

Eddington knew where the energy could come from, but not how. Two protons repel each other, and at the temperature of the core they seemed far too slow to touch. Quantum physics, and Hans Bethe in 1939, gave the answer [@bethe1939]. The next section follows the reactions.

::: check chk:str-energy-source
1. In @eq:str-isochron, what is the slope of the line for a body that formed a short time ago, with $t$ near zero?
2. Why does the lead of iron meteorites mark the start of the line?
3. Coal gives $\qty{3e7}{J/kg}$. How much energy is that for each atom of carbon, in joules and in electronvolts? Take the mass of a carbon atom as $12\,m_\mathrm{u}$.
4. By how much does the Kelvin-Helmholtz time change if a star of the same mass and radius is ten times as luminous?
5. Why could the shrinking of the Sun by $\qty{74}{m}$ a year not be seen in the nineteenth century?
6. How much mass does the Sun turn into energy each second?
:::
