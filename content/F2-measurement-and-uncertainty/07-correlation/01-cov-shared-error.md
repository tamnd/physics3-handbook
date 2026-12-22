---
title: Shared errors
---

Why did the two lengths of the opening move together? Because one tape read both. Chapter 6 treated the error of each input as a separate draw. That picture holds when each input comes from its own instrument, read once, with nothing else in common. It fails as soon as two inputs share a cause of error. Estimates whose errors share a cause are **correlated input quantities** [@jcgm2008gum]. If you knew the error of one, you would know something about the error of the other.

## Where a shared error comes from

Where should you look for a shared cause? A laboratory has a short list, and @fig:cov-shared-causes draws all five. Check each of them whenever you write a budget.

- *One instrument for two inputs.* A tape that is stretched reads every length short by the same fraction. A caliper whose jaws do not close to zero adds the same offset to every reading.
- *One calibration or reference.* A set of masses calibrated together against one standard shares the error of that standard. Two thermometers calibrated in one bath share the error of the reference thermometer of the bath.
- *One condition.* The temperature of a room expands two steel rules together. A draught that slows a pendulum slows it in every run of a session.
- *One reading used twice.* A zero reading subtracted from several readings puts its error into all of them. A mean used in two formulas carries one error into both results.
- *Readings taken at the same moments.* Two thermometers read together in a bath that drifts both see the drift.

But some errors are not shared, even on one instrument. The display rounds each reading in its own way. The eye sets each end of a tape anew, and a hand starts a stopwatch with a new delay each time. So an input usually has a shared part and an independent part, and the tape shows how to split them.

::: figure fig:cov-shared-causes {fig=f2-07-shared-causes width=1}
Five causes of a shared error, each with two inputs and the one source they share. (a) One tape for two lengths. (b) One reference mass for a set of masses. (c) One room temperature for two steel rules. (d) One zero reading subtracted from two readings. (e) Two thermometers read together in one bath. In each panel an arrow runs from the shared source to each input.
:::

## The shared and the independent part

How large is each part? Take the tape of the opening. Let $k$ be its scale factor: a reading of $L$ on the tape is a true length $(1 + k)L$. The tape is within 0.2 percent of true, so $k$ has the estimate 0. As a rectangular distribution, it has the standard uncertainty $u(k) = 0.002/\sqrt{3} = 0.0011547$. Each end of each length is set by eye, and the two settings of one length give it an independent error with $u = \qty{0.3}{mm}$. The errors of the two lengths are
$$ \delta_1 = L_1\, \delta_k + \varepsilon_1 , \qquad \delta_2 = L_2\, \delta_k + \varepsilon_2 , $$ {#eq:cov-tape-errors}
where $\delta_k$ is the error of the scale factor and $\varepsilon_1$, $\varepsilon_2$ are the reading errors. The first term of each line is the shared part: one draw of $\delta_k$ enters both. The second is the independent part.

Each length still has a standard uncertainty, found as in Chapter 5 by adding the two parts in quadrature. The shared part of $L_1 = \qty{1.200}{m}$ is $L_1 u(k) = \qty{1.3856}{mm}$, and that of $L_2 = \qty{0.800}{m}$ is $\qty{0.9238}{mm}$. So
$$ u(L_1) = \sqrt{1.3856^2 + 0.3^2}\ \mathrm{mm} = \qty{1.4177}{mm} , \qquad u(L_2) = \sqrt{0.9238^2 + 0.3^2}\ \mathrm{mm} = \qty{0.9713}{mm} . $$
But these two numbers hide the fact that the lengths share an error. The shared part is 95.5 percent of the variance of $L_1$ and 90.5 percent of that of $L_2$. A budget that lists only $u(L_1)$ and $u(L_2)$ has lost this fact. @sec:cov-covariance gets it back as a number, the covariance.

@fig:cov-shared-input splits each uncertainty into its two parts. Move the slider of the online figure to change the share of the scale factor, and watch the two lengths move together or apart.

::: figure fig:cov-shared-input {fig=f2-07-shared-input width=1 interactive=shared-input}
The standard uncertainty of each input split into a shared part and an independent part, drawn as the two sides of a right triangle whose long side is the standard uncertainty. (a) Two lengths read with one tape: $L_1 = \qty{1.200}{m}$ has the shared part 1.386 mm and $L_2 = \qty{0.800}{m}$ has 0.924 mm, each with an independent part of 0.3 mm. (b) The diameter and the thickness of a coin read with one caliper: each has the shared part 0.0115 mm and the independent part 0.0029 mm.
:::

::: example ex:cov-caliper (Two lengths on one caliper)
A caliper with a display of 0.01 mm reads the diameter of a coin as $D = \qty{21.21}{mm}$ and its thickness as $H = \qty{1.95}{mm}$. The maker gives a maximum error of $\pm\qty{0.02}{mm}$ over the first 100 mm. Assume that this error is mostly in the zero of the jaws, so that it is the same in both readings. Find the shared part and the independent part of $u(D)$ and $u(H)$.

*Estimate.* The shared error can reach 0.02 mm, but the display only rounds to 0.01 mm. So most of each uncertainty is shared.

*Solve.* The shared error is an offset $\delta_0$, the same for both lengths, as a rectangle of half-width 0.02 mm: $u_0 = 0.02/\sqrt{3}\ \mathrm{mm} = \qty{0.011547}{mm}$. The display adds an independent error to each reading, as a rectangle of half-width 0.005 mm: $u = 0.005/\sqrt{3}\ \mathrm{mm} = \qty{0.0028868}{mm}$. So
$$ u(D) = u(H) = \sqrt{0.011547^2 + 0.0028868^2}\ \mathrm{mm} = \qty{0.011902}{mm} . $$
The shared part is $0.011547^2/0.011902^2 = 94.1$ percent of each variance.

*Check.* Unlike the tape, the shared error here does not grow with the length. It is the same 0.0115 mm in the thickness of 1.95 mm as in the diameter of 21.21 mm. So it is 0.59 percent of the thickness and 0.054 percent of the diameter (@fig:cov-shared-input, panel b). @sec:cov-ratio shows what this does to the density of the coin.
:::

So a shared error can be a scale factor, which grows with the reading, or an offset, which does not. The rest of this chapter treats the two alike, because in both, one draw enters two inputs. They differ only in how large the shared part is in each input.

::: check chk:cov-shared-error
1. Which of these pairs have errors with a shared cause? (a) The masses of two apples on one kitchen scale. (b) The times of two pendulums, each on its own stopwatch. (c) The length and the width of a sheet read with one ruler.
2. A tape has $u(k) = 0.001$, and the reading of each length has $u = \qty{0.5}{mm}$. Find the shared and the independent part of the uncertainty of a length of 2.000 m.
3. Two readings $r_1$ and $r_2$ have the zero reading $z$ subtracted from each. Which part of the error of $r_1 - z$ is shared with that of $r_2 - z$?
:::
