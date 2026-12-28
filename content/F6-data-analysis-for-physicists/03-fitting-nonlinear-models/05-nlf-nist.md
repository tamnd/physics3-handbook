---
title: Certified answers
---

A fitting program can fail in ways that no plot shows. It can have a wrong sign in the Jacobian, stop too soon, or lose digits. The way to find out is to fit problems whose answers are known. NIST keeps such problems, and this section runs the program of the chapter on three of them.

## The problems of NIST

The Statistical Reference Datasets of NIST hold 27 nonlinear problems [@nist-strd-nonlinear]. NIST rates 8 of them lower in difficulty, 11 average and 8 higher. For each one it gives the readings, the model, two starts and the certified answer. The first start lies far from the answer and the second close to it. The certified values were computed in 128-bit arithmetic and confirmed by at least two programs with exact derivatives. They are printed to 11 digits. Eckerle4, the opening problem of the chapter, is one of the 27.

Three more test the program here:

| Problem | Model | Parameters | Readings | Difficulty |
| --- | --- | --- | --- | --- |
| Misra1a | $b_1 (1 - e^{-b_2 x})$ | 2 | 14 | lower |
| Thurber | a ratio of two cubics in $x$ | 7 | 37 | higher |
| MGH09 | @eq:nlf-mgh09 | 4 | 11 | higher |

Misra1a comes from a study of dental materials, a rise of the adsorbed amount $y$ towards the level $b_1$ as the pressure $x$ grows. Thurber models the mobility of electrons in a semiconductor against the logarithm of the density. MGH09 is the problem of @sec:nlf-traps. None of the readings carries an uncertainty, so the program fits with $u = 1$, and $\chi^2$ is the residual sum of squares.

## Counting the digits

NIST measures agreement by the log relative error. A value $v$ that should be $c$ has
$$ \text{digits} = -\log_{10} \frac{|v - c|}{|c|} , $$ {#eq:nlf-lre}
kept between 0 and 11. A relative error of $10^{-4}$ gives 4 digits, and a value twice too large gives 0. The package has it in a few lines:

```go file=examples/F6/nlfit/nlfit.go region=digits
// Digits returns the number of significant digits that v shares with the
// certified value c: the log relative error -log10(|v - c| / |c|) that
// NIST uses, between 0 and 11, the digits that NIST prints.
func Digits(v, c float64) float64 {
    if v == c {
        return 11
    }
    return math.Max(0, math.Min(11, -math.Log10(math.Abs(v-c)/math.Abs(c))))
}
```

For each fit the test counts the digits of every parameter and keeps the least. It also compares the residual sum of squares and the scaled standard deviations of @sec:nlf-covariance with their certified values.

## Six fits by two methods

`TestNIST` and `TestNISTRuns` fit each problem from both starts, by LM and by Gauss-Newton:

| Problem | Start | LM steps (refused) | LM digits | Gauss-Newton |
| --- | --- | --- | --- | --- |
| Misra1a | 1 | 37 (32) | 9.6 | 10.5 digits in 8 steps |
| Misra1a | 2 | 5 (0) | 9.6 | 11 digits in 5 steps |
| Thurber | 1 | 40 (42) | 7.4 | no convergence in 1000 steps |
| Thurber | 2 | 30 (31) | 7.6 | 8.5 digits in 40 steps |
| MGH09 | 1 | 192 (193) | 8.1 | runs away; stopped after 50 steps |
| MGH09 | 2 | 33 (35) | 7.3 | false minimum in 97 steps, 0 digits |

LM reaches the certified answer from all six starts, with 7.3 to 9.6 digits of every parameter (@fig:nlf-nist-digits). The residual sums of squares agree to at least 10.4 digits, and the scaled standard deviations to at least 6.7. `TestNIST` checks every standard deviation to $10^{-6}$ of its certified value.

::: figure fig:nlf-nist-digits {fig=f6-03-nist-digits width=1}
The digits that the fitted parameters share with the certified values of NIST, the least over the parameters of each fit, for the six runs of the table. Filled dots: LM. Open dots: Gauss-Newton. A cross at 0 marks a run of Gauss-Newton that did not converge. From the second start of MGH09, Gauss-Newton converges to the false minimum of @fig:nlf-mgh09.
:::

Gauss-Newton fails three times in six. From the first start of Thurber it never settles. From the first start of MGH09 it runs off, and after 50 steps its sum of squares has passed a million. From the second start of MGH09 it converges to the false minimum of @sec:nlf-traps and reports no fault.

When Gauss-Newton does converge, it gets more digits than LM, up to all 11. The reason is the stop. LM stops when its next step would move no parameter by more than $10^{-8}$ of its size, and it does not take that step. Gauss-Newton takes the small step first and then stops. The last step of LM is left out, and so are a digit or two.

## Why not 11 digits

The sum of squares has more correct digits than the parameters, and that is no accident. At the bottom of the valley, $\chi^2$ changes with the square of a change of the parameters. An error of $10^{-9}$ in a parameter moves the sum by something like $10^{-18}$ of itself, below the rounding of the computer. So any method that compares sums of squares cannot place a minimum to more than about half the digits of the arithmetic, near 8 (@sec:rts-minima). LM compares sums of squares when it decides to take or refuse a step.

Seven digits are still far more than any measurement needs. The certified value of $b_1$ in Misra1a is 238.94212918, with a standard deviation of 2.7. Only the first three digits say anything about the dental material; the rest test the arithmetic. A program that reaches 4 or 5 digits on these problems is good enough for data, provided it gets there from both starts.

::: example ex:nlf-misra (Misra1a from the first start of NIST)
The 14 readings of Misra1a run from $x = 77.6$ to 760 and from $y = 10.07$ to 81.78. The first start of NIST is $b_1 = 500$, $b_2 = 10^{-4}$. Fit the model $b_1(1 - e^{-b_2 x})$ by LM.

*Estimate.* The readings still rise at $x = 760$, so the level $b_1$ lies above 82. Near the start of the curve, $1 - e^{-b_2 x} \approx b_2 x$, so the first slope of the readings is $b_1 b_2$. The first two readings give $(14.73 - 10.07)/(114.9 - 77.6) = 0.125$. The fit should keep $b_1 b_2$ near 0.12 or 0.13 and find how to split it.

*Solve.* At the start the sum of squares is 10 780, since $b_1 b_2 = 0.05$ is too small. The first step overshoots to $b_1 = 674.17$ and $b_2 = 2.01 \times 10^{-4}$, and the sum falls to 586. After three steps it is 19.86, with $b_1 = 504.86$. Now the path has reached a long curved valley along which $b_1 b_2$ stays between 0.122 and 0.132 (@fig:nlf-misra). Steps 3 to 32 all follow one pattern. The step at $\lambda = 10^{-3}$ is tried and refused, the step at $10^{-2}$ is taken, and $\lambda$ falls back to $10^{-3}$. The method creeps along the valley in 30 short steps. After step 30, $b_1 = 280.09$ and the sum is 1.808. Two steps later the step at $10^{-3}$ is no longer refused. Five steps with $\lambda$ falling from $10^{-3}$ to $10^{-7}$ then reach
$$ b_1 = 238.94212918 , \qquad b_2 = 5.5015643 \times 10^{-4} , $$
with the sum of squares 0.12455138894. That makes 37 steps taken and 32 refused, and 9.6 digits of each parameter.

*Check.* The product $b_1 b_2 = 0.1315$ is close to the first slope of the estimate. The level $b_1 = 239$ lies well above the last reading, as the estimate asked.
:::

::: figure fig:nlf-misra {fig=f6-03-misra width=1}
Misra1a by LM from the first start of NIST. (a) The 14 readings, the curve at the start (dotted), after 3 steps (dashed) and at the end (accent). (b) The path of LM over the map of the sum of squares, drawn as level curves at 0.3, 1, 3, 10, 30, 100 and 1000, with $b_2$ in units of $10^{-4}$. The path overshoots in its first step, then follows the curved valley along which $b_1 b_2$ hardly changes, down to the certified values (dot).
:::

Gauss-Newton from the same start does something surprising. Its first step throws $b_1$ to $-3767$. Yet it converges in 8 steps, to 10.5 digits. A wild first step is not always fatal, but nothing promises that it will come back.

::: simulation sim:nlf-mlfit (Fits tested against NIST and against toys) {sim=mlfit}
The program `sims/F6/mlfit` holds LM and Gauss-Newton as in this chapter, and a maximum-likelihood fit by Newton's method on $-\ln L$ as in Chapter 2. It runs the six fits of the table, from both starts of NIST, and writes the steps and the digits of each. Then it tests the uncertainties with toys, as in @sec:lik-toys. A toy of the least-squares fit is the simulated resonance of @fig:nlf-lorentz, with $H = 1$, $f_0 = 880$ Hz, $\Gamma = 4$ Hz and $u = 0.02$ every 1 Hz from 860 to 900 Hz. A toy of the likelihood fit is 100 events from a Lorentzian density with the centre 880 Hz and the half width 2 Hz. The pull is the fitted centre less 880 Hz, divided by its uncertainty. Over 10 000 toys of each kind the pulls of LM have the mean $-0.004$ and the width 1.004, and those of the likelihood fit 0.024 and 1.010. The mean of 10 000 pulls scatters by about 0.01, and with another seed the likelihood pulls give 0.009 and 1.000.
:::

## Where it fails

A program that passes these tests can still fail on your problem. The certified answers test the arithmetic and the method on the starts that NIST chose. They do not test your model, your starts or your uncertainties. Passing on Misra1a says nothing about a peak that has two minima in your data.

The digits count agreement with the certified values, not with nature. For Eckerle4 the residuals showed that the model itself is wrong (@sec:nlf-covariance). Its certified answer is still right to 11 digits, as an answer to the wrong question.

::: check chk:nlf-nist
1. A program returns 238.9421 for the certified value 238.94212918. How many digits does it share?
2. LM agrees with the certified sum of squares to 10.4 digits, but with the parameters to only 7.3. Why are the two counts different?
3. Gauss-Newton gets 11 digits on Misra1a from the second start, LM only 9.6. Is Gauss-Newton the better method?
:::
