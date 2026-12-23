---
title: Expanding in modes
---

A chain let go from some shape swings in a mix of its modes, and each mode keeps its own frequency. How much of each mode is in the mix? For the uniform string the answer was a sine series. This section finds the same recipe for any Sturm-Liouville problem, with the weight inside every integral.

## The coefficients

Suppose a shape $f(x)$ that obeys the end conditions can be written as a sum of modes:
$$ f(x) = \sum_{n=1}^{\infty} c_n\,X_n(x) . $$
Multiply both sides by $w\,X_m$ and integrate over the interval. By @eq:stl-orthogonality every term with $n \ne m$ gives zero, so only $c_m$ is left:
$$ c_n = \frac{\int_a^b w\,f\,X_n\,\mathrm{d}x}{N_n} , \qquad N_n = \int_a^b w\,X_n^2\,\mathrm{d}x . $$ {#eq:stl-coefficients}
The number $N_n$ is the norm of mode $n$. For the sines of Chapter 7, with $w = 1$, it is $L/2$, and @eq:stl-coefficients becomes the familiar sine coefficient. Each coefficient needs only its own mode and the shape $f$, so you can find $c_5$ without $c_1$ to $c_4$.

Then each mode swings at its own frequency. A string let go from rest in the shape $f$ moves as
$$ u(x,t) = \sum_{n=1}^{\infty} c_n\,X_n(x)\cos\omega_n t . $$
The frequencies are no longer whole multiples of $\omega_1$, so the shape of the string never comes back exactly. For the chain $f_2/f_1 = 2.295$, and the mix drifts through new shapes as the swings go by.

## The tilted chain

Lay a straight stick along a chain \qty{80}{cm} long, turn the stick about the hook until the lower end sits a few centimetres aside, and pull the stick away. With $u = x/L$ and the swing at the lower end as the unit, the chain starts in the shape $f = 1 - u$. Its weight is $w = 1$, so the coefficients need only the norms of @fig:stl-zeros and one integral each. @eq:stl-coefficients gives
$$ c_1 = 1.10802 , \qquad c_2 = -0.13978 , \qquad c_3 = 0.04548 , \qquad c_4 = -0.02099 , $$
with the norms $N_n/L = 0.26951$, $0.11578$, $0.07369$ and $0.05404$. The coefficients fall fast, and they change sign, because the higher modes correct the first one in turn. At the lower end every mode has the value $1$, so the sum there is $c_1 + c_2 + \dots$, which is $1.108$, $0.968$, $1.014$ and $0.993$ after one to four terms (@fig:stl-expansion).

::: figure fig:stl-expansion {fig=f4-08-expansion width=1}
The straight chain of the tilt, $f = 1 - u$, written as a sum of the modes of the chain, with the height $u = x/L$ up the page. (a) The shape (accent) and the sums of one and two modes (dashed and dotted). (b) The error of the sums of one, two and three modes. The largest error sits at the lower end, $0.108$, $0.032$ and $0.014$ of the starting swing.
:::

So the chain swings almost wholly in its first mode. Mode 2 starts with $0.126$ of the swing of mode 1 at the lower end, and it shows as a small wiggle that runs over the swing at $\qty{1.54}{Hz}$.

## The mean-square error

Stop the sum after $N$ terms. How good is the sum, and could other numbers in place of the $c_n$ do better? Measure the miss with the weight, and expand the square. All the cross terms between different modes vanish, and the cross terms with $f$ give $c_n N_n$ by @eq:stl-coefficients. So for any numbers $b_n$,
$$ E_N = \int_a^b w\,\Bigl(f - \sum_{n=1}^{N} b_n X_n\Bigr)^2\,\mathrm{d}x = \int_a^b w\,f^2\,\mathrm{d}x - \sum_{n=1}^{N} c_n^2 N_n + \sum_{n=1}^{N} \bigl(b_n - c_n\bigr)^2 N_n . $$ {#eq:stl-error}
The last sum is never negative, and it is zero only when every $b_n = c_n$. So the coefficients of @eq:stl-coefficients give the least mean-square error that $N$ modes can give. Adding a mode never spoils the earlier coefficients, and it can only lower the error. Since $E_N \ge 0$, the squares $c_n^2 N_n$ add up to at most $\int w f^2\,\mathrm{d}x$, which is Bessel's inequality.

For the tilt, $\int f^2\,\mathrm{d}u = 1/3$. The first mode carries $c_1^2 N_1 = 0.33088$ of it, so one mode leaves an error of \qty{0.7342}{\percent} of the mean square. Two modes leave \qty{0.0556}{\percent} and three leave \qty{0.0098}{\percent}.

The energy tells the same story with more weight on the high modes. A mode holds the energy $\tfrac{1}{2}\omega_n^2 c_n^2 N_n$ times the mass per length, and by @sec:stl-eigen the energies of the modes add. With $\omega_n^2 \propto z_n$, the first mode holds \qty{95.68}{\percent} of the energy of the tilt, the second \qty{3.45}{\percent} and the third \qty{0.57}{\percent} (@fig:stl-energy). A kink or a sharp corner in $f$ puts more energy into the high modes, because the factor $\omega_n^2$ grows faster than the coefficients fall.

::: figure fig:stl-energy {fig=f4-08-energy width=1}
How the tilt of @fig:stl-expansion shares out among the modes of the chain. (a) The share of the energy in modes 1 to 5, \qty{95.68}{\percent}, \qty{3.45}{\percent}, \qty{0.57}{\percent}, \qty{0.17}{\percent} and \qty{0.06}{\percent}, on a log scale. (b) The mean-square error left after $N$ modes, as a share of the mean square of $f$ (accent), from \qty{0.73}{\percent} at $N = 1$ down to \qty{0.001}{\percent} at $N = 5$.
:::

## Completeness

Does the error go to zero as $N$ grows? For every Sturm-Liouville problem on a finite interval with $p > 0$ and $w > 0$, it does. Then the modes are called complete: $E_N \to 0$ for every $f$ with a finite $\int w f^2\,\mathrm{d}x$, and Bessel's inequality turns into an equality. The proof is in math3:N12, and we use the result without it. The sum converges in the mean square, which allows it to miss $f$ at single points. At a jump of $f$ it lands on the middle, and near the jump it overshoots, as the sine series of Chapter 7 did.

::: check chk:stl-expansion
1. Why can you find $c_3$ of the tilt without finding $c_1$ and $c_2$ first?
2. A shape is made of mode 2 and nothing else, $f = X_2$. What are its coefficients $c_n$, and what is $E_1$?
3. After one mode the mean-square error of the tilt is \qty{0.73}{\percent}, but the energy left out is \qty{4.3}{\percent}. Why are the two different?
:::
