---
title: Green's functions from modes
---

The cord between its two posts has modes, the sines of Chapter 8, and any shape that is zero at the posts is a sum of them. The tent is such a shape. So the tent must be a sum of sines. Writing it as one gives a second way to a Green's function, which works whenever the modes are known, and it shows at a glance what happens when the load is shaken at the frequency of a mode.

## The tent as a sum of sines

The cord obeys $-G'' = \delta(x - x')$ with $G = 0$ at both posts, by @eq:grn-string. Its modes are $X_n = \sin(n\pi x/L)$, with $-X_n'' = (n\pi/L)^2X_n$, and they are orthogonal with the norm $L/2$, by @eq:stl-orthogonality. Write $G = \sum_n c_n X_n(x)$ and put it into the equation:
$$ \sum_{n=1}^{\infty} c_n\Bigl(\frac{n\pi}{L}\Bigr)^2 X_n(x) = \delta(x - x') . $$
Multiply by $X_m(x)$ and integrate over the cord. On the left only $n = m$ survives and gives $c_m(m\pi/L)^2L/2$. On the right the delta picks out $X_m(x')$. So
$$ G(x, x') = \frac{2}{L}\sum_{n=1}^{\infty}\frac{\sin(n\pi x/L)\,\sin(n\pi x'/L)}{(n\pi/L)^2} . $$ {#eq:grn-modes}
Each mode enters with its value at the load, its value at the point where you look, and one over its eigenvalue. Two things can be read off at once. The sum does not change when $x$ and $x'$ swap, which is reciprocity, @eq:grn-reciprocity, with no work at all. And the high modes have large eigenvalues and enter weakly, so the stiff short waves add little to the dip. The same steps work for any Sturm-Liouville problem: the Green's function is the sum of $X_n(x)X_n(x')/(N_n\lambda_n)$ over its modes.

How many modes make a tent? A bag of \qty{50}{g} at the middle of the cord of @fig:grn-opening dips it by \qty{24.5}{mm}. The first mode by itself gives $8/\pi^2 = \qty{81.1}{\%}$ of that. Modes 2 and 4 are zero at the middle and add nothing there, and modes 1, 3 and 5 together give \qty{93.3}{\%}. With the bag at \qty{30}{cm} the tent is lopsided, and the sines need longer to build its corner. Under the bag, one mode gives \qty{9.94}{mm} of the \qty{18.4}{mm}, two give \qty{14.9}{mm}, ten give \qty{17.5}{mm} and fifty give \qty{18.2}{mm} (@fig:grn-modes). The terms fall as $1/n^2$, so the sum converges, but slowly at the corner. For a smooth load, such as the sag of @eq:grn-sag, the terms fall as $1/n^3$, and three modes are plenty.

::: figure fig:grn-modes {fig=f4-11-modes width=1}
The tent of a bag of \qty{50}{g} at \qty{30}{cm} on the cord of @fig:grn-opening, built from the modes by @eq:grn-modes, with the dip drawn downward in millimetres. (a) The sums of one, two and ten modes against the place on the cord, and the tent (dashed). The sum of ten modes has a rounded corner and small wiggles. (b) The dip under the bag against the number of modes: \qty{9.94}{mm} for one, \qty{14.9}{mm} for two and \qty{17.5}{mm} for ten, creeping up on the \qty{18.4}{mm} of the tent (thin line).
:::

## Resonance as a pole

Now shake the load. A force $F_0\cos\omega t$ at the point $x'$ makes the cord swing as $U(x)\cos\omega t$, and the wave equation turns into $-F_\mathrm{T}U'' - \mu\omega^2U = F_0\,\delta(x - x')$. With $k = \omega/c$ its Green's function, built from the modes as before, is
$$ G_\omega(x, x') = \frac{2}{L}\sum_{n=1}^{\infty}\frac{\sin(n\pi x/L)\,\sin(n\pi x'/L)}{(n\pi/L)^2 - k^2} , \qquad U = \frac{F_0}{F_\mathrm{T}}\,G_\omega(x, x') . $$ {#eq:grn-modes-omega}
At $k = 0$ this is the tent again. As $k$ grows, each denominator shrinks, and at $k = n\pi/L$ one of them is zero. There the Green's function is infinite: it has a pole, at the frequency $f_n = nc/(2L)$ of mode $n$. This is resonance, seen in the Green's function. A mode that is zero at the load or at the point where you look has a zero on top, and its pole drops out.

::: example ex:grn-shaker (Shaking the middle of the cord)
The middle of the cord of @fig:grn-opening is tied to a small shaker, which pushes it up and down with the force amplitude $F_0 = \qty{0.10}{N}$. How far does the middle swing when the shaker runs at half the first frequency, at \qty{90}{\%} and \qty{110}{\%} of it, and at twice it?

*Estimate.* A steady force of \qty{0.10}{N} at the middle dips the cord by $F_0L/(4F_\mathrm{T}) = \qty{5.0}{mm}$, by @eq:grn-tent-depth. Well below the first frequency the swing should be about that. Near the first frequency it should be much larger.

*Solution.* The first frequency is $f_1 = c/(2L) = \qty{31.6}{m/s}/\qty{2.40}{m} = \qty{13.2}{Hz}$. The sum @eq:grn-modes-omega has a closed form, which the recipe @eq:grn-recipe gives with $u_1 = \sin kx$ and $u_2 = \sin k(L - x)$, for which $C = k\sin kL$. At the middle it is
$$ U\bigl(\tfrac{L}{2}\bigr) = \frac{F_0}{2F_\mathrm{T}k}\,\tan\frac{kL}{2} , \qquad \frac{kL}{2} = \frac{\pi}{2}\,\frac{f}{f_1} . $$
At half of $f_1$, $kL/2 = \pi/4$, and the swing is $\qty{5.0}{mm}\times(4/\pi)\tan(\pi/4) = \qty{6.37}{mm}$. At $0.9\,f_1$ it is \qty{22.3}{mm}. At $1.1\,f_1$ it is \qty{-18.3}{mm}: nearly as large, and moving against the shaker, down while it pushes up. At $2f_1 = \qty{26.4}{Hz}$, $\tan\pi = 0$, and the middle does not move at all, though the two halves of the cord swing on either side of it (@fig:grn-pole).

*Check.* A program sums @eq:grn-modes-omega to \num{4001} modes and agrees with the closed form to \qty{0.001}{mm}. As $f$ goes to zero, $\tan(kL/2)/k$ goes to $L/2$, and the swing to the steady \qty{5.0}{mm}. The even modes are zero at the middle, so they have no pole there: the next pole is mode 3, at \qty{39.5}{Hz}.
:::

::: figure fig:grn-pole {fig=f4-11-pole width=1}
The swing of the middle of the cord under the shaker of @ex:grn-shaker, $F_0 = \qty{0.10}{N}$, in millimetres against the frequency of the shaker, cut off at \qty{30}{mm}. It starts at the steady \qty{5.0}{mm}, is \qty{6.37}{mm} at \qty{6.6}{Hz}, grows without bound at the first frequency \qty{13.2}{Hz} (dashed line), changes sign, is zero at \qty{26.4}{Hz}, and has its next pole at \qty{39.5}{Hz}. Above a pole the middle moves against the push (below the axis).
:::

A real cord has some damping. As in Chapter 5, damping moves each pole a little off the axis of real frequencies, so the infinite swing becomes a tall, narrow peak. Its height is set by how much the cord loses in each swing, and the place of the peak is still the frequency of the mode.

::: check chk:grn-modes
1. Why do the modes 2, 4 and 6 add nothing to the dip at the middle of the cord, whatever the load?
2. A bag hangs at a quarter of the cord. Which modes have no pole in the swing at the bag when it is shaken?
3. The shaker of @ex:grn-shaker runs at \qty{12.0}{Hz}. Use the closed form to find the swing of the middle.
:::
