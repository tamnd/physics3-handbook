---
title: The Franck-Hertz experiment
---

Section 1 says that an electron in mercury vapour keeps its energy until it has enough to excite an atom. That moment happens inside a gas, out of sight. How can a current meter tell when it comes? Franck and Hertz found a way in 1914 with three electrodes and a small voltage that pushes the electrons back.

## The tube

To catch the moment of a hit, the tube sorts the electrons by the energy they have left at the end of their flight, @fig:frh-tube. A heated cathode gives off electrons. A grid, a fine mesh at the distance $L$, is held at the voltage $V_\mathrm{a}$ above the cathode, so the electrons speed up towards it. Most of them fly through the mesh, and just behind the grid sits a collector plate, held at the voltage $V_\mathrm{r}$ below the grid. An electron reaches it only if its kinetic energy at the grid is more than $eV_\mathrm{r}$, and the slower ones turn back. A meter reads the current $I$ of the electrons that reach the collector. The **Franck-Hertz experiment** measures this current as a function of $V_\mathrm{a}$, with mercury vapour or another gas in the tube.

::: figure fig:frh-tube {fig=q1-09-tube width=1 alt="A sketch of a glass tube inside a dashed box labelled oven. At the left of the tube is a vertical plate with a zigzag heater behind it, labelled heated cathode. At the right are a dashed vertical line labelled grid and, just behind it, a solid plate labelled collector. A double arrow labelled L spans the distance from the cathode to the grid. Small dots, mercury atoms, fill the tube, and a drop labelled mercury lies at its bottom. Below the tube a source labelled V a joins the cathode and the grid, with its plus side towards the grid. A second source labelled V r joins the grid and the collector through a round meter labelled I, with its minus side towards the collector."}
A sketch of a Franck-Hertz tube of today, not to scale. The source $V_\mathrm{a}$ speeds the electrons from the heated cathode towards the grid. The source $V_\mathrm{r}$ holds the collector a little below the grid, so only electrons with enough energy at the grid are counted. The oven sets the pressure of the mercury vapour.
:::

The tube holds a drop of mercury and sits in an oven. Mercury suits the experiment for three reasons. Its vapour is made of single atoms, so no molecule can take small amounts of energy into rotation or vibration. Its atoms are heavy, so an elastic collision costs an electron only $1.1 \times 10^{-5}$ of its energy, as Section 1 showed. And a glass tube in an oven between $\qty{100}{°C}$ and $\qty{200}{°C}$ gives it a useful vapour pressure, @fig:frh-vapour.

::: figure fig:frh-vapour {fig=q1-09-vapour width=1 alt="Two panels against the temperature from 100 to 220 degrees Celsius. Panel a: the vapour pressure of mercury on a logarithmic axis from 10 to ten thousand pascal rises as a slightly bent line from about 40 Pa to about 4300 Pa. A narrow band near 112 degrees is labelled 1914, and a wide band from 140 to 200 degrees is labelled 2006. Panel b: the mean free path for exciting collisions on a logarithmic axis from 0.01 to 1 millimetre falls from about 0.6 mm to about 0.008 mm. A dot at 180 degrees marks 0.025 mm."}
(a) The vapour pressure of mercury from the fit of Rapior, Sengstock and Baev [@rapior2006]. (b) The mean free path for exciting collisions from @eq:frh-free-path with $\sigma = \qty{2.1e-19}{m^2}$. The bands mark the temperatures of Franck and Hertz in 1914 and of the modern tube in 2006.
:::

The temperature of the oven sets the density of the vapour. A denser vapour gives a shorter mean free path, so an electron excites an atom soon after it passes the threshold.

## The energy of an electron along the tube

Follow one electron in the simplest model, @fig:frh-potential. The field between the cathode and the grid is uniform, and the electron starts at rest. It excites an atom as soon as its kinetic energy reaches $E_\mathrm{x} = \qty{4.9}{eV}$, so its mean free path is taken as zero. Behind the grid the retarding voltage is $V_\mathrm{r} = \qty{1.5}{V}$.

At $V_\mathrm{a} = \qty{4.5}{V}$ the electron never reaches $E_\mathrm{x}$. It arrives at the grid with $\qty{4.5}{eV}$ and at the collector with $\qty{3.0}{eV}$, so it is counted. At $V_\mathrm{a} = \qty{5.5}{V}$ it reaches $E_\mathrm{x}$ at $x = (4.9/5.5)L = 0.89L$ and gives that energy to an atom. In the rest of the gap it gains only $\qty{0.6}{eV}$, less than $eV_\mathrm{r}$, and it turns back before the collector. At $V_\mathrm{a} = \qty{8.0}{V}$ it excites an atom at $0.61L$, gains $\qty{3.1}{eV}$ after the hit and reaches the collector with $\qty{1.6}{eV}$.

::: figure fig:frh-potential {fig=q1-09-potential width=1 alt="A graph of the kinetic energy of an electron from 0 to 8 eV against its place in the tube, from the cathode at 0 through the grid at L to the collector a quarter of L further. A dashed horizontal line marks 4.9 eV. Three lines start at 0 at the cathode. The line for 4.5 V rises straight to 4.5 eV at the grid and falls to 3.0 eV at the collector. The line for 5.5 V rises to 4.9 eV, drops to 0, rises to 0.6 eV at the grid and falls to 0 inside the gap, where it is labelled turned back. The line for 8.0 V rises to 4.9 eV, drops to 0, rises to 3.1 eV at the grid and ends at 1.6 eV at the collector. A key at the top left names the three lines."}
The kinetic energy of an electron along the tube for three accelerating voltages, in the simplest model. The electron gives $\qty{4.9}{eV}$ to an atom as soon as it has that much, and the retarding voltage is $\qty{1.5}{V}$. At $\qty{5.5}{V}$ the hit comes so close to the grid that the electron cannot climb to the collector.
:::

So the current rises with $V_\mathrm{a}$ until $eV_\mathrm{a}$ reaches $E_\mathrm{x}$. Then the electrons lose their energy just before the grid, and the current falls. It recovers once the electrons gain more than $eV_\mathrm{r}$ after their hit. Near $V_\mathrm{a} = 2E_\mathrm{x}/e$ they can excite two atoms on the way, and the current falls again. Each new peak needs one more portion $E_\mathrm{x}$, so the peaks are spaced by $E_\mathrm{x}/e$. The retarding voltage sharpens the falls: without it, an electron that has just lost its energy would still drift to the collector.

A real curve is smooth, not sharp. The electrons leave the cathode with a spread of a few tenths of an electronvolt, and they excite atoms at different places. The whole curve can also be shifted. The cathode and the grid are made of different metals, and two metals in contact differ in potential by $V_\mathrm{c} = (\phi_\mathrm{G} - \phi_\mathrm{K})/e$, the contact potential of @eq:pho-contact. Here $\phi_\mathrm{G}$ is the work function of the grid and $\phi_\mathrm{K}$ that of the cathode. An electron then reaches the grid with $e(V_\mathrm{a} - V_\mathrm{c})$, not $eV_\mathrm{a}$, and every peak moves by $V_\mathrm{c}$.

::: law law:frh-peaks (The peaks are equally spaced) {evidence=xp:frh-1914 lean="none: an empirical law tested by measurement; Section 3 refines it"}
In a Franck-Hertz tube with mercury vapour, the current has its peaks at the accelerating voltages
$$
V_k = k\,\frac{E_\mathrm{x}}{e} + V_\mathrm{c}, \qquad k = 1, 2, 3, \ldots,
$$ {#eq:frh-peaks}
with one energy $E_\mathrm{x}$ for every peak and a constant offset $V_\mathrm{c}$. The rule holds to a few percent for the first peaks when the mean free path is much shorter than $L$.
:::

## The curves of 1914

Franck and Hertz made all their electrodes of platinum [@franck1914]. A straight platinum wire, heated in its thin middle part, gave off the electrons. A fine platinum net around it, $\qty{4}{cm}$ away, was the grid. A platinum foil 1 to $\qty{2}{mm}$ outside the net collected the electrons and was joined to earth through a galvanometer. A small voltage between the net and the foil held the slow electrons back. The tube sat in a paraffin bath at 110 to $\qty{115}{°C}$. They wrote that the pressure was about $\qty{1}{mm}$ of mercury and that its exact value did not matter. The fit of @fig:frh-vapour gives 66.5 to $\qty{84.6}{Pa}$, or 0.50 to $\qty{0.63}{mm}$ of mercury.

::: experiment xp:frh-1914 (The current curves of Franck and Hertz)
The paper of 1914 prints no table, only three curves of the galvanometer deflection against the accelerating voltage [@franck1914]. The data set `franck-hertz1914` holds their points, read from a scan of the volume. Kurve 3 runs from 0 to $\qty{15}{V}$ with three peaks, @fig:frh-opening. Kurven 4 and 5 run to about $\qty{13}{V}$ with two peaks each. The readings are good to about $\qty{0.03}{V}$ in Kurve 3 and $\qty{0.05}{V}$ in Kurven 4 and 5. The retarding voltage of each curve is not given. We take the highest reading of each peak. Then Kurve 3 peaks at 4.76, 9.55 and $\qty{14.59}{V}$, Kurve 4 at 4.99 and $\qty{9.96}{V}$, and Kurve 5 at 4.78 and $\qty{9.59}{V}$.
:::

The spacings of neighbouring peaks are 4.79 and $\qty{5.04}{V}$ in Kurve 3, $\qty{4.97}{V}$ in Kurve 4 and $\qty{4.81}{V}$ in Kurve 5. Franck and Hertz gave the spacing as 4.8 to $\qty{5.0}{V}$ and took $\qty{4.9}{V}$ as the best value. The peaks of Kurve 3 lie on a line that meets $k = 0$ at $\qty{-0.20}{V}$. Both electrodes were platinum, so a small $V_\mathrm{c}$ is what you expect. But the offset also holds a voltage drop of $\qty{1.3}{V}$ along the heated wire, which spreads the starting potentials of the electrons. So the spacing is the reliable number, not the place of the first peak.

::: example ex:frh-spacing-1914 (The spacing from the three curves of 1914)
Find the spacing of the peaks and its standard error from the readings of @xp:frh-1914.

The two spacings of Kurve 3 share the middle peak. A reading error there raises one spacing and lowers the other, so the two are not independent. Their mean, $(\qty{14.59}{V} - \qty{4.76}{V})/2 = \qty{4.915}{V}$, does not depend on the middle peak at all. So take one mean spacing per curve: $\qty{4.915}{V}$, $\qty{4.97}{V}$ and $\qty{4.81}{V}$. Their mean is $\qty{4.898}{V}$, with the standard deviation $\qty{0.081}{V}$. The standard error is $\qty{0.081}{V}/\sqrt{3} = \qty{0.047}{V}$, so the spacing is $\qty{4.90(5)}{V}$.

A reading error of $\qty{0.03}{V}$ on each peak gives only $\qty{0.02}{V}$ on the spacing of Kurve 3. The curves differ by more than that, so their conditions differed too, and the scatter, not the reading error, sets the uncertainty.
:::

## A modern curve

A modern tube shows many more peaks. Rapior, Sengstock and Baev used a commercial mercury tube with $L = \qty{7}{mm}$, heated to $\qty{170}{°C}$, and swept $V_\mathrm{a}$ to $\qty{60}{V}$ [@rapior2006].

::: experiment xp:frh-2006 (A modern current curve of mercury)
The data set `rapior2006` holds the curve of their Fig. 3 [@rapior2006], read from the image to about $\qty{0.1}{V}$ and $\qty{0.15}{nA}$, @fig:frh-modern-curve. Below about $\qty{16}{V}$ the current stays near $\qty{1}{nA}$. Above it the current oscillates, with dips that deepen as the voltage grows. We locate the dips 4 to 12 by a parabola through five readings at each. They lie at 19.41, 24.12, 28.94, 33.75, 38.60, 43.54, 48.49, 53.44 and $\qty{58.60}{V}$.
:::

::: figure fig:frh-modern-curve {fig=q1-09-modern-curve width=1 alt="A graph of the collector current from 0 to 35 nA against the accelerating voltage from 0 to 60 V. The current stays below 1 nA up to about 15 V and then oscillates with a growing amplitude: small dips near 19 and 24 V, then larger ones, while the peaks rise to about 33 nA near 56 V. The dips from the 4th to the 12th are numbered. Dashed vertical lines mark the 4th dip at 19.4 V and the 12th at 58.6 V, and a double arrow between them is labelled 39.19 V = 8 × 4.90 V."}
The current of a commercial mercury tube at $\qty{170}{°C}$, from Fig. 3 of Rapior, Sengstock and Baev [@rapior2006]. The dips are numbered by their order. Eight spacings from dip 4 to dip 12 span $\qty{39.19}{V}$, so their mean is $\qty{4.90}{V}$.
:::

They read the dips rather than the peaks, and so do we. The first three dips are lost in the small current at low voltage. The order of each dip follows from its voltage, since $\qty{19.41}{V}$ is close to $4 \times \qty{4.9}{V}$. The eight spacings have the mean $\qty{4.90}{V}$, the value of 1914. But they are not equal. They grow from $\qty{4.71}{V}$ between dips 4 and 5 to $\qty{5.16}{V}$ between dips 11 and 12. A reading error of $\qty{0.1}{V}$ cannot explain a rise of $\qty{0.45}{V}$ that goes the same way along the curve. So @law:frh-peaks is only a first step, and Section 3 finds what it leaves out.

::: check chk:frh-experiment
1. Why is the collector held a little below the grid? What happens to the falls of the current if $V_\mathrm{r} = 0$?
2. Kurve 4 has peaks at $\qty{4.99}{V}$ and $\qty{9.96}{V}$. What spacing and what offset $V_\mathrm{c}$ do they give by @eq:frh-peaks?
3. Why does the current of a real tube not drop to zero at a dip?
:::
