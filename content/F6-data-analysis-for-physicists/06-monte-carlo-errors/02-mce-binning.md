---
title: Binning
---

The integrated time needs the autocorrelation function and a window to cut its sum. A simpler method gives the same error from the chain itself, with neither. Cut the chain into blocks, take the mean of each block, and treat the block means as the data. This **binning analysis**, also called the method of blocks or of batch means, is the method most programs use. This section shows why it works and how to read it.

## Blocks of growing length

Cut the chain of $N$ steps into $N/b$ blocks of $b$ steps each, and let $m_j$ be the mean of block $j$. The mean of the block means is the mean of the chain. Their spread gives an error of that mean, as if they were independent:
$$ \epsilon(b) = \frac{s_m}{\sqrt{N/b}} , $$ {#eq:mce-blocks}
where $s_m$ is the standard deviation of the $N/b$ block means. For $b = 1$ the blocks are the points, and $\epsilon(1)$ is the naive $\sigma/\sqrt{N}$. The function `Blocks` computes $\epsilon(b)$, and it drops the steps left over at the end:

```go file=examples/F6/mcerr/mcerr.go region=blocks
// Blocks returns the error of the mean of x from blocks of b steps: the standard deviation of the means of the
// n/b blocks over the square root of n/b. Steps left over at the end are dropped. For b = 1 it is the error of
// independent draws, SD(x)/sqrt(n).
func Blocks(x []float64, b int) float64 {
    nb := len(x) / b
    means := make([]float64, nb)
    for j := range means {
        means[j] = Mean(x[j*b : (j+1)*b])
    }
    return SD(means) / math.Sqrt(float64(nb))
}
```

Short blocks give too small an error, because neighbouring block means are as correlated as the points. Long blocks fix this. A block of $b \gg \tau_\mathrm{int}$ steps has a mean with the variance $2\tau_\mathrm{int}\sigma^2/b$, by @eq:mce-tauint. Two such block means share only the few steps near their common edge, and they are nearly independent. The spread of the block means then gives $\epsilon(b) = \sigma\sqrt{2\tau_\mathrm{int}/N}$, the true error, whatever $b$ is. So $\epsilon(b)$ climbs as $b$ grows, and it stops at a plateau. The height of the plateau is the error of the mean.

For the AR(1) chain the climb is known exactly. Put @eq:mce-var-mean to work on one block of $b$ steps, with $\rho(k) = \phi^k$. The sum is a geometric series again, and $b$ times the variance of a block mean is
$$ F(b) = 1 + 2 \sum_{k=1}^{b-1} \left(1 - \frac{k}{b}\right) \phi^k = 2\tau_\mathrm{int} - \frac{2\phi\,(1 - \phi^b)}{b\,(1 - \phi)^2} . $$ {#eq:mce-block-ar1}
The error from blocks of $b$ steps is $\sigma\sqrt{F(b)/N}$, which runs from $\sigma/\sqrt{N}$ at $b = 1$ to $\sigma\sqrt{2\tau_\mathrm{int}/N}$ for large $b$. For $\phi = 0.9$, $F$ is 1 at $b = 1$, 7.28 at $b = 10$, 17.2 at $b = 100$, and 18.82 at $b = 1000$, against $2\tau_\mathrm{int} = 19$. The approach is slow. For large $b$, $F(b)/2\tau_\mathrm{int}$ is close to $1 - 9.47/b$, so the error from blocks of 100 steps is still 5 percent short of the plateau.

## The plateau of the error

Panel (a) of @fig:mce-plateau shows $\epsilon(b)$ for the AR(1) chain of $2^{20}$ steps of @sec:mce-autocorrelation, with $b = 1, 2, 4, \dots, 65\,536$. The test `TestAR1Chain` checks the values:

| Block length $b$ | 1 | 16 | 64 | 256 | 512 | 1024 | 4096 | 16 384 |
|---|---|---|---|---|---|---|---|---|
| Blocks $N/b$ | 1 048 576 | 65 536 | 16 384 | 4096 | 2048 | 1024 | 256 | 64 |
| $\epsilon(b)$ | 0.00097 | 0.00305 | 0.00391 | 0.00414 | 0.00417 | 0.00416 | 0.00438 | 0.00371 |
| $\sqrt{F(b)/N}$, $\sigma = 1$ | 0.00098 | 0.00306 | 0.00393 | 0.00418 | 0.00422 | 0.00424 | 0.00425 | 0.00426 |

The measured errors follow the exact curve up to $b = 1024$, and lie near 0.0042 from $b = 256$ on. That is the error 0.0042 that the integrated time gave. Beyond $b = 4096$ the points scatter. The spread of only 64 block means is itself uncertain, by about $1/\sqrt{2 \times 63} = 9$ percent. The error at $b = 16\,384$ is 13 percent low, a fluctuation of 1.5 times that uncertainty.

So the plateau has two ends. On the left, blocks shorter than about $20\tau_\mathrm{int}$ give an error that is too small. On the right, a few long blocks give an error that is noisy. A chain needs room between the two: blocks of at least $20\tau_\mathrm{int}$ steps, and at least about a hundred of them. The chain must therefore run for some $2000\,\tau_\mathrm{int}$ steps. The height of the plateau also gives the time. From $b = 512$, $\tau_\mathrm{int} = \tfrac12 \left[\epsilon(512)/\epsilon(1)\right]^2 = 9.15$, close to the 9.28 of Sokal's window.

::: figure fig:mce-plateau {fig=f6-06-plateau width=1}
The error of the mean from blocks of $b$ steps, for $b$ from 1 to 65 536 in powers of 2. (a) The AR(1) chain of $2^{20}$ steps with $\phi = 0.9$. The dots are $\epsilon(b)$, with bars of $\epsilon/\sqrt{2(N/b - 1)}$ for the uncertainty of the spread of $N/b$ block means. The line is the exact $\sqrt{F(b)/N}$ for the true $\sigma = 1$, and the dashed line is its plateau $\sqrt{19/N} = 0.00426$. (b) The two chains of @fig:mce-opening, in units of the error from $\hat\tau$, 0.0079 and 0.079. The tuned chain reaches its plateau near $b = 64$. The timid chain climbs until $b = 8192$.
:::

Panel (b) applies the method to the two chains of @fig:mce-opening. The errors are drawn in units of the error from $\hat\tau$, so that each plateau should lie at 1. The tuned chain, with $\hat\tau = 2.39$, reaches its plateau by $b = 64$, and it stays between 0.98 and 1.00 of the error 0.0079 up to $b = 2048$. The timid chain, with $\hat\tau = 241$, climbs much longer. Its error is 0.068 at $b = 1024$ and 0.076 at $b = 4096$, and it levels off at 0.0805 for $b = 8192$ and 16 384. Those blocks are 34 and 68 times $\tau_\mathrm{int}$ long, and there are only 122 and 61 of them. The plateau of the timid chain is barely there, as the rule of $2000\,\tau_\mathrm{int}$ steps predicts for a chain of $4150\,\tau_\mathrm{int}$.

Doubling the block length is the same as replacing each pair of neighbouring points by their mean. Flyvbjerg and Petersen turned this into a recipe [@flyvbjerg1989]. Halve the chain again and again, and compute the naive error of the halved chain at each stage. The errors climb and stop, as in @fig:mce-plateau, and the plateau is the error of the mean. Their recipe and the blocks of $2^k$ steps give the same numbers.

## Blocks in a moving figure

@fig:mce-blocks is an AR(1) chain of 4096 steps with $\phi = 0.9$. Panel (a) shows its first 256 steps with the means of blocks of 16 steps. Panel (b) shows the error from blocks of every length from 1 to 512 steps, in units of the true error $\sqrt{19/4096} = 0.068$. The blocks of 16 steps give 0.047, which is 0.69 of the true error. The chain has 256 such blocks, and their spread is precise, but it measures the wrong thing.

In the moving figure you choose the correlation and the length of the blocks. With blocks of 128 steps the error reaches 0.95 of the true one, from 32 blocks. With blocks of 512 steps only 8 blocks are left, and the error falls to 0.77, by chance. With $\phi = 0$ every block length gives the true error to within about 5 percent, up to 256 steps. With $\phi = 0.99$ the chain of 4096 steps is too short for any plateau, since $\tau_\mathrm{int} = 99.5$. Even the blocks of 512 steps give only 0.70 of the true error.

::: figure fig:mce-blocks {fig=f6-06-blocks width=1 interactive=mce-blocks}
The error of a mean from blocks, for an AR(1) chain of 4096 steps with $\phi = 0.9$. (a) The first 256 steps, with the mean of each block of 16 steps as a level line across its block. (b) The error from blocks of $b$ steps, in units of the true error $\sqrt{2\tau_\mathrm{int}/4096} = 0.068$. The dots are measured on the chain, and the line is the exact $\sqrt{F(b)/2\tau_\mathrm{int}}$ of @eq:mce-block-ar1. The large dot is the block length of panel (a), 16 steps, where the error from blocks is 0.69 of the true error.
:::

::: check chk:mce-binning
1. A chain of 100 000 steps has $\tau_\mathrm{int} = 30$. Which block lengths are long enough, and how many blocks does each leave?
2. The naive error of a chain is 0.002, and the plateau of its blocks lies at 0.010. What is $\tau_\mathrm{int}$?
3. Blocks of 1000 steps and blocks of 10 000 steps give the errors 0.051 and 0.052 for a chain of $10^5$ steps. Is the plateau reached?
:::
