---
title: The Rayleigh quotient
---

Often you want only the lowest frequency, and you want it without the series. Lord Rayleigh found a way to get it from a guessed shape, and the guess need not be good. This section shows why the answer can only come out too high, and how close a rough guess comes.

## The quotient

Multiply @eq:stl-form by $X$ and integrate over the interval. Integrate the first term by parts:
$$ \int_a^b \bigl(pX'\bigr)'X\,\mathrm{d}x = \Bigl[p\,X X'\Bigr]_a^b - \int_a^b p\,X'^2\,\mathrm{d}x . $$
The bracket vanishes at a held end, at a free end and where $p = 0$, as in @sec:stl-eigen. What is left can be solved for $\lambda$:
$$ \lambda = \frac{\int_a^b \bigl(p\,X'^2 + q\,X^2\bigr)\,\mathrm{d}x}{\int_a^b w\,X^2\,\mathrm{d}x} . $$
For a string the top is $F_\mathrm{T}\int X'^2\,\mathrm{d}x$, which is twice the largest stretch energy of the mode, and the bottom is $\int\mu X^2\,\mathrm{d}x$, which is twice its largest kinetic energy divided by $\omega^2$. The quotient states that the two energies are equal. It also shows that $\lambda > 0$ whenever $q \ge 0$, unless $X$ is a constant, so every string and chain swings at a real frequency.

Now put any shape $Y$ in place of $X$:
$$ R[Y] = \frac{\int_a^b \bigl(p\,Y'^2 + q\,Y^2\bigr)\,\mathrm{d}x}{\int_a^b w\,Y^2\,\mathrm{d}x} \;\ge\; \lambda_1 . $$ {#eq:stl-rayleigh}
The shape $Y$ must vanish at every held end, but it need not obey a free-end condition. The number $R[Y]$ is the Rayleigh quotient, and it is never below the lowest eigenvalue $\lambda_1$. To see why, expand $Y = \sum b_n X_n$ as in @sec:stl-expansion. Integrating by parts again, the cross terms vanish by @eq:stl-orthogonality, and
$$ R[Y] = \frac{\sum_n \lambda_n\,b_n^2 N_n}{\sum_n b_n^2 N_n} . $$
This is an average of the eigenvalues, each counted with the positive weight $b_n^2 N_n$, so it cannot lie below the smallest. It equals $\lambda_1$ only when $Y$ is the first mode itself. Using a trial shape this way is the **Rayleigh quotient estimate**: the lowest frequency it gives is an upper bound.

The estimate is better than the shape. Let $Y = X_1 + \varepsilon\,\eta$ with $\eta$ made of the higher modes. The weights of the higher modes in the average are then of the order $\varepsilon^2$, and so is the error of $R$. Halve the miss of the shape, and the quotient comes four times closer.

::: example ex:stl-rayleigh-chain (A bound for the hanging chain)
Use the straight trial $Y = 1 - x/L$ in @eq:stl-rayleigh for a chain \qty{80}{cm} long, and compare with @ex:stl-chain.

*Estimate.* The straight line has the right value at both ends but misses the curve of the first mode. The bound should be a few per cent high.

*Solution.* For the chain $p = x$, $q = 0$ and $w = 1$. With $u = x/L$,
$$ R = \frac{\int_0^L x\,(1/L)^2\,\mathrm{d}x}{\int_0^L (1 - x/L)^2\,\mathrm{d}x} = \frac{1}{L}\,\frac{\int_0^1 u\,\mathrm{d}u}{\int_0^1 (1 - u)^2\,\mathrm{d}u} = \frac{1}{L}\,\frac{1/2}{1/3} = \frac{1.5}{L} . $$
So $\lambda_1 L \le 1.5$, against the true $1.4458$, which is \qty{3.7}{\percent} lower. The frequency goes as the square root, $f = \sqrt{g R}/(2\pi) = \qty{0.6826}{Hz}$, \qty{1.9}{\percent} above the true \qty{0.6701}{Hz}.

*Check.* A straight chain that swings as a whole is a stiff rod hung from one end. Its pendulum law, $\omega^2 = mg(L/2)/(mL^2/3) = 3g/(2L)$, gives the same $1.5/L$, and the period \qty{1.4650}{s} against \qty{1.4922}{s} for the chain. The stiff rod swings faster because it has been held to a shape that is not the free one.
:::

## Better trial shapes

A trial with a free number in it can be tuned. Take $Y = (1 - u)(1 + a u)$, which is still zero at the hook for every $a$. For $a = 0$ it is the straight line, for $a = -1$ it is $(1 - u)^2$, and for $a = 1$ it is $1 - u^2$. The quotient is a ratio of two quadratics in $a$. Its least value is $1.44603$ at $a = -0.39$, only \qty{0.016}{\percent} above $1.44580$ (@fig:stl-rayleigh). That shape misses the first mode by $0.007$ of the swing at the lower end at most, against $0.10$ for the straight line.

::: figure fig:stl-rayleigh {fig=f4-08-rayleigh width=1 interactive=stl-rayleigh}
The Rayleigh quotient of the hanging chain for the trials $Y = (1 - u)(1 + a u)$, with $u = x/L$. (a) The first mode (accent) and the trials for $a = 0$ (dashed) and $a = 1$ (dotted), with the height up the page. (b) The quotient $RL$ against $a$, which never drops below $\lambda_1 L = 1.4458$ (dashed line) and comes closest, $1.44603$, at $a = -0.39$. In the moving figure, the slider sets $a$ from $-1$ to $2$ and the readout gives $RL$ and the frequency of a chain \qty{80}{cm} long.
:::

The trial $1 - u^2$ is a warning. It bends the wrong way: it is flat at the lower end and steep at the hook, while the first mode is steep at the lower end and flat near the hook. Its quotient is $1.875$, \qty{30}{\percent} high. A good trial follows the physics: the chain bends most where the tension is least, near its lower end.

The same idea gives the frequency of a pendulum. @fig:stl-pendulum compares three bodies \qty{80}{cm} long: a bob on a light thread, a stiff rod and the chain. The bob, with all of its mass at the far end, has the period \qty{1.794}{s}. The rod and the chain carry their mass nearer the hook, so they swing faster, and the rod is the Rayleigh bound for the chain.

::: figure fig:stl-pendulum {fig=f4-08-pendulum width=1}
Three bodies \qty{80}{cm} long that swing from a hook. (a) Their shapes at the end of a swing: a bob on a light thread and a stiff rod (dashed), both straight, and the chain in its first mode (accent), bent most near its lower end. (b) Their periods: \qty{1.794}{s} for the bob, \qty{1.465}{s} for the rod and \qty{1.492}{s} for the chain. The rod is the straight trial of @ex:stl-rayleigh-chain, so its period is a lower bound for the period of the chain.
:::

::: check chk:stl-rayleigh
1. A trial shape for the chain \qty{80}{cm} long gives \qty{0.66}{Hz}. What has gone wrong?
2. Must a trial shape for the chain have zero slope at its lower end? Must it be zero at the hook?
3. Which trial gives the lower quotient for the chain, $(1 - u)^2$ or $1 - u^2$, and why?
:::
