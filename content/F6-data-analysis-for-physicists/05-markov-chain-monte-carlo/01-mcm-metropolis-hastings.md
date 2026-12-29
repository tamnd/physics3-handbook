---
title: The Metropolis-Hastings algorithm
---

A grid asks the posterior for its value everywhere, while **Markov chain Monte Carlo**, or MCMC, asks it only at the points of a walk. Each step of the walk depends only on where the walk stands, which makes it a Markov chain. This section builds the chain, tests it on a posterior with a formula, and shows why it samples the right density.

## A walk that obeys the posterior

Let $p(\theta)$ be a posterior, known up to a constant: the likelihood times the prior of @eq:bay-theorem, without the evidence. The chain stands at a point $\theta_t$ of the parameters. One step of the Metropolis algorithm has three parts.

1. Propose a point $\theta'$ near $\theta_t$. Here each coordinate gets a Gaussian step: $\theta' = \theta_t + s\,z$, with $z$ drawn from $N(0, 1)$ for each coordinate.
2. Compute the ratio $p(\theta')/p(\theta_t)$.
3. Move to $\theta'$ with the probability
$$ \alpha = \min\!\left(1, \frac{p(\theta')}{p(\theta_t)}\right) , $$ {#eq:mcm-accept}
and otherwise stay. The next point $\theta_{t+1}$ is $\theta'$ after a move and $\theta_t$ after a refusal.

A step uphill is always taken. A step downhill is taken now and then: a point where the posterior is half as large is accepted half the time. So the chain climbs toward the peak, but it does not stay at the top. It wanders over the region where the posterior is large, and it goes down into the tails as often as their probability asks.

The ratio in @eq:mcm-accept holds the posterior twice, so the evidence cancels. That cancellation is what makes MCMC useful. The evidence is the integral over all the parameters, which is the sum that the grid of @sec:bay-grid could not afford. The chain needs only the likelihood times the prior, at one point at a time.

The function `Metropolis` writes the three parts out, and it works with logarithms, as the grid did. The test of step 3 compares $\ln u$, for a uniform $u$, with $\ln p(\theta') - \ln p(\theta_t)$:

```go file=examples/F6/mcmc/mcmc.go region=metropolis
// Metropolis runs n steps of the Metropolis algorithm on logPost from x0. Each step proposes
// y = x + step*N(0, 1) in every coordinate and accepts it with the probability min(1, p(y)/p(x)).
// It returns the chain, one point a step, and the number of proposals accepted.
func Metropolis(logPost LogPost, x0, step []float64, n int, rng *rand.Rand) ([][]float64, int) {
    x := append([]float64(nil), x0...)
    lp := logPost(x)
    chain := make([][]float64, n)
    acc := 0
    for t := range chain {
        y := make([]float64, len(x))
        for i := range y {
            y[i] = x[i] + step[i]*rng.NormFloat64()
        }
        ly := logPost(y)
        if math.Log(rng.Float64()) < ly-lp { // the evidence cancels in ly - lp
            x, lp = y, ly
            acc++
        }
        chain[t] = x // a refused step repeats the old point
    }
    return chain, acc
}
```

The comparison is step 3 in disguise. A uniform $u$ falls below $\alpha$ with the probability $\alpha$, and $\ln u < \ln \alpha$ is the same event. When $\theta'$ is uphill, $\ln \alpha$ is positive and the step is always taken.

## A posterior with a formula

Take the 12 counts of @sec:bay-theorem with a flat prior. The posterior of the mean is $p(\mu) \propto \mu^{12} e^{-\mu}$ for $\mu > 0$. This is the gamma density with the mean 13 and the standard deviation $\sqrt{13} = 3.61$. Its log is `LogPoisson(12, mu)` from the package of Chapter 2. The test wraps it so that it returns $-\infty$ for $\mu \le 0$, and the chain refuses every step below zero.

The test `TestPoisson` starts the chain at $\mu = 12$, with the step $s = 4$. The first proposal is 10.66, with the ratio $(10.66/12)^{12} e^{12 - 10.66} = 0.92$, and the chain moves. The second proposal is 8.00, with the ratio 0.46, and the chain moves again. The third proposal is refused, so the third point of the chain is 8.00 once more. After 100 000 steps the chain has accepted 66.7 percent of its proposals. Its numbers agree with the formula:

| Posterior of 12 counts | Chain | Exact |
|---|---|---|
| Mean | 12.93 | 13 |
| Standard deviation | 3.56 | 3.61 |
| Median | 12.64 | 12.67 |
| 16 percent quantile | 9.43 | 9.44 |
| 84 percent quantile | 16.37 | 16.56 |

The same chain stopped after 1000 steps gives the mean 12.32, and after 10 000 steps 12.89. The error falls slowly, because each point of a chain lies close to the one before. A chain of $n$ steps carries less information than $n$ independent draws, and Chapter 6 measures how much less.

::: figure fig:mcm-poisson {fig=f6-05-poisson width=1}
A Metropolis chain on the posterior of a Poisson mean from 12 counts, with a flat prior. The chain starts at $\mu = 12$ and takes steps of width 4. (a) The first 200 steps. Each flat run is a row of refused steps, 70 of the 200. (b) The histogram of 100 000 steps in bins of 0.5, scaled to a density, and the exact posterior $\mu^{12} e^{-\mu}/12!$. The chain gives the mean 12.93 and the standard deviation 3.56, and it accepts 66.7 percent of its proposals.
:::

The flat runs of panel (a) in @fig:mcm-poisson are refusals, and they belong in the sample. A point where the chain stays for five steps counts five times. Leave the repeats out, and the points where proposals are often refused lose weight. Let $a(\mu)$ be the chance that a step from $\mu$ is accepted. The distinct points then follow $p(\mu)\, a(\mu)$ instead of $p(\mu)$. For the 12 counts, $a$ is 0.58 at $\mu = 6$, 0.65 at 12 and 0.68 at 20. It is smallest at small $\mu$, where many steps land below zero. The distinct points have the mean 13.14 instead of 13 (@exr:mcm-repeat).

## Why the walk finds the posterior

A chain on a finite set of states makes the argument plain. Let $P_{ij}$ be the probability that the chain goes from state $i$ to state $j$ in one step. The matrix $P$ is the *kernel* of the chain, and each of its rows adds up to 1. Let the chain be in state $i$ with the probability $f_i$. One step later it is in state $j$ with the probability $\sum_i f_i P_{ij}$.

Suppose the kernel has the property
$$ \pi_i P_{ij} = \pi_j P_{ji} \quad \text{for all } i, j . $$ {#eq:mcm-balance}
This is *detailed balance*: in a chain distributed as $\pi$, the flow from $i$ to $j$ in one step equals the flow back. Sum both sides over $i$. The right side is $\pi_j$, since the row $j$ of $P$ adds up to 1, so
$$ \sum_i \pi_i P_{ij} = \pi_j . $$ {#eq:mcm-stationary}
A chain distributed as $\pi$ stays distributed as $\pi$, and the target is a *stationary distribution* of the kernel.

The Metropolis rule has detailed balance with the posterior as its target. Take two points with $p(\theta') < p(\theta)$ and a symmetric proposal $q$, so that $q(\theta' \mid \theta) = q(\theta \mid \theta')$. The flow from $\theta$ to $\theta'$ is $p(\theta)\, q(\theta' \mid \theta)\, p(\theta')/p(\theta) = p(\theta')\, q(\theta' \mid \theta)$. A step back is always accepted, so the flow back is $p(\theta')\, q(\theta \mid \theta')$. The two are equal, so the posterior is a stationary distribution of the chain.

The function `Kernel` builds the matrix of the algorithm on a finite space. It takes the target and a matrix of proposals, which need not be symmetric:

```go file=examples/F6/mcmc/mcmc.go region=kernel
// Kernel returns the transition matrix of the Metropolis-Hastings algorithm on a finite space,
// for the target pi and the proposal matrix q: a move from i to j != i has the probability
// q[i][j] min(1, pi[j] q[j][i] / (pi[i] q[i][j])), and the chain stays at i with the rest.
func Kernel(pi []float64, q [][]float64) [][]float64 {
    n := len(pi)
    p := make([][]float64, n)
    for i := range p {
        p[i] = make([]float64, n)
        stay := 1.0
        for j := range p[i] {
            if j != i && q[i][j] > 0 {
                p[i][j] = q[i][j] * math.Min(1, pi[j]*q[j][i]/(pi[i]*q[i][j]))
                stay -= p[i][j]
            }
        }
        p[i][i] = stay
    }
    return p
}
```

Take three states with the target $\pi = (0.5, 0.3, 0.2)$. From each state the proposal picks one of the other two with probability $\tfrac12$. A move from state 1 to state 2 is proposed half the time. It is accepted with the probability $\min(1, 0.3/0.5) = 0.6$, so $P_{12} = 0.3$. The test `TestKernel` gets the whole kernel:
$$ P = \begin{pmatrix} 0.5 & 0.3 & 0.2 \\ 0.5 & 1/6 & 1/3 \\ 0.5 & 0.5 & 0 \end{pmatrix} . $$
The flows of panel (a) of @fig:mcm-balance are equal in pairs. For states 1 and 2 they are $\pi_1 P_{12} = 0.5 \times 0.3 = 0.15$ and $\pi_2 P_{21} = 0.3 \times 0.5 = 0.15$. Panel (b) starts the chain in state 3. After one step it is in state 1 or 2 with the probability $\tfrac12$ each. After two steps the probabilities are $(0.5, 0.233, 0.267)$. After ten they agree with the target to within $10^{-4}$.

::: figure fig:mcm-balance {fig=f6-05-balance width=1}
Detailed balance on three states. The target is $\pi = (0.5, 0.3, 0.2)$, and from each state the proposal picks one of the other two with probability $\tfrac12$. (a) The states with their target probabilities. Each arrow carries the flow $\pi_i P_{ij}$ of one step of the kernel: 0.15 each way between 1 and 2, and 0.1 each way between 1 and 3 and between 2 and 3. (b) A chain that starts in state 3. The probability of each state after $n$ steps reaches the target (dashed lines) to within $10^{-4}$ in 10 steps.
:::

Stationarity by itself does not bring a chain to the target from any start. The chain must also be able to reach every state from every other, and it must not cycle with a fixed period. A chain with these two properties tends to its stationary distribution from any start, and its averages tend to the averages of the target. A Gaussian step can reach any point, and a refused step breaks any cycle, so the Metropolis chain has both properties on a smooth posterior.

## Steps that are not symmetric

Some proposals are not symmetric. A mean $\mu$ must stay positive, and a natural step multiplies it by a random factor: $\mu' = \mu\, e^{s z}$. A step from 10 to 20 is then as likely as a step from 10 to 5. The steps upward are longer than the steps downward, and Hastings showed in 1970 how to correct for that [@hastings1970]. The acceptance becomes
$$ \alpha = \min\!\left(1, \frac{p(\theta')\, q(\theta_t \mid \theta')}{p(\theta_t)\, q(\theta' \mid \theta_t)}\right) . $$ {#eq:mcm-hastings}
The same argument as before gives detailed balance. The algorithm with this ratio is the **Metropolis-Hastings algorithm**. For a symmetric proposal the two values of $q$ cancel, and @eq:mcm-accept comes back.

For the factor $e^{sz}$, $\ln \mu'$ is Gaussian about $\ln \mu$. The change of variable of @sec:prb-transform gives the density of $\mu'$ as that Gaussian divided by $\mu'$. The ratio of the two proposals is then $\mu'/\mu$, and `MetropolisLog` adds its logarithm:

```go file=examples/F6/mcmc/mcmc.go region=hastings
// MetropolisLog samples a positive parameter with the proposal y = mu*exp(s*N(0, 1)). This
// proposal is not symmetric: the ratio q(mu | y)/q(y | mu) is y/mu, and the Hastings ratio
// multiplies p(y)/p(mu) by it. With hastings false the chain leaves the factor out.
func MetropolisLog(logPost func(float64) float64, mu0, s float64, n int, hastings bool,
    rng *rand.Rand) ([]float64, int) {
    mu, lp := mu0, logPost(mu0)
    chain := make([]float64, n)
    acc := 0
    for t := range chain {
        y := mu * math.Exp(s*rng.NormFloat64())
        ly := logPost(y)
        r := ly - lp
        if hastings {
            r += math.Log(y / mu)
        }
        if math.Log(rng.Float64()) < r {
            mu, lp = y, ly
            acc++
        }
        chain[t] = mu
    }
    return chain, acc
}
```

The test `TestHastings` runs both versions on the 12 counts, with $s = 0.5$, for 100 000 steps from $\mu = 12$. With the factor the mean is 13.005, and without it the mean is 12.031: the chain samples the wrong posterior. @fig:mcm-hastings shows which one. Leaving out $\mu'/\mu$ multiplies the target by $1/\mu$, and $\mu^{11} e^{-\mu}$ has the mean 12. That is the posterior of the prior flat in $\ln \mu$ (@sec:bay-priors). A missing factor of Hastings changes the prior without a warning.

::: figure fig:mcm-hastings {fig=f6-05-hastings width=0.8}
The factor of Hastings for a proposal that is not symmetric. The posterior of a Poisson mean from 12 counts, with a flat prior, is sampled with the proposal $\mu' = \mu\, e^{0.5 z}$, for 100 000 steps from $\mu = 12$. With the factor $\mu'/\mu$ (accent) the histogram follows $\mu^{12} e^{-\mu}/12!$, of mean 13. Without it (black) the chain follows $\mu^{11} e^{-\mu}/11!$, of mean 12, the posterior of the prior flat in $\ln \mu$. The two curves are the exact densities.
:::

## The supernovae

Now take the posterior of Chapter 4, with flat priors. Its parameters are the offset $\Delta$ and the deceleration $q_0$ of the 955 supernovae of DES-SN5YR below $z = 0.5$. `SNPost` wraps the likelihood of @sec:bay-grid as a function of a point. Each step of the chain sums over the 955 supernovae once.

The test `TestSN` starts the chain at the mean of the grid, $(0.0317, -0.449)$. The step in each parameter is $2.38/\sqrt{2}$ times its standard deviation on the grid, 0.0138 for $\Delta$ and 0.0454 for $q_0$. @sec:mcm-tuning explains the factor. The chain takes 100 000 steps and accepts 21.4 percent of them. Its numbers agree with the grid:

| Posterior of $\Delta$ and $q_0$ | Chain | Grid |
|---|---|---|
| $\Delta$ | $0.0317 \pm 0.0082$ | $0.0317 \pm 0.0082$ |
| $q_0$ | $-0.449 \pm 0.027$ | $-0.449 \pm 0.027$ |
| Correlation | 0.837 | 0.835 |

::: figure fig:mcm-path {fig=f6-05-path width=1}
A Metropolis chain on the posterior of $\Delta$ and $q_0$ from the 955 supernovae below $z = 0.5$. The two curves enclose 68 and 95 percent of the posterior on the grid of Chapter 4. (a) The first 40 steps from the mean $(0.0317, -0.449)$, with the step $2.38/\sqrt{2}$ times the standard deviation of each parameter. Each dot is a new point of the chain. A refused step adds no dot, and 33 of the 40 proposals were refused. (b) Every twentieth point of 100 000 steps. The 5000 dots fill the curves of the grid.
:::

Panel (a) of @fig:mcm-path shows the walk. In 40 steps the chain moves only 7 times, and each move goes a fraction of the width of the posterior. Panel (b) shows every twentieth point. The cloud has the tilt of the grid. The chain knows nothing of the correlation, yet it finds it.

In two dimensions the grid was cheaper: 15 360 evaluations against 100 000. The chain wins as the number of parameters grows: for the twenty offsets of @fig:mcm-opening the same 100 000 steps were enough. For a Gaussian target with independent parameters, the number of steps needed grows roughly in proportion to their number $d$ [@roberts1997]. The grid grows as $100^d$. The step size makes that work, and it is the subject of the next section.

::: check chk:mcm-metropolis-hastings
1. A chain stands at a point where $\ln p = -3.2$ and proposes a point where $\ln p = -4.0$. With what probability does it move?
2. Why does the Metropolis algorithm never need the evidence of Bayes' theorem?
3. In the example of three states, what is $P_{23}$, the probability of a move from state 2 to state 3?
:::
