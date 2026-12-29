---
title: Constant proper acceleration and the hyperbola
---

An accelerometer on a rocket reads the proper acceleration of the rocket (M1, @sec:accelerometer). The crew feels it as weight. Chapter 4 followed a rocket whose accelerometer reads $g$ all the time, and found its path from rapidities (@sec:lrt-rapidity). This section finds how the reading of the accelerometer relates to the acceleration in an inertial frame, along the motion and across it. It then draws the path of the rocket, and finds a line behind the rocket that no signal from beyond it ever crosses to reach the rocket.

## What an accelerometer reads at high speed

Let a body move at the speed $v$ along $x$ in the inertial frame $S$, with the acceleration $a = dv/dt$. Its proper acceleration $a_0$ is its acceleration in the inertial frame $S'$ in which it is at rest at that moment. Far from all masses there is no gravity, and the accelerometer reads $a_0$. At low speeds $a_0$ and $a$ are the same. At high speeds they differ, and the difference is not the same along the motion and across it.

::: derivation der:eqv-proper-acceleration (The proper acceleration along the motion and across it)
Let $S'$ move at $v$ along $x$, so that the body is at rest in $S'$ at the time $t$. A short time $dt'$ later, by the clocks of $S'$, the body has the small velocity $du'_x$ along $x$ and $du'_y$ along $y$ in $S'$. Its proper acceleration has the parts $du'_x/dt'$ and $du'_y/dt'$.

Find the velocity in $S$ with @eq:lrt-add-across, with $u'_x = du'_x$ and $u'_y = du'_y$. Along $x$, keep the first order in the small $du'_x$:

$$
u_x = \frac{v + du'_x}{1 + v\,du'_x/c^2} = v + \left( 1 - \frac{v^2}{c^2} \right) du'_x = v + \frac{du'_x}{\gamma^2} .
$$

So the speed along $x$ grows by $du_x = du'_x/\gamma^2$. Across, the denominator of @eq:lrt-add-across is $\gamma$ to the first order, and $du_y = du'_y/\gamma$.

The body is at rest in $S'$, so $dt'$ is a time of its own clock. In $S$ the same interval lasts $dt = \gamma\,dt'$ (@eq:tdl-dilation). Divide each change of velocity by $dt$:

$$
\frac{du_x}{dt} = \frac{1}{\gamma^3}\,\frac{du'_x}{dt'} , \qquad \frac{du_y}{dt} = \frac{1}{\gamma^2}\,\frac{du'_y}{dt'} .
$$

The proper acceleration is therefore

$$
a_{0\parallel} = \gamma^3 a_\parallel , \qquad a_{0\perp} = \gamma^2 a_\perp ,
$$ {#eq:eqv-proper-acceleration}

with $a_\parallel$ and $a_\perp$ the parts of the acceleration in $S$ along the velocity and across it.
:::

A body near the speed of light gains speed slowly in $S$ however hard it is pushed, since its speed stays below $c$. The factor $\gamma^3$ says how slowly. In its own frame the body accelerates as hard as its accelerometer says.

The muons of the storage ring of @sec:tdl-storage-ring move on a circle, so their acceleration is all across the motion. In the laboratory it is $v^2/r = \qty{1.3e16}{m/s^2}$. With $\gamma = 29.3$, @eq:eqv-proper-acceleration gives the proper acceleration $29.3^2 \times 1.3 \times 10^{16} = \qty{1.1e19}{m/s^2}$, about $10^{18}\,g$. That is the factor that @sec:tdl-storage-ring promised, and the muons keep time at that acceleration.

## The hyperbola

Now let the proper acceleration point along the motion and stay at $g$, as for the rocket of Chapter 4. The rate of change of $\gamma v$ is $d(\gamma v)/dt = (d(\gamma v)/dv)\,a$. The derivative of $\gamma v = v/\sqrt{1 - v^2/c^2}$ is $\gamma^3$, so @eq:eqv-proper-acceleration gives

$$
\frac{d(\gamma v)}{dt} = \gamma^3 a = g .
$$

From rest at $t = 0$, $\gamma v = gt$. The momentum of the rocket, $\gamma m v$, grows at the constant rate $mg$, as under the constant force of @eq:emc-constant-force. Solve for $v$:

$$
v = \frac{gt}{\sqrt{1 + g^2t^2/c^2}} .
$$ {#eq:eqv-speed}

At small times $v = gt$, as Newton has it. At large times $v$ nears $c$ and never reaches it. Integrate $v$ from rest at $x = 0$. The derivative of $\sqrt{1 + g^2t^2/c^2}$ is $(g^2t/c^2)/\sqrt{1 + g^2t^2/c^2}$, so

$$
x = \frac{c^2}{g}\left( \sqrt{1 + \frac{g^2t^2}{c^2}} - 1 \right) .
$$

Add $c^2/g$ to both sides and square. With $X = x + c^2/g$, the distance from a point $c^2/g$ behind the start,

$$
X^2 - c^2t^2 = \left( \frac{c^2}{g} \right)^2 .
$$ {#eq:eqv-hyperbola}

The world line is a hyperbola in the plane of $X$ and $ct$, the path that Chapter 4 found from rapidities (@eq:lrt-rocket). It is one of the hyperbolas of @fig:std-hyperbolas, drawn round the event $X = 0$, $t = 0$: the curve through the marks at the distance $c^2/g$ on the space axes of all frames whose origin is that event. A rocket of $g = \qty{9.81}{m/s^2}$ has $c/g = 0.9684$ year and $c^2/g = 0.9684$ light year.

::: example ex:eqv-09c (The time to reach 0.9c)
*Problem.* A rocket starts from rest and keeps the proper acceleration $g = \qty{9.81}{m/s^2}$. (a) How long does it take to reach $0.9c$ by the clock of the Earth? (b) How far from the Earth is it then? (c) How long does it take by the clock of the crew?

*Solution.* (a) At $0.9c$, $\gamma = 1/\sqrt{1 - 0.81} = 2.2942$ and $\gamma\beta = 2.0647$. By $\gamma v = gt$, $t = (c/g)\gamma\beta = 0.9684 \times 2.0647 = 1.999$ years.

(b) The square root in the formula for $x$ is $\sqrt{1 + (gt/c)^2} = \sqrt{1 + \gamma^2\beta^2} = \gamma$. So $x = (c^2/g)(\gamma - 1) = 0.9684 \times 1.2942 = 1.253$ light years.

(c) By @der:lrt-rocket the speed is $c\tanh(g\tau/c)$ after the time $\tau$ of the crew. So $g\tau/c = \operatorname{artanh} 0.9 = \tfrac{1}{2}\ln 19 = 1.4722$, and $\tau = 0.9684 \times 1.4722 = 1.426$ years.

*Check.* By Newton's rule $v = gt$, the rocket would reach $0.9c$ after $0.9 \times 0.9684 = 0.872$ year. The relativistic rocket takes more than twice as long by the clock of the Earth. Its crew ages 1.43 years, less than the 2.00 years of the Earth.
:::

The same rule takes a crew far. Let a rocket keep $g$ for the first half of a trip of \num{26000} light years, to the centre of the galaxy, and slow down at $g$ for the second half. Each half takes \num{13000} light years, so $\gamma - 1 = 13\,000/0.9684$ and $\gamma = 13\,425$ at the middle. By @der:lrt-rocket $g\tau/c = \operatorname{arcosh}\gamma = \ln(2\gamma) = 10.198$ for each half. The crew ages $2 \times 0.9684 \times 10.198 = 19.8$ years. On the Earth each half lasts $(c/g)\gamma\beta = 13\,001$ years, so the trip takes \num{26002} years there.

## The horizon

@fig:eqv-hyperbola draws the world line of the rocket. At large times it nears the line $X = ct$, the path of a flash of light that starts at the event $X = 0$, $t = 0$. The rocket never reaches that line, but it keeps ahead of every flash that starts on or behind it. Such a flash gains on the rocket all the time, since the rocket is slower than light, but the gap never closes. So no event on the line $X = ct$ or to the left of it can send a signal that reaches the rocket. The line is the horizon of the rocket.

::: figure fig:eqv-hyperbola {fig=r1-12-hyperbola width=1 interactive=eqv-rocket}
The world line of a rocket with the constant proper acceleration $g$, in the frame of the Earth, with $x$ and $ct$ in light years. The rocket starts from rest at the Earth, at the time zero. Its world line (accent) is a hyperbola that nears the dashed line $x = ct - c^2/g$, its horizon. The world line of the Earth is the vertical axis. A flash sent from the Earth at the time $0.5$ year reaches the rocket. A flash sent at the time $c/g = 0.968$ year runs along the horizon and never reaches it. Dots on the world line of the rocket mark each half year of its own clock.
:::

The horizon crosses the world line of the Earth at $x = 0$, $ct = c^2/g$, which is the time $c/g = 0.968$ year after the start. A message sent from the Earth before that time reaches the rocket, later and later. A message sent after it never does, though the rocket is then 0.40 light year away and moves at $0.71c$. The rocket can still see the Earth, by the light that the Earth sent before that time. It sees the clock of the Earth slow down and freeze at 0.968 year.

The horizon also has a place in the frame of the rocket. At each time $\tau$ of its clock, the line of the events that the rocket counts as simultaneous with that time passes through the event $X = 0$, $t = 0$. The rocket is then at the distance $c^2/g$ from that event, in its own frame. So the horizon is always 0.97 light year behind a rocket of $g$, by the rulers of the rocket. @exr:eqv-simultaneity shows it, and @sec:eqv-clocks uses the same event to fix the rates of the clocks at the two ends of a rocket.

::: check chk:eqv-acceleration
1. A proton moves at $0.6c$ and gains speed along its motion at \qty{1.0e15}{m/s^2} in the laboratory. What is its proper acceleration?
2. An electron moves on a circle at $0.8c$, with the acceleration \qty{1.0e17}{m/s^2} toward the centre in the laboratory. What does an accelerometer that rides with it read?
3. In @ex:eqv-09c, find the speed of the rocket after one year of the clock of the Earth.
4. A rocket keeps the proper acceleration $10g$. How long after the start does the Earth lose the chance to send it a message?
:::
