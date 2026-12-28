---
title: "Boxes in nature: dyes and quantum dots"
---

The box of Section 4 gave an electron in $\qty{1}{nm}$ a jump in the infrared. Dyes absorb visible light, and so do the grains of @fig:sch-opening. This section finds the missing step, many electrons in one box, and tests the box against measured colours. It works well for one family of dyes, fails for carrots, and gets the trend of the grains but not their numbers.

## Many electrons in one box

A box can hold many electrons. They do not all crowd into the lowest level. By the exclusion principle of Pauli, each level of a box holds at most two electrons, one with each direction of the spin of Chapter 10 (@sec:stg-spin). Q2 and C1 explain this rule. Here we use it. In the lowest state of the molecule, $N$ electrons fill the $N/2$ lowest levels, two by two, for $N$ even. The electrons of a metal fill the levels of a box as large as the piece of metal in the same way, from the bottom up to a top level. That is the sea of electrons of @sec:pho-einstein-equation, whose top lies one work function below the outside.

The weakest light that the molecule absorbs lifts one electron from the top filled level, $n = N/2$, to the lowest empty one, $n = N/2 + 1$. By @eq:sch-box-energy the jump is
$$
\Delta E = \frac{h^2}{8mL^2}\left[\left(\frac{N}{2} + 1\right)^2 - \left(\frac{N}{2}\right)^2\right] = \frac{h^2(N + 1)}{8mL^2}, \qquad \lambda = \frac{8mcL^2}{h(N + 1)}.
$$ {#eq:sch-dye}
A longer molecule has a longer box and more electrons. The factor $L^2$ grows faster than $N + 1$, so a longer molecule absorbs a longer wavelength.

## Cyanine dyes

In a cyanine dye a chain of carbon atoms joins two nitrogen atoms. Along the chain the bonds are in turn single and double, but the double bonds can sit in two places, shifted by one bond, and both pictures are equally good. So all the bonds of the chain are alike. Some of the electrons of the chain, the π electrons, are not tied to one bond and move along the whole chain. In 1949 Hans Kuhn treated them as free particles in a box as long as the chain [@kuhn1949]. This is the **free-electron model of dyes**.

Kuhn took the box as long as the zigzag chain between the two nitrogen atoms, plus one bond at each end. Each carbon atom of the chain gives one π electron, and the two nitrogen atoms together give three, one fewer than four because the dye is a positive ion.

::: example ex:sch-cyanine (A dye of Kuhn)
A cyanine dye of Kuhn has $N = 8$ π electrons and a box of $8$ bonds of length $\qty{0.139}{nm}$. Find the wavelength of its first absorption band.

The box is $L = 8 \times \qty{0.139}{nm} = \qty{1.112}{nm}$, so $E_1 = h^2/(8m_\mathrm{e}L^2) = \qty{0.304}{eV}$. Eight electrons fill the levels 1 to 4, and the jump from 4 to 5 takes $9E_1 = \qty{2.74}{eV}$. By @eq:sch-dye,
$$
\lambda = \frac{8m_\mathrm{e}cL^2}{h(N + 1)} = \frac{8 \times \qty{9.109e-31}{kg} \times \qty{2.998e8}{m/s} \times (\qty{1.112e-9}{m})^2}{\qty{6.626e-34}{J.s} \times 9} = \qty{453}{nm}.
$$
Brooker measured the band at $\qty{445}{nm}$ [@kuhn1949]. The model, with no fitted number, misses by 2 percent. The dye absorbs blue light and looks yellow.
:::

::: experiment xp:sch-kuhn-dyes (The cyanine dyes, 1949 and 1978)
Kuhn compared his model with the bands of the dyes that Brooker had measured in the 1940s, and with no fitted number found them within a few percent [@kuhn1949]. The data set `cyanine-dyes` holds a later series of four cyanines with two methyl groups on each nitrogen. Their chains hold $k = 0$, 1, 2 and 3 extra units $\mathrm{CH{=}CH}$, and $N = 2k + 6$. Their bands lie at $\qty{313}{nm}$, $\qty{416}{nm}$, $\qty{519}{nm}$ and $\qty{625}{nm}$, as Klessinger collected them and Autschbach lists them [@autschbach2007].
:::

The data can be turned round. Solve @eq:sch-dye for the length of the box, $L = \sqrt{\lambda h(N + 1)/(8mc)}$, and find the box that each measured band asks for, @fig:sch-dyes (a). The four lengths are $\qty{0.815}{nm}$, $\qty{1.066}{nm}$, $\qty{1.316}{nm}$ and $\qty{1.570}{nm}$. They lie on a straight line within $\qty{0.002}{nm}$, with a slope of $\qty{0.251}{nm}$ for each unit $\mathrm{CH{=}CH}$. A unit of the zigzag chain is two bonds of about $\qty{0.144}{nm}$ at an angle of $120^\circ$, so it adds $\qty{0.144}{nm} \times \sqrt{3} = \qty{0.249}{nm}$ to the length. The box grows by the length of the chain, to 1 percent.

::: figure fig:sch-dyes {fig=q1-13-dyes width=1 alt="Two graphs. Graph a: the box length in nanometres, from 0.6 to 1.8, against the number k of extra units, from 0 to 3. Four dots lie on a straight line that rises from 0.81 to 1.57. Graph b: the wavelength in nanometres, from 0 to 2000, against the number of double bonds, from 2 to 15. Eight dots for the measured polyenes rise slowly from 217 to 504 and level off. A dashed line for the box model rises steeply from 325 to about 2000."}
Two families of dyes against the box. (a) The cyanines of @xp:sch-kuhn-dyes: the length of the box that each measured band asks for, by @eq:sch-dye, against the number $k$ of extra units $\mathrm{CH{=}CH}$ [@autschbach2007]. The fitted line has the slope $\qty{0.251}{nm}$. (b) The polyenes of Kuhn's table, measured in hexane, against the number of double bonds (dots) [@kuhn1949]. The dashed line is the box with all bonds alike; at 11 double bonds, β-carotene, it gives $\qty{1497}{nm}$, against the measured $\qty{451}{nm}$.
:::

## Carrots: where the box fails

β-carotene, the pigment of carrots, has a chain of 22 carbon atoms with 11 double bonds, and so 22 π electrons. Kuhn's box for it spans the chain plus one bond at each end, 23 bonds with an average length of $\qty{0.1405}{nm}$, so $L = \qty{3.23}{nm}$. By @eq:sch-dye it should absorb at $\qty{1497}{nm}$, in the infrared. The measured band lies at $\qty{451}{nm}$ [@kuhn1949]. The box is wrong by a factor of more than three. A box that gives $\qty{451}{nm}$ would have to be $\qty{1.77}{nm}$ long, about half the chain.

The difference from the cyanines is in the bonds. In β-carotene the double bonds cannot shift: moving them would leave charges at the ends. So the chain keeps short double bonds of $\qty{0.135}{nm}$ and long single bonds of $\qty{0.146}{nm}$. The potential energy along the chain then rises and falls with every pair of bonds. A wave whose period fits these bumps is pushed apart into two levels, and a gap opens between the top filled and the lowest empty level. Kuhn added a sine-shaped potential with an amplitude of about $\qty{2}{eV}$, and the bands of all eight polyenes in his table came out within 9 percent. The gap stays open as the chain grows. So the bands of long polyenes move ever more slowly, from $\qty{451}{nm}$ at 11 double bonds to $\qty{504}{nm}$ at 15, @fig:sch-dyes (b). Those of cyanines keep moving to the red.

## Quantum dots

A grain of a semiconductor a few nanometres across is a box for the electrons in it. Such a grain is a **quantum dot**. In a large crystal of cadmium selenide, light of energy above the gap of $\qty{1.74}{eV}$ lifts an electron into the empty band and leaves a hole behind [@madelung2004]. The edge of the absorption is at $\qty{713}{nm}$, and every visible colour is absorbed. That is why the crystal looks nearly black.

In a dot the electron and the hole are each held in a box of the size of the grain. Each gains a confinement energy that grows as $1/D^2$, where $D$ is the diameter. Inside the crystal they move as if their masses were $0.13\,m_\mathrm{e}$ and $0.45\,m_\mathrm{e}$, and the small masses make the confinement large [@madelung2004]. So the first absorption peak lies above the gap by an amount that grows as the dot shrinks.

::: experiment xp:sch-yu-dots (Yu and co-workers, 2003)
William Yu, Xiaogang Peng and co-workers grew dots of cadmium selenide of many sizes, measured the diameter of each kind under an electron microscope, and recorded its first absorption peak [@yu2003]. They fitted a polynomial of fourth order that gives $D$ in nanometres from the peak $\lambda$ in nanometres:
$$
D = 1.6122 \times 10^{-9}\lambda^4 - 2.6575 \times 10^{-6}\lambda^3 + 1.6242 \times 10^{-3}\lambda^2 - 0.4277\,\lambda + 41.57.
$$ {#eq:sch-yu}
The data set `yu2003-cdse` holds the coefficients and the fit evaluated from $\qty{470}{nm}$ to $\qty{640}{nm}$.
:::

::: example ex:sch-dot-550 (A dot for green light)
Which diameter of a dot of cadmium selenide has its first absorption peak at $\qty{550}{nm}$? How far above the gap does the peak lie?

@eq:sch-yu with $\lambda = 550$ gives $D = \qty{3.04}{nm}$. The peak photon carries $hc/\lambda = \qty{2.254}{eV}$, which is $\qty{0.514}{eV}$ above the gap of $\qty{1.74}{eV}$. A dot of $\qty{2.10}{nm}$ peaks at $\qty{470}{nm}$, $\qty{0.898}{eV}$ above the gap, and one of $\qty{6.23}{nm}$ at $\qty{630}{nm}$, $\qty{0.228}{eV}$ above it.
:::

The box predicts that the energy above the gap grows as $1/D^2$. From $\qty{6.23}{nm}$ to $\qty{2.10}{nm}$ the diameter shrinks by a factor of 3.0, so the box asks for a factor of 8.8. The measured energy grows by a factor of 3.9, about as $D^{-1.26}$. A model of Brus puts the electron and the hole in a sphere with infinite walls, with their small masses and their Coulomb attraction [@brus1984]. It gives $\qty{605}{nm}$ for the dot of $\qty{6.2}{nm}$, close to the measured $\qty{630}{nm}$. For the dot of $\qty{2.1}{nm}$ it gives $\qty{254}{nm}$, far from the measured $\qty{470}{nm}$, @fig:sch-dot-fit.

::: figure fig:sch-dot-fit {fig=q1-13-dot-fit width=0.8 interactive=sch-dot alt="A graph of the wavelength of the first absorption peak in nanometres, from 200 to 750, against the diameter of the dot in nanometres, from 2 to 7. A solid curve from the fit of Yu rises from 470 at 2.1 to 630 at 6.2 and then flattens. A dashed curve for the sphere model rises steeply from 254 at 2.1 to 605 at 6.2. A dotted horizontal line at 713 marks the gap of the large crystal."}
The first absorption peak of dots of cadmium selenide against their diameter. Solid: the fit of Yu and co-workers to measured dots, @eq:sch-yu [@yu2003]. Dashed: the sphere model of Brus with the masses $0.13\,m_\mathrm{e}$ and $0.45\,m_\mathrm{e}$ and the Coulomb attraction [@brus1984]. Dotted: the edge of a large crystal, $\qty{713}{nm}$. The model gets the trend and misses the small dots.
:::

The model misses for three reasons. The walls of a real dot are finite, and the small dots, with the highest levels, leak most. The masses of the electron and the hole grow with their energy, so the small masses overstate the confinement in small dots. And a dot of $\qty{2}{nm}$ holds fewer than two hundred atoms, so a crystal with bands is a rough picture. All three soften the steep rise of $1/D^2$. The box gets the main fact right: smaller dots absorb and glow at shorter wavelengths, and the size of the dot sets the colour.

::: check chk:sch-nature
1. A box holds 6 electrons. Between which two levels is the weakest jump?
2. Why does the free-electron model work for cyanines and fail for β-carotene?
3. A dot of cadmium selenide grows from $\qty{3}{nm}$ to $\qty{5}{nm}$. Does its colour move towards the red or the blue?
:::
