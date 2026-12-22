---
title: The ratio of the units
---

To measure a speed, you usually watch something move and take a ruler and a clock. The speed of this section was found without that. We know $\varepsilon_0$ from the force between charges at rest and $\mu_0$ from the force between currents. In @sec:mxw-conservation $1/\sqrt{\mu_0\varepsilon_0}$ turned out to be a speed. In 1856, before Maxwell wrote his equations, [Wilhelm Weber]{.idx key="Weber, Wilhelm"} and [Rudolf Kohlrausch]{.idx key="Kohlrausch, Rudolf"} measured this speed with a [Leyden jar]{.idx}, a large ball and a [galvanometer]{.idx}. In this section we see what they measured, read their data, and follow the step that Maxwell took from their number.

## Two ways to measure one charge

In the 1850s there were two ways to say how large a charge is. The first way uses the force between charges at rest, as in Chapter 1: the electrostatic unit of charge is the charge that repels an equal charge \qty{1}{mm} away with the unit of force. The second way uses the magnetic effect of a moving charge. The magnetic unit of current is fixed by the force that the current makes, and a current of one magnetic unit that flows for \qty{1}{s} carries one magnetic unit of charge. @fig:mxw-two-units shows the two ways. Weber and Kohlrausch asked how many [electrostatic units]{.idx key="electrostatic unit"} there are in one magnetic unit of charge.

::: figure fig:mxw-two-units {fig=e1-12-two-units width=1}
One charge, two units. (a) At rest: two equal charges at the distance $r$ repel, and the force fixes the electrostatic unit. (b) In motion: two wires with equal currents attract, the force fixes the magnetic unit of current, and the charge that flows in the time $t$ is $q_\mathrm{m} = I_\mathrm{m}t$.
:::

::: derivation der:mxw-units-ratio (The ratio of the two units is a speed)
In SI, two charges $q$ at the distance $r$ repel with $F = q^2/(4\pi\varepsilon_0 r^2)$. The electrostatic system wrote the same force as $F = q_\mathrm{s}^2/r^2$, with no constant. So the number that measures the charge in that system is
$$ q_\mathrm{s} = \frac{q}{\sqrt{4\pi\varepsilon_0}} . $$
Two long parallel wires with the current $I$ at the distance $d$ attract with the force per length $\mu_0 I^2/(2\pi d)$ (@eq:bsv-parallel-force). The magnetic system wrote it as $2I_\mathrm{m}^2/d$, again with no constant. So $I_\mathrm{m} = I\sqrt{\mu_0/(4\pi)}$, and the charge carried by this current in a time $t$ is measured by
$$ q_\mathrm{m} = I_\mathrm{m}t = q\sqrt{\frac{\mu_0}{4\pi}} . $$
For the same charge $q$ the ratio of the two numbers is
$$ \frac{q_\mathrm{s}}{q_\mathrm{m}} = \frac{1}{\sqrt{4\pi\varepsilon_0}}\sqrt{\frac{4\pi}{\mu_0}} = \frac{1}{\sqrt{\mu_0\varepsilon_0}} . $$ {#eq:mxw-units-ratio}
*Units.* With lengths in millimetres, masses in milligrams and times in seconds, a force is $\mathrm{mg\,mm/s^2}$. Then $q_\mathrm{s} = r\sqrt{F}$ has the unit $\mathrm{mg^{1/2}\,mm^{3/2}\,s^{-1}}$. The current $I_\mathrm{m} = \sqrt{(F/L)\,d/2}$ is the square root of a force, $\mathrm{mg^{1/2}\,mm^{1/2}\,s^{-1}}$, so $q_\mathrm{m} = I_\mathrm{m}t$ has the unit $\mathrm{mg^{1/2}\,mm^{1/2}}$. Their ratio has the unit $\mathrm{mm/s}$: it is a speed.
:::

So measure one charge twice, by a force on charges at rest and by a force on currents. The ratio of the two numbers is the speed $1/\sqrt{\mu_0\varepsilon_0}$. Nothing in the experiment moves at this speed, and light has no part in the result.

## The measurement of 1856

::: experiment xp:mxw-weber-kohlrausch (Weber and Kohlrausch measure the ratio of the units)
[Weber and Kohlrausch]{.idx key="Weber-Kohlrausch experiment"} charged a small Leyden jar and touched its knob to a large ball, about 13 inches across, covered with tin foil (@fig:mxw-wk-apparatus). The ball took a known fraction of the charge. They then let the charge left in the jar flow to earth through a galvanometer coil of 5635 turns, through two long tubes of water that slowed the discharge. The current lasted a short time compared with the swing of the magnetized needle, so the needle got a kick. Its first swing $\varphi$, read with a mirror and a scale, measured the charge that passed. At the same time they touched the large ball to the fixed ball of a large [torsion balance]{.idx}. The force between this ball and a movable ball gave the charge in the electrostatic unit, and so the charge $E$ that went through the coil. From the constants of the galvanometer they found the time $\tau = A\varphi$, with $A = \qty{0.020915}{s}$. A current of one magnetic unit must flow through the coil for this time to give the same kick. So $E/\tau$ is the number of electrostatic units of charge in one magnetic unit [@weber1856; @assis2003]. [Assis]{.idx key="Assis, Andre Koch Torres"} gives an English translation of the paper.
:::

::: figure fig:mxw-wk-apparatus {fig=e1-12-wk-apparatus width=1}
The measurement of Weber and Kohlrausch, drawn as a diagram and not to scale. (a) A charged Leyden jar shares its charge with a large ball; the ball then shares its charge with the fixed ball of a torsion balance, where the force on a movable ball measures it. (b) The charge left in the jar flows to earth through tubes of water and a coil of many turns. The needle in the coil gets a kick, and its first swing $\varphi$ is read with a mirror and a scale.
:::

The five runs are in the data set `weber-kohlrausch1856`. The charge $E$ is in the electrostatic unit of the millimetre, milligram and second, and $E/\tau$ is in millimetres per second; the last column gives it in metres per second.

| Run | $E$ ($10^6$ units) | $\varphi$ (mrad) | $\tau$ ($10^{-4}$ s) | $E/\tau$ ($10^8$ m/s) |
| --- | --- | --- | --- | --- |
| 1 | 36.06 | 5.709 | 1.194 | 3.020 |
| 2 | 41.94 | 6.214 | 1.300 | 3.226 |
| 3 | 49.70 | 7.495 | 1.568 | 3.170 |
| 4 | 44.35 | 7.076 | 1.480 | 2.997 |
| 5 | 49.66 | 7.596 | 1.589 | 3.125 |

::: example ex:mxw-wk-speed (The speed from the runs of 1856)
Find the speed from run 1, then the mean of the five runs with its uncertainty, and compare it with the speed of light.

*Run 1.* $\tau = A\varphi = \qty{0.020915}{s} \times 0.0057087 = \qty{1.194e-4}{s}$. Then $E/\tau = 36.06 \times 10^6\ \text{units}/\qty{1.194e-4}{s} = 3.020 \times 10^{11}$ units per second, which is $3.020 \times 10^{11}\ \mathrm{mm/s} = \qty{3.020e8}{m/s}$ by @eq:mxw-units-ratio.

*The mean.* The five values of the table have the mean $\qty{3.108e8}{m/s}$ and the standard deviation $\qty{0.098e8}{m/s}$. The standard error of the mean is $0.098/\sqrt5 = 0.044$, in units of $10^8$ m/s, so
$$ \frac{1}{\sqrt{\mu_0\varepsilon_0}} = \qty{3.108(44)e8}{m/s} . $$
*Comparison.* Today's value is $\const[4]{c}$. The mean of 1856 is 3.7 percent higher, about 2.5 standard errors. So the runs share an error that their scatter does not show, for example in the constant $A$ of the galvanometer or in the charge on the balls of the torsion balance. Yet the number is within a few percent of the speed of light, from a jar, a ball and a coil (@fig:mxw-wk-runs).
:::

::: figure fig:mxw-wk-runs {fig=e1-12-wk-runs width=0.8}
The five runs of Weber and Kohlrausch: $E/\tau$ for each run, and their mean with its standard error. The horizontal line is today's speed of light. The runs scatter by about 3 percent, and the mean lies above the line by more than its error bar.
:::

Weber and Kohlrausch printed $E/(2\tau)$, half of our number, with the mean $155\,370 \times 10^6$ mm/s. In their picture of a current, positive electricity flows one way and an equal amount of negative electricity flows the other way, so only half the charge that a unit current moves is positive. Today we know that in a metal only the electrons move, and the whole charge counts. Maxwell used the full ratio, $310\,740\,000$ m/s. It differs from our mean in the last digit, because Weber and Kohlrausch rounded each value before they took the mean.

## Maxwell's step

In 1861 Maxwell found that waves in his model of the field would move at the speed $1/\sqrt{\mu_0\varepsilon_0}$, in modern terms. He saw that the ratio of Weber and Kohlrausch was close to the [speed of light]{.idx sub="and the ratio of the units"}. In his paper of 1865 he put the numbers side by side [@maxwell1865]:

| Measurement | Speed (m/s) |
| --- | --- |
| Light, Fizeau, 1849 | 314 858 000 |
| Light, from the aberration of starlight | 308 000 000 |
| Light, Foucault, 1862 | 298 000 000 |
| Ratio of the units, Weber and Kohlrausch, 1856 | 310 740 000 |

He wrote of the electric measurement: "The only use made of light in the experiment was to see the instruments". The two kinds of measurement agreed as well as the measurements of light agreed with each other (@fig:mxw-maxwell-1865). Maxwell drew the conclusion: "light is an electromagnetic disturbance propagated through the field according to electromagnetic laws." Chapter 13 makes this precise.

::: figure fig:mxw-maxwell-1865 {fig=e1-12-maxwell-1865 width=0.8}
The table of Maxwell's paper of 1865 as a graph. The three measurements of light spread over about 6 percent, and the ratio of the units of Weber and Kohlrausch lies among them. The table gives no uncertainties; the bar on the ratio is the standard error of the five runs (@fig:mxw-wk-runs). The dashed line is today's exact value of $c$.
:::

After Maxwell both kinds of measurement went on, and @fig:mxw-c-history follows them. Light was timed over a known path with a toothed wheel and then with turning mirrors [@fizeau1849; @foucault1862; @michelson1880; @michelson1935]. The ratio of the units was measured with capacitors whose capacitance could be computed from their shape [@rosa1907]. After 1945 microwave methods took over [@essen1950; @froome1958], and in 1972 the frequency and the wavelength of one laser were measured separately, which gave $c$ to four parts in a billion [@evenson1972]. The best value was then limited by the metre itself. So in 1983 the [metre]{.idx key="metre!definition of"} was defined from the second and the speed of light, and $c = \const{c}$ became exact [@cgpm1983].

::: figure fig:mxw-c-history {fig=e1-12-c-history width=1}
The measurements of the speed of light and of the ratio of the units from 1849 to 1983, on a log axis of the relative uncertainty. Filled dots give the uncertainty that the authors stated; Fizeau stated none. Open circles give how far each value lies from today's exact value. Where the circle lies above the dot, the stated uncertainty was too small. Before about 1940 the stated uncertainties are largest errors or mean deviations, not standard errors.
:::

Look at the open circles in @fig:mxw-c-history. Until 1950 most of them lie above their dots: the values were further from the truth than their authors thought. The value of [Rosa]{.idx key="Rosa, E. B."} and [Dorsey]{.idx key="Dorsey, N. E."} was low mostly because the international ohm of 1907, which their measurement used, was later found to be off by about 0.05 percent. Their bar did not include this error. Weber and Kohlrausch stated no uncertainty, so their dot is the standard error of their five runs. An error that all the runs share does not show in their scatter, so it is the hardest one to find, in 1856 and today.

::: check chk:mxw-wk
1. In run 3, $\varphi = 0.0074952$. Find $\tau$ and $E/\tau$ in m/s.
2. Why must the discharge last a short time compared with the swing of the needle?
3. Since 1983, $c$ has an exact value. Could a better repeat of the experiment of 1856 still test anything?
:::
