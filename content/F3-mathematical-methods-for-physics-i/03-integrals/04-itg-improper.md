---
title: Improper integrals
---

A rocket lifts a payload away from the Earth. The pull of the Earth falls as $1/r^2$ with the distance $r$ from its centre, but it never stops. At every distance there is some force left to work against. So the integral of the work runs over an infinite range. Is the work infinite too?

## The work to escape

Let the payload have the mass $m$, and let the Earth have the mass $M$ and the radius $R$. The force of gravity on the payload at the distance $r$ is $GMm/r^2$, toward the centre. The engine must do the work against it. To lift the payload from the ground to the distance $r_1$, by @eq:itg-ftc with the antiderivative $-1/r$ of $1/r^2$,
$$ W(r_1) = \int_R^{r_1} \frac{GMm}{r^2}\,\mathrm{d}r = GMm \Bigl[ -\frac{1}{r} \Bigr]_R^{r_1} = GMm \Bigl( \frac{1}{R} - \frac{1}{r_1} \Bigr) . $$
Here $GMm/r^2$ is in newtons and $\mathrm{d}r$ in metres, so $W$ is in joules. As $r_1$ grows, the term $1/r_1$ shrinks to zero, and $W(r_1)$ tends to $GMm/R$. The work stays finite, even though the path has no end. Most of it is done near the Earth: half of it between $R$ and $2R$, and nine tenths of it below $10R$.

An integral over an infinite range is an improper integral. It means the limit of the integrals over finite ranges:
$$ \int_a^\infty f(x)\,\mathrm{d}x = \lim_{X \to \infty} \int_a^X f(x)\,\mathrm{d}x . $$ {#eq:itg-improper}
If the limit is a finite number, the integral converges. If the integrals from $a$ to $X$ grow without limit, or never settle, the integral diverges. An integral is also called improper when the integrand grows without limit at a point, as in @ex:itg-quarter-period at $x = A$. There you cut a small piece off the range at that point, and let the piece shrink to zero.

::: figure fig:itg-escape {fig=f3-03-escape width=0.8}
The pull of the Earth on a payload of \qty{1000}{kg}, against the distance from the centre of the Earth in units of its radius. The shaded area from the ground on is the work to escape. The curve falls as $1/r^2$, so the area beyond $r_1$ shrinks as $1/r_1$.
:::

::: example ex:itg-escape (The work to escape the Earth)
Find the work to take a payload of \qty{1000}{kg} from the ground infinitely far from the Earth. Count the work against gravity and nothing else, with $GM = \const{GM_E}$ and $R = \const{R_E_mean}$. What speed must the payload have at the ground to escape with no engine?

*Estimate.* Near the ground the force is $mg$, about \qty{9.8e3}{N}. It falls off over a distance of about $R$, so the work is about $mgR$, near \qty{6e10}{J}.

*Integral.* By @eq:itg-improper and the integral above,
$$ W = \int_R^\infty \frac{GMm}{r^2}\,\mathrm{d}r = \frac{GMm}{R} , $$ {#eq:itg-escape-work}
and
$$ \frac{GM}{R} = \frac{\const{GM_E}}{\const{R_E_mean}} = \qty{6.25647e7}{J/kg} , \qquad W = m\frac{GM}{R} = \qty{6.256e10}{J} . $$
*Speed.* With no engine, the kinetic energy at the ground must pay for this work: $\tfrac12 mv^2 = GMm/R$, so
$$ v_\text{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{2 \times \qty{6.25647e7}{J/kg}} = \qty{11186}{m/s} . $$
*Check.* $GM/R^2$ is the pull per unit mass at the ground, $g$, so $GMm/R = mgR$, as the estimate said. The mass of the payload cancels in the speed: a pebble and a ship need the same \qty{11.19}{km/s}. The units of $GM/R$ are $\mathrm{m^3\,s^{-2}}/\mathrm{m} = \mathrm{m^2/s^2} = \mathrm{J/kg}$.
:::

## When is the total finite?

The force of gravity falls as $1/r^2$, and its integral converges. Would a force that falls more slowly give a finite work too? Take the powers $x^{-p}$ from $x = 1$ on, as in @fig:itg-power-tails. For $p \ne 1$, the antiderivative of $x^{-p}$ is $x^{1-p}/(1 - p)$, and
$$ \int_1^X x^{-p}\,\mathrm{d}x = \frac{X^{1-p} - 1}{1 - p} , \qquad \int_1^X \frac{\mathrm{d}x}{x} = \ln X . $$ {#eq:itg-power}
For $p > 1$, the power $X^{1-p}$ shrinks to zero as $X$ grows, and the integral tends to $1/(p - 1)$. For $p < 1$, the power grows without limit, and so does the integral. The case $p = 1$ is on the border, and it diverges too, as the logarithm grows without limit, though slowly. So
$$ \int_1^\infty x^{-p}\,\mathrm{d}x = \frac{1}{p - 1} \quad \text{for } p > 1 , \qquad \text{and it diverges for } p \le 1 . $$ {#eq:itg-p-test}

| Upper limit $X$ | 10 | 100 | 1000 | $\infty$ |
| --- | --- | --- | --- | --- |
| $p = 0.5$: $2(\sqrt{X} - 1)$ | 4.32 | 18.0 | 61.2 | diverges |
| $p = 1$: $\ln X$ | 2.30 | 4.61 | 6.91 | diverges |
| $p = 2$: $1 - 1/X$ | 0.900 | 0.990 | 0.999 | 1 |

The table shows why numbers from a computer do not settle the question. The logarithm grows by 2.30 for each factor of 10 in $X$, and at $X = 1000$ it is still less than 7. You cannot tell from a few values that it never stops. The formula tells you.

::: figure fig:itg-power-tails {fig=f3-03-power-tails width=1 interactive=improper-limit}
The functions $x^{-1/2}$, $x^{-1}$ and $x^{-2}$ from $x = 1$ to the upper limit $X = 10$, with the area under each. (a) The curves on linear axes: all three fall toward zero. (b) The area from 1 to $X$ against $X$, up to $X = 1000$. Only the area under $x^{-2}$ levels off.
:::

Many integrals of physics are not powers, but they behave like a power far out. Compare the integrand with $x^{-p}$ for large $x$: if it falls at least as fast as $x^{-p}$ with some $p > 1$, the integral converges. An exponential $e^{-x}$ falls faster than any power, and its integrals to infinity converge. Gravity with $p = 2$ converges, so a payload can escape. A force that fell as $1/r$ would hold every payload, however fast.

The same test works near a point where the integrand grows without limit. Near $x = 0$, the area under $x^{-p}$ from 0 to 1 is $1/(1 - p)$ for $p < 1$, and it diverges for $p \ge 1$. Now the slow powers converge. In @ex:itg-quarter-period the integrand behaves like $(A - x)^{-1/2}$ near the end. With $p = \tfrac12$ the time is finite, and the body reaches the end.

## The field of a long wire

A straight wire carries the charge $\lambda$ per unit length, and it is so long that its ends are far away. What is the electric field at the distance $d$ from it? Put the wire on the $x$ axis, and the point $P$ at the distance $d$ from the origin (@fig:itg-infinite-line a). The element at $x$ has the charge $\lambda\,\mathrm{d}x$, and its distance from $P$ is $\sqrt{x^2 + d^2}$. Its field at $P$ has the size $\lambda\,\mathrm{d}x/(4\pi\varepsilon_0(x^2 + d^2))$. The part along the wire cancels with that of the element at $-x$, and the part toward $P$ is the size times $d/\sqrt{x^2 + d^2}$. So
$$ E = \frac{\lambda d}{4\pi\varepsilon_0} \int_{-\infty}^{\infty} \frac{\mathrm{d}x}{(x^2 + d^2)^{3/2}} = \frac{\lambda d}{4\pi\varepsilon_0} \Bigl[ \frac{x}{d^2\sqrt{x^2 + d^2}} \Bigr]_{-\infty}^{\infty} = \frac{\lambda d}{4\pi\varepsilon_0} \cdot \frac{2}{d^2} = \frac{\lambda}{2\pi\varepsilon_0 d} , $$ {#eq:itg-line-field}
with the antiderivative from the table of @sec:itg-techniques. At both ends, $x/\sqrt{x^2 + d^2}$ tends to $\pm 1$. The integrand falls as $\lvert x \rvert^{-3}$, with $p = 3$, so the integral converges, and the far parts of the wire add little. The integral is in $\mathrm{m^{-2}}$, and the factor in front brings it to newtons per coulomb.

::: figure fig:itg-infinite-line {fig=f3-03-infinite-line width=1}
(a) A long charged wire, an element $\lambda\,\mathrm{d}x$ at $x$, and its field at the point $P$ at the distance $d$. The part of the field along the wire cancels with that of the element at $-x$. (b) The integrand of @eq:itg-line-field against $x/d$. The shaded area between $-5d$ and $5d$ is 98 percent of the whole.
:::

::: example ex:itg-line-field (The field of a charged wire)
A long wire carries \qty{5.0}{nC/m}. Find the field at \qty{0.20}{m} from it. How long must a real wire be for the formula to hold to 2 percent?

*Field.* By @eq:itg-line-field with $\varepsilon_0 = \const{epsilon_0}$,
$$ E = \frac{\qty{5.0e-9}{C/m}}{2\pi \times \const{epsilon_0} \times \qty{0.20}{m}} = \qty{449.4}{N/C} . $$
*Length.* A wire from $-L$ to $L$ gives the bracket of @eq:itg-line-field between $-L$ and $L$, that is $2L/(d^2\sqrt{L^2 + d^2})$ in place of $2/d^2$. The ratio is $L/\sqrt{L^2 + d^2}$. For $L = 5d$ it is $5/\sqrt{26} = 0.981$. So a wire of \qty{2.0}{m}, with the point opposite its middle at \qty{0.20}{m}, gives 98 percent of the field of an endless wire.

*Check.* The field falls as $1/d$, more slowly than the $1/d^2$ of a point charge, because a farther point sees more of the wire. Gauss's law in E1 gives the same field from a cylinder round the wire. The units: C/m over F/m times m is C/(F m) = V/m = N/C.
:::

## When the answer is infinite

Now try the potential of the same wire, the work per unit charge to bring a test charge from far away to $P$. The element at $x$ gives $\lambda\,\mathrm{d}x/(4\pi\varepsilon_0\sqrt{x^2 + d^2})$. Far out the integrand falls as $1/\lvert x \rvert$, with $p = 1$, and the integral diverges. The potential of an endless wire, measured from infinity, is infinite.

The infinity does not mean that the physics fails. An endless wire holds an endless charge, and no real wire does. What you can measure is the difference of the potential between two points, at the distances $d_1$ and $d_2$ from the wire. The difference of the two integrands falls as $\lvert x \rvert^{-3}$ far out, so its integral converges (@fig:itg-log-potential), and it gives
$$ V(d_1) - V(d_2) = \frac{\lambda}{2\pi\varepsilon_0} \ln\frac{d_2}{d_1} , $$ {#eq:itg-line-potential}
the integral of the field of @eq:itg-line-field from $d_1$ to $d_2$. A field in V/m over a distance in metres gives volts. A divergent integral in physics most often tells you that the model left something out. It may be the ends of the wire, the size of a charge, or the point from which you measure. Find what was left out, and ask a question that does not depend on it.

::: figure fig:itg-log-potential {fig=f3-03-log-potential width=0.8}
The integrands of the potential of a long wire at the distances $d_1$ and $d_2 = 2d_1$, against $x/d_1$. Each one falls as $1/x$, and its area diverges. Their difference falls as $1/x^3$, and its area is finite.
:::

::: check chk:itg-improper
1. Find $\int_0^\infty e^{-t/\tau}\,\mathrm{d}t$, and explain the answer in the words of radioactive decay.
2. Find $\int_1^\infty x^{-3}\,\mathrm{d}x$. Does $\int_1^\infty x^{-0.9}\,\mathrm{d}x$ converge?
3. Find the work to lift \qty{1.0}{kg} from the ground to the height $R$ above the ground, with the numbers of @ex:itg-escape. What fraction of the work to escape is it?
:::
