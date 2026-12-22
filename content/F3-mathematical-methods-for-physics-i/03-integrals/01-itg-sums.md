---
title: Totals as sums
---

Pull a spring slowly, and you feel the force grow with every centimetre. A force $F$ that stays the same does the work $W = Fd$ on a body that moves the distance $d$ along it. For the spring this formula has no meaning, because there is no single $F$ to put in it. The way out is to cut the motion into small steps. Let a body move along the $x$ axis from $x = a$ to $x = b$, under a force $F(x)$ along the axis. Cut the interval into $n$ steps of the width $\Delta x = (b - a)/n$, and pick a point $x_i$ in step $i$. Over one step the force changes little, so the work of the step is close to $F(x_i)\,\Delta x$. The total work is close to the sum
$$ W \approx \sum_{i=1}^{n} F(x_i)\,\Delta x . $$ {#eq:itg-sum}
Each term is the area of a strip of the width $\Delta x$ and the height $F(x_i)$ under the graph of the force (@fig:itg-strips). The sum is the area of all the strips together.

::: figure fig:itg-strips {fig=f3-03-strips width=1 interactive=strip-sum}
The force $F = kx$ of a spring with $k = \qty{200}{N/m}$, stretched from 0 to \qty{0.10}{m}, and the strips of @eq:itg-sum with the height taken at the left edge of each strip: (a) 4 strips, (b) 8 strips, (c) 32 strips. The gap between the strips and the line shrinks as the strips get narrower.
:::

## The spring

A spring is the one case that school physics can do without integrals, so it is a good test of @eq:itg-sum.

::: example ex:itg-spring (The work to stretch a spring)
A spring has $k = \qty{200}{N/m}$. Find the work to stretch it from its natural length by \qty{0.10}{m}, with 4 strips, with 8 strips and with 32 strips. Take the force at the left edge of each strip, then at the right edge.

*Estimate.* The force grows from zero to $kx = (\qty{200}{N/m})(\qty{0.10}{m}) = \qty{20}{N}$. The mean of the force over the stretch should be about half of \qty{20}{N}, so the work is about $(\qty{10}{N})(\qty{0.10}{m}) = \qty{1.0}{J}$.

*Four strips.* The width is $\Delta x = \qty{0.025}{m}$, and the left edges are at 0, 0.025, 0.050 and \qty{0.075}{m}. The forces there are 0, 5, 10 and \qty{15}{N}, so
$$ W_\text{left} = (0 + 5 + 10 + 15)\ \mathrm{N} \times \qty{0.025}{m} = \qty{0.75}{J} . $$
The right edges are at 0.025, 0.050, 0.075 and \qty{0.100}{m}, with the forces 5, 10, 15 and \qty{20}{N}, and $W_\text{right} = (50\ \mathrm{N})(\qty{0.025}{m}) = \qty{1.25}{J}$.

*More strips.* The same sums with 8 strips give \qty{0.875}{J} and \qty{1.125}{J}, and with 32 strips \qty{0.96875}{J} and \qty{1.03125}{J}. The whole numbers from 0 to $n - 1$ add to $n(n-1)/2$. So for $n$ strips the left sum is $kx^2/2$ times $1 - 1/n$, and the right sum is $kx^2/2$ times $1 + 1/n$. Both tend to $kx^2/2 = \qty{1.00}{J}$.

*Check.* The force grows with $x$, so the left edge of each strip gives too little and the right edge too much. The true work lies between the two sums for every $n$. The mean of the two is \qty{1.00}{J} for every $n$, the area of the triangle under the line.
:::

The error of the left sum is $kx^2/(2n)$: it falls in proportion to $1/n$. With 32 strips it is \qty{0.031}{J}, or 3 percent. A third choice of the point does much better. Take the force at the middle of each strip. For 4 strips the forces are 2.5, 7.5, 12.5 and \qty{17.5}{N}, and the sum is $(\qty{40}{N})(\qty{0.025}{m}) = \qty{1.00}{J}$, with no error at all. The reason is in the picture. On one side of the middle a corner of the strip stands above the straight line, and an equal corner is missing on the other side. For a curve, the middle point is not exact, but it is better than either edge, as @sec:itg-numerical shows.

## The integral

Let the number of strips grow without limit. For a force that changes smoothly, the sum of @eq:itg-sum tends to one number, whatever point $x_i$ you pick in each strip. This limit is the definite integral of $F$ from $a$ to $b$:
$$ \int_a^b F(x)\,\mathrm{d}x = \lim_{n \to \infty} \sum_{i=1}^{n} F(x_i)\,\Delta x , \qquad W = \int_a^b F(x)\,\mathrm{d}x . $$ {#eq:itg-definition}
The sign $\int$ is a long S, for a sum, and $\mathrm{d}x$ recalls the width $\Delta x$ of the strips. The function $F$ is the integrand, and $a$ and $b$ are the limits. The letter $x$ is a dummy: $\int_a^b F(u)\,\mathrm{d}u$ is the same number. The limit exists for every continuous function, and for functions with a finite number of jumps; the proof is in math3:N1, Chapter 10.

Read the units from the sum. Each term is a force in newtons times a length in metres, so the integral is in joules. In general, the unit of an integral is the unit of the integrand times the unit of the variable. An integral of a speed in m/s over a time in s is a distance in metres. An integral of a density in kg/m over a length in metres is a mass in kilograms. @sec:itg-misconceptions comes back to this rule.

The predictions of @fig:itg-predict follow from the areas. All three forces end at \qty{20}{N}, so all three curves fit in a rectangle of the height \qty{20}{N} and the width \qty{0.10}{m}. Its area is \qty{2.0}{J}. The student's answer is this rectangle, and it is right only for a force that is \qty{20}{N} from the start. The line (B) cuts the rectangle in half: \qty{1.0}{J}. Curve (A) lies above the line, so its work is more than \qty{1.0}{J}, and curve (C) lies below the line, so its work is less. @exr:itg-predict-check gives the numbers.

## Area with a sign

A strip where $F(x_i) < 0$ adds a negative term to the sum. The integral is the area above the axis minus the area below it, an area with a sign. In physics the sign has a meaning. A force against the motion takes energy from the body, and its work is negative.

::: figure fig:itg-signed-area {fig=f3-03-signed-area width=0.8}
The force of a spring on a block, $F = -kx$, as the block moves from $x = \qty{-0.05}{m}$ to $x = \qty{0.10}{m}$. Left of the natural length the spring pushes the block forward, and the area counts as positive. Right of it the spring pulls back, and the area counts as negative.
:::

A block on a smooth table is fixed to the spring of @ex:itg-spring. It moves from $x = \qty{-0.05}{m}$, where the spring is pressed, to $x = \qty{0.10}{m}$, where it is stretched. The force of the spring on the block is $F = -kx$ (@fig:itg-signed-area). On the first part of the path the spring pushes the block forward, and the triangle above the axis has the area $\tfrac12(\qty{0.05}{m})(\qty{10}{N}) = \qty{0.25}{J}$. On the second part the spring pulls back, and the triangle below the axis has the area $\tfrac12(\qty{0.10}{m})(\qty{20}{N}) = \qty{1.00}{J}$. The work of the spring is $\qty{0.25}{J} - \qty{1.00}{J} = \qty{-0.75}{J}$: the block loses \qty{0.75}{J} of kinetic energy, and the spring stores it.

Two rules follow from the sum. The integral over two intervals in a row is the sum of the two integrals. And the integral from $b$ back to $a$ is the negative of the integral from $a$ to $b$, because every $\Delta x$ changes its sign:
$$ \int_a^b F\,\mathrm{d}x + \int_b^c F\,\mathrm{d}x = \int_a^c F\,\mathrm{d}x , \qquad \int_b^a F\,\mathrm{d}x = -\int_a^b F\,\mathrm{d}x . $$ {#eq:itg-rules}
So the spring does the work \qty{-0.75}{J} on the way out and \qty{0.75}{J} on the way back. The total over the round trip is zero, as it must be for a spring that stores energy and gives it back. The rubber band of the lab does not give back all of it.

## The area grows at the rate of the height

Sums with many strips are slow work. For many integrals there is a much faster way. Fix the start of the stretch at zero, and let the end $x$ vary. The work done so far is a function of $x$:
$$ W(x) = \int_0^x F(x')\,\mathrm{d}x' . $$
The dummy variable is now $x'$, because $x$ is the limit. Move the end from $x$ to $x + \mathrm{d}x$. The area grows by one more thin strip, of the height $F(x)$ and the width $\mathrm{d}x$, so $\mathrm{d}W = F(x)\,\mathrm{d}x$ and
$$ \frac{\mathrm{d}W}{\mathrm{d}x} = F(x) . $$ {#eq:itg-rate}
The area under a curve grows at a rate equal to the height of the curve (@fig:itg-area-function). This is the fundamental theorem of calculus. It turns an integral into a search for a function whose derivative is the integrand. Such a function $G$, with $G' = f$, is an antiderivative of $f$. Two antiderivatives differ by a constant, which cancels in a difference, so
$$ \int_a^b f(x)\,\mathrm{d}x = G(b) - G(a) = \Bigl[ G(x) \Bigr]_a^b , \qquad G'(x) = f(x) . $$ {#eq:itg-ftc}
The proof is in math3:N1, Chapter 11.

::: figure fig:itg-area-function {fig=f3-03-area-function width=1}
(a) The force $F = kx$ of the spring, and the area $W(x)$ from 0 to $x$. One more strip of the width $\mathrm{d}x$ adds $F(x)\,\mathrm{d}x$ to the area. (b) The area $W(x) = kx^2/2$ as a function of the end point. Its slope at each $x$ is the height $F(x)$ of the curve in (a).
:::

For the spring, $F = kx$, and the function $kx^2/2$ has the derivative $kx$. So
$$ W = \int_0^x kx'\,\mathrm{d}x' = \Bigl[ \tfrac12 kx'^2 \Bigr]_0^x = \tfrac12 kx^2 , $$ {#eq:itg-spring-work}
which is \qty{1.00}{J} for the spring of @ex:itg-spring, the limit of the sums. The theorem also gives a check of every integral in this chapter. Differentiate your answer with respect to the upper limit: you must get the integrand back.

The same rule links other pairs of quantities. Integrate a velocity in m/s over the time in s, and you have a displacement in metres. A current in amperes gives the charge in coulombs that passes. The power of a lamp in watts gives the energy in joules that it uses. In each pair, the rate is the derivative of the total. A car that starts from rest with the speed $v = ct$ covers $\int_0^t ct'\,\mathrm{d}t' = \tfrac12 ct^2$ in the time $t$, the formula of school physics for a constant acceleration $c$.

## The mean of a function

A car covers \qty{100}{km} in \qty{2}{h}: its mean speed is the distance, an integral, divided by the time. In the same way, divide any integral by the width of its interval, and you have the mean of the function over the interval:
$$ \bar{f} = \frac{1}{b - a} \int_a^b f(x)\,\mathrm{d}x . $$ {#eq:itg-mean}
In the picture, $\bar{f}$ is the height of the rectangle on the same base with the same area as the region under the curve. The mean force of the spring over the stretch is $\qty{1.00}{J}/\qty{0.10}{m} = \qty{10}{N}$, half of the final force, as the estimate of @ex:itg-spring assumed. A mean has the unit of the function itself, here the newton. The mean of $\sin^2$ over a whole period is $\tfrac12$, and Chapter 13 uses this for the mean power of an oscillation.

::: check chk:itg-sums
1. A car starts from rest with the speed $v = (\qty{2.0}{m/s^2})\,t$. Estimate the distance it covers in the first \qty{5.0}{s} with 5 strips of \qty{1.0}{s} and the speed at the left edge of each strip. Then find the distance exactly.
2. Find $\int_0^\pi \sin x\,\mathrm{d}x$ and $\int_0^{2\pi} \sin x\,\mathrm{d}x$. Why is the second one zero?
3. A force $F = 3.0 + 4.0x^2$, in newtons with $x$ in metres, pushes a body from $x = 0$ to $x = \qty{1.5}{m}$. Find the work, and the mean force over the path.
:::
