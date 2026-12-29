---
title: Hamiltonian Monte Carlo
---

A random walk pays for every dimension. In @sec:mcm-tuning the best Metropolis step on a Gaussian target shrank like $2.38/\sqrt{d}$, so the chain needs about $d$ steps to cross the posterior once. The ensemble does no better in many dimensions. This section uses one more piece of information, the gradient of the posterior. With it the chain moves like a particle that rolls over the posterior, and each move can cross the whole of it.

## A particle on the posterior

Give each parameter $\theta_i$ a momentum $\phi_i$, and define an energy:
$$ H(\theta, \phi) = U(\theta) + \tfrac12 \sum_i \phi_i^2 , \qquad U(\theta) = -\ln p(\theta) . $$ {#eq:mcm-energy}
The potential energy $U$ is low where the posterior is high. The density $e^{-H}$ is the product $p(\theta)\, e^{-|\phi|^2/2}$, and under it $\theta$ follows the posterior and each $\phi_i$ is an independent standard normal variable. A sample of $(\theta, \phi)$ from $e^{-H}$ gives a sample of the posterior once the momenta are dropped.

Now let the point move by the equations of Hamilton, $\dot\theta_i = \phi_i$ and $\dot\phi_i = \partial \ln p / \partial \theta_i$. The motion keeps $H$, so it runs along a contour of $e^{-H}$. It also keeps the volume of phase space, by the theorem of Liouville (@sec:ham-phase-space). So a density that depends only on $H$ is unchanged by the motion. The particle trades potential energy for kinetic energy. It can travel far from its start and still land where $e^{-H}$ is as large as before.

**Hamiltonian Monte Carlo** builds a chain from this motion [@duane1987; @neal2011]. Each step does three things:

1. Draw a fresh momentum, each $\phi_i$ from $N(0, 1)$.
2. Follow the motion for $L$ leapfrog steps of length $\epsilon$, from $(\theta, \phi)$ to $(\theta', \phi')$.
3. Accept $\theta'$ with the probability
$$ \alpha = \min\!\left(1, e^{-\Delta H}\right) , \qquad \Delta H = H(\theta', \phi') - H(\theta, \phi) . $$ {#eq:mcm-hmc-accept}

The leapfrog is that of F5 Chapter 7 (@eq:ham-leapfrog), with the gradient of $\ln p$ as the force. Its step $\epsilon$ is the $h$ of F5:
$$ \phi \leftarrow \phi + \tfrac{\epsilon}{2} \nabla \ln p(\theta) , \qquad \theta \leftarrow \theta + \epsilon\, \phi , \qquad \phi \leftarrow \phi + \tfrac{\epsilon}{2} \nabla \ln p(\theta) . $$ {#eq:mcm-leapfrog}

The exact motion would give $\Delta H = 0$, and every step would be accepted. The leapfrog has a small error in the energy, and the accept step corrects for it. The correction is exact, since the leapfrog keeps two properties of the true motion. It keeps the volume of phase space, since each of its three parts is a shear. It is also reversible: from $(\theta', -\phi')$ the same $L$ steps lead back to $(\theta, -\phi)$ (@sec:ham-reversal). A proposal with both properties is a symmetric proposal on the pairs $(\theta, \phi)$. The ratio of @sec:mcm-metropolis-hastings is then the ratio of the densities, $e^{-H(\theta', \phi')}/e^{-H(\theta, \phi)} = e^{-\Delta H}$. A run of molecular dynamics keeps the error of its time step, while Hamiltonian Monte Carlo removes it at the price of a few refusals.

The function `HMC` follows the three steps. It measures the coordinate $i$ in units of `scale[i]`, an estimate of its standard deviation, so that one step size suits all of them:

```go file=examples/F6/mcmc/hmc.go region=hmc
// HMC runs n steps of Hamiltonian Monte Carlo on logPost, whose gradient is grad. The coordinate i is
// measured in units of scale[i]. Each step draws a momentum from N(0, 1) for each coordinate and follows
// the motion with the energy H = -ln p(x) + |p|^2/2 by l leapfrog steps of the length eps. It accepts the
// end of the trajectory with the probability min(1, exp(-dH)), where dH is the error of the energy. It
// returns the chain, the number of trajectories accepted and the error dH of each.
func HMC(logPost LogPost, grad Grad, x0, scale []float64, eps float64, l, n int,
    rng *rand.Rand) ([][]float64, int, []float64) {
    d := len(x0)
    x := append([]float64(nil), x0...)
    lp, g := logPost(x), grad(x)
    chain, dH, acc := make([][]float64, n), make([]float64, n), 0
    for t := range chain {
        p := make([]float64, d)
        h0 := -lp
        for i := range p {
            p[i] = rng.NormFloat64()
            h0 += p[i] * p[i] / 2
        }
        y, gy := append([]float64(nil), x...), g
        for s := 0; s < l; s++ { // the leapfrog: a half kick, a drift, a half kick
            for i := range p {
                p[i] += eps / 2 * scale[i] * gy[i]
                y[i] += eps * scale[i] * p[i]
            }
            gy = grad(y)
            for i := range p {
                p[i] += eps / 2 * scale[i] * gy[i]
            }
        }
        ly := logPost(y)
        h1 := -ly
        for i := range p {
            h1 += p[i] * p[i] / 2
        }
        dH[t] = h1 - h0
        if math.Log(rng.Float64()) < -dH[t] { // a trajectory with dH <= 0 is always accepted
            x, lp, g = y, ly, gy
            acc++
        }
        chain[t] = x
    }
    return chain, acc, dH
}
```

Each leapfrog step needs one gradient, so a trajectory of $L$ steps costs $L$ gradients and gives one point of the chain. For the posteriors of this chapter a gradient costs about as much as one evaluation of the posterior. The cost of a sampler is then its count of evaluations or gradients. For a large model a program differentiates the code of the posterior automatically, at a few times the cost of one evaluation.

## The step and the cliff

Take the Gaussian target of @fig:mcm-chain, with the standard deviations 1 and the correlation 0.9. Along its narrow axis the standard deviation is $\sigma_\text{min} = \sqrt{1 - 0.9} = 0.316$. Along that axis $U$ is the energy of an oscillator with the angular frequency $\omega = 1/\sigma_\text{min}$. F5 found the leapfrog stable for $h < 2/\omega$, which here means
$$ \epsilon < 2\,\sigma_\text{min} = 0.632 . $$ {#eq:mcm-hmc-limit}

`TestHMCEdge` runs 20 000 trajectories for each step $\epsilon$, with $L$ chosen so that $L\epsilon$ is close to 3:

| $\epsilon$ | $L$ | Accepted | Mean $\lvert \Delta H \rvert$ |
|---|---|---|---|
| 0.1 | 30 | 99.9 percent | 0.0019 |
| 0.4 | 8 | 84.1 percent | 0.354 |
| 0.55 | 5 | 61.1 percent | 1.25 |
| 0.62 | 5 | 26.8 percent | 10.1 |
| 0.65 | 5 | 5.4 percent | 270 |
| 0.7 | 4 | 2.6 percent | 1317 |

Below the limit the error stays bounded, in the band of @eq:ham-band. That band widens as $\omega\epsilon$ approaches 2, and the error grows fast near 0.6. Past the limit the motion along the narrow axis grows at each step, and the energy error runs into the hundreds. The chain stops, at the cliff that panel (b) of @fig:mcm-hamilton draws. One point breaks the pattern: at $\epsilon = 0.6$ with $L = 5$, 93 percent of the trajectories are accepted. Each step turns the phase of the narrow oscillation by $\arccos(1 - \omega^2\epsilon^2/2) = 2.498$, so five steps turn it by 12.49, close to $4\pi$. The trajectory ends near the phase where it started, and the energy error nearly cancels. With $L = 4$ or 6 at the same step the turns are 9.99 and 14.99, far from a multiple of $2\pi$, and only 58 and 52 percent of the trajectories are accepted. The 93 percent is luck of the numbers, on a target with a single narrow frequency. It is no reason to choose a step close to the limit.

::: figure fig:mcm-hamilton {fig=f6-05-hamilton width=1}
Hamiltonian Monte Carlo on a Gaussian target with the standard deviations 1 and the correlation 0.9. (a) Four trajectories of 15 leapfrog steps of 0.2, each from the end of the one before, from $(-1.5, -1.2)$. The curves are the contours at 1, 2 and 3 standard deviations. Each trajectory crosses a large part of the target. (b) The fraction of trajectories accepted (dots) and the mean of $\lvert \Delta H \rvert$ (open circles, on the logarithmic axis at the right). Both are drawn against the step $\epsilon$, with $L\epsilon$ close to 3. The dashed line is the limit of stability, $\epsilon = 0.632$. The high dot at $\epsilon = 0.6$ comes from five steps that turn the narrow oscillation by nearly $4\pi$.
:::

With $\epsilon = 0.3$ and $L = 10$, `TestHMC` accepts 96.5 percent of the trajectories. It finds the standard deviation 1 of $x_0$ and the correlation 0.9 to within 0.01 and 0.005. Panel (a) of @fig:mcm-hamilton shows why the chain moves fast: a trajectory runs along the length of the target and turns back at its ends. The mean squared jump of $x_0$ is 0.282 for each gradient, against 0.174 for each evaluation of a Metropolis chain with the step of @sec:mcm-tuning. In two dimensions that is a modest gain, but it grows with $d$.

## Many dimensions

`TestDims` gives each sampler 200 000 evaluations or gradients on a standard normal target in 10 and in 100 dimensions. The Metropolis chain takes the step $2.38/\sqrt{d}$, the ensemble has $\max(2d, 32)$ walkers, and the Hamiltonian chain takes $L = 10$ steps of $\epsilon = 0.3$. The table gives the mean squared jump of $x_0$ for each evaluation or gradient:

| Sampler | $d = 10$ | $d = 100$ |
|---|---|---|
| Metropolis | 0.122 | 0.0133 |
| Ensemble | 0.058 | 0.0025 |
| Hamiltonian, $L = 10$ | 0.329 | 0.379 |
| Hamiltonian, $L = 20$ | 0.0031 | 0.0032 |

From 10 to 100 dimensions the Metropolis chain slows by a factor of 9, near the factor 10 of $d$, and the ensemble by 23. The Hamiltonian chain does not slow at all, and it still accepts 98.8 percent of its trajectories. Neal gives the trend for large $d$ [@neal2011]: the step must shrink like $d^{-1/4}$ to keep the acceptance fixed. The number of gradients for each independent point then grows like $d^{1/4}$, and the number of Metropolis evaluations like $d$. Each evaluation itself costs about $d$ operations, which gives the computing times of Neal, $d^{5/4}$ and $d^2$. In 100 dimensions the mean squared jump of the Hamiltonian chain per gradient is 28.5 times that of the Metropolis chain per evaluation.

The last row is a warning: with $L = 20$ the trajectory lasts $L\epsilon = 6$, and the motion on a standard normal target has the period $2\pi = 6.28$. The particle comes back almost to its start, and the jump falls by a factor of 100. On a real posterior the periods differ from one direction to another, and a fixed length can match one of them. One cure is to draw $\epsilon$ or $L$ at random for each trajectory. Another, which programs such as Stan use, stops each trajectory when it starts to turn back.

## The valley again

The valley of $q_0$ and $j_0$ of @sec:mcm-ensemble is a hard test in three dimensions. `JerkGrad` gives the gradient of its posterior from the derivatives of `MuJ`, and `TestJerkGrad` checks it against central differences to $10^{-4}$. `TestHMCValley` sets the scale of each coordinate to its standard deviation and runs trajectories of 20 steps of 0.15. It spends 64 000 gradients, as many evaluations as each chain of @sec:mcm-ensemble:

| Sampler | Accepted | Jump of $j_0$ per evaluation or gradient |
|---|---|---|
| Best Metropolis chain | 4.8 percent | 0.0205 |
| Ensemble of 32 walkers | 63.8 percent | 0.0675 |
| Hamiltonian, $\epsilon = 0.15$, $L = 20$ | 86.4 percent | 0.0597 |

The scales lie along the axes and know nothing of the correlation $-0.960$. The trajectories find the valley anyway, because the force points into it from either side. In three dimensions the ensemble and the Hamiltonian chain tie, and the ensemble needs no gradient, but as $d$ grows the Hamiltonian chain pulls ahead.

## Where it fails

Hamiltonian Monte Carlo needs a gradient, and a posterior with a jump in it, or with a parameter that takes whole values, has none. It also needs one step size for the whole posterior. Suppose the curvature changes by a large factor from one region to another. A step that suits the wide region then breaks the limit of @eq:mcm-hmc-limit in the narrow one. The energy error then explodes, and programs such as Stan report the trajectory as a divergence. Last, it crosses a ridge between two peaks only if the ridge is low. The particle can climb no higher above its start than the kinetic energy it was given, about $d/2$ on average. A ridge many units of $U$ high stops it as it stops a Metropolis chain.

::: check chk:mcm-hamiltonian
1. A posterior is Gaussian with the standard deviations 2 and 0.1 along its axes, and every scale is 1. What is the largest stable step $\epsilon$?
2. A trajectory ends with $\Delta H = 0.5$. With what probability is it accepted? And with $\Delta H = -0.5$?
3. Why must the momentum be drawn afresh at each step of the chain?
:::
