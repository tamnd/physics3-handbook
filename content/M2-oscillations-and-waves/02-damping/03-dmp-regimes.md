---
title: Weak, critical and strong damping
---

A guitar string should ring, a car should not bounce, and a door should close without a slam. Each of them needs its own amount of damping. The roots of @eq:dmp-roots give three kinds of motion, and this section names them and finds what each is good for.

## Three regimes

When $\gamma < 2\omega_0$ the roots are complex, and the motion is @eq:dmp-underdamped: an oscillation inside a shrinking envelope. This is **underdamped motion**, and in this book we also call it weak damping. A swing, a guitar string and a [tuning fork]{.idx} are underdamped.

When $\gamma > 2\omega_0$ both roots are real and negative, and the motion is a sum of two decaying exponentials,
$$ x(t) = C_+e^{s_+t} + C_-e^{s_-t} , \qquad s_\pm = -\frac{\gamma}{2} \pm \sqrt{\frac{\gamma^2}{4} - \omega_0^2} . $$ {#eq:dmp-overdamped}
There is no oscillation. This is **overdamped motion**, or strong damping. A pendulum in honey creeps back to the bottom and stops. For a release from rest at $x_0$, the conditions $C_+ + C_- = x_0$ and $s_+C_+ + s_-C_- = 0$ give
$$ x(t) = x_0\,\frac{s_-e^{s_+t} - s_+e^{s_-t}}{s_- - s_+} . $$

When $\gamma = 2\omega_0$ the two roots are equal, $s_+ = s_- = -\omega_0$. This border between the two regimes is **critical damping**. With $\gamma = b/m$ and $\omega_0 = \sqrt{k/m}$, the critical value of the drag constant is
$$ b_\mathrm{c} = 2\sqrt{km} . $$ {#eq:dmp-critical-b}
The ratio $b/b_\mathrm{c} = \gamma/2\omega_0$, the [damping ratio]{.idx}, says how far an oscillator is from critical damping. It is less than 1 for weak damping and more than 1 for strong damping.

With equal roots, $e^{s_+t}$ and $e^{s_-t}$ are the same function, and we need a second solution.

::: derivation der:dmp-critical (The motion at critical damping)
Let $\gamma = 2\omega_0$, so that @eq:dmp-standard is $\ddot{x} + 2\omega_0\dot{x} + \omega_0^2x = 0$. One solution is $e^{-\omega_0t}$. Try $x = Dte^{-\omega_0t}$, with $D$ a constant. Then
$$ \dot{x} = D(1 - \omega_0t)\,e^{-\omega_0t} , \qquad \ddot{x} = D(-2\omega_0 + \omega_0^2t)\,e^{-\omega_0t} , $$
and
$$ \ddot{x} + 2\omega_0\dot{x} + \omega_0^2x = D\left(-2\omega_0 + \omega_0^2t + 2\omega_0 - 2\omega_0^2t + \omega_0^2t\right)e^{-\omega_0t} = 0 . $$
So $te^{-\omega_0t}$ is a second solution, and every motion at critical damping is
$$ x(t) = (C + Dt)\,e^{-\omega_0t} . $$ {#eq:dmp-critical}
From rest at $x_0$, $C = x_0$ and $D = \omega_0x_0$, so $x = x_0(1 + \omega_0t)\,e^{-\omega_0t}$.
:::

::: lean der:dmp-critical
Lean checks that $x(t) = (C + Dt)\,e^{-\omega_0t}$ solves $\ddot{x} + 2\omega_0\dot{x} + \omega_0^2x = 0$ at each time, for all real $C$, $D$ and $\omega_0$. It also checks that $x = x_0(1 + \omega_0t)\,e^{-\omega_0t}$ has $x(0) = x_0$ and $\dot{x}(0) = 0$. Lean does not check that every motion at critical damping has the form @eq:dmp-critical.
:::

@fig:dmp-regimes shows the three regimes from the same start. The weak damping swings through zero and back. The strong damping creeps: at $\gamma = 5\omega_0$ it still has 9 % of its start at $t = 12/\omega_0$. Critical damping comes back first of the three, and it never crosses zero.

::: figure fig:dmp-regimes {fig=m2-02-regimes width=1 interactive=dmp-regimes}
The motion released from rest at $x_0$ for weak damping ($\gamma = 0.5\,\omega_0$), critical damping ($\gamma = 2\omega_0$) and strong damping ($\gamma = 5\omega_0$), against $\omega_0t$. Only the weak damping crosses zero.
:::

Why does more damping make the return slower? For strong damping the product of the roots is $s_+s_- = \omega_0^2$, by @eq:dmp-characteristic, and $s_- \approx -\gamma$ when $\gamma \gg \omega_0$. So the slow root is
$$ s_+ \approx -\frac{\omega_0^2}{\gamma} . $$
The fast exponential dies at once, and the motion creeps back at the rate $\omega_0^2/\gamma$, which falls as the damping grows. At $\gamma = 4\omega_0$ the exact slow root is $-0.268\,\omega_0$, and the rule gives $-0.25\,\omega_0$. You can see the reason in the forces. The spring pushes the block back with the force $-kx$, and the dashpot lets it move only at the speed $kx/b$. The stronger the dashpot, the slower the return.

## The fastest return

How soon is the block back? It never reaches zero exactly, so we ask when it comes within a small band round zero, say 2 % of $x_0$, and stays there. This is the [settling time]{.idx} $t_\mathrm{s}$. @fig:dmp-return-time plots it against $\gamma$, computed from the exact solutions.

::: figure fig:dmp-return-time {fig=m2-02-return-time width=1}
The settling time $t_\mathrm{s}$, after which the motion released from rest at $x_0$ stays within 2 % of $x_0$ of zero, in units of $1/\omega_0$, against $\gamma/\omega_0$. Critical damping settles at $\omega_0t_\mathrm{s} = 5.83$, the fastest of the motions that do not cross zero. Weak damping with $\gamma = 1.56\,\omega_0$ crosses zero once, overshoots by 2 %, and settles at $3.6$.
:::

To the right of critical damping the time grows nearly in proportion to $\gamma$, as the slow root says. To the left, the block crosses zero, and the time jumps down each time one fewer swing leaves the band. The lowest time, $3.6/\omega_0$, is at $\gamma \approx 1.56\,\omega_0$, a little below critical. There the first [overshoot]{.idx} is as large as the band. So critical damping is the fastest return without an overshoot. If an overshoot as large as the band is allowed, a little less damping is faster. The table gives $\omega_0t_\mathrm{s}$ for a release from rest and three widths of the band, from the exact solutions. The best values sit where the overshoot equals the band.

| Band | best $\gamma/\omega_0$ | best $\omega_0t_\mathrm{s}$ | critical | $\gamma = 0.5\,\omega_0$ | $\gamma = 4\omega_0$ |
| --- | --- | --- | --- | --- | --- |
| 5 % | 1.38 | 2.86 | 4.74 | 10.8 | 11.5 |
| 2 % | 1.56 | 3.60 | 5.83 | 14.1 | 14.9 |
| 1 % | 1.65 | 4.19 | 6.64 | 17.3 | 17.5 |

@fig:dmp-phase-plane shows the same motions in the phase plane, with $x$ across and $v$ up. Weak damping is a spiral into the origin. Strong damping runs first along the fast root to the line $v = s_+x$, and then creeps along that line to the origin.

::: figure fig:dmp-phase-plane {fig=m2-02-phase-plane width=1}
The phase plane, $x/x_0$ across and $v/\omega_0x_0$ up. (a) Weak damping, $\gamma = 0.3\,\omega_0$, from rest at $x_0$: a spiral into the origin. (b) Strong damping, $\gamma = 4\omega_0$, from eight starts on a circle: each path runs quickly to the dashed line $v = s_+x$, with $s_+ = -0.268\,\omega_0$, and creeps along it.
:::

## Door closers and cars

A [door closer]{.idx}, @fig:dmp-door-closer, is a damped oscillator with the door as its mass. A spring turns the door shut, and a piston pushes oil through a narrow channel. A screw valve sets the width of the channel, and so the damping. With the valve too open the door is underdamped: it reaches the frame at speed and slams. With the valve too closed it creeps for a long time. Set near critical damping, it closes as fast as it can without a slam. The frame stops the door at zero, so here even a small overshoot is a slam, and the fastest return without one is the goal.

::: figure fig:dmp-door-closer {fig=m2-02-door-closer width=1}
(a) A cut through a door closer. The arm of the door turns a pinion that drives a piston in a cylinder of oil, and a spring pushes the piston back. A valve sets the width of the channel through which the oil flows. (b) The angle of the door against $\omega_0t$ from $90^\circ$ at rest, for $\gamma = 0.6\,\omega_0$ (the door slams into the frame), $\gamma = 2\omega_0$ (critical) and $\gamma = 6\omega_0$ (too strong).
:::

A car rides on four springs, and a [shock absorber]{.idx}, or damper, beside each spring pumps oil through valves. @fig:dmp-car-model shows the model of one corner.

::: figure fig:dmp-car-model {fig=m2-02-car-model width=1}
(a) A quarter of a car: a quarter of the body on a spring and a damper above one wheel. (b) The bounce test: the body is pushed down by $x_0$ and let go. With $b/b_\mathrm{c} = 0.3$, as in passenger cars, it overshoots by 37 % after $\qty{0.40}{s}$ and settles after one bounce. With critical damping it does not overshoot.
:::

::: example ex:dmp-car-critical (The damping of a car)
A car of $\qty{1200}{kg}$ sits on four springs that act together as $k = \qty{80}{kN/m}$. What drag constant $b$ makes its bounce critical? Passenger cars use about 0.3 of it [@slaski2011]. How does such a car bounce?

With no damping, $\omega_0 = \sqrt{k/m} = \sqrt{\qty{8.0e4}{N/m}/\qty{1200}{kg}} = \qty{8.16}{rad/s}$, so $f_0 = \qty{1.30}{Hz}$. By @eq:dmp-critical-b,
$$ b_\mathrm{c} = 2\sqrt{km} = 2\sqrt{\qty{8.0e4}{N/m} \times \qty{1200}{kg}} = \qty{1.96e4}{kg/s} . $$
At 0.3 of this, $b = \qty{5.88e3}{kg/s}$, and with $m = \qty{1200}{kg}$ the damping rate is $\gamma = b/m = \qty{4.90}{1/s}$. Then $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2/4} = \qty{7.79}{rad/s}$, and $T_\mathrm{d} = \qty{0.807}{s}$. Pushed down and let go, the body passes its rest position and overshoots, at $t = T_\mathrm{d}/2$, by
$$ e^{-\gamma T_\mathrm{d}/4} = e^{-0.988} = 0.37 $$
of the push, as @fig:dmp-car-model shows. The next overshoot is $0.37^2 = 0.14$ of the push, so the car settles after about one bounce.
:::

Why not critical damping? A stiff damper passes each bump of the road on to the body, and a softer one rides better. The survey by [Ślaski]{.idx key="Ślaski, Grzegorz"} gives about 0.3 for passenger cars, close to 1 for racing cars, which need grip more than comfort, and below 0.1 for a worn damper [@slaski2011]. A worn damper is easy to find with the [bounce test]{.idx}: the car rocks two or three times before it stops. A real damper is not an exact linear dashpot. It resists more when it stretches than when it is pressed, and its force is not proportional to the speed [@slaski2011]. The value 0.3 is the effective damping ratio of a linear model that matches it.

The needle of an [analogue meter]{.idx key="meter!analogue"} has the same problem as the door. It should come to its reading fast, without swinging round it, so meters are built close to critical damping, and @exr:dmp-meter asks what that means in seconds.

::: check chk:dmp-regimes
1. A mass of $\qty{2.0}{kg}$ hangs on a spring of $\qty{50}{N/m}$. Find $b_\mathrm{c}$.
2. An oscillator has $\omega_0 = \qty{10}{rad/s}$ and $\gamma = \qty{26}{1/s}$. Find its two roots and its slow rate. Compare with $\omega_0^2/\gamma$.
3. A door closer slams the door. Should you open or close its valve?
:::
