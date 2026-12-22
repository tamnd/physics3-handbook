---
title: The measurement model
---

A measurement seldom reads its measurand directly. A pendulum gives $g$ through a length and a period, and a tape gives a length through a reading and the state of the tape. The rule that turns the quantities you know into the quantity you want is the **measurement model**. The VIM defines it as the mathematical relation among all the quantities known to be involved in a measurement [@jcgm2012vim]. In the common explicit form it is a function
$$ Y = f(X_1, X_2, \dots, X_N) . $$ {#eq:bdg-model}
Here $Y$ is the **output quantity**, the quantity whose measured value is calculated from the model. The $X_i$ are the **input quantities**: quantities that you measure, or whose values you obtain otherwise, to calculate $Y$. The GUM writes their estimates with small letters, $x_i$, and the estimate of the output as $y = f(x_1, \dots, x_N)$ [@jcgm2008gum]. @fig:bdg-model-box draws the model as a box.

::: figure fig:bdg-model-box {fig=f2-05-model-box width=0.9}
A measurement model as a box. (a) The general form: the input quantities $X_1$ to $X_N$, each with an estimate and a standard uncertainty, enter a box labelled $f$, and the output quantity $Y$ leaves it. (b) The model of the phone pendulum, with $g$ as its output. Six inputs enter: the thread length $\ell$, the distance $d$ to the centre of mass, the period $T$, the amplitude $\theta_0$, the squared radius of gyration $r_\mathrm{g}^2$ and the air factor $C_\mathrm{b}$.
:::

## Corrections are inputs

Chapter 2 corrected a reading $r$ by a calibration, $y = r + C$, and kept the uncertainty of $C$ (@eq:ins-corrected). That is a model with two inputs. Every correction belongs in the model in the same way, as an input with an estimate and a standard uncertainty. An additive correction often has the estimate zero, and a correction factor the estimate one. A term with the estimate zero still belongs in the model, because its uncertainty does not vanish with it. A tape of class II with no certificate has an error that you do not know: your best estimate of its correction is zero, but its maximum permissible error still gives it a standard uncertainty.

::: example ex:bdg-table-model (The model of the length of a table)
The table of @ex:msr-table-length has a back edge that reads $r = \qty{1506}{mm}$ on a steel tape of class II, read to the nearest millimetre at each end. The room is at $\theta$ = 25 °C, known to $\pm 2$ K, and the tape is right at $\theta_\mathrm{ref}$ = 20 °C. Steel expands by $\alpha = \qty{11.5e-6}{1/K}$. Write the model of the length $L$, and find its estimate.

*Estimate.* A warm tape is longer, so its marks are farther apart and it reads short (@fig:bdg-table-model). Over 1.5 m and 5 K, steel grows by about $10^{-5} \times 1.5$ m, near 0.1 mm.

*The model.* The marks of the tape are spaced by $1 + \alpha(\theta - \theta_\mathrm{ref})$ times their nominal spacing, and the tape has an unknown error $\delta_\mathrm{c}$ of its class. So
$$ L = r \bigl[ 1 + \alpha(\theta - \theta_\mathrm{ref}) \bigr] + \delta_\mathrm{c} . $$
The inputs are $r$, $\theta$ and $\delta_\mathrm{c}$, with $\alpha$ and $\theta_\mathrm{ref}$ taken as exact. The output is $L$.

*The estimates.* The correction for the temperature is $r\alpha(\theta - \theta_\mathrm{ref}) = \qty{0.0866}{mm}$. The class correction has the estimate $\delta_\mathrm{c} = 0$, with the maximum permissible error $\pm 0.7$ mm at 2 m (@sec:ins-calibration), so $u(\delta_\mathrm{c}) = \qty{0.7}{mm}/\sqrt{3} = \qty{0.404}{mm}$. The reading has $u(r) = \qty{0.408}{mm}$ from its two ends (@ex:ins-two-ends). The temperature has $u(\theta) = \qty{2}{K}/\sqrt{3} = \qty{1.15}{K}$. So $L = \qty{1506.09}{mm}$.

*Check.* The correction for the temperature is 0.09 mm, as estimated, and it is known to $r\alpha u(\theta) = \qty{0.020}{mm}$. With the rule of @sec:bdg-combining these give $u_\mathrm{c}(L) = \qty{0.575}{mm}$. Leaving out the temperature term changes $u_\mathrm{c}$ by less than 0.001 mm, as @ex:msr-table-length found.
:::

::: figure fig:bdg-table-model {fig=f2-05-table-model width=1}
The model of the length of a table (@ex:bdg-table-model). (a) One table edge read with the same steel tape at 20 °C and at 25 °C, not to scale: the expansion is drawn about a thousand times larger. The marks of the warm tape are farther apart, so the end of the table falls before its tenth mark. (b) The three contributions to $u_\mathrm{c}(L)$ in mm: the reading $r$, 0.408; the class correction $\delta_\mathrm{c}$, 0.404; the temperature $\theta$, 0.020. Their combined value is 0.575 mm.
:::

## The model of the pendulum

For small swings of a point on a light thread, $g = 4\pi^2 L/T^2$, with $L$ from the pivot to the centre of mass (@eq:msr-pendulum). A phone breaks three of the conditions of that formula, and each broken condition becomes a correction in the model:
$$ g = \frac{4\pi^2 L}{T^2} \left( 1 + \frac{r_\mathrm{g}^2}{L^2} \right) \left( 1 + \frac{\theta_0^2}{16} \right)^2 C_\mathrm{b} , \qquad L = \ell + d . $$ {#eq:bdg-pendulum-model}
@fig:bdg-pendulum shows the quantities. The thread of length $\ell$ runs from the pivot to the point where it holds the bag. The distance $d$ runs from that point down to the centre of mass of the phone. The three factors are the corrections:

- *The size of the phone.* A body that swings about a pivot is a physical pendulum. If it turns as it swings, its period is that of a point at $L + r_\mathrm{g}^2/L$, where $r_\mathrm{g}$ is its radius of gyration about the centre of mass. For a uniform slab with sides $a$ and $b$ swinging in its own plane, $r_\mathrm{g}^2 = (a^2 + b^2)/12$.
- *The amplitude.* A swing of amplitude $\theta_0$, in radians, has a period longer than a small swing by about the fraction $\theta_0^2/16$.
- *The air.* The air buoys the phone up with the weight of the air it displaces. The pull back to the centre is smaller by the ratio of the densities $\rho_\mathrm{a}/\rho_\mathrm{p}$ of the air and of the phone, so $C_\mathrm{b} = 1 + \rho_\mathrm{a}/\rho_\mathrm{p}$.

Chapter 12 derives the three factors. Here they are taken as given, and each gets an estimate and an uncertainty, as any input does.

::: figure fig:bdg-pendulum {fig=f2-05-pendulum width=0.9}
The quantities of the model of the phone pendulum. (a) Not to scale: the thread of length $\ell$ hangs from the pivot to the top of the bag. The distance $d$ runs from there to the centre of mass of the phone, marked by a cross, and $L = \ell + d$. The swing has the amplitude $\theta_0$. (b) To scale: the phone, of sides $a = \qty{160}{mm}$ and $b = \qty{75}{mm}$, turns about its centre of mass as it swings; the circle of radius $r_\mathrm{g}$ about that centre marks its radius of gyration.
:::

For a phone 160 mm by 75 mm on a pendulum with $L = \qty{0.8}{m}$, the three factors are $1 + r_\mathrm{g}^2/L^2 = 1.00407$, $(1 + \theta_0^2/16)^2 = 1.00180$ for $\theta_0 = 0.120$ rad, and $C_\mathrm{b} = 1.00061$ for air of $\qty{1.2}{kg/m^3}$ and a phone of $\qty{1980}{kg/m^3}$. Together they raise $g$ by 0.65 percent, more than six times the target of Chapter 1, 1 part in 1000. A model without them gives a wrong value, however carefully you time.

A model is a choice. It holds every quantity that changes the result by a noticeable part of its uncertainty, and nothing else. @eq:bdg-pendulum-model leaves out the mass of the thread, the stretch of the thread and the tides. @sec:bdg-sources finds the sources of uncertainty and says why each of those can stay out.

::: check chk:bdg-model
1. Name the input quantities and the output quantity of the model of @ex:bdg-table-model.
2. Why does the class correction $\delta_\mathrm{c}$ stay in the model, though its estimate is zero?
3. A phone 150 mm by 70 mm hangs with $L = \qty{0.75}{m}$. Find $r_\mathrm{g}^2$ for a uniform slab and the factor $1 + r_\mathrm{g}^2/L^2$.
:::
