---
title: Exercises
---

## The unit check

::: exercise exr:san-impulse-file {level=1 kind=computation}
A file holds the impulses of three firings of a thruster: 0.20, 0.35 and 0.90. The file says nothing of the unit. (a) Write the three impulses in newton seconds if the numbers are pound-force seconds. (b) A program reads them as newton seconds. By how much does it underestimate the sum of the three? (c) Write one line that the file could have held to prevent the error.
:::

::: exercise exr:san-gimli-litres {level=1 kind=computation}
The fuel of the Boeing 767 of @ex:san-gimli has about 0.80 kg in each litre. (a) With this factor, find how many litres the crew had to add to the 7682 L in the tanks to have 22 300 kg. (b) How many times larger is this than the 4916 L that were added? (c) Write the calculation of (a) with units in each line, and show where the unit check would have stopped the calculation of the crew.
:::

::: exercise exr:san-dose {level=2 kind=context}
A medicine is given at 5 mg for each kilogram of the mass of a child. A child weighs 44 lb, and a nurse writes the dose as $5 \times 44 = 220$ mg. (a) Give each number its unit and find the error. (b) Find the right dose, with $1\ \mathrm{lb} = \qty{0.4536}{kg}$. (c) Which of the three habits of @sec:san-units would have prevented the error?
:::

## Limiting cases, symmetry and sign

::: exercise exr:san-springs {level=1 kind=derivation}
Two springs of stiffness $k_1$ and $k_2$ hang one below the other. A student finds the stiffness of the pair as $k = k_1 k_2/(k_1 - k_2)$. (a) Check the formula when the two springs change places. (b) Check it for two equal springs. (c) The right formula is $k = k_1 k_2/(k_1 + k_2)$. Check it at $k_2 \to \infty$, a spring that does not stretch, and for two equal springs.
:::

::: exercise exr:san-incline {level=2 kind=derivation}
A block slides down a slope of angle $\theta$ with the coefficient of friction $\mu$. Its acceleration down the slope is $a = g(\sin\theta - \mu\cos\theta)$. (a) Check the formula at $\mu = 0$ and at $\theta = 90°$. (b) For $\mu = 0.30$, find the angle at which $a = 0$. (c) For $\mu = 0.30$ and $\theta = 10°$ the formula gives a negative $a$, an acceleration up the slope, for a block that starts at rest. What does the check of the sign tell you about where the formula holds?
:::

::: exercise exr:san-pendulum {level=2 kind=data}
@fig:san-exr-pendulum gives the period $T$ of a pendulum, in units of $T_0 = 2\pi\sqrt{L/g}$, against the amplitude $\theta_0$, computed from the exact law. Three formulas are drawn with it: $1 + \theta_0^{2}/16$, $1 - \theta_0^{2}/16$ and $1/\sqrt{\cos(\theta_0/2)}$. (a) Check each formula at $\theta_0 \to 0$. (b) Check the sign of the change of each for a larger swing. (c) A pendulum started upside down, at $\theta_0 = 180°$, balances and never swings. Which formula passes this limit? (d) Read from the figure up to which amplitude each formula that passes (b) is within 1 % of the exact period.
:::

::: figure fig:san-exr-pendulum {fig=f1-12-exr-pendulum width=0.8}
The period of a pendulum in units of $T_0 = 2\pi\sqrt{L/g}$ against the amplitude, for @exr:san-pendulum. The dots are the exact period. The curves are three formulas, and the light lines mark the limits at 0° and 180°.
:::

::: exercise exr:san-drag {level=3 kind=derivation}
A ball falls from rest in air, with a drag force in proportion to $v^{2}$. Its speed tends to the terminal speed $v_\mathrm{t}$, and by Newton's second law $\mathrm{d}v/\mathrm{d}t = g(1 - v^{2}/v_\mathrm{t}^{2})$. Two students give the speed as $v = v_\mathrm{t}\tanh(gt/v_\mathrm{t})$ and as $v = v_\mathrm{t}(1 - \mathrm{e}^{-gt/v_\mathrm{t}})$, drawn in @fig:san-exr-drag. (a) Check both formulas at $t \to 0$, where the ball falls freely, and at $t \to \infty$. (b) At the moment when $v = v_\mathrm{t}/2$, find the acceleration that Newton's law asks for, and the acceleration that each formula gives. (c) Which formula is right? For what law of drag is the other one right?
:::

::: figure fig:san-exr-drag {fig=f1-12-exr-drag width=0.8}
Two formulas for the speed of a ball that falls from rest in air, in units of the terminal speed $v_\mathrm{t}$, against $gt/v_\mathrm{t}$, for @exr:san-drag. Both start with the slope of free fall, the dotted line, and both tend to $v_\mathrm{t}$.
:::

## Is the size right?

::: exercise exr:san-estimate-first {level=1 kind=estimation}
A student gives three results. The air in a classroom 10 m by 8 m by 3 m has the mass 288 kg. A full bath holds 1500 kg of water. A kettle that heats 1 L of water from 20 °C to 100 °C in 3 min has the power 1.9 kW. (a) Estimate each in your head, before any calculation. (b) Which result is wrong, and by what factor?
:::

::: exercise exr:san-opera-numbers {level=2 kind=computation}
Use the baseline $L = \qty{730534.61}{m}$ of OPERA. (a) Find $(v - c)/c$ that a time shift of 73.2 ns by itself would give. (b) Find $(v - c)/c$ from the corrected shift of 6.5 ns, and compare it with $2.7 \times 10^{-6}$ of the paper. (c) The corrected shift has the uncertainties 7.4 ns and 8.3 ns. Put them together as the root of the sum of their squares. Is the shift consistent with zero?
:::

::: exercise exr:san-far-sources {level=1 kind=computation}
Suppose that neutrinos were faster than light by the part $2.48 \times 10^{-5}$, as OPERA first claimed. (a) By how much would neutrinos from the Sun arrive ahead of its light, which takes 500 s? (b) By how much would the neutrinos of a supernova 10 000 light years away in our galaxy arrive ahead of its light? (c) For which of the two sources could detectors on the Earth test the claim, and why?
:::

::: exercise exr:san-neutrino-mass {level=3 kind=estimation}
A neutrino with the mass $m$ and the energy $E \gg mc^{2}$ travels a little slower than light, with $(c - v)/c \approx m^{2}c^{4}/(2E^{2})$. The 11 neutrinos of Kamiokande II from SN 1987A had energies from 7.5 to 36 MeV and arrived within 13 s [@hirata1987]. (a) Find the difference in time of arrival of a neutrino of 7.5 MeV and one of 36 MeV after 162 000 years, as a formula in $mc^{2}$. (b) Assume that they left the star at the same time, and that the whole spread of 13 s came from the mass. Find the largest $mc^{2}$ in electronvolts. (c) Why is the answer of (b) an upper bound and not a measurement?
:::
