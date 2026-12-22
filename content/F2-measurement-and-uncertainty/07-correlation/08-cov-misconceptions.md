---
title: Misconceptions
---

Correlation is easy to get wrong, and lab reports show it. Here are six wrong ideas that turn up often, each with the evidence that settles it.

::: misconception mis:cov-rare (Correlated inputs are rare)
They are common. Any instrument, calibration, reference or condition that serves two inputs makes them correlated (@sec:cov-shared-error). One tape for two lengths, one scale for two masses, one caliper for two sizes of a coin: in a laboratory this is the usual case. Even the fundamental constants are correlated in almost every pair (@sec:cov-codata). So ask of every pair of inputs: what do they share?
:::

::: misconception mis:cov-worse (A correlation always makes a result less certain)
A positive correlation hurts in a sum or a product, and it helps in a difference or a ratio (@sec:cov-law, @sec:cov-ratio). Take two lengths on one tape. Their difference is known 2.7 times better than independent lengths would give (@ex:cov-tape). The ratio of two masses on one scale does 26 times better (@ex:cov-ratio). This answers the Predict. The difference is known better, and the ratio is known to about 0.03 percent. So whether a correlation hurts depends on the model, not on the correlation.
:::

::: misconception mis:cov-zero (A correlation coefficient near zero means that the two do not depend on each other)
The correlation coefficient measures only how well a straight line follows the cloud. A curve can hide from it. Let $\delta_1$ be an error with a symmetric distribution and $\delta_2 = \delta_1^2$. The second depends on the first completely, but their covariance is the mean of $\delta_1^3$, which is zero (@fig:cov-r-zero). Independent errors have $r = 0$; the converse fails (@sec:cov-covariance). Does this break the law of propagation? No, because that law is linear near the estimates, and for a linear law $r$ is the right number. For a model curved across the uncertainties, it may not be (@sec:prp-nonlinear).
:::

::: figure fig:cov-r-zero {fig=f2-07-r-zero width=0.8}
Dependence without correlation, from 400 simulated errors. Each point has $\delta_1$ drawn from a normal distribution of standard deviation 1 and $\delta_2 = \delta_1^2$. The points lie on a parabola through the origin, and the correlation coefficient of the cloud is close to 0. The best straight line through the cloud, dashed, is flat.
:::

::: misconception mis:cov-same-type (Readings from two instruments of the same type are correlated)
A shared error needs a shared cause, not a shared make. Two kitchen scales of one model, each with its own calibration error, give independent masses. The opening figure shows the same thing. Each simulated tape has its own stretch, so the 400 tapes are independent draws (@sec:cov-shared-error). The correlation is between the two lengths read with one tape. Now calibrate both scales together against one reference. That reference is a shared cause, and the masses become correlated.
:::

::: misconception mis:cov-two-independent (A shared error can be treated as two independent ones)
It is tempting to write a shared error into the budget of each input, as if each had its own draw. But then the two copies lose their common sign. In a ratio the error fails to cancel, and in a sum it fails to double. For the two masses on one scale, this gives 0.82 percent in place of 0.031 percent (@ex:cov-ratio). For the sum of two lengths on one tape, it gives 1.72 mm in place of 2.35 mm (@ex:cov-tape). Either carry the covariance (@eq:cov-shared and @sec:cov-law) or make the shared error one input of its own.
:::

::: misconception mis:cov-cause (A strong correlation means that one causes the other)
The two thermometers of @ex:cov-thermometers have $r = 0.99$. Does A push B? No. Neither moves the other; both follow the bath. A correlation of two estimates comes from a common cause, such as a shared instrument or a shared condition. It says nothing about which way a cause runs (@sec:cov-covariance). The same holds for data in general. Two quantities that both grow with time are correlated, cause or not.
:::
