---
title: Weighing the Earth
---

How do you weigh the Earth? You cannot put it on a scale. Its field at the surface gives only the product $GM_\oplus = g_\text{s}R_\oplus^2$, and the orbits of satellites give the same product to many digits. For the mass $M_\oplus$ by itself, or the [mean density of the Earth]{.idx key="density of the Earth"}, we must know $G$. That means that we must measure the pull between two bodies of known mass in a laboratory. @ex:two-balls showed how small this pull is, about a thousand millionth of the weight of the bodies. [Henry Cavendish]{.idx key="Cavendish, Henry"} measured it in 1798 with a balance that [John Michell]{.idx key="Michell, John"} had designed and built [@cavendish1798]. This section explains his balance, finds $G$ from it, and tells why $G$ is still the least well known of the fundamental constants.

## The torsion balance

To feel a tiny force, you need something that gives way easily. Hang a light rod at its middle from a thin vertical wire, with a small ball at each end of the rod. This is a **torsion balance**. When a torque turns the rod by the angle $\theta$ about the wire, the wire twists, and it pushes back with the torque
$$ \tau = -\kappa\theta , $$ {#eq:torsion-torque}
where $\kappa$ is the torsion constant of the wire. A long thin wire has a small $\kappa$, so a small torque gives a large angle.

You do not need to know the wire to find $\kappa$. Turn the rod a little and let it go. With @eq:torsion-torque the rotation law of Chapter 8, $\tau = I\alpha$, gives $I\ddot\theta = -\kappa\theta$, the equation of simple harmonic motion. The rod swings about its rest position with the period
$$ T = 2\pi\sqrt{\frac{I}{\kappa}} , \qquad \text{so} \qquad \kappa = \frac{4\pi^2 I}{T^2} . $$ {#eq:torsion-period}
Here $I$ is the moment of inertia of the rod and the small balls about the wire. For two small balls of mass $m$ at the ends of a rod of length $L$, with the mass of the rod left out, $I = 2m(L/2)^2 = \tfrac12 mL^2$. So the period, a time that a clock measures well, gives the torsion constant.

## The experiment of Cavendish

Cavendish used a wooden rod about \qty{1.8}{m} long, with a lead ball about \qty{5}{cm} across at each end. Two large lead balls, about \qty{30}{cm} across and of about \qty{158}{kg} each, hung outside the case of the balance [@cavendish1798]. @fig:torsion-balance shows the plan. The large balls stood near the small ones on opposite sides, so that their two pulls made a torque in one sense. The rod turned until the twist of the wire balanced this torque. Then Cavendish moved the large balls to the other side of the small ones, and the rod turned the other way. Half of the change of the angle is the deflection $\theta$. The rod also swung about its new position, and the swings gave the period. He watched the rod through telescopes from outside the closed room, because the warmth of his body made currents in the air that moved the rod more than gravity did.

::: figure fig:torsion-balance {fig=m1-11-torsion-balance width=1}
The torsion balance of Cavendish, not to scale. (a) From the side: the wire holds the rod with the small balls $m$; the large balls $M$ hang from a frame that turns about the same axis. (b) From above: each large ball pulls the near small ball with the force $GMm/r^2$. The two forces make a torque that turns the rod by the angle $\theta$, until the twist of the wire balances it. Moving the large balls to the dashed positions turns the rod the other way.
:::

::: derivation der:cavendish-g (G from the torsion balance) {lean="none: a model of the measurement, not a theorem"}
Each large ball of mass $M$ pulls the small ball near it with the force $F = GMm/r^2$, where $r$ is the distance between their centres. The two forces are at right angles to the rod, at the distance $L/2$ from the wire, in the same sense of rotation. Their torque is $2F \cdot L/2 = GMmL/r^2$. At rest this torque balances the twist of the wire: $\kappa\theta = GMmL/r^2$. Put in $\kappa$ from @eq:torsion-period with $I = \tfrac12 mL^2$:
$$ \frac{4\pi^2}{T^2}\,\frac{mL^2}{2}\,\theta = \frac{GMmL}{r^2} , $$
and solve for $G$:
$$ G = \frac{2\pi^2 L r^2\,\theta}{M\,T^2} . $$ {#eq:cavendish-g}
:::

The mass $m$ of the small balls drops out, as the mass of a falling body drops out of its acceleration. @eq:cavendish-g leaves out two smaller effects, and Cavendish corrected for both. The first is the pull of each large ball on the small ball at the far end of the rod. The second is the pull of the large balls on the rod and its case. @fig:cavendish-far-ball shows the first effect to scale.

::: figure fig:cavendish-far-ball {fig=m1-11-cavendish-far-ball width=1 alt="A plan of the torsion balance to scale: a rod 1.86 metres long with a small ball at each end. A large ball sits 0.225 metres from each small ball, on opposite sides. An arrow at each small ball points to the near large ball, at right angles to the rod. A dashed line goes from the left small ball to the far large ball, 1.87 metres away, at 6.9 degrees to the rod. A short arrow along it marks the far pull, 0.014 F."}
The plan of the balance of @ex:cavendish-twist, to scale: the rod with $L = \qty{1.86}{m}$, small balls \qty{5}{cm} and large balls \qty{30}{cm} across, and $r = \qty{0.225}{m}$. Each large ball pulls the near small ball with $F$ at right angles to the rod. It also pulls the small ball at the far end, at the distance $d = \qty{1.87}{m}$. This far pull is $(r/d)^2F = 0.014F$, at $6.9^\circ$ to the rod. Only its part at right angles to the rod, $(r/d)^3F$, makes a torque, in the other sense. So the far pull makes the torque smaller by 0.17 percent. The arrows show directions, not sizes.
:::

::: example ex:cavendish-twist (How far the rod turns)
Take numbers of the size of the balance of Cavendish: $L = \qty{1.86}{m}$, $r = \qty{0.225}{m}$, $M = \qty{158}{kg}$, and the period $T = \qty{420}{s}$, that is 7 minutes. Find the deflection $\theta$ that @eq:cavendish-g predicts with $G = \const[3]{G}$, and the distance that an end of the rod moves.

*Solution.* Solve @eq:cavendish-g for $\theta$:
$$ \theta = \frac{G M T^2}{2\pi^2 L r^2} = \qty{1.00e-3}{rad} , $$
about $0.06^\circ$. The end of the rod, at $L/2$ from the wire, moves by $s = \theta L/2 = \qty{0.93}{mm}$. @fig:cavendish-swing shows how the rod moves with these numbers.

*Check.* A shift of less than a millimetre at the end of a rod of nearly two metres is small but not hard to read with a scale and a telescope. The long period makes it possible: by @eq:cavendish-g, $\theta$ grows as $T^2$, so a weaker wire gives a larger deflection. The price is that the rod needs many minutes to settle, and small currents of air or changes of temperature move it in that time.
:::

::: figure fig:cavendish-swing {fig=m1-11-cavendish-swing width=1 alt="A graph of the angle of the rod, in milliradians, against the time in minutes. Before time zero the rod rests at plus 1. At time zero the large balls move to the other side. The rod then swings between plus 1 and minus 3, about a new rest position at minus 1, with a period of 7 minutes. Dashed lines mark the two rest positions, 2 theta apart."}
The angle of the rod against the time, for the numbers of @ex:cavendish-twist: $\theta = \qty{1.00e-3}{rad}$ and $T = \qty{420}{s}$. Before $t = 0$ the rod rests at $+\theta$. At $t = 0$ the large balls move to the other side, and the rest position moves to $-\theta$. The rod swings about the new rest position, between $+\theta$ and $-3\theta$. The middle of the turning points gives the rest position, and the time between two peaks gives $T$. The change of the rest position is $2\theta$. The drawing leaves out the damping of the swings.
:::

## The density of the Earth

Cavendish did not state his result as a value of $G$. He compared the pull of the large balls with the pull of the Earth on the same small balls, and found the density of the Earth relative to water. The two forms are the same result. For a spherical Earth of mean density $\rho$, $g_\text{s} = GM_\oplus/R^2$ with $M_\oplus = \tfrac43\pi R^3\rho$, so
$$ \rho = \frac{3g_\text{s}}{4\pi G R} \qquad\text{and}\qquad G = \frac{3g_\text{s}}{4\pi \rho R} . $$ {#eq:density-earth}

Cavendish made 29 measurements. @fig:cavendish-29-values shows them, as Stigler gives them in a table [@stigler1977]. Their mean is 5.448 times the density of water, and their standard deviation is 0.22. So the standard uncertainty of the mean is $0.22/\sqrt{29} = 0.041$, and the result is
$$ \rho = \qty{5448(41)}{kg/m^3} . $$
Cavendish printed 5.48 as his mean. With the third value, 4.88, read as 5.88, the mean of the 29 numbers is 5.48. So the printed mean contains a slip of arithmetic. The mean of his own values is 5.448.

::: figure fig:cavendish-29-values {fig=m1-11-cavendish-29-values width=0.9}
The 29 values of the density of the Earth, relative to water, that Cavendish measured in 1798, in their order [@cavendish1798; @stigler1977]. The solid line is their mean, 5.448, and the band is one standard uncertainty of the mean, 0.041, on each side. The dashed line is the value of today, 5.513. After the sixth value Cavendish changed to a stiffer wire.
:::

::: example ex:g-from-cavendish (G from the density of Cavendish)
Find $G$ from the mean density $\rho = \qty{5448}{kg/m^3}$ of Cavendish, with $g_\text{s} = \const{g}$ and $R = \const{R_E_mean}$, and compare with the value of today.

*Solution.* By @eq:density-earth,
$$ G = \frac{3g_\text{s}}{4\pi \rho R} = \qty{6.75e-11}{m^3 kg^-1 s^-2} . $$
The relative uncertainty of $\rho$, $0.041/5.448 = 0.75$ percent, gives $G$ the same relative uncertainty, $\qty{0.05e-11}{m^3 kg^-1 s^-2}$.

*Check.* The value of today is $\const[3]{G}$. The result of Cavendish is 1.1 percent too large, about 1.4 times its uncertainty. That is a good agreement for a measurement of 1798. The mean density of the Earth today, from $GM_\oplus$ and the volume of the Earth, is \qty{5513}{kg/m^3}. It is twice the density of the rocks at the surface, so the inside of the Earth must be much denser than its crust, as the dense core of @fig:field-inside-earth shows.
:::

The 29 values are the data of @lab:cavendish.

## G today

Since 1798 many laboratories have measured $G$, with torsion balances, with pendulums, with beams that tilt and with clouds of cold atoms in free fall. The [CODATA]{.idx} adjustment of 2022 gives
$$ G = \const[full]{G} , $$
a relative standard uncertainty of 2.2 parts in $10^5$ [@mohr2025]. The masses of the electron and the proton are known to about 3 parts in $10^{10}$, more than ten thousand times better. Three facts make $G$ hard to measure.

- The force is tiny. Between bodies on a table the pull is of the order of $10^{-9}$ of their weight. So small forces from currents of air, electric charges, magnets and changes of temperature compete with it.
- Nothing screens gravity. Every mass near the balance, the walls, the person who reads it and the water in the ground, pulls the balls too. The experimenters must compute or cancel all these pulls.
- A real wire is not a perfect spring. Its torsion constant changes a little with the speed of the twist, so the $\kappa$ found from the period is not exactly the $\kappa$ of a slow deflection.

Even the best experiments of the last decades differ from each other by more than their stated uncertainties. CODATA therefore makes the uncertainties of the measurements larger before it averages them [@mohr2025]. So the uncertainty of $G$ is not set by any one experiment. It reflects the disagreement between them.

::: check chk:cavendish
1. Two torsion balances are the same except that the wire of the second one has a four times larger $\kappa$. How do their periods and their deflections compare?
2. Why does the mass $m$ of the small balls not appear in @eq:cavendish-g?
3. The mean density of the Earth is \qty{5.5e3}{kg/m^3}, and rocks at the surface have about \qty{2.7e3}{kg/m^3}. What does this tell you about the inside of the Earth?
4. If $G$ were 1 percent larger than we think, which of these would change: the measured $g$, the value of $GM_\oplus$ from satellites, the value of $M_\oplus$?
:::
