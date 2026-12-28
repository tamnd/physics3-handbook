---
title: The speed limit of electrons
---

The formulas of this chapter make a sharp prediction. Work done on a body raises its energy without limit, but its speed only creeps towards $c$. Newton's $\tfrac{1}{2}mu^2$ says instead that the speed grows as the square root of the energy. The two predictions part when the kinetic energy is comparable with $mc^2$. For a proton that is about \qty{1}{GeV}, and for an electron only \qty{0.5}{MeV}, the energy of a small accelerator.

## Bertozzi's experiment

In 1964 William Bertozzi at MIT timed electrons of five kinetic energies, from \qty{0.5}{MeV} to \qty{15}{MeV} [@bertozzi1964]. A Van de Graaff accelerator gave the electrons up to \qty{1.5}{MeV}, and a linear accelerator after it raised them to \qty{4.5}{MeV} and \qty{15}{MeV}. The electrons came in short bursts. Each burst passed a pickup, flew $L = \qty{8.4}{m}$ along an empty tube and stopped in an aluminium disc. Both gave electric pulses, and an oscilloscope showed the time $t$ between them. The data set `bertozzi1964` holds the times of the five runs, as teaching sources quote the paper.

## The prediction

The accelerator sets the kinetic energy $K$. The speed follows from three formulas of this chapter. The energy is $E = K + mc^2$ by @eq:emc-energy. The momentum then follows from @eq:emc-relation, $(pc)^2 = E^2 - (mc^2)^2 = K^2 + 2Kmc^2$. The speed is $u/c = pc/E$ by @eq:emc-velocity, so

$$
\beta_u = \frac{\sqrt{K\,(K + 2mc^2)}}{K + mc^2} .
$$ {#eq:emc-beta-k}

When $K \ll mc^2$, the numerator is close to $\sqrt{2Kmc^2}$ and the denominator close to $mc^2$, so $\beta_u \approx \sqrt{2K/mc^2}$, Newton's speed. When $K \gg mc^2$, the numerator and the denominator both approach $K$, and $\beta_u$ approaches 1 from below. The time of flight is $t = L/(\beta_u c)$, and it can never be shorter than the time of light, $L/c = \qty{2.802e-8}{s}$.

The table puts the five runs next to @eq:emc-beta-k, with $mc^2 = \qty{0.511}{MeV}$. The measured speed is $L/t$.

| $K$ (MeV) | $t$ measured ($10^{-8}$ s) | $u/c$ measured | $u/c$ by @eq:emc-beta-k | $t$ by @eq:emc-beta-k ($10^{-8}$ s) | $u/c$ by Newton |
| --- | --- | --- | --- | --- | --- |
| 0.5 | 3.23 | 0.868 | 0.863 | 3.25 | 1.40 |
| 1.0 | 3.08 | 0.910 | 0.941 | 2.98 | 1.98 |
| 1.5 | 2.92 | 0.960 | 0.967 | 2.90 | 2.42 |
| 4.5 | 2.84 | 0.987 | 0.995 | 2.82 | 4.20 |
| 15 | 2.80 | 1.001 | 0.9995 | 2.80 | 7.66 |

Four of the five times agree with the prediction to $\qty{0.03e-8}{s}$, within one percent. The run at \qty{1.0}{MeV} took 3.5 percent longer than predicted: its speed, $0.910c$, is below the $0.941c$ of the electron of @ex:emc-electron-mev. The table that teaching sources quote gives no error for each time, so the size of this miss cannot be judged from it. Newton's speeds are wrong by factors from 1.6 to 7.7, and all five are faster than light.

::: figure fig:emc-bertozzi {fig=r1-08-bertozzi width=1 interactive=emc-bertozzi}
Bertozzi's electrons. (a) The speed $u/c$ against the kinetic energy, on a log scale from \qty{0.05}{MeV} to \qty{20}{MeV}. The solid curve is @eq:emc-beta-k, the dashed curve is Newton's $\sqrt{2K/mc^2}$, which crosses the dotted line $u = c$ at \qty{0.255}{MeV}. The dots are the five runs. (b) The time of flight over \qty{8.4}{m}, with the same curves and dots. The dotted line is the time of light, \qty{2.80e-8}{s}.
:::

@fig:emc-bertozzi shows the same data. Newton's curve leaves the speed of light behind at $K = \tfrac{1}{2}mc^2 = \qty{0.255}{MeV}$, below the first run. The measured speeds bend over like the solid curve and level off at $c$, within the error of the timing.

::: example ex:emc-bertozzi-run (The run at 4.5 MeV)
Bertozzi's electrons of \qty{4.5}{MeV} took $\qty{2.84e-8}{s}$ to fly \qty{8.4}{m}. Find the time that @eq:emc-beta-k predicts, and the time that Newton predicts.

*Solution.* The energy is $E = 4.5 + 0.511 = \qty{5.011}{MeV}$, and $pc = \sqrt{4.5 \times (4.5 + 1.022)} = \sqrt{24.849} = \qty{4.9849}{MeV}$. So $u/c = 4.9849/5.011 = 0.99479$. The time is $t = 8.4/(0.99479 \times \qty{2.9979e8}{m/s}) = \qty{2.817e-8}{s}$. Newton gives $u/c = \sqrt{2 \times 4.5/0.511} = 4.197$ and $t = \qty{0.668e-8}{s}$.

*Check.* The measured time is 0.8 percent longer than the prediction, and more than four times Newton's. The Lorentz factor is $E/mc^2 = 9.806$, and $\sqrt{1 - 1/9.806^2} = 0.99479$, the same speed.
:::

## How close to light

At \qty{15}{MeV} the electron has $E = \qty{15.511}{MeV}$, and by @eq:emc-gap its speed falls short of $c$ by $1 - \beta_u = \tfrac{1}{2}(0.511/15.511)^2 = 5.43 \times 10^{-4}$. Over \qty{8.4}{m} it then lags behind light by $(L/c)(1/\beta_u - 1) = \qty{2.802e-8}{s} \times 5.43 \times 10^{-4} = \qty{1.5e-11}{s}$. An error of one unit in the last digit of the measured time is $\qty{1e-10}{s}$, almost seven times more. The run of \qty{15}{MeV} therefore cannot tell the electron from light. It tests the limit, and the low runs test the shape of the curve: at \qty{0.5}{MeV} the electron lags by $\qty{0.45e-8}{s}$.

## The energy arrives

The table rests on the energies that the accelerator gave. If the electrons had less energy than the voltage says, they would be slow for that reason. Bertozzi tested this with heat. The electrons stopped in the aluminium disc, and their kinetic energy warmed it. A thermocouple measured the rise of temperature, and the charge that reached the disc counted the electrons. At two energies the heat for each electron agreed with the energy from the accelerator, within the errors of the measurement [@bertozzi1964].

So the work $eV$ of the accelerator reached the disc as kinetic energy, and only the speed did not follow. This is what @der:emc-kinetic assumed: the work-energy theorem holds, with the momentum $\gamma_u mu$ in place of $mu$. The rule that fails is $\tfrac{1}{2}mu^2$.

## Why no body reaches $c$

The same formulas show that no amount of work brings a body with mass to the speed of light. By @eq:emc-velocity and @eq:emc-relation,

$$
\beta_u = \frac{pc}{E} = \frac{pc}{\sqrt{(pc)^2 + (mc^2)^2}} .
$$

For $m > 0$ the denominator is larger than the numerator, so $\beta_u < 1$ at every finite momentum. A force that acts for a finite time gives a finite momentum (@eq:emc-constant-force), and finite work gives a finite energy. The speed $c$ is reached only in the limit of infinite energy, since $K = (\gamma_u - 1)\,mc^2$ grows without bound as $u$ approaches $c$. Only a particle with $m = 0$ moves at $c$, and then at every energy (@sec:emc-relation).

::: check chk:emc-bertozzi
1. At what kinetic energy does Newton's formula give an electron the speed of light? At what kinetic energy does a proton reach $0.5c$ by @eq:emc-beta-k?
2. An electron has $K = \qty{0.5}{MeV}$. Find its speed by @eq:emc-beta-k, and the time it takes to fly \qty{8.4}{m}.
3. Why did Bertozzi measure the heat in the aluminium disc?
4. Why does the run of \qty{15}{MeV} test the speed limit, but not the value of $mc^2$?
:::
