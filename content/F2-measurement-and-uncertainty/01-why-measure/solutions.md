---
title: Solutions
---

## Check yourself

::: answer chk:msr-why-ready
1. 0.000 035 kg is 0.035 g, or 35 mg. 2.5 μg is $2.5 \times 10^{-9}$ kg.
2. $6.626 / 6.022 = 1.100$ and $10^{-34} / 10^{23} = 10^{-57}$, so the quotient is $1.100 \times 10^{-57}$.
3. The sum is 7.22 s, so the mean is 1.805 s. The readings run from 1.78 s to 1.84 s, a spread of 0.06 s.
4. The scale reads 3 g high on 500 g, which is 0.6 percent.
5. Estimate the position between the marks, for example 143.7 mm. Writing only 144 mm throws away what you can see; writing 143.70 mm claims more than you can see. Chapter 2 turns the reading between the marks into a standard uncertainty.
:::

::: answer chk:msr-measurement
1. $T = 1.794(12)$ s. The interval of one standard uncertainty runs from 1.782 s to 1.806 s.
2. The difference is 0.5 g, and its standard uncertainty is $\sqrt{0.2^2 + 0.2^2} = 0.28$ g. The limit $2u(d)$ is 0.57 g, and 0.5 g is below it: the results are compatible, with the ratio 1.8.
3. The direction in which the diameter is taken, and whether the rim and its milled edge count. For a slightly oval coin the direction matters most: the measurand must say the largest diameter, the smallest, or the mean over all directions.
:::

::: answer chk:msr-error-uncertainty
1. The error is about $20.003 - 20.000\,0 = +0.003$ g. Here it can be given, because the certified mass is known ten times more finely than the balance displays, so it can stand in for the true value. The error is still uncertain by about 0.000 1 g from the certificate and by the rounding of the display.
2. A systematic error: it is the same in every run. The mean of 20 runs keeps the same 0.2 s; averaging reduces only the random part.
3. The phone is precise, because its readings agree to 0.01 m/s². It is not accurate: $g$ is at most about 9.83 m/s² anywhere at the surface of the Earth, so 9.95 m/s² has an error of more than 1 percent. In general you need a reference, here a known value of the local $g$, to judge the accuracy.
:::

::: answer chk:msr-si
1. The metre depends on $c$ and $\Delta\nu_\mathrm{Cs}$. The kilogram depends on $h$, $c$ and $\Delta\nu_\mathrm{Cs}$.
2. The number is exact because it defines the metre: whatever the speed of light is, the metre is the length that makes the number come out. Any measured length or speed still has the uncertainty of the realization of the metre and the second in the laboratory.
3. $\lambda = c/\nu = (299\,792\,458\ \mathrm{m/s}) / (473.612 \times 10^{12}\ \mathrm{Hz}) = 632.99$ nm, the red line of a helium-neon laser. It used $c$, and the frequency in hertz traces to $\Delta\nu_\mathrm{Cs}$ through the second.
:::

::: answer chk:msr-kilogram
1. The same coil in the same field gives the factor $BL$ in both modes, and it cancels when the two equations are divided. It cancels only if $BL$ is the same in the two modes: the field must not change between them, and the coil must be at the same place and move straight up.
2. The volume is $\pi D^3/6 = 4.294 \times 10^{-4}$ m³, or 429.4 cm³. A cell has the volume $(0.543 \times 10^{-9}\ \mathrm{m})^3 = 1.601 \times 10^{-28}$ m³, so about $2.68 \times 10^{24}$ cells fit, which hold $2.15 \times 10^{25}$ atoms.
3. About $1 \times 10^{-8}$ of its mass, or 10 μg. It came from the uncertainty of $h$: before 2019, $h$ was known to about $1 \times 10^{-8}$ and the prototype was exact. Fixing $h$ moved the uncertainty to the prototype.
:::

::: answer chk:msr-traceability
1. No. The chain is broken at the reference thermometer of the laboratory, which has no calibration and so no documented link to the SI. The certificate passes on a value with no traceable uncertainty.
2. $\sqrt{0.01^2 + 0.05^2 + 0.3^2} = 0.30$ g. Improve the comparison of 0.3 g first: the other two change the result by less than 0.005 g.
3. Wear removes a different amount of metal from each coin, so the masses spread more than the tolerance of the mint allows, and the tolerance no longer describes the coins. Wear also takes mass off every coin in the same direction, an error shared by all coins of the stack. A known mean does not remove the spread, and the uncertainty has no documented source.
:::

::: answer chk:msr-phone-g
1. The value of $g$ depends on the place: on the latitude and on the height. The measurand must name the place, by latitude and height, and the time, though the time matters little for a phone.
2. $g = 2H/t^2 = 2(1.50\ \mathrm{m}) / (0.553\ \mathrm{s})^2 = 9.81$ m/s². For a ping-pong ball the drag of the air is not negligible, so $H = \tfrac12 g t^2$ fails: the ball falls more slowly and the formula gives too small a $g$.
3. $g$ is proportional to $L$, so an error of 1 cm in 0.800 m changes $g$ by 1.25 percent.
:::

## Exercises

::: answer exr:msr-predict-check
(a) Pair (a): 6 g, 4.24 g, ratio 1.41. Pair (b): 2.0 mm, 0.71 mm, ratio 2.83. (b) Pair (b) disagrees more and is not compatible.
:::

::: solution exr:msr-predict-check
(a) Pair (a): the difference is 6 g, its standard uncertainty $\sqrt{3^2 + 3^2} = 4.24$ g, and the ratio 1.41. Pair (b): the difference is 2.0 mm, its standard uncertainty $\sqrt{0.5^2 + 0.5^2} = 0.71$ mm, and the ratio 2.83.

(b) Pair (b) disagrees more, though its difference looks smaller. Pair (b) is not compatible by @eq:msr-compatible, because 2.83 is more than 2; pair (a) is compatible.

(c) A difference divided by its standard uncertainty is a pure number with no unit. It says how many standard uncertainties apart the results are, which is the same question for a mass and for a length.
:::

::: answer exr:msr-coin-thickness
For example: across the rim or across the design (up to about 0.1 mm), and where on the rim (a few hundredths of a millimetre).
:::

::: solution exr:msr-coin-thickness
A measurand fit for the purpose: "the thickness of the coin across its rim, between two flat jaws, at the place where the rim is thickest, at room temperature". Two open choices: (1) Across the rim or across the design: the raised design can be 0.1 mm higher or lower than the rim, ten times the 0.01 mm you want. (2) Where on the rim: wear and the minting of the coin can make the rim vary by a few hundredths of a millimetre around the coin. The temperature does not need fixing: a change of 10 K changes a thickness of 2 mm by less than 0.001 mm.
:::

::: answer exr:msr-short-form
(b) $7.5 \times 10^{-7}$. (c) Yes: the ratio is 0.87.
:::

::: solution exr:msr-short-form
(a) In words: the mass is 199.999 87 g, with a standard uncertainty of 0.000 15 g. With the sign: $m = (199.999\,87 \pm 0.000\,15)$ g, where the number after $\pm$ is a standard uncertainty.

(b) $u_\mathrm{r} = 0.000\,15 / 199.999\,87 = 7.5 \times 10^{-7}$.

(c) The interval of one standard uncertainty runs from 199.999 72 g to 200.000 02 g, and it contains 200 g. The difference from the nominal mass is 0.000 13 g; the nominal mass has no uncertainty, so $u(d) = 0.000\,15$ g, and the ratio is 0.87. The weight is compatible with its nominal mass.
:::

::: answer exr:msr-four-results
(a) A-B 1.25, A-C 1.79, A-D 0.51, B-C 3.05, B-D 2.20, C-D 1.64. (b) B-C and B-D. (c) Not from these numbers; B is the first to ask about.
:::

::: solution exr:msr-four-results
(a) The differences and their standard uncertainties, in milligrams, and the ratios: A and B, 8 and 6.4, ratio 1.25; A and C, 14 and 7.8, ratio 1.79; A and D, 3 and 5.8, ratio 0.51; B and C, 22 and 7.2, ratio 3.05; B and D, 11 and 5.0, ratio 2.20; C and D, 11 and 6.7, ratio 1.64.

(b) B and C, and B and D, are not compatible.

(c) No. B is in both pairs that disagree, so B is the first to ask about. But B could be right and the other three could share an error, such as one wrong value of the density of the air for the buoyancy correction. Ask each laboratory for its budget: its reference standards and their certificates, its corrections, and the conditions of the weighing.
:::

::: answer exr:msr-error-or-uncertainty
(a) and (c) are wrong; (b) and (d) are right.
:::

::: solution exr:msr-error-or-uncertainty
(a) Wrong. An error has one sign and is not known. Write: "the standard uncertainty of my reading is 0.5 mm".

(b) Right. In a simulation the true value is known, so the error can be computed.

(c) Wrong. A standard uncertainty is not a limit: the length may be more than 0.3 mm from the true value, only less likely. Write: "the standard uncertainty of the length is 0.3 mm".

(d) Right. A known systematic effect is corrected, and the uncertainty of the correction stays in the result.
:::

::: answer exr:msr-four-sets
(a) Means 100.00 g, 102.04 g, 100.04 g and 102.42 g; ranges 0.2 g, 0.3 g, 3.1 g and 3.2 g. (b) P accurate, Q precise but not true, R true but not precise, S neither. (c) Q, by $-2.04$ g.
:::

::: solution exr:msr-four-sets
(a) P: mean 100.00 g, range 0.2 g. Q: mean 102.04 g, range 0.3 g. R: mean 100.04 g, range 3.1 g. S: mean 102.42 g, range 3.2 g.

(b) P is precise and true, and so accurate. Q is precise but not true: its readings agree with each other and are all about 2 g high. R is true but not precise: its mean is near 100.0 g, but single readings are up to 1.5 g off. S is neither precise nor true. Only P gives accurate single readings.

(c) Correct Q by $-2.04$ g, the mean difference from the reference; it then reads like P. The correction has an uncertainty from the five readings and from the reference. S could be corrected by $-2.4$ g, but its scatter would remain.
:::

::: answer exr:msr-thermometer
(a) 0.32 °C. (b) 0.45 °C wrongly, 0.14 °C rightly.
:::

::: solution exr:msr-thermometer
(a) Each temperature has $\sqrt{0.1^2 + 0.3^2} = 0.32$ °C.

(b) The rise is 2.7 °C. Wrongly, as independent: $\sqrt{0.10 + 0.10} = 0.45$ °C. With the shared calibration, the covariance is $0.3^2 = 0.09$ °C², and @eq:msr-u-difference-shared gives $\sqrt{0.10 + 0.10 - 2(0.09)} = \sqrt{0.02} = 0.14$ °C.

(c) The calibration error is the same in both readings and cancels in the difference. What remains is the noise of the two readings. A thermometer with a poor calibration can still measure a change of temperature well.
:::

::: answer exr:msr-tape-correction
(a) $+0.37$ mm, 1843.37 mm. (b) 0.31 mm, so 1843.4(3) mm. (c) Yes.
:::

::: solution exr:msr-tape-correction
(a) The correction grows in proportion to the length: $+0.4 \times 1843.0/2000 = +0.369$ mm. The corrected value is 1843.37 mm.

(b) The uncertainty of the correction scales in the same way, $0.1 \times 1843.0/2000 = 0.092$ mm. With the placing: $\sqrt{0.3^2 + 0.092^2} = 0.31$ mm. The result is 1843.4(3) mm.

(c) Yes. The correction of 0.37 mm is larger than the standard uncertainty of 0.31 mm. Leaving it out would leave a known error in the result. Its own uncertainty adds little.
:::

::: answer exr:msr-light-time
(a) 0.2998 m. (b) 3.0 m. (c) $c$ and $\Delta\nu_\mathrm{Cs}$, exact by definition.
:::

::: solution exr:msr-light-time
(a) $c \times 1\ \mathrm{ns} = 0.2998$ m, about 30 cm.

(b) $c \times 10\ \mathrm{ns} = 3.0$ m.

(c) $c$, and $\Delta\nu_\mathrm{Cs}$ through the second. Both are exact by definition, so they add no uncertainty. The uncertainty of the distance comes from the clocks and from the path of the signal.
:::

::: answer exr:msr-kilogram-formula
(b) $h\Delta\nu_\mathrm{Cs}/c^2 = 6.7774 \times 10^{-41}$ kg, whose inverse is $1.475\,521 \times 10^{40}$.
:::

::: solution exr:msr-kilogram-formula
(a) $(\mathrm{kg\ m^2\ s^{-1}})(\mathrm{s^{-1}}) / (\mathrm{m\ s^{-1}})^2 = \mathrm{kg}$.

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
(b) With the exact values, $h\Delta\nu_\mathrm{Cs}/c^2 = (6.626\,070\,15 \times 10^{-34})(9\,192\,631\,770) / (299\,792\,458)^2$ kg, which is $6.777\,4 \times 10^{-41}$ kg. Its inverse is $1.475\,521 \times 10^{40}$, so 1 kg is that many times $h\Delta\nu_\mathrm{Cs}/c^2$.

(c) The mass $h\Delta\nu_\mathrm{Cs}/c^2$ is about $7 \times 10^{-41}$ kg, more than ten orders of magnitude below the mass of an electron. No balance can weigh it. The formula defines the kilogram; a Kibble balance or a silicon sphere is needed to link $h$ to a mass that a balance can compare.
:::

::: answer exr:msr-old-second
(a) It cannot be realized again, and the motion of the Earth is not steady. (b) So that every earlier result stayed valid.
:::

::: solution exr:msr-old-second
(a) The year 1900 is past, so the unit cannot be realized again in a laboratory: it must be recovered from astronomical observations over years. And the motion of the Earth is not steady: the tides slow its spin, and its orbit changes slowly, so a unit tied to them is tied to a moving thing.

(b) Every measurement made before 1967 was in the old second. If the new second had differed from the old by more than the uncertainty of the old one, every earlier result would have needed a correction. Keeping the two within the old uncertainty kept all earlier results valid.
:::

::: answer exr:msr-kibble-units
(c) 12.25 mA.
:::

::: solution exr:msr-kibble-units
(a) $mgv$ has the unit $\mathrm{kg} \cdot \mathrm{m/s^2} \cdot \mathrm{m/s} = \mathrm{kg\ m^2/s^3} = \mathrm{W}$. $UI$ has $\mathrm{V} \cdot \mathrm{A} = \mathrm{W}$.

(b) From $mg = BLI$, $BL = mg/I$ has the unit N/A. From $U = BLv$, $BL = U/v$ has the unit V/(m/s) = V s/m. The two agree, because N m = J = V A s.

(c) $I = mg/(BL) = (0.500\ \mathrm{kg})(9.80\ \mathrm{m/s^2}) / (400\ \mathrm{T\,m}) = 12.25$ mA.
:::

::: answer exr:msr-sphere-atoms
(a) $2.15 \times 10^{25}$. (b) 0.997 kg. (c) About $7 \times 10^{-9}$, or 0.6 nm.
:::

::: solution exr:msr-sphere-atoms
(a) $V = \pi D^3/6 = 4.294 \times 10^{-4}$ m³. One cell has $(0.543\ \mathrm{nm})^3 = 1.601 \times 10^{-28}$ m³. The number of atoms is $8V/a^3 = 2.15 \times 10^{25}$, with $a$ the edge of the cell.

<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
(b) $m = N M / N_\mathrm{A} = (2.145 \times 10^{25})(0.0280\ \mathrm{kg/mol}) / (6.022 \times 10^{23}\ \mathrm{mol^{-1}}) = 0.997$ kg, near 1 kg.

(c) The volume goes as $D^3$, so a relative error of the diameter gives three times that relative error of the volume, and of the mass. For 2 parts in $10^8$ in the mass, the diameter must be known to about $7 \times 10^{-9}$, which is 0.6 nm on 93.6 mm, a few atoms.
:::

::: answer exr:msr-planck-pairs
(a) Six. (b) NIST-17 and IAC-17, ratio 4.05, from different methods. (c) IAC-11 and IAC-15. (d) About 1.4 expected, 6 found.
:::

::: solution exr:msr-planck-pairs
(a) Six of the 28 ratios are larger than 2: NIST-15 with NRC-17 (2.01), with IAC-15 (2.13) and with IAC-17 (2.70); NRC-17 with IAC-17 (2.81); NIST-17 with IAC-17 (4.05); IAC-11 with IAC-17 (2.20).

(b) NIST-17 and IAC-17, with 4.05. One is a Kibble balance and the other a silicon sphere, so they come from different methods.

(c) IAC-11 and IAC-15: they measured spheres from the same crystal, partly with the same methods, so a part of their errors is shared, and @eq:msr-u-difference does not hold. All four XRCD values also share the factor $N_\mathrm{A} h$, but its relative uncertainty of $5 \times 10^{-10}$ is too small to matter.

(d) About 28/20 = 1.4 pairs would be expected, and there are six. This is a sign that some uncertainties were too small; the CODATA task group drew the same conclusion and enlarged them by 1.7. The count is rough, because the 28 pairs share values and are not independent of each other. Chapter 8 makes the test properly.
:::

::: answer exr:msr-drift
(a) 0.5 μg per year, 0.5 parts in $10^9$ per year. (b) 20 years.
:::

::: solution exr:msr-drift
(a) 50 μg in 100 years is 0.5 μg per year. On 1 kg that is $0.5 \times 10^{-9}$, half a part in $10^9$, per year.

(b) $1 \times 10^{-8}$ is 10 μg on 1 kg, so 20 years of drift.
:::

::: answer exr:msr-ladder
(a) 10 μg, 31.6 μg, 0.501 mg, 20.006 mg. (b) By less than 0.01 μg; by 6 μg. (c) The balance of the factory.
:::

::: solution exr:msr-ladder
(a) Down the chain: 10 μg; $\sqrt{10^2 + 30^2} = 31.6$ μg; $\sqrt{31.6^2 + 500^2} = 501$ μg, or 0.501 mg; $\sqrt{0.501^2 + 20^2} = 20.006$ mg.

(b) A national laboratory ten times better changes the bottom by less than 0.01 μg. A calibration laboratory ten times better changes it from 20.006 mg to 20.000 mg, by 6 μg.

(c) The balance of the factory. Its 20 mg dominates the sum of squares; the rungs above it hardly count.
:::

::: answer exr:msr-coins-covariance
(c) 0.88 g, against 0.52 g for independent coins.
:::

::: solution exr:msr-coins-covariance
(a) The variance of the sum of $n$ masses is the sum of the $n$ variances $u^2$ and of twice the covariance of each of the $n(n-1)/2$ pairs, $\rho u^2$. So it is $n u^2 + n(n-1)\rho u^2$, and the standard uncertainty is its square root, $u\sqrt{n + n(n-1)\rho}$.

(b) For $\rho = 0$ it is $u\sqrt{n}$, the independent case. For $\rho = 1$ it is $u\sqrt{n + n^2 - n} = nu$, the case of one shared deviation.

(c) $0.115\ \mathrm{g} \times \sqrt{20 + 20 \times 19 \times 0.1} = 0.115\ \mathrm{g} \times \sqrt{58} = 0.88$ g. The independent case gives 0.52 g, so a correlation of only 0.1 raises the uncertainty by 70 percent. For a large $n$, a small correlation is not small in its effect.
:::

::: answer exr:msr-g-latitude
(a) 0.53 percent. (b) 2.0091 s and 2.0038 s, a difference of 5.3 ms. (c) Yes.
:::

::: solution exr:msr-g-latitude
(a) $(9.832 - 9.780)/9.780 = 0.0053$, about half a percent.

(b) $T = 2\pi\sqrt{L/g}$ gives 2.0091 s at the equator and 2.0038 s at the poles, a difference of 5.3 ms.

(c) Yes. A relative uncertainty of $1 \times 10^{-3}$ is about 0.01 m/s², and the difference between the equator and the poles is 0.052 m/s², about five times larger.
:::

::: answer exr:msr-free-fall-sound
(a) 0.4516 s. (b) 3.26 ms and 1.46 ms; the measured time is 1.80 ms short. (c) 9.885 m/s², $+0.80$ percent, systematic.
:::

::: solution exr:msr-free-fall-sound
(a) $t = \sqrt{2H/g} = 0.4516$ s.

(b) The click travels $\sqrt{(1.000\ \mathrm{m})^2 + (0.50\ \mathrm{m})^2} = 1.118$ m and arrives 3.26 ms late; the bang travels 0.50 m and arrives 1.46 ms late. The measured time is the bang minus the click, so it is $1.46 - 3.26 = -1.80$ ms short: 0.4498 s.

(c) $g = 2H/t^2 = 2(1.000\ \mathrm{m}) / (0.4498\ \mathrm{s})^2 = 9.885$ m/s², an error of $+0.80$ percent. The error is systematic: it is the same in each drop from the same set-up, and it does not average away. Put the phone at the same distance from the two points to cancel it.
:::

::: answer exr:msr-pendulum-length
(a) 2.006 s. (b) 9.712 m/s², 1.0 percent low. (c) The two errors are of the same size; find the centre of mass first.
:::

::: solution exr:msr-pendulum-length
(a) $T = 2\pi\sqrt{L/g} = 2.006$ s.

(b) Your guess puts the centre of mass 1.0 cm too high, so you use $L = 0.990$ m with the true period: $g = 4\pi^2 L/T^2 = 9.712$ m/s², 1.0 percent low.

(c) The error of 1.0 cm in the length gives 1.0 percent, and the error of 0.010 s in the period gave 1.1 percent: the two are of the same size. Find the centre of mass first. Balancing the phone on a pencil finds it to a few millimetres in a minute, while timing to better than 0.010 s needs many swings (Chapter 3).
:::

::: answer exr:msr-lab-own
Your own numbers; see the solution for what to check.
:::

::: solution exr:msr-lab-own
Your numbers are your own. Check them against these points. (a) The table has five rows, with three readings each, and the nominal mass and the two uncertainties for each row. (b) The bars grow with the number of coins, as $\sqrt{n}$ for the coins. (c) The result names the range of loads, the largest difference, the combined standard uncertainty at the largest load, and the sources of the uncertainty. The sources are the tolerance of the coins and the resolution of the display. (d) In most kitchens the coins limit the check: their tolerance, and their wear if they are not new.
:::

::: answer exr:msr-three-scales-sim
(a) About 94 percent. (b) About 30 percent.
:::

::: solution exr:msr-three-scales-sim
(a) The first and the third readings differ by 4 g on average, with a random part of standard deviation $\sqrt{2^2 + 2^2} = 2.8$ g. The limit of @eq:msr-compatible is $2\sqrt{3^2 + 3^2} = 8.5$ g. A run of 1000 bags gives about 94 percent of the bags compatible; the fraction changes by about 1 percent from run to run, and a run of $10^5$ bags gives 94.3 percent.

(b) With the offsets $\pm 5$ g, the mean difference is 10 g, above the limit, and only about 30 percent of the bags are compatible.

(c) The test asks whether a difference is larger than its uncertainty allows. An offset of the size of the stated uncertainty is allowed by that uncertainty, so a single comparison rarely finds it. Compatible means "no evidence of an offset beyond the stated uncertainty", not "no offset". To find a smaller offset, compare against a better reference, or repeat the comparison many times.
:::

::: hint exr:msr-coins-covariance
Write the variance of the sum as a sum over all ordered pairs $(i, j)$ of the covariances, with the variance $u^2$ when $i = j$ and $\rho u^2$ when $i \ne j$. Count the pairs of each kind.
:::

::: hint exr:msr-three-scales-sim
For each bag draw two normal numbers of standard deviation 2 g, add them to $498$ g and $502$ g, round each to 1 g, and test whether the difference is at most $2\sqrt{3^2 + 3^2}$ g.
:::
