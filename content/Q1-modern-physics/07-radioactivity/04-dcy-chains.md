---
title: Decay chains and equilibrium
---

Uranium-238 has a half-life of 4.463 billion years, and radium-226 one of only 1600 years [@kondev2021]. Yet every uranium ore still holds radium, although the Earth is far older than 1600 years. The radium of today cannot be left over from the birth of the Earth. It must be made all the time, and it is. Radium is a late link in the **decay chain** of uranium, a line of nuclei that each decay into the next. This section solves the simplest chain, a parent and its daughter, and finds why the daughter often decays exactly as fast as it is made.

## Parent and daughter

Let a parent with the decay constant $\lambda_1$ decay into a daughter that is itself radioactive, with the decay constant $\lambda_2$. The parent follows the decay law of @sec:dcy-decay-law. The daughter gains a nucleus at each decay of the parent and loses one at each of its own decays:

$$
\frac{\mathrm{d}N_1}{\mathrm{d}t} = -\lambda_1 N_1, \qquad \frac{\mathrm{d}N_2}{\mathrm{d}t} = \lambda_1 N_1 - \lambda_2 N_2.
$$ {#eq:dcy-chain-rates}

Start with $N_1(0)$ nuclei of the parent and no daughter. Then $N_1 = N_1(0)\,e^{-\lambda_1 t}$, and for $\lambda_1 \neq \lambda_2$ the daughter grows and falls as

$$
N_2(t) = N_1(0)\,\frac{\lambda_1}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right).
$$ {#eq:dcy-bateman}

You can check by differentiation that @eq:dcy-bateman solves @eq:dcy-chain-rates and is zero at $t = 0$. Bateman solved a chain of any length in this way in 1910 [@bateman1910], and @eq:dcy-bateman is the first of his solutions. A detector sees activities, so divide the daughter activity $A_2 = \lambda_2 N_2$ by the parent activity $A_1 = \lambda_1 N_1$:

$$
\frac{A_2}{A_1} = \frac{\lambda_2}{\lambda_2 - \lambda_1}\left(1 - e^{-(\lambda_2 - \lambda_1)t}\right).
$$ {#eq:dcy-activity-ratio}

The whole story of a chain of two lies in this ratio. Its course depends on which of the two members lives longer.

::: figure fig:dcy-chain-ratios {fig=q1-07-chain-ratios width=1 alt="Three panels, each with the activity of a parent and of its daughter against time, relative to the parent activity at the start. Panel (a), radium-226 to radon-222, time 0 to 30 days on linear axes: the parent is a flat line at 1. The daughter rises from 0 through 0.5 at 3.8 days and comes close to 1 after 20 days. Panel (b), lead-212 to bismuth-212, time 0 to 48 hours, logarithmic vertical axis from 0.01 to 1: the parent is a falling straight line; the daughter rises, crosses the parent at 3.8 hours and then runs parallel to it, a little above. Panel (c), bismuth-210 to polonium-210, time 0 to 400 days, logarithmic vertical axis from 0.001 to 1: the parent falls steeply, the daughter rises to a peak of 0.032 at 25 days, where it crosses the parent, and then falls slowly."}
A parent and its daughter, with the half-lives of NUBASE2020 [@kondev2021] in @eq:dcy-bateman. Each activity is divided by the parent activity at the start. (a) Secular equilibrium: radon-222 grows into a sealed radium source. (b) Transient equilibrium: bismuth-212 settles at 1.105 times the activity of its parent lead-212. (c) No equilibrium: polonium-210 outlives its parent bismuth-210.
:::

## Secular and transient equilibrium

If the parent lives far longer than the daughter, $\lambda_1 \ll \lambda_2$, then @eq:dcy-activity-ratio becomes $A_2/A_1 = 1 - e^{-\lambda_2 t}$. The daughter activity grows with the daughter's own half-life, and after a few of them it equals the parent activity. The daughter then decays exactly as fast as it is made. This state is **secular equilibrium**, from the Latin word for a long age, @fig:dcy-chain-ratios (a). It holds only while the daughter stays with the parent. A gas that escapes, or a chemist who separates the two, breaks it, and the growth starts again from zero.

::: example ex:dcy-radon-growth (Radon grows into a radium source)
A radium-226 source is sealed in a glass tube with no radon in it. What share of the radium activity does the radon-222 reach after one radon half-life, $\qty{3.8215}{d}$ [@kondev2021], and after $\qty{30}{d}$?

The radium half-life, 1600 years, is about $153\,000$ times the radon half-life, so $\lambda_1 \ll \lambda_2$ and $A_2/A_1 = 1 - e^{-\lambda_2 t}$. After one radon half-life $e^{-\lambda_2 t} = 1/2$, so the radon has half the radium activity. After 30 days, $\lambda_2 t = 0.693147 \times 30/3.8215 = 5.441$, and $A_2/A_1 = 1 - e^{-5.441} = 0.9957$. Hospitals once sealed radium in this way and drew off the radon every few weeks as a source for treatment.
:::

In secular equilibrium $\lambda_1 N_1 = \lambda_2 N_2$, so the numbers of nuclei are in the ratio of the half-lives, $N_2/N_1 = t_{1/2,2}/t_{1/2,1}$. A member with a short life is rare, and a member with a long life is common.

::: example ex:dcy-radium-ore (Radium in a tonne of uranium)
Uranium ore that has lain undisturbed for millions of years has its radium-226 in secular equilibrium with its uranium-238. How much radium does it hold per tonne of uranium-238? Use $t_{1/2} = \qty{4.463e9}{yr}$ for uranium-238, $\qty{1600}{yr}$ for radium-226 [@kondev2021], and the molar masses $\qty{238.05}{g/mol}$ and $\qty{226.03}{g/mol}$.

The ratio of the numbers of nuclei is $N_{\mathrm{Ra}}/N_{\mathrm{U}} = 1600/(4.463 \times 10^{9}) = 3.585 \times 10^{-7}$. The ratio of the masses is smaller by $226.03/238.05$, so it is $3.404 \times 10^{-7}$. A tonne of uranium-238 holds $\qty{0.340}{g}$ of radium. Marie and Pierre Curie worked through tonnes of ore residues to win a fraction of a gram, and now you see why.
:::

If the parent lives only some ten times longer than the daughter, and not thousands of times, the exponential in @eq:dcy-activity-ratio still dies away. The ratio then settles at $\lambda_2/(\lambda_2 - \lambda_1)$, a little above 1, and both activities fall together with the half-life of the parent. This state is *transient equilibrium*. Lead-212, with $t_{1/2} = \qty{10.627}{h}$, and its daughter bismuth-212, with $\qty{60.55}{min}$ [@kondev2021], show it in @fig:dcy-chain-ratios (b). The ratio settles at $10.627/(10.627 - 1.0092) = 1.105$. On the way, the daughter activity crosses the parent activity at the moment when the number of daughter nuclei is largest. That moment follows from $\mathrm{d}N_2/\mathrm{d}t = 0$:

$$
t_{\max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2 - \lambda_1}.
$$ {#eq:dcy-tmax}

For lead-212 and bismuth-212 it gives $\qty{3.79}{h}$.

If the daughter lives longer than the parent, $\lambda_2 < \lambda_1$, there is no equilibrium. The parent dies out first, and the daughter is left to decay with its own half-life. Bismuth-210, with $\qty{5.012}{d}$, feeds polonium-210, with $\qty{138.376}{d}$ [@kondev2021]. @eq:dcy-tmax puts the largest amount of polonium at $\qty{24.9}{d}$, @fig:dcy-chain-ratios (c). The polonium activity there is only 3.2 percent of the starting activity of the bismuth, because the polonium decays so slowly.

## The uranium-238 series

Uranium-238 does not reach a stable nucleus in one step. Its series has 14 radioactive members, uranium-238 itself included, and ends as lead-206, @fig:dcy-u238-series. Each alpha decay lowers $A$ by 4, and each beta decay leaves $A$ as it is. The mass number falls from 238 to 206, by 32, so the chain has $32/4 = 8$ alpha decays. These lower $Z$ by 16, but $Z$ falls only from 92 to 82, by 10. So the chain also has 6 beta decays, each of which raises $Z$ by 1.

::: figure fig:dcy-u238-series {fig=q1-07-u238-series width=1 alt="A chart with the neutron number N, from 124 to 146, across and the charge number Z, from 82 to 92, up. Fifteen boxes mark the members of the uranium-238 series, each with its symbol and half-life. They run from U-238 at the top right, 4.46 billion years, to Pb-206 at the bottom left, marked stable. Long arrows that go two down and two to the left mark the 8 alpha decays. Short arrows that go one up and one to the left mark the 6 beta decays. The box of Rn-222, 3.82 days, is shaded and labelled gas. A legend at the upper left gives the alpha step as minus 2 in N and in Z. It gives the beta minus step as minus 1 in N and plus 1 in Z."}
The uranium-238 series on the chart of the nuclides, with the half-lives of NUBASE2020 [@kondev2021]. An alpha decay moves two steps down and two to the left, and a beta decay one step up and one to the left. Protactinium-234 enters in its excited state of $\qty{1.159}{min}$. Side branches below 0.1 percent are left out. Radon-222 is the only gas.
:::

In an old ore the whole chain is in secular equilibrium, because uranium-238 outlives every member. Every one of the 14 radioactive members then has the same activity as the uranium-238 at its head. A gram of uranium-238 has the activity $\lambda N = \qty{12450}{Bq}$, so the chain in an old ore gives $14 \times \qty{12450}{Bq} = \qty{1.74e5}{Bq}$ per gram of uranium-238. Thorium-232 and uranium-235 head two more natural series, which end at lead-208 and lead-207.

## Radon in houses

One link of the series is different. Radon-222 is a noble gas, so it does not stay where its parent radium sits. Soil and rock everywhere hold a little uranium, a few grams per tonne, and therefore a little radium. The radon from it seeps up through the soil, and it enters a house through cracks in the floor and gaps around pipes, @fig:dcy-radon-house. A house that is warmer than the ground draws the air of the soil in, much as a chimney draws.

::: figure fig:dcy-radon-house {fig=q1-07-radon-house width=0.8 alt="A sketch in cut of a house on soil. Below the house, rock labelled uranium and radium. Wavy arrows labelled Rn-222 rise from the rock through the soil. They enter the house through a crack in the floor slab and through a gap around a pipe. Inside, a room labelled Rn and its daughters Po-218, Pb-214, Bi-214, Po-214. A small figure of a person stands in the room. A dashed arrow labelled warm air rises inside the house and leaves through a gap in the roof."}
How radon enters a house, a sketch not to scale. The gas rises from the radium in the ground and comes in where the floor is open. Its short-lived daughters are metals that cling to dust in the air of the room.
:::

The radon itself is breathed in and mostly breathed out again. Its daughters polonium-218, lead-214, bismuth-214 and polonium-214 are another matter. They are metals that cling to dust and to the lining of the lungs, and they decay there within an hour. Two of them send alpha particles into the cells of the lung. The World Health Organization recommends a reference level of $\qty{100}{Bq/m^3}$ for the radon in a home [@who2009]. That level means few atoms: $N = A/\lambda = \qty{100}{Bq} \times \qty{3.8215}{d} \times \qty{86400}{s/d}/0.693147 = 4.8 \times 10^{7}$ atoms of radon in a cubic metre of air. A good fan under the floor brings most homes below this level. @sec:dcy-dating compares the dose from radon with the other doses of daily life.

::: check chk:dcy-chains
1. In secular equilibrium, why are the activities of parent and daughter equal while their numbers of nuclei are not?
2. A chemist separates the radium from an old uranium ore. What happens to the radium activity of the ore during the next thousand years?
3. How many alpha and how many beta decays lead from thorium-232 to lead-208?
:::
