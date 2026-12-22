---
title: A push of no length
---

How much does the shape of a short push matter? A bat hits a ball, a hammer hits a nail, a pencil taps a glass. In each case the force rises and falls within a time far shorter than anything we watch afterwards. The motion after the push depends on one number of the force, and this section finds which one. The answer leads to a pulse that is narrower than any real one but has the same area: the Dirac delta.

## Impulse

A force $F(t)$ acts on a body from the time $t_1$ to the time $t_2$. By Newton's second law the momentum changes by
$$ \Delta p = \int_{t_1}^{t_2} F(t)\,\mathrm{d}t = J , $$ {#eq:dlt-impulse}
the impulse of the force (M1, Chapter 5). The integral is the area under the curve of $F$ against $t$. Many forces share the same area, whether weak and long or strong and short, and whether a rectangle, a triangle or half a sine. Each one changes the momentum by the same $J$.

The body hardly moves while a short push acts. If the push lasts $\tau$ and leaves the speed $\Delta v$, the body moves at most about $\Delta v\,\tau$ during the push. For a pencil that leaves a glass at \qty{1}{m/s} after \qty{1}{ms}, that is \qty{1}{mm}. So during a short push the position stays put while the momentum jumps by $J$. Afterwards the body moves under the other forces, starting from the new momentum. The shape of the push has dropped out, and only its area matters.

::: example ex:dlt-tap (The force of a tap)
The rubber end of a pencil of \qty{5.0}{g} hits a glass at \qty{1.0}{m/s} and bounces back at \qty{1.0}{m/s}. The contact lasts \qty{1.0}{ms}. Find the impulse on the glass and the mean force. Find the peak force if the force has the shape of a rectangle, of half a sine and of a triangle.

*Estimate.* The momentum of the pencil turns round, so the impulse is about twice $\qty{5}{g} \times \qty{1}{m/s}$, that is \qty{0.01}{N s}. Spread over \qty{1}{ms} that is a force of about \qty{10}{N}, the weight of a litre of water.

*Solution.* The momentum of the pencil changes from $mv$ to $-mv$, so the glass gives it the impulse $-2mv$. By Newton's third law the glass receives
$$ J = 2mv = 2 \times \qty{5.0e-3}{kg} \times \qty{1.0}{m/s} = \qty{0.010}{N s} . $$
The mean force over $\tau = \qty{1.0}{ms}$ is $J/\tau = \qty{10}{N}$. A rectangle has its height equal to the mean, \qty{10}{N}. Half a sine, $F_0\sin(\pi t/\tau)$ for $0 < t < \tau$, has the area $2F_0\tau/\pi$, so $F_0 = \pi J/2\tau = \qty{15.708}{N}$. A triangle has the area $F_0\tau/2$, so $F_0 = 2J/\tau = \qty{20}{N}$.

*Check.* The three shapes have the same area, \qty{0.010}{N s}, and the peak is larger where the shape is narrower at the top. The lead end of the same pencil touches for \qty{0.10}{ms}, so it needs ten times the force for the same impulse. The peak of half a sine is then \qty{157}{N}, as in @fig:dlt-opening.
:::

::: figure fig:dlt-tap-shapes {fig=f4-04-tap-shapes width=0.8}
Three models of the force of the tap of @ex:dlt-tap against time, each with the impulse \qty{0.010}{N s} in \qty{1.0}{ms}. They are a rectangle of \qty{10}{N} (ink), half a sine with the peak \qty{15.7}{N} (accent) and a triangle with the peak \qty{20}{N} (dashed). The three areas are equal.
:::

## Narrow pulses of fixed area

Can we make the push shorter and shorter while keeping its area? Take a pulse of the area $1$, and squeeze it in time by a factor while raising it by the same factor. The area stays $1$, the width shrinks and the peak grows. Three such families are
$$ \delta_\varepsilon(x) = \frac{1}{\varepsilon\sqrt{2\pi}}\,e^{-x^2/2\varepsilon^2} , \qquad \frac{1}{\varepsilon}\ \text{for}\ |x| < \frac{\varepsilon}{2} , \qquad \frac{\varepsilon/\pi}{x^2 + \varepsilon^2} , $$ {#eq:dlt-families}
the Gaussian, the rectangle and the Lorentzian, each with the area $1$ for every width $\varepsilon$. As $\varepsilon$ shrinks, each one is taller and narrower (@fig:dlt-narrow-pulses). At any fixed $x \ne 0$ each one falls to zero, while at $x = 0$ each one grows without bound.

::: figure fig:dlt-narrow-pulses {fig=f4-04-narrow-pulses width=1 interactive=narrow-pulses}
Narrow pulses of fixed area. (a) The Gaussian $\delta_\varepsilon$ of @eq:dlt-families for $\varepsilon = 1$, $0.5$, $0.25$ and $0.125$, with the peaks $0.399$, $0.798$, $1.596$ and $3.192$. (b) Their running areas from $-\infty$ to $x$: each curve rises from $0$ to $1$, and the rise is steeper for the narrower pulse. In the moving figure, the slider sets $\varepsilon$, and the integral against $\cos x$ nears $\cos 0 = 1$ as the pulse narrows.
:::

The limit is not a function: no function is zero everywhere but at one point and still has the area $1$. What the family does have is a limit of its integrals against any smooth function $f$. Over the width of a narrow pulse, $f$ hardly changes, so
$$ \int_{-\infty}^{\infty} f(x)\,\delta_\varepsilon(x)\,\mathrm{d}x \approx f(0)\int_{-\infty}^{\infty}\delta_\varepsilon(x)\,\mathrm{d}x = f(0) , $$
and the error goes to zero with $\varepsilon$. The Dirac delta $\delta(x)$ is the name for this limit. It is written inside integrals as if it were a function, with the rule
$$ \int_{-\infty}^{\infty} f(x)\,\delta(x - a)\,\mathrm{d}x = f(a) $$ {#eq:dlt-sift}
for every $f$ that is continuous at $a$. This is the sifting rule: the delta picks the value of $f$ at the one point where it sits (@fig:dlt-sifting). With $f = 1$ it gives the area $1$. @sec:dlt-distributions says what kind of object the delta is.

::: example ex:dlt-sift-three (Three pulses, one limit)
Compute $\int\cos x\,\delta_\varepsilon(x)\,\mathrm{d}x$ for the three families of @eq:dlt-families, for $\varepsilon = 0.3$ and $\varepsilon = 0.1$. Which one comes closest to the limit $\cos 0 = 1$?

*Estimate.* Near $0$, $\cos x \approx 1 - x^2/2$, so each integral is $1$ less half the mean of $x^2$ under the pulse. The pulse with the widest spread of $x^2$ is the farthest from $1$.

*Solution.* For the Gaussian, the transform @eq:ftr-gaussian at $\omega = 1$ gives $\int\cos x\,e^{-x^2/2\varepsilon^2}\,\mathrm{d}x = \varepsilon\sqrt{2\pi}\,e^{-\varepsilon^2/2}$, so the integral is $e^{-\varepsilon^2/2}$: $0.955997$ for $\varepsilon = 0.3$ and $0.995012$ for $\varepsilon = 0.1$. For the rectangle, $(1/\varepsilon)\int_{-\varepsilon/2}^{\varepsilon/2}\cos x\,\mathrm{d}x = \sin(\varepsilon/2)/(\varepsilon/2)$: $0.996254$ and $0.999583$. For the Lorentzian, the residue at $x = i\varepsilon$ in @eq:ctr-cos-integral gives $e^{-\varepsilon}$: $0.740818$ and $0.904837$.

*Check.* All three tend to $1$. The rectangle is closest, since its mean of $x^2$ is $\varepsilon^2/12$, against $\varepsilon^2$ for the Gaussian. The Lorentzian is far behind: its tails fall only as $1/x^2$, so its error shrinks as $\varepsilon$ and not as $\varepsilon^2$.
:::

::: figure fig:dlt-sifting {fig=f4-04-sifting width=1}
The sifting rule as an area. (a) The function $f(x) = \cos x$ (ink), with the value $f(1) = \cos 1 = 0.5403$ (dot), and the Gaussian pulse $\delta_\varepsilon(x - 1)$ with $\varepsilon = 0.3$ (accent). (b) Their product, whose area (shaded) is $0.5165$, near $f(1)$. With $\varepsilon = 0.1$ the area is $0.5376$.
:::

## The units of the delta

What are the units of $\delta(x)$? The sifting rule with $f = 1$ says that $\int\delta(x)\,\mathrm{d}x = 1$, a pure number. So $\delta(x)$ has the units of $1/x$. A delta in time, $\delta(t)$, is in \unit{s^{-1}}. A delta in position, $\delta(x)$, is in \unit{m^{-1}}. The narrow pulses agree, since each one has the height $1/\varepsilon$ in the units of $1/x$.

So the force of a kick of impulse $J$ at the time $t_0$ is
$$ F(t) = J\,\delta(t - t_0) , $$ {#eq:dlt-kick}
in \unit{N s} times \unit{s^{-1}}, which is \unit{N}. Its integral over any time that holds $t_0$ is $J$. Writing a short push this way keeps its impulse, which sets the motion after it, and drops its shape, which does not. @sec:dlt-fourier says when a push is short enough for that, and the answer depends on the frequencies of the body that is pushed.

::: check chk:dlt-impulse
1. A push of \qty{40}{N} for \qty{0.05}{s} and a push of \qty{2000}{N} for \qty{1}{ms} act on the same body at rest. Which one leaves the body with more momentum?
2. Compute $\int_{-\infty}^{\infty}(x^2 + 3)\,\delta(x - 2)\,\mathrm{d}x$ and $\int_{0}^{5}e^{x}\,\delta(x + 1)\,\mathrm{d}x$.
3. A charge $q$ sits at $x = a$ on a line. In what units is $q\,\delta(x - a)$, and what does it describe?
:::
