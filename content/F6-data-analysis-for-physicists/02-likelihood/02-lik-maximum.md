---
title: The maximum of the likelihood
---

Twenty muons stop in a block of plastic and decay, and a clock records how long each one lived. What lifetime do the 20 times give, and is it a good estimate?

## The best count is the count

Start with the counter of @sec:lik-function. Its log-likelihood is
$$ \ln L(\mu) = k \ln\mu - \mu - \ln k! . $$
At the top of a smooth curve the slope is zero. The derivative is $k/\mu - 1$, which is zero at $\mu = k$. The second derivative, $-k/\mu^2$, is negative, so this is a maximum and not a minimum. For 12 counts the best mean is 12, as @fig:lik-poisson-12 showed.

The value of the parameter that makes the likelihood largest is the **maximum-likelihood estimate**, written $\hat\theta$:
$$ L(\hat\theta) \ge L(\theta) \quad \text{for every } \theta . $$ {#eq:lik-mle}
For one count it gives $\hat\mu = k$, as anyone would guess. The method earns its keep in cases where a guess is harder.

## The lifetime of a muon

::: example ex:lik-muon (The lifetime from 20 decay times)
A computer draws 20 decay times from the exponential density with $\tau = 2.197$ μs, the lifetime of the muon [@navas2024]. The times, in μs, are

| times 1 to 5 | 3.11 | 3.79 | 0.79 | 1.96 | 7.49 |
| --- | --- | --- | --- | --- | --- |
| times 6 to 10 | 2.17 | 0.61 | 0.61 | 2.53 | 1.10 |
| times 11 to 15 | 0.46 | 3.73 | 1.82 | 0.14 | 2.82 |
| times 16 to 20 | 1.07 | 2.98 | 4.91 | 2.91 | 0.00 |

The last muon decayed within 0.005 μs of its arrival. Find the maximum-likelihood estimate of $\tau$.

*Estimate.* The times scatter from 0 to 7.5 μs, and about half of them lie below 2.2 μs. The answer should be near 2 μs.

*Solve.* By @eq:lik-log the log-likelihood is
$$ \ln L(\tau) = \sum_{i=1}^{n} \left( -\ln\tau - \frac{t_i}{\tau} \right) = -n \ln\tau - \frac{1}{\tau} \sum_{i=1}^{n} t_i . $$
Its derivative is $-n/\tau + \sum t_i/\tau^2$. Set it to zero and multiply by $\tau^2/n$ to find
$$ \hat\tau = \frac{1}{n} \sum_{i=1}^{n} t_i = \bar{t} . $$ {#eq:lik-lifetime}
The best lifetime is the mean of the times. The 20 times add up to 45.0 μs, so $\hat\tau = 2.25$ μs, a little above our estimate.

*Check.* The estimate lies 0.05 μs above the true value. Is that a fair distance? The test below draws many sets of 20 times, and their estimates scatter by about 0.49 μs. So 0.05 μs is a small fraction of the usual scatter.
:::

The mean is not the only guess one might make, and the median of the 20 times is 2.1 μs. But the median of an exponential lies at $\tau \ln 2$, not at $\tau$, so the median would need a correction. The likelihood gives the right estimate without that extra step.

How good is the method? A single sample cannot tell, so the test runs it on 10 000 simulated samples of 20 times with a known $\tau$:

```go file=examples/F6/likelihood/likelihood_test.go region=toys
// Toy experiments of 20 decay times of known mean: the estimate scatters
// about tau with the standard deviation tau/sqrt(20).
func TestLifetimeToys(t *testing.T) {
    r := rand.New(rand.NewPCG(5, 5))
    const tau, n, toys = 2.197, 20, 10000
    var s, s2 float64
    for i := 0; i < toys; i++ {
        e := Lifetime(Times(n, tau, r))
        s += e
        s2 += e * e
    }
    mean := s / toys
    sd := math.Sqrt(s2/toys - mean*mean)
    near(t, "mean of the estimates", mean, tau, 3*tau/math.Sqrt(n*toys))
    near(t, "spread of the estimates", sd, tau/math.Sqrt(n), 0.03*tau/math.Sqrt(n))
}
```

The estimates average to 2.197 μs, the true value, within their scatter. Their standard deviation is $\tau/\sqrt{20} = 0.49$ μs. That is the spread of a mean of 20 values with the standard deviation $\tau$, as in @sec:dis-clt. So one set of 20 muons fixes the lifetime to about 20 percent.

## The score

The slope of the log-likelihood has a name of its own. The **score** is
$$ S(\theta) = \frac{\mathrm{d} \ln L}{\mathrm{d}\theta} . $$ {#eq:lik-score}
At the maximum the score is zero. For the counter, $S(\mu) = k/\mu - 1$, and for the lifetime, $S(\tau) = -n/\tau + \sum t_i/\tau^2$. Since $\ln L$ is a sum over events, each event adds its own term to the score.

The score has one more property that later chapters use: averaged over many data sets drawn at the true $\theta$, it is zero. For the counter, the mean of $k$ is $\mu$, so the mean of $k/\mu - 1$ is 0. @exr:lik-score-mean shows that this holds for any density whose range does not depend on $\theta$.

## When no formula gives the top

The Z peak of Chapter 1 holds 47 events from 80 to 100 GeV. Its natural line is the Breit-Wigner of @sec:prb-transform, with the full width $\Gamma = 2.4955$ GeV [@navas2024]. Where is its centre $M$? Take the density of one mass to be
$$ f(m \mid M) = \frac{\Gamma/2\pi}{(m - M)^2 + \Gamma^2/4} . $$
Take the logarithm and differentiate with respect to $M$ to find the score:
$$ S(M) = \sum_{i=1}^{n} \frac{2(m_i - M)}{(m_i - M)^2 + \Gamma^2/4} . $$ {#eq:lik-bw-score}
Clear the fractions, and $S(M) = 0$ becomes a polynomial of degree 93 in $M$. No formula gives its roots.

Newton's method of @sec:rts-newton finds the root instead, with each step following the tangent of the score down to zero:
$$ M_{j+1} = M_j - \frac{S(M_j)}{S'(M_j)} . $$
This is @eq:rts-newton-min applied to $\ln L$, since $S$ is its first derivative and $S'$ its second. The function `PeakScore` of the package returns $S$ and $S'$, and `Newton` takes the steps:

```go file=examples/F6/likelihood/likelihood.go region=newton
// Newton finds a zero of the score s, whose derivative is ds, starting
// from x. It stops when a step is below tol times x, and returns the zero
// and the number of steps.
func Newton(s, ds func(float64) float64, x, tol float64) (float64, int, error) {
    for n := 1; n <= 50; n++ {
        d := ds(x)
        if d == 0 || math.IsNaN(d) {
            return x, n, errors.New("likelihood: zero or undefined derivative")
        }
        step := s(x) / d
        x -= step
        if math.Abs(step) < tol*math.Abs(x) {
            return x, n, nil
        }
    }
    return x, 50, errors.New("likelihood: no convergence in 50 steps")
}
```

A good start is the median of the masses, 90.68 GeV, which the far events in the tails of the Breit-Wigner hardly move. Panel (b) of @fig:lik-newton shows the steps. The first goes to 90.463 GeV and the second to 90.478 GeV, and the third moves less than 0.0001 GeV. The score at 90.478 GeV is zero and its slope there is negative, so $\ln L$ has a maximum. The estimate is $\hat M = 90.48$ GeV.

::: figure fig:lik-newton {fig=f6-02-newton width=1}
Newton's method on the score of the Z peak, $S(M)$ of @eq:lik-bw-score for the 47 events from 80 to 100 GeV. (a) From 96 GeV, the tangents lead to 92.96 GeV and then to 85.27 GeV, where the score is nearly flat; the next step leaves the plot. (b) From the median, 90.68 GeV, the steps go to 90.463 GeV and 90.478 GeV, the zero of the score.
:::

## Where it fails

Start the same method at 96 GeV, as in panel (a) of @fig:lik-newton. The first tangent leads to 92.96 GeV, past the root, and the second to 85.27 GeV, where the curve is almost flat. There the tangent is nearly level and meets zero far away, beyond 6000 GeV, and the method never comes back.

The cause is the shape of the score. Each event adds a bump to it, and far from the centre the bumps make wiggles. There $S'$ can be positive or close to zero, so $\ln L$ is not shaped like a hill. Newton's method trusts the local tangent, and a wiggle sends it the wrong way.

Three habits guard against this. Start from a value that far events hardly move, such as the median, and at the end check that $S$ is zero and $S'$ is negative. Look at $\ln L$ on a grid once, to see that the top you found is the highest one. The test of the package starts each of 2000 simulated peaks at its median, and checks the score and its slope at the end.

The estimate, 90.48 GeV, lies 0.7 GeV below the mass of the Z, 91.19 GeV, and the model leaves out the resolution of the detector. Whether a gap of 0.7 GeV is surprising for 47 events is a question for the intervals later in this chapter.

::: check chk:lik-maximum
1. Three runs of the same length give 3, 5 and 4 counts. What is the maximum-likelihood estimate of their common mean?
2. Three muons decay after 1, 2 and 6 μs. What is $\hat\tau$?
3. At 90.68 GeV the score of the Z peak is $-1.342$ GeV⁻¹ and its slope is $-6.181$ GeV⁻². Where does one Newton step lead?
:::
