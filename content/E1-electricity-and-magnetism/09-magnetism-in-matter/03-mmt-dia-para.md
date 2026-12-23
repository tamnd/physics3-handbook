---
title: Diamagnetism and paramagnetism
---

Go back to the five objects on their threads in @fig:mmt-predict. Only the iron clip jumps to the magnet. The copper coin, the grape and the gold ring are pushed away, and the aluminium is pulled. These forces are so weak that a thread hides the effect. For such materials the susceptibility is tiny, and it can have either sign, as the measured values in @fig:mmt-chi-scale show. [Bismuth]{.idx key="bismuth"}, copper, water and most other substances have $\chi_m < 0$: their magnetization points against the field. Aluminium, platinum and oxygen have $\chi_m > 0$: their magnetization points along it. Iron is in another class, far off the scale.

::: figure fig:mmt-chi-scale {fig=e1-09-chi-scale width=1}
The size of the susceptibility of some materials at room temperature, on a log scale. Above the line, paramagnetic materials ($\chi_m > 0$); below it, diamagnetic ones ($\chi_m < 0$). Liquid oxygen is at $-200$ °C. Values from [@griffiths2017], Table 6.1. The susceptibility of iron is of the order of $10^3$ or more and depends on the field.
:::

The sign decides the force. A material with $\chi_m > 0$ is pulled toward a strong field, and a material with $\chi_m < 0$ is pushed away from it. So the [grape]{.idx sub="pushed by a magnet"} of @fig:mmt-opening, which is mostly water, moves away from the magnet. This section explains the two signs with the atoms of @sec:mmt-atoms, and then computes the force.

## Diamagnetism

The molecules of water have no moment that a magnet could turn, and still the magnet pushes the grape. The field itself gives each molecule a small moment, which points against the field. This response is **diamagnetism**, and all matter has it. In a material whose atoms have no moment of their own, such as water, it is the only response, and the material is diamagnetic. In copper the free electrons add a small paramagnetism, weaker than the diamagnetism, so copper is diamagnetic too.

::: derivation der:mmt-diamagnetic (The moment that a field adds to an orbit)
An electron goes round a nucleus on a circle of radius $r$ at the speed $v$. The pull of the nucleus, $F_\mathrm{e}$, keeps it on the circle: $F_\mathrm{e} = m_\mathrm{e} v^2/r$. Now a field $\mathbf{B}$ at right angles to the orbit is switched on, and we assume that the radius does not change. The magnetic force $-e\mathbf{v}\times\mathbf{B}$ has the size $evB$ and points along the radius: toward the centre or away from it, depending on the sense of the orbit. For the orbit of @fig:mmt-dia-orbit (a), it points toward the centre, so a larger force now keeps the electron on the same circle, and the electron must go faster:
$$ \frac{m_\mathrm{e}(v + \Delta v)^2}{r} = F_\mathrm{e} + e(v + \Delta v)B . $$
The change $\Delta v$ is small, so we keep only the terms of first order in $\Delta v$ and $B$: $2m_\mathrm{e} v\,\Delta v/r = evB$, or
$$ \Delta v = \frac{erB}{2m_\mathrm{e}} . $$
The moment of the orbit is $evr/2$ (@der:mmt-orbit-moment), so it changes by $er\,\Delta v/2$:
$$ \Delta m = \frac{e^2 r^2 B}{4m_\mathrm{e}} . $$ {#eq:mmt-dia-moment}
For this orbit the moment points against $\mathbf{B}$, so the change also points against $\mathbf{B}$. For the orbit of @fig:mmt-dia-orbit (b), which goes the other way, the force points away from the centre, the electron slows down, and its moment, which points along $\mathbf{B}$, becomes smaller. Again the change points against $\mathbf{B}$.
:::

::: figure fig:mmt-dia-orbit {fig=e1-09-dia-orbit width=1}
Two orbits of the same radius in a field $\mathbf{B}$ out of the page. (a) Counterclockwise: the magnetic force $F_\mathrm{B}$ adds to the pull $F_\mathrm{e}$ of the nucleus, and the electron speeds up. (b) Clockwise: $F_\mathrm{B}$ points out, and the electron slows down. In both cases the change $\Delta\mathbf{m}$ of the moment points into the page, against $\mathbf{B}$.
:::

So both senses of motion give a change of moment against the field. In an atom with no moment, the orbits of the two senses cancel before the field is switched on, but their changes add. How does the electron speed up? While the field grows, it changes the magnetic flux through the orbit, and a changing flux makes an electric field along the orbit that pushes the electron. Chapter 10 treats this effect, which is Faraday's law. It gives the same $\Delta v$, and it shows that the response opposes the change of the field, as Lenz's rule says.

The change is small. For $r = a_0$ and $B = \qty{1}{T}$, @eq:mmt-dia-moment gives $\Delta m = \qty{1.97e-29}{A.m^2}$, two millionths of a Bohr magneton.

::: estimate est:mmt-water-chi (The susceptibility of water)
In an atom or a molecule, the orbits point in all directions, and only the part of the orbit at right angles to $\mathbf{B}$ counts. The average of $r^2$ over this part is $2/3$ of the mean square distance of the electron from the nucleus, so on average each electron adds $-e^2 r^2 B/(6m_\mathrm{e})$. Take $r = a_0$ for each electron. Water has $\qty{3.34e28}{m^{-3}}$ molecules with 10 electrons each, so $n = \qty{3.34e29}{m^{-3}}$ electrons. Then $M = -n e^2 a_0^2 B/(6m_\mathrm{e})$, and with $B \approx \mu_0 H$,
$$ \chi_m = \frac{M}{H} = -\frac{\mu_0 n e^2 a_0^2}{6m_\mathrm{e}} = -5.5 \times 10^{-6} . $$
The measured value is $-9.0 \times 10^{-6}$.
:::

The sign and the size are right, which is good for a model with one guessed radius. The quantum theory of the atom gives the mean square radius of each electron. It also confirms the result of the model: the diamagnetic response of a closed shell does not depend on temperature, because it does not depend on how the atoms are turned.

## Paramagnetism

An atom with unpaired electrons has a moment of its own, of about one Bohr magneton. In a field, the energy of the moment, $U = -\mathbf{m}\cdot\mathbf{B}$, is lowest when it points along the field. If nothing else acted, all the moments would turn along the field. But the atoms collide and vibrate, and the thermal motion turns the moments in random directions. The result is a small net moment along the field, which grows with $B$ and falls with the temperature. This response is **paramagnetism**. It is larger than the diamagnetism of the same atoms, so the material is paramagnetic.

How large is the net moment? At $\qty{1}{T}$ the energy $\mu_\mathrm{B} B$ of a moment of one Bohr magneton is $\qty{9.27e-24}{J}$, and at room temperature the thermal energy $k_\mathrm{B}T$ is $\qty{4.05e-21}{J}$, 440 times more. So the moments point almost at random, with only a small excess along the field.

::: derivation der:mmt-curie (Curie's law)
Thermal physics gives the chance that a system at the temperature $T$ is in a state of energy $U$: it is proportional to the [Boltzmann factor]{.idx} $\mathrm{e}^{-U/(k_\mathrm{B}T)}$. Take a simple model in which each moment points either along $\mathbf{B}$, with $U = -mB$, or against it, with $U = +mB$. The chances of the two states are in the ratio $\mathrm{e}^{x} : \mathrm{e}^{-x}$, with $x = mB/(k_\mathrm{B}T)$. The mean moment along $\mathbf{B}$ is
$$ \langle m_z\rangle = m\,\frac{\mathrm{e}^{x} - \mathrm{e}^{-x}}{\mathrm{e}^{x} + \mathrm{e}^{-x}} = m\tanh x . $$
For $x \ll 1$, as at room temperature, $\tanh x$ is close to $x$, and $\langle m_z\rangle = m^2 B/(k_\mathrm{B}T)$. Moments that can point in any direction give one third of this, because only one of the three directions in space is along the field (an exercise of this chapter works out the average). With $n$ moments per volume, $M = n\langle m_z\rangle$, and with $B \approx \mu_0 H$,
$$ \chi_m = \frac{\mu_0 n m^2}{3k_\mathrm{B}T} = \frac{C}{T} . $$ {#eq:mmt-curie}
The [Curie constant]{.idx} $C = \mu_0 n m^2/(3k_\mathrm{B})$ depends on the material.
:::

::: law law:mmt-curie (Curie's law) {evidence=xp:mmt-curie lean="none: an empirical law; the evidence is the measurements of Curie and the later measurements on paramagnetic gases and salts"}
In a weak field, and at temperatures where the thermal energy is much larger than the magnetic energy of the moments, the susceptibility of a paramagnetic material is inversely proportional to the absolute temperature:
$$ \chi_m = \frac{C}{T} . $$
:::

::: experiment xp:mmt-curie (Curie's measurements)
In his doctoral work, Pierre Curie measured the force on small samples in the field of an electromagnet with a torsion balance, at temperatures from room temperature to above 1000 °C [@curie1895]. For oxygen gas, between room temperature and about 450 °C, he found that the product of the susceptibility and the absolute temperature stayed constant within his uncertainty. He found that the susceptibility of most diamagnetic bodies, such as water, did not change with temperature, and that iron lost its strong magnetism above a definite temperature.
:::

::: example ex:mmt-oxygen (The susceptibility of oxygen)
An oxygen molecule has two unpaired electrons. Quantum theory gives it the effective moment $m = 2\sqrt{2}\,\mu_\mathrm{B} = 2.83\,\mu_\mathrm{B}$ to use in @eq:mmt-curie. Find $\chi_m$ of oxygen gas at $\qty{1}{atm}$ and 20 °C.

*Estimate.* The number per volume of a gas is about $2.5 \times 10^{25}$ per cubic metre; $\mu_0 n m^2/(3k_\mathrm{B}T)$ is about $10^{-6} \times 2.5 \times 10^{25} \times 7 \times 10^{-46}/(1.2 \times 10^{-20})$, about $1.5 \times 10^{-6}$.

*Solution.* The number of molecules per volume is
$$ n = \frac{p}{k_\mathrm{B}T} = \qty{2.50e25}{m^{-3}} , $$
with $p = \const{atm}$ and $T = \qty{293.15}{K}$. The moment is $m = \qty{2.62e-23}{A.m^2}$. Then
$$ \chi_m = \frac{\mu_0 n m^2}{3k_\mathrm{B}T} = 1.78 \times 10^{-6} . $$

*Check.* The measured value is $1.9 \times 10^{-6}$ (@fig:mmt-chi-scale), 6 % more. The sign and the size are right.
:::

@fig:mmt-curie shows the law for oxygen in a closed bottle, where $n$ stays fixed when the temperature changes. Halve the absolute temperature and $\chi_m$ doubles. The plot of $1/\chi_m$ against $T$ is a straight line through the origin, the form in which such data are tested. Liquid oxygen has $\chi_m = 3.9 \times 10^{-3}$: it is much colder, and it has about 850 times more molecules per volume. A strong magnet can hold a stream of [liquid oxygen]{.idx} between its poles.

::: figure fig:mmt-curie {fig=e1-09-curie width=1}
Curie's law for oxygen gas in a closed bottle, with $n = \qty{2.50e25}{m^{-3}}$ and $m = 2.83\,\mu_\mathrm{B}$. (a) $\chi_m$ against $T$. (b) $1/\chi_m$ against $T$: a straight line, which would pass through the origin. The curve and the line are the law; the dot is the one measured value at $\qty{293}{K}$ from [@griffiths2017].
:::

## The force on a weak material

A magnet pulls a paramagnetic body and pushes a diamagnetic one. Now we compute how hard.

::: derivation der:mmt-force-linear (The force on a small body of linear material)
A small body of volume $V$ and susceptibility $\chi_m$, with $|\chi_m| \ll 1$, sits in a field $B$ that changes along $z$. The field gives it the moment $m = MV = \chi_m H V = \chi_m V B/\mu_0$. This moment is caused by the field and grows with it, so its energy is half of $-mB$: raising the field from 0 to $B$ costs $-\int_0^B m\,\mathrm{d}B' = -\chi_m V B^2/(2\mu_0)$. So
$$ U = -\frac{\chi_m V B^2}{2\mu_0} , \qquad F_z = -\frac{\mathrm{d}U}{\mathrm{d}z} = \frac{\chi_m V}{\mu_0}\,B\,\frac{\mathrm{d}B}{\mathrm{d}z} . $$ {#eq:mmt-force-linear}
For $\chi_m > 0$ the force points toward the stronger field; for $\chi_m < 0$, toward the weaker field.
:::

The force depends on $B\,\mathrm{d}B/\mathrm{d}z$, not only on $B$: a uniform field pushes nothing. The force is also independent of the direction of $\mathbf{B}$, so the north pole and the south pole of a magnet act the same way. This answers the last question of the prediction.

::: estimate est:mmt-grape (The push on a grape)
A grape of diameter $\qty{22}{mm}$ sits $\qty{3}{mm}$ above a stack of four NdFeB discs, each $\qty{10}{mm}$ across and $\qty{5}{mm}$ thick (@fig:mmt-grape-force). On the axis, the field is $B_\mathrm{s} = \qty{0.30}{T}$ at the bottom of the grape and falls to $\qty{0.03}{T}$ at its middle. Think of the grape as a set of thin columns along the axis. For a column of cross-section $A$, @eq:mmt-force-linear gives the force $(\chi_m A/\mu_0)\,B\,\mathrm{d}B$ on each piece of length $\mathrm{d}z$, and the sum over the column is $\chi_m A (B_\mathrm{top}^2 - B_\mathrm{s}^2)/(2\mu_0)$. The field at the top is nearly zero. The field is strong only over about the area of the face of the magnet, so take $A = \qty{1}{cm^2}$, and $\chi_m = -9.0 \times 10^{-6}$, the value for water. The size of the push is
$$ F = \frac{|\chi_m| A B_\mathrm{s}^2}{2\mu_0} = \qty{3.2e-5}{N} . $$
:::

::: figure fig:mmt-grape-force {fig=e1-09-grape-force width=1}
(a) A stack of four disc magnets and a grape $\qty{3}{mm}$ above it, to scale. (b) The field on the axis of the stack against the height $z$ above its top face, from the formula for a uniformly magnetized cylinder with $\mu_0 M = \qty{1.28}{T}$. The band marks the heights that the grape fills. The field is $\qty{0.30}{T}$ at the bottom of the grape and falls tenfold by its middle.
:::

The weight of a grape of $\qty{5}{g}$ is $\qty{0.049}{N}$, 1500 times more. A grape on a table does not move. But a grape on a straw balance on a pin, as in @fig:mmt-opening, turns with almost no friction, and the push of the magnet turns it slowly away. The lab of this chapter does this experiment.

::: example ex:mmt-frog (The field that floats a frog)
In 1997 [Berry]{.idx key="Berry, Michael"} and [Geim]{.idx key="Geim, Andre"} floated a live frog in the bore of a magnet with a field of about $\qty{16}{T}$ at its centre [@berry1997]. A [frog]{.idx sub="floating in a magnet"} is mostly water. Find the value of $B\,\mathrm{d}B/\mathrm{d}z$ at which water floats.

*Estimate.* With $B$ of about $\qty{10}{T}$ and a fall to zero over about $\qty{0.1}{m}$, $B\,\mathrm{d}B/\mathrm{d}z$ is about $10 \times 10/0.1 = 10^3$ in $\mathrm{T^2/m}$.

*Solution.* A piece of water of volume $V$ floats when the upward magnetic force of @eq:mmt-force-linear equals its weight $\rho V g$:
$$ \frac{|\chi_m| V}{\mu_0}\,B\left|\frac{\mathrm{d}B}{\mathrm{d}z}\right| = \rho V g . $$
The volume cancels, so every piece of the frog floats at the same place:
$$ B\left|\frac{\mathrm{d}B}{\mathrm{d}z}\right| = \frac{\mu_0\rho g}{|\chi_m|} = \qty{1.37e3}{T^2/m} , $$
with $\rho = \qty{1000}{kg/m^3}$ and $\chi_m = -9.0 \times 10^{-6}$.

*Check.* The stack of magnets of @est:mmt-grape gives $B\,|\mathrm{d}B/\mathrm{d}z| = \qty{24}{T^2/m}$ at the bottom of the grape, about 60 times too small. A floating frog needs a magnet of a laboratory for strong fields.
:::

@fig:mmt-frog shows this for a model coil with $\qty{16}{T}$ at its centre. The field pushes water up most strongly near the top end of the coil, where the field is still strong and falls fast. Water floats where $-B\,\mathrm{d}B/\mathrm{d}z$ crosses the level $\qty{1.37e3}{T^2/m}$ on its falling side, $\qty{7}{cm}$ above the centre in this model. There, a frog that rises feels less push and sinks back, and a frog that sinks feels more push. Berry and Geim also show why the frog is stable to the side [@berry1997]. For the frog it is like free fall, because every part of it floats in the same way.

::: figure fig:mmt-frog {fig=e1-09-frog width=1}
A model of a magnet that floats a frog: a thin solenoid of radius $\qty{3}{cm}$ and length $\qty{12}{cm}$ with $\qty{16}{T}$ at its centre. The real magnet is a thick coil, so the numbers show only the size of the effect. (a) $B$ on the axis against the height $z$ above the centre. (b) $-B\,\mathrm{d}B/\mathrm{d}z$ against $z$, with the level at which water floats (dashed). The dot marks the stable point, at $z = \qty{7.1}{cm}$, where $B = \qty{5.6}{T}$.
:::

::: check chk:mmt-dia-para
1. Copper and aluminium are both metals that are not magnetic in daily life. Which is pulled by a strong magnet, and which is pushed?
2. Why does the diamagnetic response of every orbit point against the field, whichever way the electron goes?
3. A paramagnetic salt has $\chi_m = 3.0 \times 10^{-4}$ at $\qty{300}{K}$. What is it at $\qty{100}{K}$, if it follows Curie's law?
4. Does a diamagnetic body move toward the north pole of a magnet or toward its south pole? Why?
:::
