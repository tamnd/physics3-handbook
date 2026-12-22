---
title: Error and uncertainty
---

The bag of flour has a mass. It is one definite mass, whether or not anyone weighs it, to the extent that the measurand is defined (@sec:msr-measurement). The VIM calls a value that fits the definition of the measurand a true value. A scale gives a measured value. The **measurement error** is the measured value minus the true value [@jcgm2012vim]. If the bag holds 500.8 g of flour and paper, a reading of 497 g has the error $-3.8$ g.

You never know that number. To know the error, you would need the true value, and if you had the true value you would not need to measure. Every value you have of the mass of the bag comes from some measurement, and carries an error of its own. So the error of a measurement is a quantity that exists and that you cannot find. In this book a sentence that gives an error as a number is always about one of two cases. One is a simulation, in which the program knows the true value because it made it up. The other is a check against a reference that is far better than the instrument, where the reference stands in for the true value.

## Two kinds of error

The error of a reading has parts that behave differently when you repeat the reading. The VIM names two of them.

- A random error changes from one reading to the next in a way that you cannot predict. Examples are the last digit of a balance in a draught, the moment you press a stopwatch, the noise of a phone sensor. Repeat the reading many times and the random errors scatter on both sides. Their mean tends to zero, and Chapter 3 shows how fast.
- A systematic error stays the same from one reading to the next, or changes in a way that you could predict if you knew its cause. Examples are a scale that reads 0.6 percent high, a tape that was printed slightly short, a pendulum whose length you measured to the wrong point. Repeating the reading does not reduce it, and the scatter of the readings does not show it.

When you know a systematic effect, you correct for it. A tape that a certificate says is 0.4 mm short over 2 m gets a correction of $+0.4$ mm at 2 m. The GUM asks that every result be corrected for all the systematic effects that are known and that matter [@jcgm2008gum]. A correction is itself measured, so it has an uncertainty, and that uncertainty stays in the result. The error that remains after all the corrections is not known, and neither is its sign. Chapter 12 shows the systematic errors that the history of physics found only later.

## The uncertainty is a number you can state

You cannot state the error, but you can state how large it is likely to be. That statement is the **measurement uncertainty**: a number, never negative, that gives the spread of the values that can reasonably be attributed to the measurand, on the evidence you have [@jcgm2012vim]. When the uncertainty is written as a standard deviation, it is called the standard uncertainty $u(x)$. Each country that uses the VIM has these names in its own language, and they are the words of its calibration certificates. The Vietnamese standard TCVN 6165:2009 calls the two *độ không đảm bảo đo* and *độ không đảm bảo đo chuẩn* [@tcvn2009vim]. The standard deviation is the word of probability for the typical distance of a value from the centre of its distribution. Math 3.0 defines it in math3:S22, Chapter 2, and Chapter 4 of this book uses it in full. For now, read $u(x)$ as the size of the error that you would expect, given everything you know about the measurement.

@fig:msr-error-target puts the two words side by side. The error is one definite number with a sign, unknown. The uncertainty is a stated width, with no sign. The uncertainty comes from what you know: the resolution of the display, a calibration certificate, the scatter of repeated readings, the size of the corrections. It does not need the true value. That is why a result can carry an uncertainty and cannot carry an error.

::: figure fig:msr-error-target {fig=f2-01-error-target width=0.85}
Error and uncertainty on a line of mass. The true value (a hollow mark, drawn faint because nobody knows where it is) and the measured value (the dot) are a distance apart, which is the error. The bar around the measured value, of one standard uncertainty on each side, is the uncertainty, which you can state. The error is fixed but not known; the uncertainty is known but says nothing about the sign of the error.
:::

The GUM sorts the ways to find a standard uncertainty into two groups. A Type A evaluation uses the statistics of repeated readings (Chapter 3). A Type B evaluation uses other information: the resolution of a scale, a certificate, a specification of a maker, a value in a handbook (Chapter 2). The two types are ways to evaluate an uncertainty. They are not two kinds of error, and a random error can be evaluated by Type B, a systematic one by Type A.

## Accuracy and precision

The two words are common in speech, and the VIM gives each a narrow meaning.

- The accuracy of a measurement is the closeness of agreement between a measured value and the true value. It is a quality, not a number: a reading is more accurate or less accurate, and the uncertainty is what you state to give the quality a size.
- The precision of a measurement is the closeness of agreement between readings of the same object repeated under stated conditions. It says how close the readings are to each other, not to the true value.
- The trueness is the closeness of the mean of many repeated readings to the true value. A measurement with a large systematic error has a poor trueness.

@fig:msr-accuracy-precision shows the four cases as shots at a target, where the centre stands for the true value. A set of readings can be precise and far from the truth: a scale that reads 0.6 percent high gives the same wrong value every time. Precision is easy to see, because it is the scatter of the readings. Trueness is hard to see, because it needs a reference.

::: figure fig:msr-accuracy-precision {fig=f2-01-accuracy-precision width=1}
Four sets of ten readings as shots at a target; the centre stands for the true value. (a) Precise and true: a tight group at the centre. (b) Precise, not true: a tight group off the centre, as from a systematic error. (c) True, not precise: a wide group whose centre is at the centre of the target. (d) Neither: a wide group off the centre. Only (a) is accurate in the sense of the VIM.
:::

This book says "uncertainty" where many older books say "error", as in "the error is $\pm 3$ g". The old usage mixes a number you can state with a number you cannot. Chapter 13 shows the trouble it causes in a report.

## When two results share an error

@eq:msr-u-difference for the uncertainty of a difference assumed two independent results. When the same systematic error is in both results, it cancels in their difference, and the difference is known better than the rule says. Then the standard uncertainty of the difference is
$$ u^2(d) = u^2(x_1) + u^2(x_2) - 2\,u(x_1, x_2) , $$ {#eq:msr-u-difference-shared}
where $u(x_1, x_2)$ is the covariance of the two estimates: the product of the shared standard uncertainties when one error enters both results in full and with the same sign. For independent results it is zero, and @eq:msr-u-difference-shared becomes @eq:msr-u-difference. Chapter 7 derives the equation and treats a partly shared error. The next example uses the case of an error shared in full.

::: example ex:msr-two-desks (Two people measure one desk)
Ana and Ben measure the length of a desk with the same steel tape, one after the other. Ana gets 1503.0 mm and Ben 1505.0 mm. Each reading has a standard uncertainty of 0.6 mm from placing the tape at the two ends; these errors are independent. The tape itself may be printed slightly long or short, with a standard uncertainty of 0.5 mm over this length, and both use the same part of the same tape. Do the two results agree?

*Estimate.* The difference of 2 mm is more than three times the 0.6 mm of a single reading. The shared error of the tape cannot cause a difference, because it moves both readings the same way.

*The uncertainty of one reading.* Each result has the two parts, independent of each other, and its standard uncertainty is $\sqrt{0.6^2 + 0.5^2}\ \mathrm{mm} = \qty{0.78}{mm}$.

*The wrong way.* Treat the two results as independent, with @eq:msr-u-difference: $\sqrt{0.61 + 0.61}\ \mathrm{mm} = \qty{1.10}{mm}$. The difference of 2.0 mm is 1.8 times this value, and the results look compatible.

*The right way.* The tape error is the same in both readings, so the covariance is $(\qty{0.5}{mm})^2 = 0.25\ \mathrm{mm}^2$, and @eq:msr-u-difference-shared gives
$$ \sqrt{0.61 + 0.61 - 2(0.25)}\ \mathrm{mm} = \qty{0.85}{mm} . $$
This is the uncertainty of the two placings only, $\sqrt{0.6^2 + 0.6^2}$, because the tape error has cancelled. The difference of 2.0 mm is 2.4 times $u(d)$, above the limit of 2 of @eq:msr-compatible.

*Check.* The two results are not compatible, and the shared tape could not be the cause. Ana asks Ben where he put the tape: along the back edge, while she used the front edge. The desk is not a perfect rectangle, as the table of @ex:msr-table-length was not, and the two measured two measurands. Ignoring the covariance would have hidden this.
:::

::: check chk:msr-error-uncertainty
1. A balance reads 20.003 g for a reference mass whose certificate gives 20.000 0(1) g. What is the error of the reading, as well as you can know it, and why can you give it here?
2. A stopwatch is started 0.2 s late in every run by the same person. Is this a random or a systematic error? Does timing 20 runs and taking the mean reduce it?
3. A phone measures $g$ ten times and gets values that agree to 0.01 m/s², all near 9.95 m/s². Is the phone precise? Is it accurate? What would you need to know to say?
:::
