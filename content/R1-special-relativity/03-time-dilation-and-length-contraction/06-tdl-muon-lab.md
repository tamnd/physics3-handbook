---
title: "Lab: muons on a roof and at its foot"
---

Frisch and Smith needed a mountain, a tonne of iron and a large detector (@sec:tdl-muons-cosmic). A smaller test fits in a backpack. Count the muons on the roof of a tall building, then on open ground at its foot (@fig:tdl-lab-setup). Between the two places each muon crosses the air of the height of the building. If its clock did not run slow, many more would decay on the way.

::: figure fig:tdl-lab-setup {fig=r1-03-lab-setup width=1}
The kit and the two places. (a) Two CosmicWatch detectors, one on the other. Each holds a slab of plastic scintillator $5 \times 5 \times 1$ cm in its case. A short cable joins them, so that they count only a muon that crosses both, and a power bank runs them. (b) The roof of a building \qty{100}{m} tall, away from the edge, and open ground at its foot, away from the walls. Between the two places a muon crosses \qty{100}{m} of air.
:::

::: lab lab:tdl-muons (Muons on a roof and at its foot) {kind=home kit=maker}
*Kit.* Two CosmicWatch desktop muon detectors [@axani2018] and the short audio cable that joins them. A power bank with a USB output for each detector, and a laptop or a microSD card to record the counts. A phone with a barometer. A plastic box that holds the two detectors and keeps the sun off them. Permission to use the roof of a building about \qty{100}{m} tall.

*Steps.*

1. Lay one detector on the other, slab over slab, and join them with the cable. Set them to coincidence mode. A detector by itself also counts the noise of its light sensor and the gamma rays of the rocks and the concrete around it. A muon crosses both slabs within a fraction of a microsecond, and the noise and most gamma rays hit only one. So count only the coincidences.
2. Make a test run of 10 minutes at the foot. Expect about 0.28 coincidences each second, the rate that the makers measured with the two slabs in contact [@axani2018]. A rate far from it means a loose cable or a wrong setting.
3. Find the height $h$ of the roof above the place at the foot. Take it from the plans of the building, or from the barometer of the phone. Near the ground the pressure falls by about \qty{12}{Pa} for each metre of height, so \qty{100}{m} gives about \qty{1.2}{kPa}.
4. On the roof, choose a place on the open roof, a few metres from the edge and from walls, tanks and machine rooms. Nothing may stand above the detectors. At the foot, choose open ground at a distance from the building at least equal to its height. The building then hides only a narrow slice of sky away from the vertical, where few muons come from.
5. Count for 30 minutes on the roof, then for 30 minutes at the foot, and go on in turn until you have six runs at each place. For each run note the start, the end, the count, the pressure and the temperature. The air pressure changes with the weather, and the rate of muons changes with it. Runs in turn make such slow changes fall on both places alike.
6. Keep the detectors in their box, lying flat, at the same height above the floor or the ground at both places. The gain of the light sensor changes with temperature, so keep the box in the shade.

::: safety
Go on the roof only with the permission of the managers of the building, and only on a roof with a railing or a parapet. Stay away from the edge, and never climb on the parapet, a ladder or a tank. Do not go up in a storm, in strong wind or after dark. Work with a partner. Each detector makes about \qty{30}{V} for its light sensor from the \qty{5}{V} of USB, at a tiny current. Do not open a case while it is powered. Do not leave the power bank in the sun, and do not use one that is swollen or damaged.
:::
:::

## The prediction

The number to compare with is the ratio of the rate at the foot to the rate on the roof. One muon gives a first estimate. Take a muon with the momentum $\qty{1}{GeV}/c$. Its mass is $\qty{105.7}{MeV}/c^2$, so $\gamma\beta = p/(mc) = 9.46$. With a slow clock it covers on average $\gamma\beta c\tau_\mu$ before it decays, and $c\tau_\mu = \qty{658.6}{m}$. That is about \qty{6230}{m}. The chance that it survives \qty{100}{m} is

$$
e^{-100/6230} = 0.984 .
$$

If its clock kept the time of the ground, it would cover only $\beta c\tau_\mu = \qty{655}{m}$ on average, and the chance would be $e^{-100/655} = 0.858$.

The muons on the roof have a wide spread of momenta, from below $\qty{1}{GeV}/c$ to above $\qty{100}{GeV}/c$. The fast ones survive better than the estimate, and the slow ones worse. The program below adds them all up.

::: simulation sim:tdl-muons (The ratio of the rates by a program) {sim=muons}
The program `sims/R1/muons` takes the spectrum of muons at sea level from the fit of Reyna to the measured spectra [@reyna2006]. It splits the spectrum into 300 momenta from $\qty{0.05}{GeV}/c$ to $\qty{1000}{GeV}/c$ and 30 angles from the vertical. A muon at the angle $\theta$ crosses the air along the path $h/\cos\theta$. On the way it loses energy by the Bethe formula for air, about \qty{2}{MeV} for each \qty{1}{g/cm^2}, and it may decay by @eq:tdl-decay-moving. A muon counts at the foot if it survives and keeps the \qty{5}{MeV} that it needs to cross both slabs. For \qty{100}{m} of air, \qty{12}{g/cm^2}, the program gives the ratio 0.9887 with time dilation and 0.8177 without it. With no loss of energy the ratio with dilation is 0.9891, so over \qty{100}{m} the loss changes almost nothing. On the summit of Mount Washington, \qty{1907}{m} up, it would matter more: 6.7 percent of the muons stop in the air on the way down.
:::

By the program, the mean momentum of the muons on the roof is about $\qty{6.4}{GeV}/c$. So the sum with dilation lies above the estimate for one muon of $\qty{1}{GeV}/c$. Without dilation the momentum hardly matters. Nearly all these muons have $\beta$ close to 1, so each covers about \qty{655}{m} on average, as in the estimate.

The sum without dilation is lower for another reason: most muons come in at a slant. A muon at the angle $\theta$ crosses the air along $h/\cos\theta$. For the muons that a flat detector counts, the mean of $1/\cos\theta$ is 1.33. That gives about $e^{-1.33 \times 100/655} = 0.816$, near the 0.818 of the program. For vertical muons only, the program gives 0.858. With dilation the slant matters less, because the muons that come in at a slant have higher momenta. The program gives 0.9885 for vertical muons and 0.9887 for all. Either way the two predictions differ by about 17 percent of the rate.

## The analysis

The counts are random, as the decays of @sec:tdl-muons-cosmic were. A count $N$ has the error $\sqrt{N}$, by the law of Poisson. @fig:tdl-lab-counts shows twelve simulated runs.

::: figure fig:tdl-lab-counts {fig=r1-03-lab-counts width=1}
Simulated readings, not a measurement, from `sims/R1/muons`. (a) Twelve runs of 30 minutes, on the roof (hollow dots) and at the foot (filled dots) in turn, each with its error $\sqrt{N}$. The solid line is the count expected at the foot with time dilation, and the dashed line the count without it, both from the mean count on the roof. (b) The predicted ratio of the rates at the foot and on the roof, against the height of the roof, with time dilation and without it. The dot is the simulated ratio at \qty{100}{m}, $1.016 \pm 0.026$.
:::

::: example ex:tdl-lab (The ratio of the counts)
*Problem.* In six runs of 30 minutes on the roof a pair of detectors counts 3050 muons. In six runs at the foot, \qty{100}{m} lower, it counts 3099. Find the ratio of the rates and its error. Which prediction does it support, 0.989 with time dilation or 0.818 without it?

*Solution.* The two places had the same time, so the ratio of the rates is the ratio of the counts:

$$
R = \frac{N_\mathrm{f}}{N_\mathrm{r}} = \frac{3099}{3050} = 1.016 .
$$

Each count has the error $\sqrt{N}$, so its relative error is $1/\sqrt{N}$. The relative errors of a quotient add in squares. So

$$
\sigma_R = R\sqrt{\frac{1}{N_\mathrm{f}} + \frac{1}{N_\mathrm{r}}} = 1.016 \times \sqrt{\frac{1}{3099} + \frac{1}{3050}} = 0.026 .
$$

The ratio lies $(1.016 - 0.989)/0.026 = 1.0$ error from the prediction with dilation. It lies $(1.016 - 0.818)/0.026 = 7.6$ errors from the prediction without it. A distance of one error is common, and a distance of 7.6 errors does not happen by chance. So the counts support time dilation.

*Check.* The rate on the roof is $3050/(6 \times 1800\ \mathrm{s}) = 0.28$ per second, the rate of step 2. Without dilation the foot would have counted about $0.818 \times 3050 = 2495$ muons, some 600 fewer than it did.
:::

The ratio came out above 1, though no prediction is above 1. That is not a fault. With an error of 0.026, a ratio that is truly 0.989 lands above 1 in about one run of the lab out of three. The lab can tell dilation from no dilation. It cannot see the small drop of 1.1 percent that dilation still leaves. For that the error must be some five times smaller than 0.011, and the counts some 140 times larger.

A floor of concrete \qty{20}{cm} thick weighs about \qty{46}{g/cm^2}, as much as \qty{380}{m} of air. So the lab must not be done inside. Under 30 floors the program gives the ratio 0.40 even with dilation, since most of the slow muons stop in the concrete.

::: check chk:tdl-lab
1. Why do the two detectors count only the muons that cross both slabs?
2. Why are the runs taken on the roof and at the foot in turn, rather than all on the roof first?
3. A pair of detectors counts 1000 muons on a roof and 820 at the foot. Which prediction does the ratio support, and by how many errors does it miss the other?
:::
