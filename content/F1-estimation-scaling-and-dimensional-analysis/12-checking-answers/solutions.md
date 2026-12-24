---
title: Solutions
---

## Check yourself

::: answer chk:san-ready
1. $150\ \mathrm{lb} \times \qty{0.4536}{kg}/(1\ \mathrm{lb}) = \qty{68.0}{kg}$.
2. $\dim(v^{2}/g) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}) = \mathsf{L}$, a length.
3. $t = \qty{7.30e5}{m}/\const{c} = \qty{2.4e-3}{s}$, or 2.4 ms.
:::

::: answer chk:san-units
1. $50\ \mathrm{lbf\,s} \times \qty{4.448}{N.s}/(1\ \mathrm{lbf\,s}) = \qty{222}{N.s}$.
2. The number is $\qty{0.070}{L/km}$. A reader who wants kilometres for each litre and takes the number as $\qty{0.070}{km/L}$ is wrong by a factor of about 200, since the car goes $100/7.0 = \qty{14.3}{km}$ on a litre.
3. A pound-force second and a newton second are both impulses, with the dimension $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$. Each equation was homogeneous in either unit. The two units differ by the pure number 4.45, and the check of dimensions cannot see a pure number.
:::

::: answer chk:san-limits
1. At $\theta_0 \to 0$ it gives $2\pi\sqrt{L/g}$, the period of small swings, so it passes. But for a larger $\theta_0$ it gives a shorter period, so it has the wrong sign and fails the second check. The right formula has $1 + \theta_0^{2}/16$.
2. At $\theta = 90°$ the block falls freely and $v = \sqrt{2gh}$, which the formula gives. At $\theta \to 0$ the formula gives $v \to 0$. But without friction the block still drops the height $h$, so its energy gives $v = \sqrt{2gh}$ at any angle. The formula fails, and the right one has no $\sin\theta$.
3. The wrong formula is half of the right one at every angle. A limit at which the right formula is zero finds the wrong one zero too, and the symmetry about 45° holds for both. A limit tests how a formula changes, not a factor that is the same everywhere.
:::

::: answer chk:san-size
1. In your head, $70 \times 10 \times 3 \approx \qty{2000}{J}$. The result is 100 times larger, as if the height had been put in as 300, in centimetres. The right value is $70 \times 9.8 \times 3\ \unit{J} = \qty{2.1e3}{J}$.
2. $\qty{500}{s} \times 10^{-5} = \qty{5e-3}{s}$, or 5 ms.
3. Laws such as relativity have passed many tests, and a result far from all of them is much more often a slip or a fault, as with OPERA, than a new law. A search for the error costs little, and a false claim costs much.
:::

::: answer chk:san-neutrino-lab
1. $\Delta t = \qty{3.5}{h} = \qty{1.26e4}{s}$, and 30 000 years is $\qty{9.47e11}{s}$, so $|v - c|/c \lesssim 1.3 \times 10^{-8}$.
2. $\qty{5}{s}/\qty{9.47e11}{s} = 5.3 \times 10^{-12}$.
3. It compares neutrinos with neutrinos, all timed by one clock. It assumes only that they left the star within a short time of each other, not when the light left.
:::

## Exercises

::: answer exr:san-impulse-file
(a) 0.89, 1.56 and 4.00 N s. (b) It reads 1.45 N s in place of 6.45 N s, so it is low by 5.00 N s, a factor of 4.45. (c) For example, `unit: N s` at the head of the file, with the numbers converted to newton seconds.
:::

::: solution exr:san-impulse-file
(a) Multiply by $\qty{4.448}{N.s}$ for each pound-force second: $0.20 \times 4.448 = 0.89$, $0.35 \times 4.448 = 1.56$ and $0.90 \times 4.448 = 4.00$ N s.

(b) The true sum is $\qty{6.45}{N.s}$. Read as newton seconds the sum is $0.20 + 0.35 + 0.90 = \qty{1.45}{N.s}$. The program is low by $\qty{5.00}{N.s}$, and the true sum is 4.45 times what it reads.

(c) A line that names the unit, such as `unit: N s`, lets the program that reads the file test the unit before it uses the numbers. The interface of the Mars Climate Orbiter asked for newton seconds, but the file itself did not say which unit it held [@mcomib1999].
:::

::: answer exr:san-gimli-litres
(a) About 20 190 L. (b) 4.1 times. (c) See the solution.
:::

::: solution exr:san-gimli-litres
(a) In the tanks: $7682\ \mathrm{L} \times \qty{0.80}{kg/L} = \qty{6146}{kg}$. To add: $22\,300\ \mathrm{kg} - 6146\ \mathrm{kg} = \qty{16154}{kg}$, or $\qty{16154}{kg}/(\qty{0.80}{kg/L}) = 20\,190$ L. The report, with 0.805 kg/L, gives 20 036 L [@lockwood1985].

(b) $20\,190/4916 = 4.1$.

(c) The crew multiplied $7682\ \mathrm{L} \times 1.77\ \mathrm{lb/L} = 13\,597\ \mathrm{lb}$ and then subtracted this from 22 300 kg. With the units written, the line $22\,300\ \mathrm{kg} - 13\,597\ \mathrm{lb}$ cannot be done, and the calculation stops until the pounds are turned into kilograms.
:::

::: answer exr:san-dose
(a) The dose is 5 mg/kg and the mass is 44 lb, so the product is in mg·lb/kg, not in mg. (b) 100 mg. (c) Convert at the start.
:::

::: solution exr:san-dose
(a) $5\ \mathrm{mg/kg} \times 44\ \mathrm{lb} = 220\ \mathrm{mg\,lb/kg}$. The unit is not a mass, so the result cannot be a dose in milligrams.

(b) $44\ \mathrm{lb} \times \qty{0.4536}{kg}/(1\ \mathrm{lb}) = \qty{20.0}{kg}$, so the dose is $\qty{5}{mg/kg} \times \qty{20.0}{kg} = \qty{100}{mg}$. The nurse's dose is 2.2 times too large, the ratio of the units.

(c) The habit of converting at the start: with the mass of the child written in kilograms first, the product is in milligrams. Writing the units in every line would also have shown the error.
:::

::: answer exr:san-springs
(a) The formula changes sign, so it fails. (b) It gives an infinite stiffness, which is wrong. (c) $k \to k_1$ as $k_2 \to \infty$, and $k = k_1/2$ for two equal springs; both are right.
:::

::: solution exr:san-springs
(a) With the springs changed, $k_2 k_1/(k_2 - k_1) = -k$. The pair is the same, so the stiffness cannot change, and it cannot be negative. The formula fails the check of symmetry.

(b) For $k_1 = k_2$ the bottom is zero and $k$ is infinite: two springs would make a pair that does not stretch at all. This is wrong.

(c) As $k_2 \to \infty$, $k = k_1/(k_1/k_2 + 1) \to k_1$. A spring that does not stretch adds nothing, and the pair is as stiff as the first spring. For $k_1 = k_2$, $k = k_1^{2}/(2k_1) = k_1/2$. Each spring carries the same force and stretches by the same amount, so the pair stretches twice as far and is half as stiff. The right formula is symmetric in $k_1$ and $k_2$, and it passes all three checks.
:::

::: answer exr:san-incline
(a) $a = g\sin\theta$ at $\mu = 0$, and $a = g$ at $\theta = 90°$. (b) 16.7°. (c) The formula holds only while the block slides down.
:::

::: solution exr:san-incline
(a) At $\mu = 0$, $a = g\sin\theta$, the acceleration down a slope without friction. At $\theta = 90°$, $\cos\theta = 0$, so the friction is zero, and $a = g$: the block falls freely beside a wall that does not press on it.

(b) $a = 0$ where $\tan\theta = \mu = 0.30$, at $\theta = 16.7°$.

(c) $a = 9.8 \times (\sin 10° - 0.30\cos 10°)\ \unit{m/s^2} = \qty{-1.19}{m/s^2}$. Friction opposes the motion and cannot start a block moving up a slope. The formula takes the force of friction as $\mu$ times the normal force, pointing up the slope, and that holds only while the block slides down. Below 16.7° a block at rest stays at rest, and the friction is smaller than $\mu$ times the normal force. The check of the sign shows where the formula ends.
:::

::: answer exr:san-pendulum
(a) All three give 1. (b) $1 + \theta_0^{2}/16$ and $1/\sqrt{\cos(\theta_0/2)}$ grow; $1 - \theta_0^{2}/16$ falls and fails. (c) Only $1/\sqrt{\cos(\theta_0/2)}$, which grows without limit. (d) Up to about 74° for $1 + \theta_0^{2}/16$, and about 96° for $1/\sqrt{\cos(\theta_0/2)}$.
:::

::: solution exr:san-pendulum
(a) At $\theta_0 = 0$ each formula gives $T/T_0 = 1$, the period of small swings.

(b) A larger swing takes longer, as the dots show. $1 + \theta_0^{2}/16$ grows with $\theta_0$, and so does $1/\sqrt{\cos(\theta_0/2)}$, since the cosine falls. $1 - \theta_0^{2}/16$ falls, so it has the wrong sign.

(c) A pendulum at 180° balances upside down and takes forever to swing, so the period must grow without limit. $1/\sqrt{\cos(\theta_0/2)}$ does, since $\cos 90° = 0$. $1 + \theta_0^{2}/16$ gives only $1 + \pi^{2}/16 = 1.62$ there.

(d) The exact values are 1.073 at 60° and 1.180 at 90°. $1 + \theta_0^{2}/16$ gives 1.069 and 1.154, low by 0.4 % and 2.2 %, so it leaves the band of 1 % near 74°. $1/\sqrt{\cos(\theta_0/2)}$ gives 1.075 and 1.189, high by 0.2 % and 0.8 %, and leaves the band near 96°. Both pass the checks of (a) and (b). Only the second passes (c), and it stays close to the exact period for longer.
:::

::: answer exr:san-drag
(a) Both give $v \approx gt$ for small $t$ and $v \to v_\mathrm{t}$ for large $t$. (b) Newton's law asks for $3g/4$. The tanh gives $3g/4$, and the exponential $g/2$. (c) The tanh is right. The exponential is right for a drag in proportion to $v$.
:::

::: solution exr:san-drag
(a) For small $x$, $\tanh x \approx x$ and $1 - \mathrm{e}^{-x} \approx x$, so both give $v \approx v_\mathrm{t} \cdot gt/v_\mathrm{t} = gt$, free fall. For large $x$, $\tanh x \to 1$ and $\mathrm{e}^{-x} \to 0$, so both tend to $v_\mathrm{t}$.

(b) Newton's law gives $g(1 - 1/4) = 3g/4$. For the tanh, $\mathrm{d}v/\mathrm{d}t = g(1 - \tanh^{2}(gt/v_\mathrm{t})) = g(1 - v^{2}/v_\mathrm{t}^{2})$, which is $3g/4$ at $v = v_\mathrm{t}/2$. For the exponential, $\mathrm{d}v/\mathrm{d}t = g\mathrm{e}^{-gt/v_\mathrm{t}} = g(1 - v/v_\mathrm{t})$, which is $g/2$.

(c) The tanh obeys the equation at every speed, so it is right. The exponential obeys $\mathrm{d}v/\mathrm{d}t = g(1 - v/v_\mathrm{t})$, the law for a drag in proportion to $v$, as for a small bead that falls slowly in oil. Both formulas pass the two limits. Only a check in the middle, against the equation itself, tells them apart.
:::

::: hint exr:san-drag
Differentiate each formula with respect to $t$, and write the result in terms of $v$ only.
:::

::: answer exr:san-estimate-first
(a) About 300 kg, about 150 kg and about 2 kW. (b) The bath, 10 times too large.
:::

::: solution exr:san-estimate-first
(a) The air: $\qty{1.2}{kg/m^3} \times \qty{240}{m^3} \approx \qty{300}{kg}$. The bath: about 1.5 m by 0.7 m, filled 0.15 m deep, holds about $\qty{0.16}{m^3}$, or 160 kg of water. The kettle: $\qty{4200}{J/(kg.K)} \times \qty{1}{kg} \times \qty{80}{K}/\qty{180}{s} \approx \qty{1900}{W}$.

(b) The bath is wrong by a factor of about 10. A volume of $\qty{0.15}{m^3}$ was perhaps written as 1.5 or turned into litres twice. The other two agree with the estimates.
:::

::: answer exr:san-opera-numbers
(a) $3.0 \times 10^{-5}$. (b) $2.67 \times 10^{-6}$, the value of the paper. (c) 11.1 ns, and 6.5 ns is 0.6 of it, so yes.
:::

::: solution exr:san-opera-numbers
(a) $t_c = \qty{2.4368}{ms}$, so $\qty{73.2e-9}{s}/\qty{2.4368e-3}{s} = 3.0 \times 10^{-5}$. The loose cable by itself was larger than the claimed effect.

(b) $\qty{6.5e-9}{s}/\qty{2.4368e-3}{s} = 2.67 \times 10^{-6}$, which rounds to the $2.7 \times 10^{-6}$ of the paper [@opera2012].

(c) $\sqrt{7.4^{2} + 8.3^{2}}\ \unit{ns} = \qty{11.1}{ns}$. The shift is 0.6 of its uncertainty, well inside it, so it is consistent with zero, that is, with neutrinos at the speed of light.
:::

::: answer exr:san-far-sources
(a) 12.4 ms. (b) 0.248 years, or about 91 days. (c) The supernova.
:::

::: solution exr:san-far-sources
(a) $\qty{500}{s} \times 2.48 \times 10^{-5} = \qty{0.0124}{s}$.

(b) $10\,000\ \text{years} \times 2.48 \times 10^{-5} = 0.248$ years, or 91 days.

(c) The Sun shines and sends neutrinos without a break, so there is no moment in its light to compare with a moment in its neutrinos. A supernova sends a short burst of neutrinos and then light, and the time between them can be measured. Neutrinos three months ahead of the light would be plain to see.
:::

::: answer exr:san-neutrino-mass
(a) $\Delta t = T\, \frac{m^{2}c^{4}}{2}\left(\frac{1}{E_1^{2}} - \frac{1}{E_2^{2}}\right)$, with $T = \qty{5.10e12}{s}$. (b) About 17 eV. (c) The burst at the star itself lasts seconds.
:::

::: solution exr:san-neutrino-mass
(a) Over the time $T$, a neutrino slower than light by the part $\epsilon$ arrives $\epsilon T$ after the light. The neutrino of 7.5 MeV is late by more than that of 36 MeV, by
$$ \Delta t = T\, \frac{m^{2}c^{4}}{2}\left(\frac{1}{E_1^{2}} - \frac{1}{E_2^{2}}\right) , $$
with $T = 162\,000\ \text{years} = \qty{5.10e12}{s}$.

(b) $1/7.5^{2} - 1/36^{2} = \qty{0.01701}{MeV^{-2}}$. With $\Delta t \le \qty{13}{s}$,
$$ m^{2}c^{4} \le \frac{2 \times \qty{13}{s}}{\qty{5.10e12}{s} \times \qty{0.01701}{MeV^{-2}}} = \qty{3.0e-10}{MeV^2} , $$
so $mc^{2} \le \qty{1.7e-5}{MeV}$, or about 17 eV.

(c) The neutrinos do not all leave the star at one moment. The collapse sends them out over some seconds, so a part of the 13 s comes from the star, and the mass can be smaller. The data give a largest value, not a value.
:::

::: hint exr:san-neutrino-mass
Write the delay of each neutrino as $\epsilon T$ with $\epsilon = m^{2}c^{4}/(2E^{2})$, and subtract the two delays.
:::

::: answer exr:san-rounding
(a) 100 ns. (b) 60.4 ns. (c) Eight figures. (d) It finds the small difference directly, without subtracting two close numbers.
:::

::: solution exr:san-rounding
(a) $t_c = \qty{730534.61}{m}/\const{c} = \qty{2.4368012}{ms}$, which is 2.4368 ms to five figures. The neutrino takes $t_c/(1 + \epsilon) = \qty{2.4367408}{ms}$, or 2.4367 ms. The difference of the rounded times is 0.0001 ms, or 100 ns.

(b) $\epsilon t_c = 2.48 \times 10^{-5} \times \qty{2.4368e-3}{s} = \qty{6.04e-8}{s}$, or 60.4 ns. The result of (a) is 66 % too large.

(c) The difference is $6 \times 10^{-5}$ ms, so the times must be kept to $10^{-7}$ ms to give it to three figures: 2.4368012 ms and 2.4367408 ms, eight figures each. With seven figures the difference is 60 ns, with two figures only.

(d) The formula $\epsilon t_c$ never forms the two close times. The relative error of a product is the sum of the relative errors of its factors, so three figures of $t_c$ give three figures of the result. Before you subtract two close numbers, look for a formula for their difference.
:::

::: answer exr:san-two-methods
(a) 2.44 ms. (b) Both used the same number from the table. (c) The check of the size, or the unit check.
:::

::: solution exr:san-two-methods
(a) $L/c = \qty{730.535}{km}/(\qty{3.00e5}{km/s}) = \qty{2.44e-3}{s}$, or 2.44 ms. With $L$ in metres and $c$ in kilometres per second, the result is in $\mathrm{m\,s/km}$, a thousandth of a second, and the student read it as seconds.

(b) The spreadsheet did the same division with the same two numbers. It checked the arithmetic, which was right, and not the input, which was wrong. Both methods shared the step that failed.

(c) The check of the size: light goes 300 000 km in a second, so 730 km takes about 1/400 of a second, not 2 s. The unit check also catches the error, if each number carries its unit: m divided by km/s is not s.
:::

::: answer exr:san-lab-clock
(a) 6.4 s, well inside the minute, so yes. (b) 3.039 h, or $\qty{1.094e4}{s}$, and again $2.1 \times 10^{-9}$. The minute changes the bound by 0.5 %. (c) For lining up single events of the two detectors.
:::

::: solution exr:san-lab-clock
(a) 7:35:41.37 − 7:35:35 = 6.4 s. The clock of Kamiokande II was uncertain by a minute, so the two first events may well be one moment of one burst.

(b) 10:37:55 − 7:35:35 = 3 h 2 min 20 s = 10 940 s = 3.039 h, and $\qty{10940}{s}/\qty{5.10e12}{s} = 2.1 \times 10^{-9}$. A clock wrong by a minute either way gives $\Delta t$ from 10 880 s to 11 000 s, and the bound from $2.13 \times 10^{-9}$ to $2.16 \times 10^{-9}$. The bound uses a time of three hours, and a minute is 0.5 % of it.

(c) The burst lasted about 12 s. A doubt of a minute hides which event of Kamiokande II came at the same time as which event of IMB, so the order of the events of the two detectors is unknown [@fiorillo2023]. A comparison of single events needs a clock good to a fraction of a second.
:::

::: answer exr:san-lab-order
(a) 12.6 MeV, 25.4 MeV and 10.2 MeV. (b) The energetic events would come first. The data do not show this. (c) No. They fit a mass, but they do not show it.
:::

::: solution exr:san-lab-order
(a) Before 1 s: 20.0, 13.5, 7.5, 9.2 and 12.8 MeV, with the mean 12.6 MeV. From 1 s to 2 s: 35.4, 21.0 and 19.8 MeV, with the mean 25.4 MeV. After 9 s: 8.6, 13.0 and 8.9 MeV, with the mean 10.2 MeV.

(b) A neutrino of high energy would be faster, and it would arrive first. The energies would fall with the time from the start. They do not: the events of the first second have a lower mean energy than the next three, and the event of the highest energy, 35.4 MeV, came 1.5 s after the first.

(c) A mass makes the neutrinos of low energy late, and the last three events have low energies. But the star does not send all its neutrinos at one moment, and their energy can change during the burst. The means are also uncertain. The standard error of the mean is 2.2 MeV for the first group and 1.4 MeV for the last, so their difference of 2.4 MeV is about one standard error. Three events cannot tell a mass from a change at the star. @exr:san-neutrino-mass uses the same events for an upper bound, not a measurement.
:::

::: answer exr:san-lab-square
(a) $4.8 \times 10^{-12}$ and $1.08 \times 10^{-10}$. (b) 524 s, or 8.7 min. (c) It passes the bound from the light and fails the bound from the spread.
:::

::: solution exr:san-lab-square
(a) $\epsilon(\qty{7.5}{MeV}) = 2.48 \times 10^{-5} \times (7.5/17\,000)^{2} = 4.8 \times 10^{-12}$, and $\epsilon(\qty{35.4}{MeV}) = 2.48 \times 10^{-5} \times (35.4/17\,000)^{2} = 1.08 \times 10^{-10}$.

(b) $(1.075 \times 10^{-10} - 0.048 \times 10^{-10}) \times \qty{5.10e12}{s} = \qty{524}{s}$, or 8.7 min.

(c) The fastest neutrino arrives $1.075 \times 10^{-10} \times \qty{5.10e12}{s} = \qty{548}{s}$ ahead of the light, 9 minutes, far less than the 3.04 h of @eq:san-lab-light. So the law passes the bound from the light, as the dashed line of @fig:san-exr-square shows. Its $\epsilon$ at 35.4 MeV is also below $2.1 \times 10^{-9}$. But the two neutrinos would arrive 524 s apart, and the events of Kamiokande II came within 12.44 s. The difference of $\epsilon$ is $1.03 \times 10^{-10}$, about 40 times the bound of @eq:san-lab-spread. The law fails, and only the spread shows it.
:::
