---
title: Ensemble samplers
---

A Metropolis step has a size and a direction, and both must suit the posterior. When the posterior is a long, thin valley along a diagonal, no step along the axes suits it. This section builds such a valley from the supernovae, and walks it with a sampler that needs no step size.

## A valley in the supernovae

Chapter 4 fixed the jerk at $j_0 = 1$, the value of the standard model of cosmology. The jerk is the next term in the expansion of the distance with redshift, after the deceleration (@sec:bay-grid). Let it go free. `MuJ` computes the modulus with the luminosity distance expanded to $z^3$, and `Jerk` is the posterior of $\Delta$, $q_0$ and $j_0$ with flat priors:

```go file=examples/F6/mcmc/mcmc.go region=valley
// MuJ returns the distance modulus at z for H0 = 70 km/s/Mpc, with the deceleration q0 and
// the jerk j0, from the expansion of the luminosity distance to z^3.
func MuJ(z, q0, j0 float64) float64 {
    dl := posterior.C * z / 70 * (1 + (1-q0)*z/2 - (1-q0-3*q0*q0+j0)*z*z/6)
    return 5*math.Log10(dl) + 25
}

// Jerk is the posterior of the offset delta, the deceleration q0 and the jerk j0, with flat
// priors: x = (delta, q0, j0). Below z = 0.5 the data fix q0 and j0 badly apart, and the
// posterior is a long and thin valley along a line in the plane of q0 and j0.
func Jerk(sn []posterior.SN) LogPost {
    return func(x []float64) float64 {
        s := 0.0
        for _, p := range sn {
            r := (p.Mu - MuJ(p.Z, x[1], x[2]) - x[0]) / p.U
            s += r * r
        }
        return -s / 2
    }
}
```

Below $z = 0.5$ the term in $z^3$ is small, and its coefficient holds both $q_0$ and $j_0$. A larger $j_0$ can be offset by a smaller $q_0$, so the data fix a combination of the two far better than either. The result is the valley of panel (a) of @fig:mcm-valley. The correlation of $q_0$ and $j_0$ is $-0.960$. In units of the two standard deviations, the valley is $\sqrt{1.96/0.04} = 7$ times longer than it is wide.

Run the Metropolis algorithm on it with steps along the axes. A step long enough to travel along the valley mostly lands outside it and is refused. A step short enough to stay inside crawls. The test `TestJerk` tries five step sizes, each a multiple of $2.38/\sqrt{3}$ times the standard deviation of each parameter. Each chain takes 64 000 steps from the mean of the posterior:

| Multiple of the step | Accepted | Mean squared jump of $j_0$ |
|---|---|---|
| 0.05 | 79.2 percent | 0.0021 |
| 0.1 | 61.5 percent | 0.0058 |
| 0.2 | 39.0 percent | 0.0127 |
| 0.4 | 19.0 percent | 0.0199 |
| 1 | 4.8 percent | 0.0205 |

The jump stops growing near 0.02. The full step of @sec:mcm-tuning, which suits a round target, here accepts fewer than one step in twenty. The posterior has the standard deviation 0.78 in $j_0$, a variance of 0.61. Even the best of these chains needs about 30 steps to move its own width in the mean square.

## The stretch move

Goodman and Weare proposed in 2010 to move many walkers at once, and to let the walkers set the steps [@goodman2010]. Take an ensemble of $K$ walkers, each a point in the space of the $d$ parameters. To move the walker $x_k$, pick another walker $x_j$ at random and propose a point on the line through both:
$$ y = x_j + z\,(x_k - x_j) . $$ {#eq:mcm-stretch}
The factor $z$ is random, with the density
$$ g(z) \propto \frac{1}{\sqrt{z}} \quad \text{for } \frac{1}{a} \le z \le a , $$ {#eq:mcm-g}
and zero outside. The constant $a$ is usually 2. For $z > 1$ the walker moves away from $x_j$, and for $z < 1$ it moves toward it. The move is accepted with the probability
$$ \alpha = \min\!\left(1, z^{d-1} \frac{p(y)}{p(x_k)}\right) . $$ {#eq:mcm-stretch-accept}

::: figure fig:mcm-stretch {fig=f6-05-stretch width=1}
The stretch move of Goodman and Weare. (a) An ensemble of walkers (dots) in a long, tilted valley. To move the walker $x_k$, pick another walker $x_j$ and propose a point on the line through both, $y = x_j + z\,(x_k - x_j)$. With $a = 2$ the factor $z$ lies between $\tfrac12$ and 2, the thick part of the line. (b) The density $g(z) \propto 1/\sqrt{z}$ on $[1/a, a]$, here for $a = 2$. It has the property $g(1/z) = z\, g(z)$.
:::

The factor $z^{d-1}$ is the Hastings factor of this move. A step with factor $z$ stretches the volume around $x_k$ by $z^d$. Along the line, which is one of the $d$ directions, $g$ itself makes up one power of $z$, through $g(1/z) = z\,g(z)$. The other $d - 1$ powers remain, and @eq:mcm-stretch-accept puts them back (@exr:mcm-zfactor).

Draw $z$ by the inverse of its distribution function. The integral of $g$ is proportional to $\sqrt{z}$, so $\sqrt{z}$ is uniform between $1/\sqrt{a}$ and $\sqrt{a}$. With $u = 1 + (a - 1)U$ for a uniform $U$, that is $z = u^2/a$. The function `Stretch` does one sweep after another, and in each sweep it moves every walker once:

```go file=examples/F6/mcmc/mcmc.go region=stretch
// Stretch moves an ensemble of walkers by the stretch move of Goodman and Weare. Each walker k
// in turn picks another walker j at random and proposes y = x_j + z (x_k - x_j), where z has the
// density proportional to 1/sqrt(z) on [1/a, a]. In d dimensions the move is accepted with the
// probability min(1, z^(d-1) p(y)/p(x_k)). It returns the walkers after each sweep and the moves
// accepted.
func Stretch(logPost LogPost, walkers [][]float64, sweeps int, a float64,
    rng *rand.Rand) ([][][]float64, int) {
    nw, d := len(walkers), len(walkers[0])
    x, lp := make([][]float64, nw), make([]float64, nw)
    for k := range x {
        x[k] = append([]float64(nil), walkers[k]...)
        lp[k] = logPost(x[k])
    }
    out, acc := make([][][]float64, sweeps), 0
    for s := range out {
        for k := range x {
            j := rng.IntN(nw - 1) // any walker but k
            if j >= k {
                j++
            }
            u := 1 + (a-1)*rng.Float64()
            z := u * u / a // z from g(z), by the inverse of its distribution
            y := make([]float64, d)
            for i := range y {
                y[i] = x[j][i] + z*(x[k][i]-x[j][i])
            }
            ly := logPost(y)
            if math.Log(rng.Float64()) < float64(d-1)*math.Log(z)+ly-lp[k] {
                x[k], lp[k] = y, ly
                acc++
            }
        }
        out[s] = append([][]float64(nil), x...)
    }
    return out, acc
}
```

A sampler that moves a whole ensemble by such steps is an **ensemble sampler**, and it has no step size to tune. The walkers spread out over the posterior, and the line through two of them follows the shape of the ensemble. In a valley the lines lie mostly along the valley, and the steps are long along it and short across it. Goodman and Weare call this property *affine invariance*. Stretch or tilt the coordinates by any linear map, and the move does the same thing in the new coordinates. The valley of $q_0$ and $j_0$ looks to the ensemble like a round posterior.

## The valley, walked

The test `TestJerk` starts 32 walkers in a small cloud near $(\Delta, q_0, j_0) = (0.03, -0.45, 1)$, the values of Chapter 4. It runs 2000 sweeps, 64 000 evaluations of the posterior, as many as each Metropolis chain above. The first 250 sweeps are the burn-in. The walkers accept 63.8 percent of their moves, and the posterior is:

| Parameter | Mean | Standard deviation |
|---|---|---|
| $\Delta$ | 0.0507 | 0.0114 |
| $q_0$ | $-0.149$ | 0.129 |
| $j_0$ | $-1.08$ | 0.78 |

The offset has moved from 0.0317 to 0.0507, since it is correlated with $q_0$, and $q_0$ is now free to move along the valley. The expansion to $z^3$ is rough at $z = 0.5$, so these numbers describe the model of the expansion and not the universe. The lab of @sec:mcm-supernova-lab fits the full model of the standard cosmology instead.

::: figure fig:mcm-valley {fig=f6-05-valley width=1}
A long valley: the ensemble against the Metropolis algorithm. The posterior of $\Delta$, $q_0$ and $j_0$ from the 955 supernovae below $z = 0.5$, with flat priors, in which $q_0$ and $j_0$ have the correlation $-0.960$. (a) The grey dots are 5600 points of the ensemble of 32 walkers, in the plane of $q_0$ and $j_0$. The accent line is the first 2000 steps of a Metropolis chain from the mean, with steps along the axes of 0.4 times $2.38/\sqrt{3}$ of each standard deviation. (b) The mean squared jump of $j_0$ for each evaluation of the posterior. The dots are the Metropolis chains with five step sizes, with the acceptance rate beside each. The dashed line is the ensemble, 0.0675.
:::

The speed is the mean squared jump for each evaluation of the posterior. One sweep costs 32 evaluations and moves each of the 32 walkers once. The jump of one walker from one sweep to the next is then the jump per evaluation of the whole ensemble. For $j_0$ it is 0.0675, against 0.0205 for the best Metropolis chain: 3.3 times as large. A walker needs about $0.78^2/0.0675 = 9$ sweeps, or 288 evaluations, to move by the width of $j_0$. In those 288 evaluations all 32 walkers move that far, so the cost is 9 evaluations for each walker. Panel (a) of @fig:mcm-valley shows why. In 2000 steps the Metropolis chain zigzags along a part of the valley.

The ensemble passes the same tests as the Metropolis chain. On the Gaussian target of @fig:mcm-chain, with the correlation 0.9, `TestStretch` runs 4000 sweeps of 32 walkers and discards the first 400. It finds the means 0, the standard deviations 1 and the correlation 0.9, to within the tolerances of the test, 0.06, 0.05 and 0.01. The simulation `mcmc` adds the Monte Carlo errors, from 50 batches of the chain. The ensemble gives the correlation $0.914 \pm 0.016$, and a Metropolis chain of 200 000 steps gives $0.901 \pm 0.009$. On the posterior of Chapter 4 the ensemble finds the means and the correlation of the grid. It agrees to within 0.0005 in $\Delta$, 0.002 in $q_0$ and 0.01 in the correlation.

## Where the ensemble fails

The stretch move has its limits. Its proposals lie on lines through pairs of walkers, so the walkers must span the space. If they all start on one line, or in one plane of a space of three dimensions, they stay there for good. Start them in a small cloud with some spread in every direction, and use more walkers than twice the number of parameters. The 32 walkers of `TestJerk` cover 3 parameters with room to spare.

The walkers also depend on one another. Suppose half of them sit in each peak of a posterior with two peaks. The lines between the peaks cross a region of low posterior, and the moves along them are refused. The ensemble then samples each peak, but with the wrong weights. In many dimensions, a line through two walkers rarely points where the posterior is large, and the acceptance falls. The stretch move suits posteriors of a few to a few dozen parameters with one peak, which covers many fits in physics. Affine invariance undoes a stretch or a tilt but not a bend, so a curved valley, shaped like a banana, still slows the ensemble.

Foreman-Mackey and colleagues wrote the Python package `emcee` around the stretch move [@foremanmackey2013]. It made the method a standard tool of astronomy, and many fits of supernovae and of exoplanets run on it. The 30 lines of `Stretch` hold the same algorithm.

::: check chk:mcm-ensemble
1. The walker $x_k = (1, 1)$ is moved with the help of $x_j = (0, 0)$ and the factor $z = 2$. What point is proposed, and what values can $z$ take for $a = 2$?
2. In three dimensions a stretch move with $z = 2$ proposes a point where the posterior is 0.3 times as large. With what probability is it accepted?
3. Why must the walkers not all start on one line?
:::
