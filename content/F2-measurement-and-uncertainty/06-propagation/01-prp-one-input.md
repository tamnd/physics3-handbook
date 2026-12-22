---
title: One input and the tangent line
---

Start with a model of one input, $Y = f(X)$. You know an estimate $x$ with the standard uncertainty $u(x)$, and you want $u(y)$ for $y = f(x)$. The input has an error $\delta$ that you do not know, and the output inherits the error $f(x + \delta) - f(x)$. Near $x$, a smooth curve is close to its tangent line, so
$$ f(x + \delta) - f(x) \approx f'(x)\, \delta . $$
The error of the output is the error of the input times the slope. A constant times an error has a standard deviation that is the magnitude of the constant times that of the error (@sec:rep-standard-error). So
$$ u(y) = \lvert f'(x) \rvert \, u(x) . $$ {#eq:prp-one-input}
@fig:prp-tangent draws the rule. A band of half-width $u(x)$ on the horizontal axis goes up to the tangent and across to the vertical axis. There it is a band of half-width $\lvert f'(x) \rvert u(x)$. The same band of $x$ gives a wider band of $y$ where the curve is steeper.

::: figure fig:prp-tangent {fig=f2-06-tangent width=0.9 interactive=tangent-line}
The rule of one input as a tangent line, for $y = x^2$. (a) At $x = 1$, a band of $x$ with $u(x) = 0.25$ goes up to the tangent and across, and becomes $y = 1$ with $u(y) = 0.5$. (b) At $x = 2.5$, the same band of $x$ becomes $y = 6.25$ with $u(y) = 1.25$. The tangent is steeper there, and the band of $y$ is wider. Across the band the curve leaves the tangent by at most $u^2(x) = 0.0625$, which is 12.5 percent of $u(y)$ in (a) and 5 percent in (b).
:::

## Where the rule comes from

The rule rests on a Taylor expansion with a remainder (math3:N1, Chapter 9). If $f$ has a second derivative between $x$ and $x + \delta$, then
$$ f(x + \delta) = f(x) + f'(x)\, \delta + \tfrac{1}{2} f''(\xi)\, \delta^2 $$ {#eq:prp-taylor}
for some $\xi$ between $x$ and $x + \delta$. @eq:prp-one-input drops the last term. The rule therefore holds on three conditions:

- *The curve is nearly straight across the band.* The dropped term must be small beside the kept one for errors of a few $u(x)$. A safe test is $\lvert f''(x) \rvert u(x) \ll \lvert f'(x) \rvert$: the slope changes little across one standard uncertainty.
- *The slope is not zero.* Where $f'(x) = 0$ the rule gives $u(y) = 0$, which is false. The output still moves, by the second-order term.
- *The units agree.* The derivative takes $x$ in the units of $u(x)$. An angle goes in radians, so half a degree enters as $0.5 \times \pi/180 = 0.008727$ rad.

@sec:prp-nonlinear finds what happens when the first two conditions fail, and gives a test that catches it.

## Four functions

Four shapes come up again and again. @fig:prp-four-functions draws them, each with the same band of $x$.

- *A square,* $y = x^2$: $u(y) = 2x\, u(x)$. Divided by $y = x^2$, this is $u(y)/y = 2\, u(x)/x$: the relative uncertainty doubles.
- *A square root,* $y = \sqrt{x}$: $u(y) = u(x)/(2\sqrt{x})$, so $u(y)/y = \tfrac{1}{2} u(x)/x$: the relative uncertainty halves.
- *A reciprocal,* $y = 1/x$: $u(y) = u(x)/x^2$, so $u(y)/y = u(x)/x$: the relative uncertainty is the same. The rule fails near $x = 0$, where the curve bends sharply.
- *A sine,* $y = \sin x$: $u(y) = \lvert \cos x \rvert\, u(x)$. At 30 degrees with $u(x) = 0.5$ degree, $u(y) = 0.866 \times 0.008727 = 0.00756$. At 90 degrees the rule gives zero, and fails.

::: figure fig:prp-four-functions {fig=f2-06-four-functions width=1}
The same band of input through four functions. Each panel shows the curve, the tangent at one point, and the band of $x$ with the band of $y$ that the tangent makes of it. (a) $y = x^2$ at $x = 2$. (b) $y = \sqrt{x}$ at $x = 2$. (c) $y = 1/x$ at $x = 2$ and at $x = 0.5$; near zero the curve bends away from its tangent within the band. (d) $y = \sin x$ at 30 and at 90 degrees; at 90 degrees the tangent is flat, and its band of $y$ has zero width. The band of $x$ has the half-width $u(x) = 0.25$ in every panel, with $x$ in radians in (d).
:::

::: example ex:prp-tile (The area of a square tile)
A square floor tile has the side $a = \qty{300.0}{mm}$, measured with $u(a) = \qty{0.5}{mm}$. Find its area and the standard uncertainty of the area.

*Estimate.* The side is known to 1 part in 600. An area has two sides, so it should be known to about 2 parts in 600, or 0.33 percent of 90 000 mm², about 300 mm².

*Solve.* The model is $A = a^2$, so $A = \qty{90000}{mm^2}$. Its derivative is $\mathrm{d}A/\mathrm{d}a = 2a = \qty{600}{mm}$. By @eq:prp-one-input,
$$ u(A) = 2a\, u(a) = \qty{600}{mm} \times \qty{0.5}{mm} = \qty{300}{mm^2} . $$
So $A = \qty{90000}{mm^2}$ with $u(A) = \qty{300}{mm^2}$, a relative standard uncertainty of 0.333 percent.

*Check.* Change the side by one standard uncertainty each way, as in @eq:bdg-step. Then $(\qty{300.5}{mm})^2 - A = \qty{300.25}{mm^2}$ and $A - (\qty{299.5}{mm})^2 = \qty{299.75}{mm^2}$. They differ from the rule by $u(a)^2 = \qty{0.25}{mm^2}$, the dropped term of @eq:prp-taylor. @fig:prp-tile shows the strips that make up the change.
:::

::: figure fig:prp-tile {fig=f2-06-tile width=0.8}
Why the area of a square changes by $2a\,\delta$ (@ex:prp-tile). A square of side $a$ grows by $\delta$ on two sides, not to scale. The change of area is two strips of area $a\delta$ and a small corner square of area $\delta^2$. The first-order rule keeps the two strips and drops the corner. For $a = \qty{300}{mm}$ and $\delta = \qty{0.5}{mm}$ the two strips are 300 mm² together and the corner is 0.25 mm².
:::

The check of @ex:prp-tile is worth making a habit. The rule uses the slope at $x$, while a step of $\pm u(x)$ uses the curve itself. When the two agree, the curve is straight enough over the band. When they differ by a noticeable part, the rule has failed, and @sec:prp-nonlinear says what to do.

::: check chk:prp-one-input
1. A circle has a radius of 50.0 mm, with the standard uncertainty 0.2 mm. Find its area and the standard uncertainty of the area.
2. Find the relative standard uncertainty of $\sqrt{x}$ and of $1/x$ when $x$ is known to 2 percent.
3. Why does an angle of $u(\theta) = 0.5$ degree enter the rule as 0.008727 and not as 0.5?
:::
