---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter. Useful numbers: $\qty{1}{u} = \qty{1.6605e-27}{kg}$, $\hbar^2/m_\mathrm{e} = \qty{0.0762}{eV.nm^2}$, and $k_\mathrm{B} \times \qty{300}{K} = \qty{0.02585}{eV}$. A wave number of $\qty{1000}{cm^{-1}}$ belongs to a photon of $\qty{0.1240}{eV}$.

## A minimum is a spring

::: exercise exr:qho-gases (Three gases, three bonds) {level=1 kind=computation}
The small swings of three molecules have the wave numbers 2359 for $\mathrm{N_2}$, 1580 for $\mathrm{O_2}$ and $\qty{917}{cm^{-1}}$ for $\mathrm{F_2}$. One atom has the mass 14.003, 15.995 and $\qty{18.998}{u}$. (a) Find the stiffness of the three bonds. (b) Chemists draw three lines between the atoms of $\mathrm{N_2}$, two in $\mathrm{O_2}$ and one in $\mathrm{F_2}$. Do the numbers agree with this picture? (c) Can you see these swings in the infrared light that has passed through the gases?
:::

::: exercise exr:qho-read (Read a spring from a curve) {level=2 kind=data}
@fig:qho-ex-well shows the potential energy of hydrogen chloride near its bond length. The masses are 1.008 and $\qty{34.969}{u}$. (a) Read $U$ at $x = \qty{-10}{pm}$ and at $x = \qty{10}{pm}$. Why are they not equal? (b) Take the mean of the two, and find the stiffness. Why is the mean better than each one? (c) Find the wave number of the small swings. The measured one is $\qty{2991}{cm^{-1}}$. (d) Would you get a better value from $\pm\qty{5}{pm}$?
:::

::: figure fig:qho-ex-well {fig=q2-04-ex-well width=0.85}
The potential energy of hydrogen chloride near its minimum, for @exr:qho-read.
:::

::: exercise exr:qho-morse (A formula for a whole well) {level=2 kind=derivation}
A good model for the well of a molecule is $U = D\,\bigl(1 - e^{-bx}\bigr)^2$, with the depth $D$ and a constant $b$. (a) What is $U$ at $x = 0$ and far out? (b) Expand the exponential function for small $x$. Show that $k = 2Db^2$. (c) Show that the next term is $-bx$ times the first one. (d) Carbon monoxide has $k = \qty{1902}{N/m}$ and $D = \qty{11.2}{eV}$. Find $b$, and the $x$ at which the parabola is wrong by 10 %.
:::

## The equation without units

::: exercise exr:qho-ion (An ion in a trap) {level=1 kind=computation}
A calcium ion of $\qty{40.0}{u}$ swings in an electric trap with $\omega/2\pi = \qty{1.0}{MHz}$. (a) Find $x_0$ and the spread $\Delta x$ of the lowest state. (b) Find $\hbar\omega$ in electronvolts. (c) At which temperature is $k_\mathrm{B}T$ equal to $\hbar\omega$? (d) You want half the spread. How must you change the frequency of the trap?
:::

::: exercise exr:qho-field (A spring that is pulled) {level=2 kind=derivation}
A constant force $F$ pulls at a particle on a spring, so its potential energy is $\frac12m\omega^2x^2 - Fx$. (a) Write it as a parabola again, with the bottom at a new place $d$ and at a new height. (b) What are the levels, and what are the wave functions? Which light does the particle absorb now? (c) @fig:qho-ex-field shows an example. Read $d$ and the shift of the levels, and find $F$ in units of $\hbar\omega/x_0$. (d) A stray field of $\qty{1.0}{V/m}$ acts on the ion of @exr:qho-ion. How far does it move the ion? Compare with $x_0$.
:::

::: figure fig:qho-ex-field {fig=q2-04-ex-field width=0.85}
The potential energy and the three lowest levels, without a force (dashed) and with a constant force (solid), for @exr:qho-field.
:::

::: exercise exr:qho-quartic (A bowl with a flat bottom) {level=3 kind=derivation}
A particle has the potential energy $U = \beta x^4$. Close to the minimum there is no parabola. (a) Take a Gaussian of the spread $s$. The mean of $x^4$ in it is $3s^4$. Write down its mean energy. (b) Find the $s$ with the lowest mean energy, and this energy. (c) Measure energies in $(\hbar^2/2m)^{2/3}\beta^{1/3}$. The exact lowest level is 1.060. How good is your value? Is it too high or too low, and could it be the other way? (d) Do the same for a spring. Why is the result exact there?
:::

## A series that must end

::: exercise exr:qho-by-hand (Two states by hand) {level=1 kind=computation}
Use @eq:qho-recursion. (a) Find the polynomial $g$ for $\varepsilon = \frac72$, starting with $a_1 = 1$. (b) Find it for $\varepsilon = \frac92$, starting with $a_0 = 1$. (c) Compare both with @tbl:qho-hermite. (d) Where are the nodes?
:::

::: exercise exr:qho-shots (Too low or too high) {level=2 kind=data}
@fig:qho-ex-shots shows three solutions of @eq:qho-unitless for three energies that lie close together. All start with the height 1 and the slope 0. Only the right half is drawn. (a) Which one belongs to a level? (b) How many nodes does the whole state have? Find its energy. (c) Which of the other two has too little energy? Give a reason without a formula. (d) Between which two values does $\varepsilon$ lie for the curve in panel (c)?
:::

::: figure fig:qho-ex-shots {fig=q2-04-ex-shots width=1}
Three shots for three energies, for @exr:qho-shots.
:::

::: exercise exr:qho-half (A spring with a wall) {level=2 kind=derivation}
A hard wall stands at $x = 0$. For $x > 0$ the particle feels the spring, $U = \frac12m\omega^2x^2$. (a) Which states of the whole spring also solve this problem? (b) Write down the levels. How large are the steps? (c) What must you change in the norm? (d) A ball bounces from the wall and swings only on one side. Find its frequency, and compare it with the step.
:::

::: exercise exr:qho-power (From a corner to a box) {level=3 kind=derivation}
A particle moves in $U = C|x|^p$ with $p > 0$. (a) How do the distance of the turning points and the largest momentum grow with $E$? (b) Count half waves as in @sec:qho-series. Show that high levels go as $E \propto n^{2p/(p + 2)}$. (c) Test it for the spring and for the box, which is the case of an endless $p$. (d) For which $p$ do the steps shrink? The steps of a molecule shrink. What does that say about the shape of its well?
:::

## The states and the spring

::: exercise exr:qho-peaks (Where to look) {level=1 kind=computation}
(a) At which places is a particle in the state $n = 1$ most often found? Where are its turning points? (b) Do the same for $n = 2$. How much higher are the outer bumps of the density than the middle one? (c) For a high $n$ the last bump lies close to the turning point. Why does it never lie outside?
:::

::: exercise exr:qho-density (Which state is it?) {level=2 kind=data}
@fig:qho-ex-density shows the density of a calcium ion of $\qty{40.0}{u}$ in a trap. (a) Which state is it? (b) The nodes of $H_3$ are at $\xi = 0$ and $\pm\sqrt{3/2}$. Find $x_0$ from the graph. (c) Find the frequency of the trap. (d) Find the energy of the ion in electronvolts, and its turning points. (e) A second ion in the same trap has a density with one bump. How wide is it, from middle to where it has fallen to $1/e$?
:::

::: figure fig:qho-ex-density {fig=q2-04-ex-density width=0.85}
The density of an ion in a trap, for @exr:qho-density.
:::

::: exercise exr:qho-tail (Beyond the turning point once more) {level=2 kind=derivation}
The particle is in the state $n = 1$. (a) Show that $\psi_1^2\,\mathrm{d}x = \frac{2}{\sqrt\pi}\,\xi^2e^{-\xi^2}\,\mathrm{d}\xi$. (b) Integrate by parts, and show that the chance to find it beyond its turning points is $1 - \operatorname{erf}\sqrt3 + 2\sqrt{3/\pi}\;e^{-3}$. (c) Find the number, with $\operatorname{erf}\sqrt3 = 0.98569$. (d) It is smaller than for $n = 0$. Which of the two particles is found farther from the middle, all the same?
:::

::: exercise exr:qho-sum (The smallest swing) {level=2 kind=derivation}
A particle starts in $\Psi = (\psi_0 + \psi_1)/\sqrt2$. (a) Show that $\psi_1 = \sqrt2\,\xi\,\psi_0$. (b) Show that the mean position is $\langle x\rangle = \frac{x_0}{\sqrt2}\cos\omega t$. (c) Find the mean energy. How far would a ball with this energy swing? (d) Now take $(\psi_0 + \psi_2)/\sqrt2$. Does its mean position swing? What does its density do, and how often in one period of the ball?
:::

::: exercise exr:qho-warm (Warm gases) {level=1 kind=computation}
In a warm gas the number of molecules in a level falls by the factor $e^{-\Delta E/(k_\mathrm{B}T)}$ from one level to the next. (a) Find this factor at $\qty{300}{K}$ for carbon monoxide, with a step of $\qty{2143}{cm^{-1}}$. (b) At which temperature does it reach 1 %? (c) Iodine has a step of $\qty{214}{cm^{-1}}$. Find its factor at $\qty{300}{K}$, and the part of its molecules in the lowest state. (d) Which of the two gases shows more than one band of the kind in @fig:qho-opening?
:::

## The ladder

::: exercise exr:qho-rungs (Steps by hand) {level=1 kind=computation}
Use only @eq:qho-roots. (a) What are $\hat{a}\,\psi_9$ and $\hat{a}^\dagger\psi_{15}$? (b) What are $\hat{a}\,\hat{a}\,\psi_3$ and $\hat{a}\,\hat{a}\,\hat{a}\,\psi_2$? (c) What are $\hat{a}^\dagger\hat{a}\,\psi_4$ and $\hat{a}\,\hat{a}^\dagger\,\psi_4$? Does their difference agree with @eq:qho-order? (d) A particle on a spring has the energy $\frac{27}{2}\hbar\omega$. How many steps is it above the ground, and by which factor does $\hat{a}$ multiply its state?
:::

::: exercise exr:qho-order (The order counts) {level=2 kind=derivation}
(a) Show that $\hat{H} = \hbar\omega\,(\hat{a}\,\hat{a}^\dagger - \frac12)$. Why is the sign of the $\frac12$ now a minus? Test the formula on $\psi_0$. (b) Multiply out $(\hat{a} + \hat{a}^\dagger)(\hat{a} + \hat{a}^\dagger)$, and take care of the order. (c) Which terms of (b) give a mean value in $\psi_n$ that is not zero? Find $\langle x^2\rangle$ again. (d) Show that $\hat{a}\,(\hat{a}^\dagger)^2 - (\hat{a}^\dagger)^2\,\hat{a} = 2\hat{a}^\dagger$.
:::

## Mean values and light

::: exercise exr:qho-shake (How much a bond shakes) {level=1 kind=computation}
Hydrogen, $\mathrm{H_2}$, has the reduced mass $\qty{0.504}{u}$ and small swings with the wave number $\qty{4401}{cm^{-1}}$. Its bond is $\qty{74.1}{pm}$ long. (a) Find $x_0$. (b) Find the spread of the length of the bond in the lowest state and in the state $n = 1$. What part of the bond is this? (c) Find the spread of the relative speed of the two atoms in the lowest state. (d) Compare with carbon monoxide. Which has the larger share in the difference, the softer spring or the smaller mass?
:::

::: exercise exr:qho-crooked (A push that is not straight) {level=2 kind=derivation}
The charge at the ends of a real molecule does not grow evenly with $x$. Then light pushes with $x + cx^2$, where $c$ is small. (a) Find $x^2\,\psi_0$ as a sum of states. (b) Which new step does this allow from the lowest state? (c) The strength of a step goes with the square of its factor. Show that the new step is weaker than the step from 0 to 1 by about the factor $c^2x_0^2$. (d) How large must $cx_0$ be for a factor of 130? In real carbon monoxide this is not the whole story. What else makes the band from 0 to 2 possible?
:::

## The state that swings

::: exercise exr:qho-weights (Read a swing from its steps) {level=2 kind=data}
A calcium ion with $x_0 = \qty{15.9}{nm}$ was in its lowest state. Then its trap was moved aside in no time by the distance $d$. @fig:qho-ex-weights shows how often a measurement finds each level. (a) Compare the bars for $n = 0$ and $n = 1$, and find $\bar{n}$ from @eq:qho-poisson. (b) Test the value with the bars for 2 and 3. (c) How far was the trap moved? (d) How do the bars change if it is moved twice as far?
:::

::: figure fig:qho-ex-weights {fig=q2-04-ex-weights width=0.85}
The probabilities of the levels of an ion, for @exr:qho-weights.
:::

::: exercise exr:qho-breathing (A packet that breathes) {level=3 kind=derivation}
A packet on a spring starts at rest with its centre at $x = 0$. Its wave function is a real Gaussian with the spread $s$. (a) Write it as a sum of states. Show that $\langle x^2\rangle$ can contain only a constant and terms that swing with $2\omega$. (b) The start is real. Show that then $\langle x^2\rangle = A + B\cos2\omega t$. (c) Find $A$ from the energy and $B$ from the start, and show @eq:qho-breathing. (d) What becomes of the formula if the spring is taken away, so that $\omega$ goes to zero? (e) An ion with $x_0 = \qty{15.9}{nm}$ starts with half the spread of its lowest state. How wide does it get, and when?
:::

## Real molecules

::: exercise exr:qho-oxygen (The other heavy molecule) {level=1 kind=computation}
In one of 500 molecules of carbon monoxide the oxygen atom has the mass $\qty{17.999}{u}$, not $\qty{15.995}{u}$. (a) Find the reduced mass and the factor $\rho$ of the frequency. (b) Predict the first step as in @ex:qho-isotope. (c) Which of the two changes shifts the band more, one more neutron in the carbon or two more in the oxygen? Give the reason.
:::

::: exercise exr:qho-chloride (Two bands of hydrogen chloride) {level=2 kind=computation}
Hydrogen chloride takes infrared light at $\qty{2886}{cm^{-1}}$ and, much more weakly, at $\qty{5668}{cm^{-1}}$. These are the steps from 0 to 1 and from 0 to 2 [@huber1979]. (a) Find $\chi\,\hbar\omega$ as a wave number from these two numbers. (b) Find $\hbar\omega$ and $\chi$. (c) Predict the depth of the well with @eq:qho-depth. (d) Measured is $\qty{4.62}{eV}$. The model was much better for carbon monoxide. Over which part of the ladder do the data reach in each case?
:::

::: exercise exr:qho-area (The area under the steps) {level=3 kind=derivation}
Draw the steps of a molecule against $n + 1$, as in @fig:qho-morse. (a) Why is the sum of all steps the energy that lifts the molecule from its lowest state to the end of the ladder? (b) Take the straight line of @eq:qho-shrink. Show that the area of the triangle under it is $\hbar\omega/(4\chi)$. (c) The sum of the steps is a little less than the triangle. Which strip is missing on the left, and what does its energy mean? (d) For hydrogen the formula gives $\qty{4.95}{eV}$, and the measured depth is $\qty{4.75}{eV}$. What does this tell you about the high steps of the real molecule?
:::
