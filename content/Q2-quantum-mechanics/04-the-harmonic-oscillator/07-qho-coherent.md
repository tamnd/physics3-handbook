---
title: A state that swings
---

A ball on a spring swings, and it does not change its shape. The states $\psi_n$ do not swing at all. A packet of any shape does swing, but in general it gets wider and narrower on the way. Is there a wave that moves to and fro like a ball and stays as it is? Schrödinger asked this in 1926, and the same summer he had the answer [@schrodinger1926c]. You make it with your hand: take the lowest state, move it aside and let it go.

## Move the lowest state

Pull a ball by the distance $d$ to the right, hold it there and let go. The same can be done with the wave. Its shape is the Gaussian $\psi_0$, with the top at $x = d$:
$$ \Psi(x, 0) = \psi_0(x - d) . $$
This is no stationary state. So write it as a sum, as in @eq:sst-sum, and ask how much of each $\psi_n$ is in it. We could do the integrals. With the ladder there is a shorter way.

::: derivation der:qho-moved (The parts of the moved state)
The lowest state obeys $\psi_0' = -\xi\,\psi_0$. For the moved one read $\xi - d/x_0$ in place of $\xi$. So its derivative is $-(\xi - d/x_0)\,\Psi$, and
$$ \hat{a}\,\Psi = \frac{1}{\sqrt2}\Bigl(\xi - \xi + \frac{d}{x_0}\Bigr)\,\Psi = \alpha\,\Psi , \qquad \alpha = \frac{d}{\sqrt2\,x_0} . $$
$\hat{a}$ does nothing to this wave but multiply it by a number. Now put in the sum $\Psi = \sum c_n\psi_n$. On the left $\hat{a}\,\psi_n$ is $\sqrt n\,\psi_{n-1}$. Compare the factors of $\psi_{n-1}$ on both sides:
$$ \sqrt n\;c_n = \alpha\,c_{n-1} . $$
So $c_1 = \alpha c_0$, $c_2 = \alpha^2c_0/\sqrt2$, and in general $c_n = \alpha^nc_0/\sqrt{n!}$. The squares must add up to 1. Their sum is $c_0^2$ times the series of $e^{\alpha^2}$, and this fixes $c_0^2 = e^{-\alpha^2}$.
:::

So a measurement of the energy finds the level $n$ with the probability
$$ |c_n|^2 = e^{-\alpha^2}\,\frac{\alpha^{2n}}{n!} . $$ {#eq:qho-poisson}
You know this law. It is the Poisson distribution of @eq:dis-poisson, with the mean $\alpha^2$. It counts clicks in a detector and drops on a roof tile, things that come one by one and do not care about each other. Here it counts steps. The mean number of steps is
$$ \bar{n} = \alpha^2 = \frac{d^2}{2x_0^2} , $$ {#eq:qho-mean-n}
and the scatter about it is $\sqrt{\bar{n}}$, @fig:qho-weights.

::: figure fig:qho-weights {fig=q2-04-weights width=1}
The probability of the level $n$ in the lowest state that was moved by $d$. For $d = 1$, 3 and $6\,x_0$ the means are 0.5, 4.5 and 18.
:::

## Let it go

Now the clocks run. The state $\psi_n$ gets the factor $e^{-i(n + 1/2)\omega t}$. One part of it, $e^{-i\omega t/2}$, is the same for all, and it does not show. The other part is $(e^{-i\omega t})^n$. Together with $\alpha^n$ it makes $(\alpha e^{-i\omega t})^n$. So at the time $t$ the wave has the same form as at the start, and only the number is a new one:
$$ \alpha(t) = \alpha\,e^{-i\omega t} . $$ {#eq:qho-alpha}
And $\hat{a}\,\Psi = \alpha(t)\,\Psi$ still holds. A state with this property is called a **coherent state**. The number $\alpha(t)$ runs around a circle, at the pace of the ball.

What does the wave look like while it runs? The equation $\hat{a}\,\Psi = \alpha(t)\,\Psi$ is again a simple one:
$$ \frac{\partial\Psi}{\partial\xi} = -\bigl(\xi - \sqrt2\,\alpha(t)\bigr)\,\Psi . $$
Its solution is a Gaussian. The real part of $\sqrt2\,\alpha(t)$ is the place of the top, $(d/x_0)\cos\omega t$. The imaginary part gives a factor $e^{ipx/\hbar}$, the wave of a momentum. So
$$ |\Psi(x, t)|^2 = \psi_0^2(x - d\cos\omega t) , \qquad \langle p\rangle = -m\omega d\,\sin\omega t . $$ {#eq:qho-coherent}
The hill swings to and fro between $d$ and $-d$, and it keeps its shape for ever, @fig:qho-coherent. Its top is where the ball is, and its momentum is that of the ball. This is as close as a quantum particle can come to a ball on a spring. The product of its spreads is $\hbar/2$ at each moment.

::: figure fig:qho-coherent {fig=q2-04-coherent width=1 interactive=qho-coherent}
(a) The density of a moved lowest state, for $d = 3\,x_0$, at the start and after each eighth of a period up to one half. The dots are a ball that was let go at the same place and the same time. (b) The same for a full period, seen from above: time runs to the right, and the dark band is where the particle is likely to be. In the moving figure, let the packet go at another place or with another spread.
:::

Why does it keep its shape here, while a free packet spreads? The fast parts of a free packet run away from the slow ones. On a spring the fast parts swing farther out, but all parts need the same time to come back. And the lowest state has exactly the width at which the push of the spring and the spreading of the wave balance.

::: example ex:qho-gram (How many steps in a gram?)
A gram on a soft spring swings with $\qty{1.0}{Hz}$ and $\qty{1.0}{cm}$ to each side. From @tbl:qho-scales $x_0 = \qty{1.3e-16}{m}$. So
$$ \bar{n} = \tfrac12\Bigl(\frac{\qty{1.0e-2}{m}}{\qty{1.30e-16}{m}}\Bigr)^2 = 3.0 \times 10^{27} . $$
The scatter is the root, $5 \times 10^{13}$ steps. This looks like a great many. But compared with the mean it is only 2 parts in $10^{14}$. No instrument measures an energy so well. So the gram has an energy, as far as anyone can tell, and it swings all the same. The place is as sharp: $\Delta x = \qty{9e-17}{m}$.
:::

Here the two worlds meet. For the ball "it has the energy $E$" and "it swings" go together. For a wave they exclude each other. A sharp energy means no motion, and motion needs many levels. For $\bar{n} = 3 \times 10^{27}$ there is room for both.

## Seen in a trap

In 1996 a group in Boulder made such states with one single ion of beryllium [@meekhof1996]. The ion sat in an electric trap and swung with about $\qty{11}{MHz}$. Its $x_0$ is $\qty{10}{nm}$. They cooled it to the lowest state, and then pushed it for some microseconds with a force at the frequency of the trap. A child on a swing is pushed in the same way, at the right moments.

To see the result they did not look at the ion's place. They measured how often it was found on each rung. The numbers followed @eq:qho-poisson with $\bar{n} = 3.1 \pm 0.1$. By @eq:qho-mean-n this ion swung by $d = \sqrt{2\bar{n}}\,x_0 \approx \qty{25}{nm}$ to each side, and its wave was only $\qty{7}{nm}$ wide.

## Other widths breathe

And if you start with a packet that is too narrow? Its centre still moves like a ball, by @eq:wfn-ehrenfest. But its width does not stay. A narrow packet has a large spread of momentum, and it flies apart. After a quarter of a period it is widest, and then the spring drives it together again. With the spread $s$ at the start one finds
$$ (\Delta x)^2 = s^2\cos^2\omega t + \Bigl(\frac{\hbar}{2m\omega s}\Bigr)^2\sin^2\omega t . $$ {#eq:qho-breathing}
The packet breathes, two times in each period. For $s = x_0/\sqrt2$ the two factors in front are equal, and because $\cos^2\omega t + \sin^2\omega t = 1$ the width stays the same. This is the coherent state. You show the formula in @exr:qho-breathing.

::: check chk:qho-coherent
1. You move the lowest state by $d = 2\,x_0$ and let it go. Find $\bar{n}$ and the probability that a measurement of the energy still gives $\frac12\hbar\omega$.
2. When in its swing does the wave function of a coherent state have the shortest waves under its hill?
3. The mean energy of a coherent state is $\hbar\omega(\bar{n} + \frac12)$. Show that this is the energy of the ball plus the zero-point energy.
:::
