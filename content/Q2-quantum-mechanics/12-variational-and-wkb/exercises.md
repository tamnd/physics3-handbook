---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. All figures of the exercises are calculated. For an electron use $\hbar^2/2m = \qty{0.0381}{eV.nm^2}$. With $E - U$ in electronvolts the wave number is $\qty{5.123}{nm^{-1}} \times \sqrt{E - U}$.

## Guesses

::: exercise exr:vwk-trapezoid (A box with a flat roof) {level=2 kind=derivation}
@fig:vwk-ex-well shows three guesses for the ground state of a box of the length $L$. Each one rises evenly over the width $wL$ at both walls, and it is flat in between. (a) Which one has the highest mean energy? Decide from the picture, with one sentence. (b) Show that the mean energy is
$$ \langle E\rangle = \frac{\hbar^2}{2mL^2}\,\frac{2}{w\,(1 - \frac43w)} . $$
(c) Which $w$ is best, and by how many percent is its energy too high? (d) The tent with $w = \frac12$ has the energy $1.216\,E_1$. Which other $w$ gives the same value?
:::

::: figure fig:vwk-ex-well {fig=q2-12-ex-well width=0.9}
Three guesses for a box, with $w = 0.10$, 0.25 and 0.50. All are normalized. For @exr:vwk-trapezoid.
:::

::: exercise exr:vwk-spring (A tent for the spring) {level=2 kind=derivation}
Take the guess $\phi = e^{-\kappa|x|}$ for the ground state of the oscillator of Chapter 4. (a) Show that the kinetic energy is $\hbar^2\kappa^2/2m$. (b) Show that $\langle x^2\rangle = 1/(2\kappa^2)$, and find the mean energy. (c) Find the best $\kappa$ and the lowest energy. Compare it with $\frac12\hbar\omega$. (d) At which places is this guess bad? (e) Which energy would the family $e^{-ax^2}$ give, and why do you not need to calculate it?
:::

::: exercise exr:vwk-odd (The second level) {level=2 kind=computation}
You look for the second level of a box of the length $L$. The guess is $\phi = x(L - x)(L - 2x)$. (a) Why can its energy not lie below $E_2$? (b) Calculate its mean energy, and compare it with $E_2$. (c) A friend takes $\phi = x^2(L - x)$ for the second level and makes the energy as low as possible with more free numbers. Which level does the friend find?
:::

::: exercise exr:vwk-share (How much is wrong?) {level=1 kind=computation}
The best Gaussian for hydrogen has the energy $-\qty{11.55}{eV}$. The two lowest levels with $l = 0$ are $-13.61$ and $-\qty{3.40}{eV}$. (a) How large can the wrong share of the guess be at most, by @eq:vwk-share? (b) An integral over the exact state gives the true share of the ground state, 0.957. Find the mean energy $E_\chi$ of the wrong part. (c) This energy is positive. What does that mean for the electron?
:::

## Atoms and molecules

::: exercise exr:vwk-ions (Seven ions with two electrons) {level=2 kind=data}
Take helium and remove nothing but add protons: Li⁺, Be²⁺ and so on up to O⁶⁺ all have two electrons. @fig:vwk-ex-ions shows by how much @eq:vwk-best-charge misses the measured energy. (a) The measured energies of helium and of O⁶⁺ are $-79.0$ and $-\qty{1610.7}{eV}$. Calculate the energy of O⁶⁺ by the formula, and the error in percent for both. (b) The energy grows by a factor of 20 from helium to oxygen, but the first errors are nearly equal. Explain it with the second order of Chapter 11: how do the repulsion and the distances of the levels change with $Z$? (c) From carbon on, the error grows after all. The electrons near a nucleus with the charge $Z$ move with $Z/137$ of the speed of light. What has been left out?
:::

::: figure fig:vwk-ex-ions {fig=q2-12-ex-ions width=0.85}
The formula with one free charge lies too high by this energy, for ions with two electrons and the nuclear charge $Z$. Calculated from the ionization energies in the NIST tables [@kramida2026]. For @exr:vwk-ions.
:::

::: exercise exr:vwk-sun (Why sunlight starts where it does) {level=1 kind=computation}
It takes $\qty{0.754}{eV}$ to remove the second electron from the ion H⁻. (a) Up to which wavelength can light do this? (b) Green light has $\qty{550}{nm}$. How much kinetic energy does the freed electron get? (c) The guess with two charges gave $\qty{0.36}{eV}$. Which limit would follow from it? Would the guess lead you to a wrong answer for visible light?
:::

::: exercise exr:vwk-count (Count the electrons in orbitals) {level=1 kind=data}
The table shows three molecules [@huber1979].

| Molecule | Length (nm) | Energy to break it (eV) |
| --- | --- | --- |
| $\mathrm{H_2^+}$ | 0.106 | 2.65 |
| $\mathrm{H_2}$ | 0.074 | 4.48 |
| $\mathrm{He_2^+}$ | 0.108 | 2.36 |

(a) How many electrons does each one have in $\psi_+$ and in $\psi_-$? (b) Take the number in $\psi_+$ minus the number in $\psi_-$. Does the order of the bonds follow it? (c) $\mathrm{H_2}$ has twice as many binding electrons as $\mathrm{H_2^+}$, but its bond is not twice as strong. Why? (d) What do you expect for the ion $\mathrm{H_2^-}$?
:::

::: exercise exr:vwk-stretch (The free number that every guess has) {level=3 kind=derivation}
Take any guess for an atom, with the mean energies $T$ for the motion and $U$ for all electric terms. Now shrink it: divide all its lengths by a number $s$. (a) Show that the kinetic energy becomes $s^2T$ and the electric energy $sU$. (b) Find the best $s$ and the lowest energy. (c) Show that after this step the electric energy is exactly $-2$ times the kinetic energy. So this is true for every guess that has been stretched in the best way, also for a poor one. (d) Test it with the first guess for helium, $\zeta = 2$. It has $T = \qty{108.8}{eV}$ and $U = -\qty{183.7}{eV}$. (e) Do the same with the first row for $\psi_+$ in @tbl:vwk-bond-parts. What happens to the distance of the protons?

::: hint
For (a) use the slopes of @eq:vwk-kinetic, and ask what happens to a slope and to $1/r$ if every length is divided by $s$. For (b) you have a parabola in $s$.
:::
:::

## Waves with a changing length

::: exercise exr:vwk-read-wave (Read a wave) {level=2 kind=data}
@fig:vwk-ex-wave shows the real part of the wave of an electron with $E = \qty{10.0}{eV}$ that runs to the right. (a) Where is the electron fast, and where is it slow? Use two different signs of it. (b) Measure the wavelength near the left end and near the right end. Take several waves together. Find the kinetic energy at both places, and the potential. (c) By which factor should the height of the wave grow? Compare it with the figure. (d) The potential changes between about 3 and $\qty{5}{nm}$. Test @eq:vwk-slow there, and say whether many electrons turn back.
:::

::: figure fig:vwk-ex-wave {fig=q2-12-ex-wave width=1}
The real part of a wave at one moment. For @exr:vwk-read-wave.
:::

::: exercise exr:vwk-ladders (Three ladders, three valleys) {level=2 kind=data}
A particle sits in a valley $U = c\,|x|^k$ with a positive $k$. (a) Show with @eq:vwk-rule that its levels go like
$$ E_n \propto \left(n - \tfrac12\right)^{2k/(k + 2)} . $$
(b) @fig:vwk-ex-ladders shows the first levels of three valleys, with $k = 1$, 2 and 4. Which ladder belongs to which valley? (c) Check the exponent with the levels 3 and 5 of each ladder. (d) What do you get for a huge $k$? Which valley is this? (e) Put in $k = -1$ and compare with hydrogen. What is right, and what is not?
:::

::: figure fig:vwk-ex-ladders {fig=q2-12-ex-ladders width=0.9}
The first levels of three valleys, counted from the floor. For @exr:vwk-ladders.
:::

::: exercise exr:vwk-average (A small term in WKB) {level=3 kind=derivation}
Add a small smooth term $H'(x)$ to a valley with two soft walls. (a) The number of humps stays the same, so the integral in @eq:vwk-rule must stay the same too. Show that the level moves by
$$ \Delta E = \frac1T\oint H'\,\mathrm{d}t , $$
the mean of $H'$ over the *time* of one period $T$. (b) Compare this with the first order of Chapter 11 (@thm:ptb-first). Which density does the WKB wave have? (c) Apply it to the spring with the small term of @eq:ptb-quartic. You need the mean of $\cos^4$ over a period, $\frac38$. Show that $\Delta E = \frac32\,b\,\hbar\omega\,(n + \frac12)^2$, if you count $n$ from 0. (d) Compare this with @eq:ptb-quartic-first for $n = 0$, 2 and 10.

::: hint
Look at how $p = \sqrt{2m(E - U - H')}$ changes if $E$ and $H'$ both change a little. Then use $\mathrm{d}t = \mathrm{d}x/v$. In (c) the energy of the spring fixes the largest distance, $A^2 = 2E/m\omega^2$, and $x_0^2 = \hbar/m\omega$.
:::
:::

## Neutrons over a mirror

::: exercise exr:vwk-moon (A neutron on the Moon) {level=1 kind=computation}
On the Moon $g$ is $\qty{1.62}{m/s^2}$. (a) How high is the lowest bounce of a neutron there, by @eq:vwk-heights? (b) Find its energy. (c) Where is it easier to see the levels, on the Moon or on the Earth? Think of the slit and of the blur of the energy.
:::

::: exercise exr:vwk-room (How many states fit in a slit?) {level=1 kind=estimation}
Use $h_n = \qty{16.5}{\micro m} \times (n - \frac14)^{2/3}$. (a) How many states of a neutron have a height below $\qty{30}{\micro m}$, the widest slit of the lab? (b) How many for a slit of $\qty{1.0}{mm}$? (c) How many below $\qty{1}{m}$? (d) How far apart are the heights of two neighbouring states at $\qty{1}{m}$? Why does nobody notice the levels of a neutron that falls from a table?
:::

::: exercise exr:vwk-weigh (Weigh a neutron with a tone) {level=2 kind=data}
In Grenoble the steps from level 1 to 3 and from 1 to 4 were measured at $464.8 \pm 1.3$ and $649.8 \pm \qty{1.8}{Hz}$ [@cronenberg2018]. (a) Show that all these frequencies grow with $g$ like $g^{2/3}$. (b) With $g = \qty{9.805}{m/s^2}$ the exact levels give 462.9 and $\qty{647.1}{Hz}$. Find $g$ from each of the two measured tones, with its error. (c) The WKB rule gives 465.0 and $\qty{649.4}{Hz}$ for the same $g$. Which $g$ would you find with it? (d) The result of (c) lies closer to the true $g$ of the place. Does this make WKB the better theory here?
:::

::: exercise exr:vwk-which-state (Which state is this?) {level=2 kind=data}
@fig:vwk-ex-neutron shows where a neutron over a mirror on the Earth can be found. (a) Which level is it? (b) Calculate its height $h_n$ by the rule, and mark it in the figure. (c) Find the speed at the mirror and the wavelength there. Compare it with the distance of the first zeros in the figure. (d) Why do the humps get wider and higher towards the top?
:::

::: figure fig:vwk-ex-neutron {fig=q2-12-ex-neutron width=0.9}
The density of a neutron over a mirror against the height. For @exr:vwk-which-state.
:::

## Hills

::: exercise exr:vwk-hills (Rank three hills) {level=2 kind=data}
Electrons with $\qty{1.0}{eV}$ meet the three hills of @fig:vwk-ex-hills. All three are $\qty{3.0}{eV}$ high, and at the energy of the electrons all are $\qty{0.80}{nm}$ wide. (a) Rank the transmissions before you calculate anything. (b) Calculate $G$ for each hill. For a straight slope the integral of a root gives $\frac23$ of the width times the largest value. (c) Find the front factors and the three rates. (d) A computer finds $3.3 \times 10^{-5}$, $7.8 \times 10^{-4}$ and $5.6 \times 10^{-4}$. For which hill is the rule worst, and why?
:::

::: figure fig:vwk-ex-hills {fig=q2-12-ex-hills width=1}
Three hills. The red line is the energy of the electrons. For @exr:vwk-hills.
:::

::: exercise exr:vwk-tip (The current from a sharp tip) {level=2 kind=computation}
In Chapter 3 a strong field pulled electrons out of a metal (@eq:tnl-field). In the metal the fastest electrons have $\qty{7.0}{eV}$ over the floor, and $\phi = \qty{4.5}{eV}$ is missing to get out. (a) What kind of edge is the surface, and what kind is the far end of the barrier? Find the front factor. (b) Calculate $T$ in fields of 4.0 and $\qty{5.0}{V/nm}$. (c) Somebody forgets the front factor and finds the field from a measured $T$ near $\qty{4}{V/nm}$. How large is the error of the field? (d) What does this say about the worth of the front factor?
:::

::: exercise exr:vwk-nuclei (One factor for five nuclei) {level=1 kind=data}
The five nuclei of @tbl:tnl-alpha have these factors $s$ of the inner edge: 1.40 for thorium 232, 1.42 for uranium 238 and 1.52 for radium 226. Polonium 210 has 1.59 and polonium 212 has 1.88. (a) Divide each computed half-life by its $s$. For which nuclei does the result get better? (b) By how many powers of ten do the measured half-lives differ? By which factor does $s$ differ? (c) Why did the rule of Chapter 3 work so well without this factor?
:::
