---
title: Evaluating the inputs
---

Each input of the model needs an estimate $x_i$ and a standard uncertainty $u(x_i)$. Chapters 2 and 3 gave the two ways to find them. A Type A evaluation uses the scatter of repeated readings (@sec:rep-type-a); a Type B evaluation uses everything else: a scale, a data sheet, a class, a certificate, a judgement (@sec:ins-type-b). Both give a standard deviation of the same kind, and one input can need both.

This section evaluates the six inputs of the pendulum of @fig:bdg-opening. The readings are simulated readings, so marked: @sec:bdg-pendulum-lab gives the steps that produce them, and you can make your own.

## The six inputs

*The length of the thread, $\ell$.* With the phone hanging, the tape reads 704 mm from the pivot to the top of the bag. Each end is read to the nearest millimetre, which gives 0.408 mm from the two ends (@ex:ins-two-ends). The tape is of class II, with the maximum permissible error $\pm 0.5$ mm up to 1 m, so its rectangle gives $0.5/\sqrt{3} = 0.289$ mm (@sec:ins-calibration). Together, $u(\ell) = \sqrt{0.408^2 + 0.289^2}\ \mathrm{mm} = \qty{0.500}{mm}$, Type B.

*The distance to the centre of mass, $d$.* The top of the bag is 20 mm above the phone, and the phone is 160 mm long. If the centre of mass is at the middle of the phone, $d = \qty{100}{mm}$. But a battery and a camera are not spread evenly, so the centre could lie anywhere within about $\pm 10$ mm of the middle. The rectangle gives $u(d) = \qty{10}{mm}/\sqrt{3} = \qty{5.77}{mm}$, Type B.

*The period, $T$.* Five runs of twenty periods each, timed from the peaks of the angular velocity, give a mean of $\bar{T} = \qty{1.800226}{s}$ with $s = \qty{0.248}{ms}$. So $s(\bar{T}) = \qty{0.248}{ms}/\sqrt{5} = \qty{0.1109}{ms}$, Type A with $\nu = 4$. Each run has a sampling error of about $\qty{10}{ms}/(20\sqrt{6}) = \qty{0.204}{ms}$ (@eq:ins-peak-time), but it changes from run to run. It is already in the scatter, and it must not be counted twice. The clock is different. Its error, within $\pm 50$ ppm, is the same in every run, so averaging does not reduce it. It adds a Type B term of $\qty{1.800}{s} \times 50 \times 10^{-6}/\sqrt{3} = \qty{0.0520}{ms}$. Then $u(T) = \sqrt{0.1109^2 + 0.0520^2}\ \mathrm{ms} = \qty{0.1225}{ms}$.

*The amplitude, $\theta_0$.* The phone records its angular velocity, whose peak is $\omega_\mathrm{max} = 2\pi\theta_0/T$ for a sinusoidal swing. The swing dies away during a run, from about 0.13 rad to 0.11 rad. The model needs one value, so take the middle, $\theta_0 = \qty{0.120}{rad}$. Treat it as a rectangle of half-width 0.010 rad, which gives $u(\theta_0) = \qty{0.0058}{rad}$, Type B.

*The radius of gyration, $r_\mathrm{g}^2$.* For a uniform slab of 160 mm by 75 mm, $r_\mathrm{g}^2 = \qty{0.002602}{m^2}$. A real phone is not uniform, and the bag adds a little. A judgement of 20 percent gives $u(r_\mathrm{g}^2) = \qty{0.00052}{m^2}$, Type B.

*The factor for the air, $C_\mathrm{b}$.* With $\rho_\mathrm{a} = \qty{1.2}{kg/m^3}$ and $\rho_\mathrm{p} = \qty{1980}{kg/m^3}$, $C_\mathrm{b} = 1.000606$. The air also moves with the phone and adds a little more, which Chapter 12 computes. Here half of the correction serves as its standard uncertainty: $u(C_\mathrm{b}) = 0.000303$, Type B.

@fig:bdg-input-shapes shows the distributions behind four of these numbers. Their shapes differ, but each is summed up by its standard deviation, and @sec:bdg-combining needs nothing else.

::: figure fig:bdg-input-shapes {fig=f2-05-input-shapes width=1}
The distributions assigned to four inputs of the pendulum, each with its estimate and the band $\pm u$ shaded. (a) The length of the thread: the two rounded ends and the class of the tape, three rectangles 1 mm wide, add to a rounded bell that ends at $\pm 1.5$ mm, $u = \qty{0.500}{mm}$. (b) The distance to the centre of mass: a rectangle 20 mm wide, $u = \qty{5.77}{mm}$. (c) The period: a normal curve with $u = \qty{0.1225}{ms}$. (d) The amplitude: a rectangle from 0.110 rad to 0.130 rad, $u = \qty{0.0058}{rad}$.
:::

## The budget table

An **uncertainty budget** is a statement of the uncertainty of a measurement, of its components, and of how they were calculated and combined [@jcgm2012vim]. Most budgets take the form of a table with one row for each input. The columns give the estimate, the standard uncertainty, the type of evaluation, the distribution and the degrees of freedom. @sec:bdg-combining adds two more: the contribution of each input to the uncertainty of the output, and its share.

| Input | Estimate $x_i$ | $u(x_i)$ | Type | Distribution | $\nu$ |
| --- | --- | --- | --- | --- | --- |
| $\ell$ | 704.0 mm | 0.500 mm | B | two ends and a class | large |
| $d$ | 100 mm | 5.77 mm | B | rectangle, $\pm 10$ mm | about 8 |
| $T$ | 1.800226 s | 0.1225 ms | A and B | normal | 4 for the scatter |
| $\theta_0$ | 0.120 rad | 0.0058 rad | B | rectangle, $\pm 0.010$ rad | large |
| $r_\mathrm{g}^2$ | 0.002602 m² | 0.00052 m² | B | judgement | about 8 |
| $C_\mathrm{b}$ | 1.000606 | 0.000303 | B | judgement | about 8 |

The last column needs a word. A Type A term from five runs has $\nu = 4$. A Type B term whose limits you trust, such as the class of the tape, has a large $\nu$. A judgement trusted to about 25 percent has $\nu \approx 8$ (@sec:ins-type-b). The values of $\nu$ do not enter the combined standard uncertainty. Chapter 13 uses them to choose the coverage factor of the final result.

Two rules keep the table honest. Each source appears once: the sampling error of the period is in the scatter, and so it gets no row of its own. And each row says where its number came from, so that a reader can check it or improve it.

::: check chk:bdg-evaluating
1. Why does the clock error of the phone not average down over the five runs, while the sampling error does?
2. The swing in a run falls from 0.15 rad to 0.11 rad. Find $\theta_0$ and $u(\theta_0)$ by the method of this section.
3. Which inputs of the table rest on a judgement, and what would replace each judgement with a measurement?
:::
