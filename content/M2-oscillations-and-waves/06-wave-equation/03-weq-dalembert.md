---
title: d'Alembert's solution
---

Pull a long rope up at one point into a small peak, hold it, and let go. You might expect the peak to drop where it is. Instead it splits into two peaks of half the height, which run off to the two sides. The reason is that the wave equation has a simple general solution. It is any shape that moves to the right at $v$, plus any shape that moves to the left at $v$. In this section we show that these are all the solutions. Then we find the two shapes from the shape and the velocity of the string at one time. The method gives the motion of a [plucked string]{.idx key="string!plucked"} and of a [struck string]{.idx key="string!struck"} with no more than a pencil.

## Shapes that move

Take any function $f$ of one variable, and set $y(x, t) = f(x - vt)$. At $t = 0$ the string has the shape $y = f(x)$. At a later time $t$, the value that $f$ had at $x$ is found at $x + vt$, because $(x + vt) - vt = x$. So the whole shape has moved to the right by $vt$, without a change, as in @fig:weq-travel (a). In the same way, $g(x + vt)$ is the shape $g$ moving to the left at $v$.

::: figure fig:weq-travel {fig=m2-06-travel width=1}
(a) The shape $f(x - vt)$ at the times $0$, $t_1$ and $2t_1$. (b) The shape $g(x + vt)$ at the same times. The shapes are lopsided, so that you can check that they do not change. The dashed lines follow the crests.
:::

These shapes solve the wave equation. Let $\xi = x - vt$. By the chain rule (math3:N2),
$$ \frac{\partial}{\partial x} f(x - vt) = f'(\xi) , \qquad \frac{\partial}{\partial t} f(x - vt) = -v\,f'(\xi) , $$
and once more,
$$ \frac{\partial^2}{\partial x^2} f(x - vt) = f''(\xi) , \qquad \frac{\partial^2}{\partial t^2} f(x - vt) = v^2 f''(\xi) . $$
So $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$, for every function $f$ with a second derivative. The same steps work for $g(x + vt)$, with $+v$ in the place of $-v$. The wave equation is linear, so the sum of two solutions is a solution, and
<!-- phb:allow U003 f and g are functions of one variable here, not a frequency and the gravity of the Earth -->
$$ y(x, t) = f(x - vt) + g(x + vt) $$ {#eq:weq-general}
solves @eq:weq-wave for every pair of functions $f$ and $g$. This is **d'Alembert's solution**. He found it in 1747 for the vibrating string [@dalembert1747].

Now the second question of @fig:weq-predict has its answer. The shape $f$ can be wide or narrow; it moves at $v$ in each case. The wide pulse and the narrow pulse move at the same speed. The speed of a pulse does not tell you how quickly or how hard the end was shaken. Only $F_\mathrm{T}$ and $\mu$ set the speed.

::: derivation der:weq-general (Every solution has d'Alembert's form)
Use the new variables $\xi = x - vt$ and $\eta = x + vt$, and write the solution as a function $\psi(\xi, \eta)$. By the chain rule, with $\partial\xi/\partial x = \partial\eta/\partial x = 1$, $\partial\xi/\partial t = -v$ and $\partial\eta/\partial t = v$,
<!-- phb:allow U003 psi is a function of xi and eta here, with the unit of y, not a wave function -->
$$ \frac{\partial y}{\partial x} = \frac{\partial \psi}{\partial \xi} + \frac{\partial \psi}{\partial \eta} , \qquad \frac{\partial y}{\partial t} = -v\,\frac{\partial \psi}{\partial \xi} + v\,\frac{\partial \psi}{\partial \eta} . $$
Do it once more:
<!-- phb:allow U003 psi is a function of xi and eta here, with the unit of y, not a wave function -->
$$ \frac{\partial^2 y}{\partial x^2} = \frac{\partial^2 \psi}{\partial \xi^2} + 2\,\frac{\partial^2 \psi}{\partial \xi\,\partial \eta} + \frac{\partial^2 \psi}{\partial \eta^2} , \qquad \frac{\partial^2 y}{\partial t^2} = v^2\left(\frac{\partial^2 \psi}{\partial \xi^2} - 2\,\frac{\partial^2 \psi}{\partial \xi\,\partial \eta} + \frac{\partial^2 \psi}{\partial \eta^2}\right) . $$
<!-- phb:allow U003 psi is a function of xi and eta here, with the unit of y, not a wave function -->
Subtract $v^2$ times the first from the second: $\partial^2 y/\partial t^2 - v^2\,\partial^2 y/\partial x^2 = -4v^2\,\partial^2 \psi/\partial\xi\,\partial\eta$. So the wave equation says
$$ \frac{\partial^2 \psi}{\partial \xi\,\partial \eta} = 0 . $$
<!-- phb:allow U003 f and g are functions of one variable here, not a frequency and the gravity of the Earth -->
Then $\partial \psi/\partial\eta$ does not change with $\xi$, so it depends on $\eta$ only. Its integral over $\eta$ is a function $g(\eta)$, plus a constant of integration that can depend on $\xi$, call it $f(\xi)$. So $\psi = f(\xi) + g(\eta)$, which is @eq:weq-general.
:::

## The motion from the start

A string is set going by giving it a shape and a velocity at $t = 0$. Call them $y_0(x)$ and $u_0(x)$: $y(x, 0) = y_0(x)$ and $\partial y/\partial t\,(x, 0) = u_0(x)$. These two functions fix $f$ and $g$.

::: derivation der:weq-initial (The solution from the shape and the velocity at the start)
At $t = 0$, @eq:weq-general and its time derivative give
<!-- phb:allow U003 f and g are functions of one variable here, not a frequency and the gravity of the Earth -->
$$ f(x) + g(x) = y_0(x) , \qquad -v\,f'(x) + v\,g'(x) = u_0(x) . $$
<!-- phb:allow U003 f and g are functions of one variable here, not a frequency and the gravity of the Earth -->
Integrate the second equation from $0$ to $x$ and divide by $v$: $g(x) - f(x) = \frac{1}{v}\int_0^x u_0(x')\,\mathrm{d}x' + C$, with a constant $C$. Add and subtract the first equation:
<!-- phb:allow U003 f and g are functions of one variable here, not a frequency and the gravity of the Earth -->
$$ g(x) = \frac{1}{2}\,y_0(x) + \frac{1}{2v}\int_0^x u_0(x')\,\mathrm{d}x' + \frac{C}{2} , \qquad f(x) = \frac{1}{2}\,y_0(x) - \frac{1}{2v}\int_0^x u_0(x')\,\mathrm{d}x' - \frac{C}{2} . $$
Put $x + vt$ into $g$ and $x - vt$ into $f$, and add. The constants cancel, and the two integrals join into one integral from $x - vt$ to $x + vt$.
:::

The result is [d'Alembert's formula]{.idx},
$$ y(x, t) = \frac{1}{2}\left[y_0(x - vt) + y_0(x + vt)\right] + \frac{1}{2v}\int_{x - vt}^{x + vt} u_0(x')\,\mathrm{d}x' . $$ {#eq:weq-dalembert}
It holds on a string so long that its ends play no part. Chapter 7 adds the ends. The first term says that the shape at the start splits into two halves, one moving each way. The second term says that the velocity at the start builds up a displacement from all the points within the distance $vt$.

::: lean der:weq-initial
Lean checks this derivation for $v \ne 0$, for functions $f$ and $g$ with the derivatives $f'$ and $g'$ at each point, and for a continuous $u_0$. From the two conditions at $t = 0$, for all $x$, it shows @eq:weq-dalembert for $f(x - vt) + g(x + vt)$ at each $x$ and $t$. The integral is the integral of Mathlib. The form @eq:weq-general is an assumption here.
:::

## A plucked string

Pull a long string aside at one point into a triangle, hold it at rest, and let it go. Then $u_0 = 0$, and @eq:weq-dalembert gives two copies of the triangle at half the height, one moving to the left and one to the right. @fig:weq-pluck-split shows them.

::: figure fig:weq-pluck-split {fig=m2-06-pluck-split width=1 interactive=weq-dalembert}
A long string pulled into a triangle of height $h$ and half-width $w$, let go from rest, at four times. The string (dark) is the sum of two half-size triangles (dashed) that move apart at $v$. Look at the flat top in the second row.
:::

::: example ex:weq-pluck (A plucked rope)
A long rope carries waves at $v = \qty{10}{m/s}$. Its middle is pulled up into a triangle of height $h = \qty{4.0}{cm}$ and half-width $w = \qty{0.50}{m}$, and let go from rest at $t = 0$. (a) Describe the shape at $t = \qty{0.025}{s}$. (b) When does the middle point first come back to $y = 0$? (c) Where are the two pulses at $t = \qty{0.10}{s}$?

*Solution.* The two half triangles have the height $h/2 = \qty{2.0}{cm}$ and move apart at \qty{10}{m/s}. (a) At $t = \qty{0.025}{s}$ each has moved $vt = \qty{0.25}{m} = w/2$. For $|x| < w/2$ both are present. One rises with $x$ and the other falls at the same rate, so their sum is flat: the string has a flat top at \qty{2.0}{cm} from $x = \qty{-0.25}{m}$ to $x = \qty{0.25}{m}$. Outside it, the string falls in a straight line to zero at $x = \pm(w + vt) = \pm\qty{0.75}{m}$. (b) The middle comes to zero when both halves have left it, at $vt = w$, so $t = (\qty{0.50}{m})/(\qty{10}{m/s}) = \qty{0.050}{s}$. (c) At the time \qty{0.10}{s} the peaks are at $x = \pm v \times \qty{0.10}{s} = \pm\qty{1.0}{m}$, and the string is straight and at rest for $|x| < w$.

*Check.* The area under the string should not change, since each half carries half of it away. At the start it is $hw = \qty{0.040}{m} \times \qty{0.50}{m} = \qty{0.020}{m^2}$. At \qty{0.025}{s} the trapezoid has the top \qty{0.50}{m}, the base \qty{1.50}{m} and the height \qty{0.020}{m}, so its area is $\frac{1}{2}(\qty{0.50}{m} + \qty{1.50}{m}) \times \qty{0.020}{m} = \qty{0.020}{m^2}$.
:::

## A struck string

Now let the string be straight at the start, and give a part of it a velocity, as a [piano hammer]{.idx key="piano!hammer"} does. Let $y_0 = 0$, and let $u_0 = u$ for $|x| < \ell$ and zero elsewhere. Only the integral of @eq:weq-dalembert is left. It is $u/(2v)$ times the length of the part of the interval from $x - vt$ to $x + vt$ that lies inside $|x| < \ell$.

At the middle, $x = 0$, the interval is $2vt$ long and lies inside the struck part until $vt = \ell$. So the middle rises at the steady speed $u$: $y(0, t) = (u/2v) \times 2vt = ut$. After $vt = \ell$ the interval holds the whole struck part, of length $2\ell$, and $y(0, t) = u\ell/v$ for all later times. @fig:weq-hit shows the result. A flat top at the height $u\ell/v$ widens to both sides at the speed $v$, and ramps of width $2\ell$ join it to the string at rest. The string does not come back down. A string so long that its ends play no part keeps the displacement that the hammer gave it.

::: figure fig:weq-hit {fig=m2-06-hit width=0.85}
A straight string at rest whose middle part, of length $2\ell$, is given the upward speed $u$ at $t = 0$ (the arrows), at four times. See how the middle rises and then stops, and how the flat top widens.
:::

## Where a signal can reach

The lines $x - vt = \text{constant}$ in the plane of $x$ and $t$ are the paths along which $f$ keeps its value. The lines $x + vt = \text{constant}$ do the same for $g$. They are the [characteristics]{.idx key="characteristics of the wave equation"} of the wave equation.

@eq:weq-dalembert says that $y(x_0, t_0)$ needs $y_0$ at the two points $x_0 \pm vt_0$ and $u_0$ between them, and nothing else (@fig:weq-characteristics (a)). In the other direction, a disturbance in a short piece near $x_1$ reaches the point $x$ only after the time $|x - x_1|/v$ (@fig:weq-characteristics (b)). No signal moves along the string faster than $v$. A tug on one end of a long rope is felt at the other end only after the time $L/v$, and not at once as in the ideal rope of M1, which has no mass.

::: figure fig:weq-characteristics {fig=m2-06-characteristics width=1 interactive=weq-characteristics}
The two families of lines $x - vt = \text{constant}$ and $x + vt = \text{constant}$ (light grey) in the plane of $x$ and $t$. (a) The displacement at one point and one time depends on the start only on the shaded interval. (b) A short piece of string at the start affects only the shaded wedge.
:::

::: check chk:weq-dalembert
1. Which way, and at what speed, does the shape $y = A\,e^{-(x + 3t)^2}$ move, with $x$ in metres and $t$ in seconds?
2. Show by the chain rule that $y = (x - vt)^3$ solves the wave equation.
3. A long string with $v = \qty{20}{m/s}$ is struck at $x = 0$. When does the point at $x = \qty{3.0}{m}$ first move?
4. The hammer of @fig:weq-hit gives the string the momentum $2\mu\ell u$. At a late time, which parts of the string move, and how fast? Show that they carry the same momentum.
:::
