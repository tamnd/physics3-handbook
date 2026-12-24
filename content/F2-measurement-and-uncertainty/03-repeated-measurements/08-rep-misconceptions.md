---
title: Misconceptions
---

Repeated readings invite six wrong ideas, and lab reports hold all six. Each is answered below with the results of this chapter.

::: misconception mis:rep-s-falls (The standard deviation falls as you take more readings)
The experimental standard deviation $s(q_k)$ estimates the spread $\sigma$ of single readings, which is a property of the process: your thumb, the stopwatch, the swing. More readings do not change the process, so $s$ settles near $\sigma$ rather than falling (@sec:rep-standard-deviation, @fig:rep-s-spread). In the lab, twenty timings of one swing have $s = 0.073$ s, close to the 0.079 s of the first ten. What falls is the standard deviation of the mean, $s/\sqrt{n}$.
:::

::: misconception mis:rep-no-limit (The uncertainty of a mean can be made as small as you like)
The law $s/\sqrt{n}$ holds only for independent readings from one distribution, with a scatter large against the resolution (@sec:rep-standard-error). Each condition gives a floor in practice. A resolution larger than the scatter leaves an error that every reading shares. A drift makes the mean chase a moving value. A correlation $\rho$ between all readings leaves a variance near $\rho\sigma^2$ however large $n$ is (@eq:rep-var-mean-rho, @fig:rep-law-fails). And an error that is the same in every reading, such as a thumb that always stops early, does not show in the scatter at all.
:::

::: misconception mis:rep-drop-outlier (A reading far from the others is a mistake and can be dropped)
A reading far from the rest may be a slip, or it may be a real part of the scatter, and from the number you cannot tell which. Dropping readings because they are far makes $s$ too small and the result too sure of itself. Look for a cause first: a missed stop, a value typed wrong, a change of the apparatus. Cavendish's third value is a misprint found by checking his arithmetic, and his first six values were made with a different wire (@sec:rep-cavendish). If you find a cause, correct or exclude the reading and say so; if you do not, keep it, and compare the mean with the median (@sec:rep-mean).
:::

::: misconception mis:rep-n-or-n-minus-1 (Dividing by $n$ instead of $n - 1$ is a detail that never matters)
The deviations are measured from the mean, which the readings themselves fixed, so their squares add up to less than the squares from the true centre. Dividing by $n$ makes $s^2$ too small on average by the factor $(n - 1)/n$ (@sec:rep-standard-deviation). For two readings that is a factor of 2 in the variance, and for five readings 20 percent.
:::

::: misconception mis:rep-se-is-spread (The standard deviation of the mean is the spread of the readings)
The two answer different questions. The experimental standard deviation $s(q_k)$ says how far a single new reading is likely to fall from the centre. The standard deviation of the mean $s(\bar{q}) = s/\sqrt{n}$ says how far the mean is likely to be from the value it estimates (@sec:rep-standard-error). For the twenty timings of one swing in the lab, $s = 0.073$ s and $s(\bar{q}) = 0.016$ s (@sec:rep-pendulum-timing-lab). Mixing them up is an error by a factor of $\sqrt{n}$.
:::

::: misconception mis:rep-removes-errors (Repeated readings remove every error)
Repeating averages away only the errors that change from one reading to the next. An error that every reading shares is the same in the mean as in each reading (@sec:rep-type-a, @sec:rep-cavendish). Examples are the offset of an instrument, the anticipation of your thumb and the attraction of the parts of Cavendish's balance. A Type A uncertainty covers only what changed while you repeated; the shared errors need Type B terms. The comparison with the phone in the lab tests for one of them (@sec:rep-pendulum-timing-lab).
:::
