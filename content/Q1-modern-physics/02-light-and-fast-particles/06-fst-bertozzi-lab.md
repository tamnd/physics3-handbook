---
title: "Data lab: Bertozzi's fast electrons"
---

Five times of flight from 1964 are enough to weigh the electron. In @sec:fst-speed-limit we read Bertozzi's five runs by eye. Then @sec:fst-momentum-energy compared them with the times that relativity predicts. In this lab you treat the same five times as a measurement of one number, the rest energy $m_\mathrm{e}c^2$ of the electron. If $K = (\gamma - 1)mc^2$ holds, the kinetic energy is proportional to $\gamma - 1$, and the slope of the line is $mc^2$. You need no kit, only a spreadsheet or a short program.

## From a time to the Lorentz factor

Each run gives a kinetic energy $K$, set by the accelerator, and a time of flight $t$ over the path $L = \qty{8.4}{m}$. The speed in units of $c$ and the Lorentz factor follow from the time:

$$ \beta = \frac{L}{ct}, \qquad \gamma - 1 = \frac{1}{\sqrt{1 - \beta^2}} - 1 . $$ {#eq:fst-lab-beta}

An error in $t$ becomes an error in $\gamma$. A longer time gives a smaller $\beta$, with $\mathrm{d}\beta/\mathrm{d}t = -\beta/t$, and $\mathrm{d}\gamma/\mathrm{d}\beta = \gamma^3\beta$. So a small uncertainty $\sigma_t$ of the time gives

$$ \sigma_\gamma = \gamma^3\beta^2\,\frac{\sigma_t}{t} . $$ {#eq:fst-lab-sigma}

@eq:fst-lab-sigma is the first term of a Taylor series, and it holds only while $\sigma_\gamma$ is small compared with $\gamma - 1$. The factor $\gamma^3$ makes the error grow fast as $\beta$ nears 1. At $\gamma = 2$ an error of 1 percent in $t$ is an error of 6 percent in $\gamma - 1$. At $\gamma = 6$ it is an error of 2.1 in $\gamma$, two fifths of $\gamma - 1$. At $\beta \geq 1$ @eq:fst-lab-beta gives no $\gamma$ at all. So a time of flight is a good way to measure the speed of a slow electron. It is a poor way to measure the energy of a fast one.

::: example ex:fst-lab-first-run (The first run)
The run of $\qty{0.5}{MeV}$ took $t = \qty{3.23e-8}{s}$. Find $\beta$, $\gamma - 1$ and $\sigma_\gamma$ for a time uncertainty of $\sigma_t = \qty{0.05e-8}{s}$.

*Solution.* @eq:fst-lab-beta gives $ct = \qty{9.6833}{m}$ and $\beta = \qty{8.4}{m}/\qty{9.6833}{m} = 0.86747$. Then $1 - \beta^2 = 0.24749$, $\gamma = 2.0101$ and $\gamma - 1 = 1.0101$. @eq:fst-lab-sigma gives $\sigma_\gamma = 8.122 \times 0.75251 \times 0.05/3.23 = 0.095$. The prediction for $K = \qty{0.5}{MeV}$ and $mc^2 = \qty{0.511}{MeV}$ is $\gamma - 1 = 0.978$, so the run lies $0.032$, a third of $\sigma_\gamma$, above it.
:::

## The fit

The model is a straight line through the origin, $\gamma - 1 = sK$, with the slope $s = 1/(mc^2)$. The uncertainty is in $\gamma - 1$, not in $K$, so $\gamma - 1$ is the quantity that the fit must explain. A fit by least squares with the weight $1/\sigma_{\gamma,i}^2$ for run $i$ gives

$$ s = \frac{\sum_i K_i(\gamma_i - 1)/\sigma_{\gamma,i}^2}{\sum_i K_i^2/\sigma_{\gamma,i}^2}, \qquad \sigma_s = \left(\sum_i \frac{K_i^2}{\sigma_{\gamma,i}^2}\right)^{-1/2} . $$ {#eq:fst-lab-fit}

@eq:fst-lab-fit holds when the errors of the runs are independent, the energies $K_i$ are exact, and the $\sigma_{\gamma,i}$ are the true standard uncertainties. The rest energy is then $mc^2 = 1/s$ with the uncertainty $\sigma_s/s^2$. The sum

$$ \chi^2 = \sum_i \frac{\left(\gamma_i - 1 - sK_i\right)^2}{\sigma_{\gamma,i}^2} $$ {#eq:fst-lab-chi2}

tests the model and the uncertainties together. For $n$ runs and one slope, $\chi^2$ is near $n - 1$ when both are right.

## The lab

::: lab lab:fst-bertozzi (Bertozzi's fast electrons) {kind=data data=bertozzi1964}
*Goal.* Find the rest energy of the electron, with its uncertainty, from the five times of flight of Bertozzi (1964). Test whether $K = (\gamma - 1)mc^2$ describes the runs.

*Data.* The data set `bertozzi1964` (in `data/Q1/bertozzi1964/`) holds the five runs [@bertozzi1964]. The times are the table of the paper as teaching sources quote it. The paper gives no uncertainty for each time. This lab takes $\sigma_t = \qty{0.05e-8}{s}$ for each run, the same for all and independent from run to run. This value is an assumption of the lab, not a value of the paper.

| $K$ (MeV) | $t$ ($10^{-8}$ s) | $\beta$ | $\gamma - 1$ | $\sigma_\gamma$ |
| --- | --- | --- | --- | --- |
| 0.5 | 3.23 | 0.8675 | 1.010 | 0.095 |
| 1.0 | 3.08 | 0.9097 | 1.408 | 0.188 |
| 1.5 | 2.92 | 0.9596 | 2.553 | 0.707 |
| 4.5 | 2.84 | 0.9866 | 5.13 | 3.94 |
| 15 | 2.80 | 1.0007 | none | none |

*Analysis.*

1. For each run, compute $\beta$ and $\gamma - 1$ with @eq:fst-lab-beta and $\sigma_\gamma$ with @eq:fst-lab-sigma. Check your numbers against the table.
2. Plot $K$ against $\gamma - 1$, with a horizontal error bar of $\pm\sigma_\gamma$ on each point.
3. Fit the line $\gamma - 1 = sK$ to the runs that have a $\gamma$, with @eq:fst-lab-fit. Find $mc^2 = 1/s$ and its uncertainty.
4. Compute $\chi^2$ with @eq:fst-lab-chi2, and the residual of each run in units of its $\sigma_\gamma$.
5. Compare your $mc^2$ with $\qty{0.511}{MeV}$ [@mohr2025]. By how many standard uncertainties do they differ?
6. Find the weight of each run, $K_i^2/\sigma_{\gamma,i}^2$, as a fraction of the sum. Which runs fix the result?

*Results.* The four runs with $\beta < 1$ give $s = \qty{1.70(13)}{1/MeV}$, so

$$ m_\mathrm{e}c^2 = \qty{0.589(44)}{MeV} , $$

@fig:fst-lab-fit. The value of CODATA, $\qty{0.511}{MeV}$, lies 1.8 standard uncertainties below it. The fit has $\chi^2 = 5.7$ for 3 degrees of freedom. A value as large as this or larger comes by chance in 13 percent of such fits. So the model passes, but not by much. The residuals are $+1.70$, $-1.55$, $+0.01$ and $-0.64$ in units of $\sigma_\gamma$. The run of $\qty{1.0}{MeV}$ is the one that @sec:fst-momentum-energy found $\qty{0.10e-8}{s}$ slow.

The weights are 45, 46, 7 and 2 percent. So the two slowest runs fix the result. The run of $\qty{4.5}{MeV}$ counts for almost nothing, because its $\sigma_\gamma$ is three quarters of its $\gamma - 1$. A fit with no weights, $K = a(\gamma - 1)$ by plain least squares, gives $a = \qty{0.805}{MeV}$. It is wrong, because it follows the run of $\qty{4.5}{MeV}$, the least certain of the four.

::: figure fig:fst-lab-fit {fig=q1-02-lab-fit width=0.8 alt="A plot of the kinetic energy K, from 0 to 5 MeV, against gamma minus 1, from 0 to 10. Four points with horizontal error bars: 1.01 plus or minus 0.09 at 0.5 MeV, 1.41 plus or minus 0.19 at 1.0 MeV, 2.55 plus or minus 0.71 at 1.5 MeV, and 5.13 plus or minus 3.94 at 4.5 MeV, whose bar is long. A solid line from the origin, labelled fit, has the slope 0.589 MeV. A dashed line from the origin, labelled 0.511 MeV, is a little less steep. The first point lies to the right of both lines and the second to the left of both."}
The kinetic energy of four of Bertozzi's runs against $\gamma - 1$ from their times of flight [@bertozzi1964]. The error bars come from the assumed time uncertainty $\sigma_t = \qty{0.05e-8}{s}$ through @eq:fst-lab-sigma; the paper gives none. The weighted line through the origin (solid) has the slope $mc^2 = \qty{0.589(44)}{MeV}$; the dashed line has the slope $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$. The run of $\qty{15}{MeV}$ has $\beta > 1$ and no point.
:::

*Doubts.* The uncertainty of the result rests on the assumed $\sigma_t$. With $\sigma_t = \qty{0.10e-8}{s}$ the fit gives the same $mc^2$, because all the weights change by the same factor. But the uncertainty doubles to $\qty{0.088}{MeV}$, and $\chi^2$ falls to 1.4. The value $\chi^2 = 5.7$ hints that the scatter of the runs is somewhat larger than $\qty{0.05e-8}{s}$.

The five runs share the path length and the zero of the clock, the delay of the cables between the two signals. An error in either one moves every $\beta$ in the same direction. So it does not average out over the runs, and @eq:fst-lab-fit, which assumes independent errors, does not include it. With a path 1 percent longer, $\qty{8.484}{m}$, the fit gives $\qty{0.536}{MeV}$. With a path 1 percent shorter it gives $\qty{0.685}{MeV}$, and the run of $\qty{15}{MeV}$ then has $\beta < 1$ and enters the fit. So an error of 1 percent in $L$ moves the result by more than the uncertainty that comes from all the times.

The run of $\qty{15}{MeV}$ has $\beta = 1.0007$. With $\sigma_t = \qty{0.05e-8}{s}$ this is $\beta = 1.001 \pm 0.018$, in agreement with $c$. Relativity predicts $t = \qty{2.8035e-8}{s}$, and light takes $L/c = \qty{2.8019e-8}{s}$. The difference, $\qty{1.5e-11}{s}$, is about 30 times smaller than $\sigma_t$, so the run cannot tell an electron of $\qty{15}{MeV}$ from light. It tests the speed limit, not the rest energy.

The energies $K$ come from the accelerator, and the calorimeter at the end of the path checked them (@sec:fst-speed-limit). So the lab tests the link between the energy and the speed, not the accelerator.

*Your record.* Redo the fit with your own choice of $\sigma_t$, and with a path of $\qty{8.3}{m}$ and of $\qty{8.5}{m}$. Then try Newton: compute $mc^2 = 2K/\beta^2$ for each run, as $K = \frac{1}{2}mv^2$ demands. You get $\qty{1.33}{MeV}$, $\qty{2.42}{MeV}$, $\qty{3.26}{MeV}$, $\qty{9.25}{MeV}$ and $\qty{29.96}{MeV}$, one value for each run, growing with $K$. No single mass fits Newton's rule; one rest energy, within its uncertainty, fits all the runs of relativity.
:::

Five times of flight, read on an oscilloscope in 1964, give the rest energy of the electron to 7.5 percent. The value agrees with the modern one within two standard uncertainties. The lab also shows the limit of the method. Near $c$ the speed changes too little, and a time of flight says almost nothing about the energy. So to weigh fast electrons, physicists bend them in a magnetic field. This measures the momentum $p = \gamma mv$ directly.
