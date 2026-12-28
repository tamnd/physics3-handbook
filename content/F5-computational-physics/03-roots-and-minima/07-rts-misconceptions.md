---
title: Misconceptions
---

Four wrong ideas about roots and minima, each with the evidence against it.

::: misconception mis:rts-sign-change (A change of sign means a root)
A change of sign brackets a root only when $f$ is continuous on the bracket. Bisection on $1/x$ over $[-1, 2]$ converges to 0, where $1/x$ has a pole and no root (@sec:rts-bisection). In the finite well, $\xi\tan\xi - \eta$ changes sign at every pole of $\tan$, and the cure is to multiply by $\cos\xi$ before bracketing (@sec:rts-physics). The converse fails too. A double root such as that of $(x - 1)^2$ touches the axis without a change of sign, so no bracket finds it. Look at the function, or at its formula, before you trust a bracket.
:::

::: misconception mis:rts-newton-fast (Newton's method always converges fast)
Newton's method doubles the number of correct digits at each step only near a simple root and with a good start (@sec:rts-newton). From 0 on $x^3 - 2x + 2$ the guesses jump between 0 and 1 for ever. At a double root each step only halves the error. On the slope of the Lennard-Jones potential, a start at 1.3 lies beyond the inflection. The guesses then move out by a seventh at each step (@sec:rts-minima). The method gives no warning until the steps stop shrinking. Start it from the physics, or keep it inside a bracket as `Safe` does.
:::

::: misconception mis:rts-minimum-digits (A minimum can be found as closely as a root)
Near a minimum, $f$ changes with the square of the distance. So a search that compares values cannot see a relative step below about $\sqrt{\epsilon_\mathrm{m}}$. On the Lennard-Jones potential the golden section stops at an error of $1.39 \times 10^{-9}$, however small the tolerance (@sec:rts-minima). Newton's method on the slope $V'$ reaches $2.2 \times 10^{-16}$, because $V'$ crosses zero with a nonzero slope. The minimum value itself is known to full precision. To find where a minimum lies to more than eight digits, find the root of the derivative.
:::

::: misconception mis:rts-no-formula (An answer with no formula is only an estimate)
A root found by a computer is as exact as the numbers that go in. Wien's equation $x = 5(1 - e^{-x})$ has no formula for its root, yet the root gives Wien's constant to all the digits that CODATA prints (@sec:rts-physics). The formulas are often the estimates. Hill's formula puts L1 0.34 percent too far out. The rule $\tan\theta = M/m$ misses the hanging weight by up to 18° (@sec:rts-pendulum-lab). A formula is worth having for what it shows, such as how L1 scales as $\mu^{1/3}$, and a root finder gives the number.
:::
