---
title: What a systematic error is
---

Chapter 3 showed that the mean of $n$ readings scatters $\sqrt{n}$ times less than one reading (@sec:rep-standard-error). That rule has a condition: the errors of the readings must average to zero. Some errors do not. They push every reading the same way, and a mean of a thousand readings keeps them in full.

## An error that does not average away

Write each reading as the value of the measurand plus two errors:
$$ x_k = \mu + b + e_k , \qquad k = 1, \dots, n . $$ {#eq:sys-model}
Here $\mu$ is the value of the measurand and $b$ is an error that is the same in every reading. The $e_k$ are independent errors with mean zero and standard deviation $\sigma$. The VIM calls $b$ the **systematic error** [@jcgm2012vim]. It is the part of the error that stays constant in repeated readings, or that changes in a way you could predict. The $e_k$ are the random errors. An estimate of $b$ is called the bias.

Average the readings. The mean is $\bar{x} = \mu + b + \bar{e}$, and since each $e_k$ has mean zero,
$$ \langle \bar{x} \rangle = \mu + b , \qquad \sigma(\bar{x}) = \frac{\sigma}{\sqrt{n}} . $$ {#eq:sys-mean}
The first result holds for every $n$, so the mean tends to $\mu + b$, not to $\mu$. The second says how fast it gets there. The error of the mean, $\bar{x} - \mu = b + \bar{e}$, has the mean square
$$ \langle (\bar{x} - \mu)^2 \rangle = b^2 + \frac{\sigma^2}{n} . $$ {#eq:sys-mse}
More readings shrink the second term and leave the first. Once $\sigma/\sqrt{n}$ falls below $\lvert b \rvert$, further readings buy almost nothing.

The scatter of the readings shows $\sigma$ and says nothing about $b$. Every reading of @fig:sys-dots (b) is shifted by the same amount, and the dots look exactly as tidy as those of (a). So the Type A evaluation of Chapter 3 cannot find a systematic error. Only a change of conditions, a second method or a known value can (@sec:sys-finding).

::: figure fig:sys-dots {fig=f2-12-dots width=1}
Ten simulated readings of one length with a steel tape, as dots on a line in millimetres, measured from the true length. (a) The tape at 20 °C: the dots scatter about zero with $s = 1.5$ mm. (b) The ten readings of @ex:sys-tape, with the same tape in the sun at 35 °C: the dots scatter as much, about $-4.9$ mm. A dashed line at zero marks the true length, and a bar above each row marks the mean with $\pm 2$ standard uncertainties of the mean.
:::

@fig:sys-offset shows @eq:sys-mean at work. The mean of the simulated readings settles as $n$ grows, and it settles on the wrong value. Its band of $\pm 2\sigma/\sqrt{n}$ narrows round $\mu + b$, and it never covers $\mu$.

::: figure fig:sys-offset {fig=f2-12-offset width=1 interactive=sys-offset}
The running mean of up to 1000 simulated readings of the tape at 35 °C, with $\sigma = 1.5$ mm and $b = -4.91$ mm. It is drawn against the number of readings $n$ on a logarithmic axis from 1 to 1000. The mean wanders at first and settles near $b$. A shaded band of $\pm 2\sigma/\sqrt{n}$ about $b$ narrows as $n$ grows. A dashed line at zero marks the true length, and the band never reaches it.
:::

## The correction and its uncertainty

A systematic effect that you know gets a correction, the value added to the result to compensate for it (@sec:ins-calibration). The GUM asks that a result be corrected for every known systematic effect that matters [@jcgm2008gum]. The correction is never known exactly, since it comes from a model and from inputs that have uncertainties of their own. So it enters the measurement model as an input, with an estimate and a standard uncertainty. The correction removes the known part of $b$, and its uncertainty stays in the budget.

::: example ex:sys-tape (A steel tape in the sun)
A steel tape was calibrated at 20 °C. In the sun it reads a length ten times, with the mean $\bar{x} = \qty{28.4500}{m}$ and $s = \qty{1.5}{mm}$. A thermometer gives the tape a temperature of $t = 35.0$ °C, with $u(t) = 1.0$ °C. The steel expands by $\alpha = 11.5 \times 10^{-6}$ per kelvin, with $u(\alpha) = 1.0 \times 10^{-6}$ per kelvin. Find the corrected length and its standard uncertainty.

*Estimate.* The warm tape is longer, so its marks are farther apart, and it reads short. It reads short by about $28 \text{ m} \times 10^{-5} \times 15$, near 5 mm.

*Model.* The length is $L = \bar{x}\,(1 + \alpha\,\Delta t)$ with $\Delta t = t - 20$ °C. So the correction is $c = \bar{x}\,\alpha\,\Delta t = 28.4500 \times 11.5 \times 10^{-6} \times 15.0\ \mathrm{m} = \qty{4.908}{mm}$, and $L = \qty{28.4549}{m}$.

*Uncertainty of the correction.* The temperature gives $\bar{x}\,\alpha\,u(t) = \qty{0.327}{mm}$. The coefficient gives $\bar{x}\,u(\alpha)\,\Delta t = \qty{0.427}{mm}$. In quadrature, $u(c) = \qty{0.538}{mm}$.

*Combine.* The mean of ten readings has $u = 1.5/\sqrt{10}\ \mathrm{mm} = \qty{0.474}{mm}$. So $u_\mathrm{c}(L) = \sqrt{0.474^2 + 0.538^2}\ \mathrm{mm} = \qty{0.717}{mm}$.

*Meaning.* The correction is ten times the standard uncertainty of the mean. Leave it out and the result is wrong by 4.9 mm, with a stated uncertainty of 0.47 mm. Put it in and the uncertainty grows to 0.72 mm, and it now covers the error. A correction can raise the uncertainty, and still give the better result.
:::

::: figure fig:sys-correction {fig=f2-12-correction width=1}
The tape of @ex:sys-tape on a number line in metres, from 28.448 m to 28.458 m. The mean of the readings, 28.4500 m, has a short bar of $\pm 1$ standard uncertainty, 0.47 mm. An arrow of 4.91 mm runs from it to the corrected length, 28.4549 m, which has a longer bar of $\pm 0.72$ mm.
:::

The temperature of the example raises a further question. A thermometer in the air reads the air, while a tape in the sun can be warmer. That gap would be a second systematic effect, inside the first. Nothing in the readings shows it, so you find it only by asking how the tape could differ from the model.

## Known and unknown effects

Errors come in two kinds, random and systematic, but uncertainties do not. The GUM groups the evaluations of uncertainty by method, Type A and Type B, not by the kind of error behind them. The correction of the tape has a Type B uncertainty. The mean of the readings has a Type A one. The two combine in the same way.

The systematic effects that you have thought of are corrected, and their corrections carry uncertainties. The effects that nobody has thought of are a different matter. They get no correction and no line in the budget, so the stated uncertainty leaves them out. They are the **unknown systematic effects**, and nothing inside one measurement can reveal them. The rest of the chapter shows how they were found later, by comparing measurements with each other.

::: check chk:sys-what
1. Each reading of a scale is 2.0 g too high, and its random errors have $\sigma = \qty{0.5}{g}$. What do the mean of 4 readings and the mean of 400 readings tend to, and by how much does each scatter?
2. In @ex:sys-tape, which input gives the larger part of $u(c)$? What would halve it?
3. Why does the scatter of the readings in @fig:sys-dots (b) give no warning of the shift?
:::
