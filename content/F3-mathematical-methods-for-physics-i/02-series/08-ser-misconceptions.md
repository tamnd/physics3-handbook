---
title: Misconceptions
---

Six wrong ideas about derivatives and series are common, also among students who can expand a function. Each one below comes with the evidence against it.

::: misconception mis:ser-more-terms (More terms always make a series better)
Inside its radius of convergence a series improves with each term, though maybe slowly. Outside, it does not converge, and more terms make it worse. The series of $\ln(1 + x)$ converges for $\lvert x \rvert < 1$ (@sec:ser-taylor). At $x = 1.5$ its terms $1.5^n/n$ grow, and the partial sums swing farther and farther from $\ln 2.5 = 0.916$ (@fig:ser-misc-more-terms). The series of the pendulum period fails at $180^\circ$, where the period is infinite (@sec:ser-pendulum). Before you add terms, check that the small parameter is inside the radius, and check that the terms shrink.
:::

::: figure fig:ser-misc-more-terms {fig=f3-02-misc-more-terms width=0.8}
The partial sums of the series of $\ln(1 + x)$ against the number of terms from 1 to 12. At $x = 0.5$ (dots joined by a solid line) they settle on $\ln 1.5$. At $x = 1.5$ (open circles, dashed) they swing wider at each step: 1.5, 0.375, 1.5, 0.234, 1.753, and on. The value $\ln 2.5 = 0.916$ is the accent line.
:::

::: misconception mis:ser-small-angle-ninety (The small-angle rule holds for any angle below 90 degrees)
The rule $\sin\theta \approx \theta$ has an error that grows as $\theta^2/6$. It is good to 1 percent up to $14^\circ$, and it is 4.7 percent off at $30^\circ$ (@ex:ser-one-percent). For the period of a pendulum the limit of 1 percent is near $23^\circ$; at $60^\circ$ the period is 7.3 percent longer than $T_0$, and at $90^\circ$ 18 percent (@sec:ser-pendulum). No angle is small in itself: the accuracy you need sets the limit.
:::

::: misconception mis:ser-first-order-wrong (A first-order formula is wrong)
A formula to first order is not wrong; it is right to a known accuracy, and the next term tells you which. The first-order $g$ at the height of the ISS is 1.2 percent low, and the size of the next term, $3(h/R)^2 = 1.2$ percent, says so before you compute the exact value (@ex:ser-iss-gravity). For a car, the first correction to Newton's kinetic energy is 7.5 parts in $10^{15}$ (@ex:ser-car-energy). Most formulas of physics are first-order formulas, and they are good because the error is known (@sec:ser-error).
:::

::: misconception mis:ser-parameter-units (A small parameter can have units)
"The height is small" has no meaning until you say compared with what. A height of \qty{400}{km} is 400000 in metres and 0.4 in megametres, but $h/R = 0.063$ in every unit (@sec:ser-small-parameter). A small parameter is a ratio of two quantities of the same kind, and only a pure number can be compared with 1. The same \qty{400}{km} is large next to the length of a pendulum and small next to the radius of the Earth.
:::

::: misconception mis:ser-isochronous (The period of a pendulum never depends on the amplitude)
The period of a pendulum grows with its amplitude, as $T_0(1 + \theta_0^2/16 + \dots)$ (@eq:ser-period-series). The growth is small for a small swing, 0.19 percent at $10^\circ$, and that is why it was missed for a long time. In @lab:ser-big-swing the period at $80^\circ$ is 13.6 percent longer than $T_0$, and a phone sees the growth already at $10^\circ$. A pendulum clock keeps good time only because its amplitude is small and steady (@sec:ser-pendulum).
:::

::: misconception mis:ser-data-derivative (A derivative from data is as good as the data)
A derivative from data divides a difference of readings by a step. A small reading error $\delta$ becomes an error $\delta/h$ in the slope, and an error of up to $4\delta/h^2$ in a second derivative (@sec:ser-rates). Heights read to \qty{5}{mm} at 60 frames per second give a speed uncertain by \qty{0.3}{m/s} from neighbouring frames (@fig:ser-misc-noise). The derivative is worse than the data, and a smaller step makes it worse still. Use a larger step, or fit a smooth curve to many readings.
:::

::: figure fig:ser-misc-noise {fig=f3-02-misc-noise width=0.8}
The speed of a falling phone at $t = \qty{0.45}{s}$ from a central difference of heights read to \qty{5}{mm}, against the step $h$ from 1/60 s to 0.2 s. Dots: one set of simulated readings. Grey band: the noise error $\pm\delta/h$ about the true speed \qty{4.41}{m/s} (accent line). The half-width of the band is \qty{0.3}{m/s} at the smallest step and \qty{0.025}{m/s} at the largest.
:::
