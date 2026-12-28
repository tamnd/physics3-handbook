---
title: A response that waits
---

The cord and the wire had a condition at each end, and a load anywhere was felt everywhere, on both sides of it. Time is not like that. A car that a passenger gets into at noon does not sink at a minute to twelve. The conditions of a problem in time are both at the start, and the Green's function built on them is zero before the load. This section builds it with the recipe of the last section, finds that it is the impulse response of Chapter 4, and uses it to ask how far a car sinks when someone gets in.

## Both conditions at the start

Take the damped oscillator of Chapter 4, @eq:dlt-oscillator, at rest until the force begins. Its Green's function $G(t, t')$ is the motion under a unit kick at the time $t'$:
$$ m\ddot{G} + 2m\gamma\dot{G} + m\omega_0^2 G = \delta(t - t') , \qquad G = \dot{G} = 0 \ \text{at the start} . $$
Build it as the tent was built, one piece on each side of the load. Before $t'$ there is no force, and $G$ must be a free motion that starts at rest. The only such motion is $G = 0$. So the left piece is fixed by the conditions at the start, as $u_1$ was fixed by the left end. The right piece is a free motion as well, but no condition at a later time is there to fix it. The two joining conditions do it instead. $G$ is continuous at $t'$, so it starts from $0$, and integrating the equation over a short interval round $t'$ gives the jump $m\bigl[\dot{G}(t'^+) - \dot{G}(t'^-)\bigr] = 1$. These are the starting values @eq:dlt-jump of a kick, and the free motion with them is the damped sine of @eq:dlt-impulse-response, started at $t'$:
$$ G(t, t') = \Theta(t - t')\,\frac{e^{-\gamma(t - t')}\sin\omega_\mathrm{d}(t - t')}{m\,\omega_\mathrm{d}} = h(t - t') . $$ {#eq:grn-causal}
The Green's function of a problem in time and its impulse response are one and the same thing. The response to any force is the sum of the rings, the convolution @eq:dlt-convolution, and the transform of $G$ is the transfer function of Chapter 5, @eq:lpl-h. A Green's function with this property, zero until the load acts, is called causal, and the response it gives, which comes only after its cause, is a **retarded response**.

Two things are new next to the cord. First, $G$ depends on $t$ and $t'$ only through $t - t'$. The oscillator is the same at every moment, so a kick an hour later gives the same ring an hour later. The cord is not the same at every place: the nails stand at $0$ and $L$, and a tent near a nail is lower than one at the middle. Second, $G$ is not symmetric. A kick at $t'$ moves the mass at a later time $t$, but $G(t', t)$, the effect at $t'$ of a kick at the later $t$, is zero. Reciprocity needed the same conditions at both ends of the interval, so that the end values in @eq:stl-green cancel. Here both conditions sit at the start, and at the far end the motion is free. The damper breaks the symmetry as well: its term in $\dot{G}$ keeps the equation from having the form of Chapter 8 as it stands, like the motion of the drawn wire. @fig:grn-causal shows $G$ read both ways.

::: figure fig:grn-causal {fig=f4-11-causal width=1}
The causal Green's function @eq:grn-causal of the car corner of @ex:grn-car, in millimetres per newton second. (a) As a function of $t$, for a kick at $t' = \qty{0.2}{s}$: zero before the kick, then the damped ring with the period \qty{0.87}{s}. (b) As a function of $t'$, for the moment $t = \qty{1.5}{s}$ (dashed line): the weight with which a force at $t'$ counts at $t = \qty{1.5}{s}$. Forces in the last half second count most, and those about \qty{0.6}{s} back count with a minus sign. A force after \qty{1.5}{s} has not acted yet and counts zero.
:::

## A passenger gets in

::: example ex:grn-car (Sitting down in a car)
A passenger of \qty{75}{kg} gets into a car. Take it that the corner under her seat carries all of her weight, so that the answer is on the large side. With her in it, the corner moves as a mass $m = \qty{350}{kg}$ on its spring, which bounces at $f_0 = \qty{1.2}{Hz}$, and the damper gives $\gamma = 0.30\,\omega_0$. How far does the corner sink if her weight comes on at once, and if it comes on steadily over \qty{0.2}{s} or over \qty{1.0}{s}?

*Estimate.* Her weight is $F_0 = \qty{75}{kg}\times\qty{9.81}{m/s^2} = \qty{736}{N}$, and the spring has $k = m\omega_0^2 = \qty{350}{kg}\times(2\pi\times\qty{1.2}{Hz})^2 = \qty{1.99e4}{N/m}$. In the end the corner sits $F_0/k = \qty{3.7}{cm}$ lower. A sudden load on a spring with no damper would carry it to twice that, \qty{7.4}{cm}, and back. The damper takes some of the overshoot, so the deepest point lies between \qty{3.7}{cm} and \qty{7.4}{cm}. A slow load overshoots less.

*Solution.* The numbers of the oscillator are $\omega_0 = \qty{7.540}{s^{-1}}$, $\gamma = \qty{2.262}{s^{-1}}$ and $\omega_\mathrm{d} = \omega_0\sqrt{1 - 0.30^2} = \qty{7.193}{s^{-1}}$. A sudden load is the step $F_0\,\Theta(t)$. The Green's function adds up its kicks into $x(t) = F_0\,s(t)$, where $s$, the running integral of $G$, is the answer to a unit step of @ex:dlt-square-push. The corner is deepest when it stops, $\dot{x} = F_0\,G(t, 0) = 0$, which happens first at $\omega_\mathrm{d}t = \pi$, at $t = \qty{0.437}{s}$. There $\cos\omega_\mathrm{d}t = -1$ and $\sin\omega_\mathrm{d}t = 0$, and
$$ x_\mathrm{max} = \frac{F_0}{k}\bigl(1 + e^{-\pi\gamma/\omega_\mathrm{d}}\bigr) = \qty{3.70}{cm}\times(1 + 0.372) = \qty{5.07}{cm} . $$
A load that grows steadily over the time $\tau$ is a row of small steps, each of the size $F_0\,\mathrm{d}t'/\tau$, spread from $t' = 0$ to $t' = \tau$. The corner adds their answers:
$$ x(t) = \frac{F_0}{\tau}\int_0^{\tau} s(t - t')\,\mathrm{d}t' . $$
A program works this out and finds the deepest point. For $\tau = \qty{0.2}{s}$ it is \qty{4.95}{cm}, at $t = \qty{0.54}{s}$. For $\tau = \qty{1.0}{s}$ it is \qty{3.95}{cm}, at $t = \qty{1.27}{s}$. Dropping in costs \qty{1.4}{cm} of extra travel. Sitting down in \qty{0.2}{s} saves only \qty{1}{mm} of it, but sitting down in a second saves most of it.

*Check.* The final value theorem @eq:lpl-final-value gives the end. The force has the transform $F_0$ divided by the transform variable, so the transform of $x$ times that variable is $F_0$ times the transfer function @eq:lpl-h. When the variable goes to zero, only the constant term $m\omega_0^2$ of the denominator is left, and the transfer function goes to $1/(m\omega_0^2)$. So the corner ends at $F_0/(m\omega_0^2) = F_0/k$, the \qty{3.70}{cm} of the estimate. The load over \qty{0.2}{s} can be checked by a rule of the undamped spring. There the small steps of a ramp start rings at different times, which partly cancel and leave a ring smaller by the factor $\sin(\omega_0\tau/2)/(\omega_0\tau/2) = 0.908$. With that factor on the overshoot, $1 + 0.908\times 0.372 = 1.338$, which is $\qty{4.95}{cm}/\qty{3.70}{cm}$.
:::

::: figure fig:grn-car {fig=f4-11-car width=1}
The corner of @ex:grn-car sinking under a passenger of \qty{75}{kg}, in centimetres against the time in seconds. (a) The load, $F_0 = \qty{736}{N}$, put on at once (accent), steadily over \qty{0.2}{s} (dashed) and over \qty{1.0}{s} (dotted). (b) The answers. The sudden load carries the corner to \qty{5.07}{cm} at \qty{0.44}{s}, the one over \qty{0.2}{s} to \qty{4.95}{cm} and the one over \qty{1.0}{s} to \qty{3.95}{cm}. All three settle at $F_0/k = \qty{3.70}{cm}$ (thin line).
:::

How fast is sudden? @fig:grn-overshoot answers by the deepest point against the time $\tau$ that the load takes. The scale for $\tau$ is the period of the ring, $T_\mathrm{d} = 2\pi/\omega_\mathrm{d} = \qty{0.87}{s}$. A load that comes on within a tenth of a period acts as a step. One that takes half a period loses more than a third of the overshoot, and one that takes a period or more loses most of it. The rule is the one of the kicks in Chapter 4: what the corner does after the load depends on how much of the load falls within one ring. The suspension of a car is made with this in mind. A pothole lasts a few hundredths of a second and hits the wheel as a kick, while the body, ringing near \qty{1}{Hz}, should feel the slow rise and fall of the road and little else [@gillespie1992].

::: figure fig:grn-overshoot {fig=f4-11-overshoot width=0.8}
The deepest point of the corner of @ex:grn-car, divided by $F_0/k$, against the time $\tau$ over which the load comes on, in units of the period $T_\mathrm{d} = \qty{0.87}{s}$. It is $1.372$ for a sudden load, $1.338$ for \qty{0.2}{s}, $1.231$ for half a period and $1.073$ for a whole period (dots). The dashed line is the corner with no damper, $1 + \lvert\sin(\pi\tau/T_0)\rvert/(\pi\tau/T_0)$, which overshoots to twice the end for a sudden load and does not overshoot at all when $\tau$ is its own whole period $T_0 = 2\pi/\omega_0 = \qty{0.83}{s}$.
:::

::: check chk:grn-causal
1. Why is $G(t, t') = 0$ for $t < t'$? Which condition of the problem makes it so?
2. The Green's function of the cord depends on $x$ and $x'$ apart, the one of the oscillator only on $t - t'$. What in the two problems makes the difference?
3. A spring with no damper, $k = \qty{2.0e4}{N/m}$, gets a sudden load of \qty{500}{N}. How far down does it go at its deepest?
:::
